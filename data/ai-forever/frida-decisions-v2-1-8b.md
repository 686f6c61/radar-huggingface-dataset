# ai-forever/FRIDA-Decisions-V2-1.8B

## Resumen

FRIDA-Decisions-V2-1.8B es un modelo de decisión estructurada desarrollado por ai-forever (Sberbank) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-2B orientado a puntuar respuestas candidatas frente a una entrada compartida de texto o imagen, en ruso o inglés. No es un modelo generativo al uso: su propósito es emitir decisiones estructuradas (elección, puntuación ordinal, sí/no y ranking) para tareas sensibles a la latencia como enrutamiento, triaje, clasificación y reranking.

El modelo tiene 1.755.489.249 parámetros (aproximadamente 1,8B), arquitectura densa de 16 capas en BF16 con un codificador de visión, y una ventana de contexto de 32.768 posiciones compartida entre el estado y los candidatos de una misma petición. Su relevancia actual radica en que ofrece una alternativa compacta y desplegable en CPU (vía ONNX con cuantización mixta INT8) o en GPU (vía vLLM con plugin específico) para tareas de decisión que tradicionalmente requerirían modelos mucho mayores o pipelines ad hoc.

El modelo está etiquetado en el Hub como `zero-shot-classification`, con soporte para `onnx`, `safetensors`, `vllm` y código personalizado (`custom_code`), y cuenta con 672 descargas y 12 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 16 capas en BF16 con codificador de visión (base: Qwen/Qwen3.5-2B) |
| Parametros totales | 1.755.489.249 (~1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones (presupuesto compartido entre estado y candidatos) |
| Tipos de cuantizacion | BF16 (checkpoint principal); INT8 mixto (paquete ONNX para CPU) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y ONNX (model.onnx + model.onnx_data, ~3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-2B con arquitectura transformer densa de 16 capas en precisión BF16, al que se ha añadido un codificador de visión para procesar imágenes junto con texto. La innovación principal no está en la arquitectura base sino en la cabeza de decisión y el protocolo de inferencia: el modelo puntúa un conjunto de respuestas candidatas contra un estado compartido (`state`, texto o hasta 16 imágenes), y admite cuatro tipos de pregunta estructurada: `choice` (elección entre al menos dos opciones), `score` (puntuación ordinal con al menos dos niveles, devolviendo el nivel esperado bajo las probabilidades), `noul` (decisión sí/no) y `ranking` (una puntuación bruta por candidato, disponible a través del servidor vLLM).

Un detalle técnico relevante es la reutilización del estado entre candidatos: en inferencia con Transformers, cuando el estado alcanza 1.536 posiciones (incluyendo parches de imagen y delimitadores), el modelo reutiliza el estado entre candidatos de la misma petición; por debajo de ese umbral procesa cada candidato de forma independiente. El autor advierte que con aritmética BF16 ambos caminos pueden producir puntuaciones ligeramente distintas y que candidatos muy próximos pueden intercambiar posiciones, por lo que recomienda `use_shared_state=False` para comparaciones directas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada sobre texto e imágenes: elección entre candidatos (`choice`), puntuación ordinal (`score`), decisión binaria sí/no (`noul`) y ranking con puntuaciones brutas (`ranking`).
- Clasificación zero-shot: el pipeline del Hub está etiquetado como `zero-shot-classification`.
- Enrutamiento y triaje: pensado explícitamente para tareas de routing y triage sensibles a la latencia.
- Reranking de candidatos: devuelve puntuaciones por candidato para reordenar listas.
- Procesamiento multimodal: admite hasta 16 imágenes por petición en la lista `images`, en base64 o data URI, en el orden en que el modelo debe leerlas.
- Multilingüe limitado: ruso e inglés.
- Integración con tooling de despliegue: soporte nativo en Transformers 5.24.1 (pipeline `decision`), vLLM 0.32.0 con plugin `frida_decisions_v2`, y ONNX Runtime en CPU sin PyTorch ni Triton.
- Sin modo de razonamiento extendido ni generación libre de texto: el modelo emite decisiones, no respuestas generativas.

## Casos de uso

- Enrutamiento de consultas en un sistema multiagente: el modelo recibe la consulta del usuario como `state` y un conjunto de agentes o intenciones como `criteria` en una pregunta `choice`, devolviendo el destino más probable. Su tamaño de 1,8B y su presupuesto de 32.768 posiciones permiten enrutar consultas largas con latencia baja.
- Triaje de tickets de soporte: con una pregunta `score` ordinal (por ejemplo, niveles de urgencia de 1 a 5), el modelo devuelve el nivel esperado bajo las probabilidades, lo que permite priorizar colas sin un modelo generativo grande.
- Clasificación zero-shot de documentos o imágenes: usando `choice` con criterios textuales, se clasifican correos, incidencias o capturas en categorías definidas en tiempo de inferencia, sin reentrenamiento.
- Reranking en pipelines RAG: tras una recuperación inicial, el modelo puntúa cada fragmento candidato contra la consulta mediante `ranking` (vía vLLM) o `score` (vía Transformers), reordenando los resultados antes de pasarlos a un generador.
- Verificación visual binaria: con `noul` e imágenes en base64, el modelo responde preguntas sí/no sobre contenido visual (por ejemplo, "¿la imagen muestra un cielo azul?"), útil en moderación o control de calidad automatizado.
- Despliegue en CPU sin GPU: el paquete ONNX mixto INT8 (~3,9 GB) permite ejecutar decisiones de texto e imagen en entornos sin PyTorch ni Triton, adecuado para edge o servidores sin acelerador.
- Filtrado previo en pipelines de moderación: decisiones binarias rápidas (`noul`) para descartar o escalar contenido antes de modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona secciones de "Evaluation" y "serving performance" con cargas de trabajo medidas, pero los valores concretos no están incluidos en la información proporcionada. Tampoco se dispone de resultados del benchmark `razvilka` enlazado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos (1,755B parámetros × 2 bytes), más overhead de activaciones y del codificador de visión; en la práctica se recomienda al menos 6-8 GB de VRAM para texto y algo más con imágenes.
- Paquete ONNX mixto INT8: descarga de ~3,9 GB en el primer uso y ejecución en CPU sin PyTorch ni Triton; el grafo cuantiza 84 proyecciones del decodificador con escalas de activación por token, mientras que el codificador de imagen, las proyecciones down del feed-forward y la cabeza de decisión permanecen en FP32.
- GPU recomendadas: no disponibles de forma explícita en la información; por tamaño, el modelo cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en BF16, y en GPUs de datacenter como A100, H100 o L40S con margen amplio.
- Despliegue: vLLM 0.32.0 con el plugin `frida_decisions_v2` (entorno Linux CUDA, Transformers 5.19.0, FLA 0.6.0); Transformers 5.24.1 con el pipeline `decision` y `trust_remote_code=True`; ONNX Runtime en CPU con el cliente `frida_onnx` del repositorio FRIDA.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona una sección de "serving performance" con cargas medidas, pero sin cifras en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDA-Decisions-V2-1.8B | ~1,8B (denso, con visión) | 32.768 posiciones | Decisión estructurada (choice, score, noul, ranking) | Apache 2.0 | Hugging Face, ONNX, vLLM |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible en la información | Generación de texto | no disponible en la información | Hugging Face |
| Alternativas de clasificación zero-shot de tamaño similar | no disponible | no disponible | Clasificación zero-shot | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base Qwen/Qwen3.5-2B, del que FRIDA-Decisions-V2-1.8B es un ajuste fino especializado en decisión estructurada con soporte de visión. No se dispone de datos de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; no hay soporte declarado para castellano ni otros idiomas.
- No es un modelo generativo: no produce texto libre, solo decisiones estructuradas; no debe usarse para generación, resumen o diálogo abierto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de decisiones incorrectas en candidatos muy próximos: el autor advierte que con BF16 los caminos con y sin estado compartido pueden producir puntuaciones ligeramente distintas y que candidatos cercanos pueden intercambiar posiciones.
- El paquete ONNX INT8 puede diferir de BF16, especialmente en rankings con puntuaciones próximas.
- La reutilización de estado entre candidatos solo se activa a partir de 1.536 posiciones; por debajo, cada candidato se procesa de forma independiente, lo que afecta al coste computacional.
- El presupuesto de 32.768 posiciones es compartido entre el estado y todos los candidatos de la petición; conjuntos de candidatos grandes reducen el espacio disponible para el estado.
- Requiere código personalizado (`trust_remote_code=True`) en Transformers y un plugin específico en vLLM (`frida_decisions_v2`), lo que añade dependencias de versiones concretas (Transformers 5.24.1 o 5.19.0, vLLM 0.32.0, FLA 0.6.0).
- El cliente ONNX descarga ~3,9 GB en el primer uso y necesita `onnx/model.onnx` y `onnx/model.onnx_data` juntos si se copia el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B, cuya licencia no está detallada en la información disponible.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible validar el rendimiento frente a alternativas sin evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/FRIDA-Decisions-V2-1.8B
- Paquete ONNX: https://huggingface.co/ai-forever/FRIDA-Decisions-V2-1.8B/tree/main/onnx
- Repositorio FRIDA en GitHub: https://github.com/ai-forever/FRIDA
- Cliente ONNX V2: https://github.com/ai-forever/FRIDA/tree/84e83c411012814ca2e8b7dd8c8863274e5930c3/decisions/v2/inference/onnx
- Benchmark razvilka: https://huggingface.co/datasets/artemsnegirev/razvilka
- Artículo en Habr (RU): https://habr.com/ru/companies/sberbank/articles/1112312/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

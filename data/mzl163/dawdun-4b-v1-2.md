# mzl163/DawDun-4B-v1.2

## Resumen

DawDun-4B-v1.2 es un modelo de decisión multimodal desarrollado por el usuario mzl163 (publicado bajo el espacio Doffe en los comandos de descarga). Se construye sobre un backbone Qwen3.5 de 4.539.265.536 parámetros (BF16, 723 tensores) y añade una cabeza clasificadora lineal independiente de 255 clases (forma [255, 2560]). Su propósito no es generar texto libre, sino devolver respuestas tipadas y una probabilidad para cada candidato propuesto en una única pasada forward, sin producir razonamiento ni texto de respuesta.

El modelo resuelve un problema concreto de los sistemas basados en LLM: la evaluación determinista y con probabilidades calibradas sobre opciones definidas por el usuario. Admite tres tipos de pregunta (`choice`, `noul` y `score` ordenado), con 2-255 candidatos para elección, probabilidad de verdad para `noul` y 2-10 niveles ordenados para `score`. Es relevante porque elimina la necesidad de parsear salidas generativas y permite puntuar candidatos de forma consistente en tareas de enrutamiento, clasificación y decisión en agentes.

El modelo acepta entradas de texto e imagen (pipeline `image-text-to-text`), con hasta 65.536 tokens de texto, hasta 10.000 tokens expandidos cuando hay imágenes y un máximo de 4 imágenes por petición (cada una limitada a 1.638.400 píxeles). Se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal Qwen3.5 (capas de atención completa bidireccionales y capas recurrentes con compuerta causales) más cabeza lineal de clasificación independiente de 255 clases |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens de texto; 10.000 tokens expandidos con imágenes |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; pesos en BF16 (model.safetensors y readout.safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), más archivos nativos de tokenizador y procesador |

## Arquitectura y entrenamiento

El modelo combina un backbone multimodal Qwen3.5 (723 tensores en BF16) con una cabeza clasificadora lineal separada de forma [255, 2560]. Las capas de atención completa son bidireccionales, mientras que las capas recurrentes con compuerta mantienen comportamiento causal. El clasificador lee un único token terminal, `<|fim_suffix|>`, tras un prefijo vacío de asistente delimitado por las etiquetas think, y no genera texto de razonamiento. Las preguntas de una misma petición se renderizan de forma independiente y se agrupan en la dimensión de batch. La temperatura es 1.0 para todas las tareas, sin caché KV, truncamiento ni filtrado de opciones.

La documentación no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles. El autor indica que los subconjuntos públicos de benchmarks se usaron para monitorización de desarrollo y selección de modelo. El paquete incluye un adaptador opcional Decision Index (`engine:D3Engine`), un archivo `runtime-equivalence.json` con comparaciones controladas frente a la implementación medida y los archivos de configuración que definen el libro de códigos de 255 clases, la cabeza y los parámetros de entrada.

## Capacidades

- Decisión tipada en una pasada: `choice` (2-255 candidatos), `noul` (probabilidad de verdad) y `score` ordenado (2-10 niveles), devolviendo una probabilidad por candidato.
- Procesamiento multimodal de texto e imagen con intercalado de marcadores `<image>` en el estado de entrada.
- Comprensión de texto de estado amplio, con hasta 65.536 tokens de entrada de texto.
- Soporte de multiple imágeness por petición (hasta 4), con conversión RGB y preprocesado de rejilla de parches bicúbica.
- Evaluación por lotes de múltiples preguntas en una misma petición, renderizadas de forma independiente.
- No genera texto de razonamiento ni de respuesta: la salida es solo la distribución sobre las clases definidas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: se envía el mensaje del usuario como `state` y un conjunto de intenciones candidatas como pregunta `choice`, obteniendo la probabilidad de cada una en una sola pasada sin parsear texto generado.
- Enrutamiento de peticiones en pipelines multi-agente: el modelo puntúa candidatos de herramientas o agentes para decidir a cuál derivar, aprovechando la salida probabilística para aplicar umbrales de confianza.
- Validación de estado con imágenes: dado un estado textual y una imagen (por ejemplo, una captura o una foto), se determina mediante `choice` o `noul` si se cumple una condición concreta.
- Puntuación ordenada en evaluaciones de calidad: con `score` y 2-10 niveles ordenados, el modelo asigna un nivel con probabilidad asociada a una respuesta o producto, útil para ranking y filtrado.
- Detección de subordinación/afirmaciones mediante `noul`: comprobar la probabilidad de que una afirmación sea verdadera dado un contexto multimodal.
- Moderación y clasificación de contenido: puntuar textos e imágenes frente a un catálogo de 255 clases definidas por el equipo, sin generación libre que introduzca variabilidad.
- Análisis de documentos largos con imagen: con hasta 65.536 tokens de texto y 4 imágenes, decidir sobre candidatos definidos en un expediente extenso.

## Benchmarks y rendimiento

El autor publica dos índices agregados de evaluación pública (Decision Index 0.4.1, edición pública de suite 0.3). No se desglosan resultados por benchmark individual en la información disponible.

| Panel | Cobertura | Índice |
|---|---|---:|
| Texto público | 37 benchmarks contados | 71.71 |
| Visión pública completa | 12.210 peticiones / 11 benchmarks | 78.379681 |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los archivos de predicciones y puntuaciones por benchmark están en el dataset Decision Index citado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible explícitamente; el repo pesa 9,1 GB y los pesos son 4.539.265.536 parámetros en BF16, lo que implica del orden de 9 GB solo en pesos, más memoria de activación y procesador multimodal.
- GPU recomendada por el autor: NVIDIA H800, entorno de referencia medido con Python 3.12, PyTorch 2.6.0+cu124, Transformers 5.13.1, flash-linear-attention 0.3.2 y causal-conv1d 1.5.0.post8.
- Se indica que la extensión CUDA necesita una wheel precompilada compatible o un kit CUDA con `nvcc` coincidente. Para otras GPU hay que instalar la pareja PyTorch/torchvision correspondiente y omitir las restricciones de referencia; esos entornos no han sido medidos para esta versión.
- Compatibilidad con GPU de consumo: no documentada en la información disponible.
- Opciones de despliegue: el paquete incluye su propio cargador (`load_model` en `inference.py`) y script `inference.py --model . --device cuda:0 --input examples/text.json`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; de hecho, el autor advierte que los cargadores genéricos de generación de texto no reconstruyen la disposición de pesos.
- Latencia y throughput: no disponibles en la información proporcionada; el autor señala que las mediciones de latencia del lado del mantenedor corresponden al leaderboard. Se aplica un presupuesto de 8.192 tokens de batch en texto, con retroceso de memoria evaluado, lo que puede hacer más lentas las entradas muy largas.

## Comparativa con modelos similares

No se dispone de resultados ni de modelos comparables cuantificados en la información proporcionada; el formato de reputación (cabeza clasificadora de 255 clases sin generación) no es directamente comparable con LLM generativos. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DawDun-4B-v1.2 | 4.539.265.536 | 65.536 tokens de texto / 10.000 con imagen | Índice texto 71.71; visión 78.379681 | Apache-2.0 | Hub; carga con su propio `load_model` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni razonamiento; cualquier tarea que requiera salida libre queda fuera de su contrato.
- El cargador debe ser el incluido; los cargadores genéricos de transformers no reconstruyen la cabeza de clasificación.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica de forma convencional al no generar texto, pero las probabilidades sobre clases pueden ser sobreconfiadas; el autor no documenta calibración más allá de la devolución de probabilidades.
- Idiomas soportados: no disponibles; el contrato menciona texto en castellano en los ejemplos pero no se acredita cobertura multilingüe.
- Restricciones de licencia: Apache-2.0, con avisos de terceros preservados en `licenses/`; se permite uso comercial siempre que se cumplan las condiciones de atribución y avisos.
- Requisitos de entorno estrictos: la extensión CUDA y dependencias como flash-linear-attention y causal-conv1d requieren compilación o wheels específicas; entornos distintos al H800/Triton 3.2 no han sido medidos.
- El archivo de equivalencia del autor aclara que no se afirma paridad bit a bit entre contextos de ejecución.
- La versión del paquete descarga desde `Doffe/DawDun-4B-v1.2` aunque el ID del repositorio es `mzl163/DawDun-4B-v1.2`; conviene verificar la ruta de descarga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha y se creó el 2026-12-25; se trata de un lanzamiento sin validación de terceros aún.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzl163/DawDun-4B-v1.2
- Dataset de resultados de Decision Index: https://huggingface.co/datasets/Doffe/DawDun-4B-v1.2-Decision-Index
- Repositorio de descarga referenciado en la model card: https://huggingface.co/Doffe/DawDun-4B-v1.2

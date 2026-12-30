# Hdatf/hdatf-Decision-4B-ko-v1

## Resumen

hdatf-Decision-4B-ko-v1 es un modelo de decisión de 4.539 millones de parámetros (clase 4B) desarrollado por LabChin, el equipo de investigación de HDATF (Hyundai ATF), y publicado el 4 de diciembre de 2026. Se construye como un ajuste fino con LoRA sobre Adjudex-4B v7 (newsbang/adjudex-4b-v7), que a su vez parte de Qwen3.5-4B, y está especializado en tareas de juicio y clasificación en coreano.

Su particularidad es que no genera texto libre: recibe una situación (texto e imágenes) junto con una lista de opciones y devuelve una distribución de probabilidad sobre esas opciones. Soporta tres tipos de pregunta: choice (hasta 255 opciones), noul (sí/no) y score (escala de 2 a 10 niveles). Esto lo convierte en una pieza orientada a evaluación automática, moderación, ranking y sistemas de decisión estructurados, más que a un asistente conversacional.

El modelo es relevante porque ocupa un nicho poco cubierto: modelos pequeños (4B) con salida probabilística calibrada en lugar de texto generativo, lo que simplifica la integración en pipelines deterministas. Declara 72,02 puntos en el Korean Jev Decision Index v0.2 (82.452 preguntas) y 67,63 en el Decision Index 0.3 público. La licencia Apache 2.0 y el formato safetensors en BF16 lo hacen desplegable en entornos CUDA con GPU de gama media-alta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) basado en Qwen3.5-4B a través de Adjudex-4B v7, ajustado con LoRA |
| Parametros totales | 4.539.265.536 (4B clase) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en la configuración del modelo; la capa de servicio incluida acepta hasta 8.192 tokens por consulta y rechaza entradas mayores sin truncar. El entrenamiento en coreano usó hasta 3.072 tokens |
| Tipos de cuantizacion | Solo BF16 publicado (≈9,1 GB). No se han publicado versiones GGUF, 4-bit ni 8-bit; las puntuaciones tras cuantización no se han medido |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Apache 2.0 (conserva el NOTICE del modelo base) |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal heredado de Qwen3.5-4B a través de la cadena Adjudex-4B v7, sobre el que se aplicó un ajuste fino con LoRA usando datos de decisión en coreano. El codificador de imagen es idéntico al del modelo base: los hashes de los 297 tensores coinciden con Adjudex-4B v7, según el autor. El modelo gestiona solicitudes con texto e imágenes (hasta 4 imágenes por petición; formatos PNG, JPEG y WEBP como data URLs, con límite de 8 MB y 16 millones de píxeles por imagen; el servidor redimensiona cada imagen a entre 256×256 y 2048×2048 píxeles totales).

El caso de uso diferenciador es la salida probabilística: no hay generación autoregresiva de texto libre, sino una distribución sobre las opciones de la consulta. Los conjuntos de datos que aparecen en las etiquetas del modelo son skt/kobest_v1, KorQuAD/squad_kor_v1, klue/klue, miracl/miracl y e9t/nsmc, además de los datos propietarios de ajuste LoRA. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se sirve a través del código HTTP incluido en el repositorio (source/src/autojev), y no está disponible la inferencia alojada de Hugging Face.

## Capacidades

- Clasificación de elección múltiple con hasta 255 opciones por pregunta, devolviendo una probabilidad por opción.
- Preguntas de sí/no (tipo noul) con salida probabilística calibrada.
- Puntuación en escala (tipo score) de 2 a 10 niveles.
- Entrada multimodal: texto e imágenes (hasta 4 por petición), útil para decisiones basadas en contenido visual combinado con contexto textual.
- Evaluación automática de LLM (llm-as-a-judge) y tareas de zero-shot classification.
- Soporte de coreano e inglés.
- No genera texto libre: la salida es siempre una distribución de probabilidad sobre opciones.
- Rechazo explícito de entradas por encima de 8.192 tokens en el servidor incluido, sin truncado silencioso.

## Casos de uso

- Evaluación automática de respuestas de LLM (judge): se envía un prompt con la pregunta, la respuesta candidata y varias alternativas; el modelo devuelve probabilidades sobre qué opción es la mejor, permitiendo construir rankings robustos sin post-procesar texto generado.
- Moderación de contenido en coreano: para cada pieza de contenido se definen categorías de riesgo como opciones y se obtiene una probabilidad por categoría, con umbrales configurables para activar revisiones humanas.
- Enrutamiento de tickets y solicitudes en atención al cliente: el sistema define las categorías de destino como opciones; el modelo calcula la probabilidad de pertenencia a cada departamento y deriva el ticket, con soporte para adjuntar capturas de pantalla hasta cuatro imágenes.
- Clasificación de documentos con imágenes adjuntas: por ejemplo, verificación de reclamaciones con fotos de producto, comprobantes o facturas; el modelo recibe el texto descriptivo y las imágenes y devuelve probabilidad por categoría de decisión (aceptar, rechazar, revisionar).
- Sistemas de puntuación de calidad (QA) sobre respuestas de modelos: la escala de 2 a 10 niveles permite convertir la evaluación de calidad en un score numérico probabilístico, útil para monitorizar modelos en producción.
- Sistemas de decisión en pipeline de datos: selección automática entre hipótesis de extracción o entre traducciones candidatas, con umbrales de confianza basados en la probabilidad devuelta por opción.

## Benchmarks y rendimiento

Los resultados siguientes proceden del model-index de la model card y están marcados como no verificados (verified: false).

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| Korean Jev Decision Index v0.2 (82.452 preguntas) | Score oficial (score.py) | 72,02 | Dataset bzantium/korean-jev-decision-index; evaluado el 2026-12-04 |
| Decision Index 0.3 (conjunto público) | Score oficial del kit | 67,63 | Dataset multimodalart/decision-index-leaderboard; evaluado el 2026-12-09. 140.178 preguntas, de las que 30 superaban 8.192 tokens y fueron rechazadas (contabilizadas como fallo) |

Datos complementarios declarados por el autor en la model card (no forman parte del model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| Typed Decisions (test de 400 casos, 2.000 decisiones) | Exactitud | 0,6905 |
| Typed Decisions | KL | 0,1993 |
| Typed Decisions | Brier | 0,1053 |
| Typed Decisions | ECE | 0,0304 |
| Decision Index 0.3 (modelo base Adjudex-4B v7, referencia) | Score oficial del kit | 68,01 |

El propio autor señala que en la tabla zero-shot de Typed Decisions el modelo ocupa la posición 33 de 50 modelos, y que el modelo base obtiene 0,38 puntos más en Decision Index 0.3. No hay resultados publicados de benchmarks de visión (por ejemplo, Vision Decision Index). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida oficialmente; el autor indica que el mínimo no está caracterizado. Con los pesos BF16 (9.078.531.072 bytes, ≈9,1 GB) el requisito teórico mínimo de memoria para cargar pesos es de unos 10 GB, más el espacio para el contexto activo y las imágenes; no hay mediciones confirmadas.
- GPU de referencia usada por el autor: Nintendo B200 en partición MIG 1g.45gb (una por servidor), en BF16.
- Cabe en GPU de consumo: no hay datos de que se haya probado en GPUs de consumo. Con 9,1 GB de pesos BF16, tarjetas de 16 GB o 24 GB serían candidatas, pero no está verificado por el autor. Las versiones cuantizadas (GGUF/4-bit/8-bit) no están publicadas.
- Despliegue: el repositorio incluye un servidor HTTP propio en source/src/autojev sobre pesos de Hugging Face. No hay integración con vLLM, Ollama, llama.cpp ni TGI documentada en la información disponible. No está habilitada la inferencia alojada de Hugging Face.
- Latencia y throughput: no disponibles. El informe no aporta tiempos por pregunta ni características de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdatf-Decision-4B-ko-v1 | 4.539 M | 262.144 tokens de config; 8.192 por consulta en el servidor incluido | 72,02 en Korean Jev Decision Index v0.2; 67,63 en Decision Index 0.3 | Apache 2.0 | Pesos BF16 en Hugging Face, sin inferencia alojada |
| Adjudex-4B v7 (newsbang) | Clase 4B (modelo base) | No disponible en esta ficha | 68,01 en Decision Index 0.3 | No disponible | Pesos en Hugging Face |
| Qwen3.5-4B (modelo base de la cadena) | Clase 4B | No disponible en esta ficha | No aplica (modelo generativo, no de decisión) | No disponible en esta ficha | Pesos en Hugging Face |

No hay en la información disponible datos suficientes para comparar con otras alternativas de la categoría (modelos de decisión de 4B, jueces LLM open source o clasificadores calibrados). No se dispone de parámetros de contexto, licencias ni puntuaciones de terceros como para construir una tabla comparativa más allá de los modelos de la cadena de construcción indicados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo se entrenó sobre datos de coreano y podría heredar sesgos de los datasets de origen (klue, kobest, nsmc, miracl, KorQuAD) y del modelo base Qwen3.5-4B.
- Riesgo de alucinación: la salida no es texto libre, sino probabilidades sobre opciones; el riesgo relevante es de calibración deficiente de esas probabilidades, no de invención textual. En Typed Decisions el ECE declarado es 0,0304, lo que mide desviación entre confianza y precisión.
- Limitaciones de contexto e idioma: el servidor incluido solo admite hasta 8.192 tokens por pregunta y rechaza entradas mayores (en la evaluación global, 30 de 140.178 preguntas fallaron por esta razón). El entrenamiento en coreano usó hasta 3.072 tokens. El soporte multilingüe se limita a coreano e inglés; no se han validado otros idiomas.
- Rendimiento en visión: no hay ninguna puntuación medida; el codificador de imagen es el del modelo base sin cambio y no se ha evaluado en benchmarks visuales.
- Cuantización no disponible: solo BF16, lo que excluye despliegues en GPUs con menos de ~10 GB de VRAM hasta que se publiquen versiones cuantizadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor mantiene el NOTICE del modelo base y hay que conservarlo al redistribuir.
- Caveats de producción: la evaluación declara scores no verificados; el autor indica que el modelo base obtiene 0,38 puntos más en Decision Index 0.3 que este modelo ajustado en coreano, lo que sugiere un compromiso entre rendimiento global y específico de coreano. No hay inferencia alojada, y el servidor HTTP bundled es el único punto de entrada documentado.
- Despliegue: no hay integraciones documentadas con vLLM, llama.cpp, Ollama ni TGI; cualquier integración de producción requerirá envolver el servidor propio o reescribir la capa de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
- Modelo base Adjudex-4B v7: https://huggingface.co/newsbang/adjudex-4b-v7
- Resultados de Decision Index (dataset): https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1
- Korean Jev Decision Index v0.2 (dataset): https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Decision Index 0.3 public suite (leaderboard): https://huggingface.co/datasets/multimodalart/decision-index-leaderboard
- Datasets de referencia usados en las etiquetas: https://huggingface.co/datasets/skt/kobest_v1, https://huggingface.co/datasets/KorQuAD/squad_kor_v1, https://huggingface.co/datasets/klue/klue, https://huggingface.co/datasets/miracl/miracl, https://huggingface.co/datasets/e9t/nsmc

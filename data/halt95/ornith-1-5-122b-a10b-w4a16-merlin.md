# halt95/Ornith-1.5-122B-A10B-W4A16-Merlin

## Resumen

Ornith-1.5-122B-A10B-W4A16-Merlin es una cuantización de pesos publicada por el usuario halt95 sobre el modelo base ornith-ai/Ornith-1.5-122B, un fine-tune de Qwen3.5-122B-A10B. Se trata de un modelo de mezcla de expertos (MoE) con 128.257.390.832 parámetros totales y aproximadamente 10.000 millones activos por token, que incorpora torre de visión y una ventana de contexto de 262.144 tokens. La versión cuantizada reduce el peso en disco de unos 233 GiB a aproximadamente 66 GiB mediante expertos en INT4, lo que permite servir el modelo completo, con todo su contexto, en cuatro GPU de 24 GB.

El checkpoint está pensado para ejecutarse con el motor Merlin (versión 3.0.2.5), un servidor compatible con la API de OpenAI que implementa decodificación especulativa con la capa MTP (multi-token prediction) del propio modelo, caché KV en FP8 E4M3 con escalas estáticas y reparto del modelo entre GPU Ampere (sm86). La relevancia actual del artefacto es práctica: demuestra que un MoE de 122B con visión y 262K de contexto puede desplegarse en hardware de consumo profesional (RTX 3090) sin renunciar a la ventana completa, algo que en BF16 requeriría bastante más memoria.

La ficha describe el checkpoint cuantizado, no el modelo base original. Los detalles de entrenamiento, composición del dataset y benchmarks de calidad del modelo base no están disponibles en la información proporcionada; los únicos datos de rendimiento publicados son de inferencia (throughput y latencia) sobre cuatro RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet y capas de atención completa, más torre de visión y capa MTP; derivado de Qwen3.5-122B-A10B |
| Parametros totales | 128.257.390.832 |
| Parametros activos | Aproximadamente 10B por token (denominación A10B); 256 expertos enrutados por capa en 48 capas |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simétrico, proyecciones QKV/Z y salida de Gated DeltaNet en INT8 por canal, resto en BF16, caché KV en FP8 E4M3 con escalas estáticas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), empaquetado para vLLM y para el motor Merlin |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-122B-A10B, una arquitectura MoE con 48 capas que combina dos mecanismos de atención: 36 capas Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención completa. Cada capa enruta tokens hacia 256 expertos más expertos compartidos, con unos 10B parámetros activos por token. Incorpora además una torre de visión, lo que habilita la modalidad image-text-to-text, y una capa MTP (multi-token prediction) que se reutiliza como cabeza de borrador para decodificación especulativa.

El checkpoint de halt95 no reentrena el modelo: aplica cuantización post-entrenamiento con compressed-tensors. Los expertos enrutados, incluidos los de la capa MTP, pasan a INT4 con granularidad de grupo 128 y simetría; las proyecciones QKV/Z y de salida de las capas DeltaNet quedan en INT8 por canal; y se mantienen en BF16 las 12 capas de atención completa, los expertos compartidos, los routers, los parámetros a/b y convolucionales de DeltaNet, las normas, los embeddings, el lm_head (que también actúa como cabeza de borrador), el resto de componentes MTP y la torre de visión. La caché KV se almacena en FP8 E4M3 con escalas estáticas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) mediante torre de visión en BF16.
- Modo de razonamiento extendido: la model card indica "thinking on" en las mediciones de rendimiento, con etiquetas think en la generación.
- Decodificación especulativa nativa mediante la capa MTP, usada por el motor Merlin para acelerar la generación.
- Conversación multi-turno (tag conversational) con formato compatible con la API de OpenAI a través de Merlin.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la ventana larga y el modo thinking lo hacen viable, pero no hay confirmación documentada.

## Casos de uso

- Análisis de documentos largos con imágenes: informes, contratos o expedientes de hasta 262K tokens junto con figuras y capturas, aprovechando la ventana completa en cuatro RTX 3090 y la torre de visión para extraer y resumir contenido mixto.
- Asistencia sobre bases de código extensas: el contexto de 262K permite cargar repositorios medianos completos y mantener conversaciones de refactorización con historial largo, con decodificación especulativa para reducir la latencia en respuestas largas.
- Procesamiento por lotes de conversaciones: con 522 tok/s agregados en ocho peticiones concurrentes de 16K tokens, es adecuado para tareas de extracción, clasificación o resumen en cola sobre GPU de 24 GB.
- Despliegue en infraestructura propia de gama media: equipos con cuatro RTX 3090 pueden ofrecer un endpoint compatible con OpenAI para prototipos y entornos internos, sin depender de clústeres de A100/H100.
- Investigación en eficiencia de inferencia: la combinación de W4A16, caché KV en FP8 y decodificación especulativa con MTP sirve como banco de pruebas reproducible para estudiar compromisos entre precisión, memoria y throughput.
- Prellenado de prompts muy largos: con 4.101 tok/s de prellenado para un prompt de 100K tokens, es viable indexar o resumir corpus grandes en una sola pasada antes de la generación.
- Evaluación de cuantización: comparar este checkpoint INT4/INT8 contra el modelo base en BF16 permite medir la degradación introducida por la cuantización en tareas de visión y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos publicados son de rendimiento de inferencia sobre cuatro RTX 3090 con el motor Merlin 3.0.2.5 y modo thinking activado:

| Metrica | Valor |
|---|---|
| Decodificacion, un stream (contexto 4K) | 152 tok/s |
| Decodificacion, un stream (contexto 262K) | 106 tok/s |
| Decodificacion agregada, 8 peticiones concurrentes de 16K | 522 tok/s |
| Prellenado (prompt de 100K tokens) | 4.101 tok/s |
| Contexto maximo en 4x RTX 3090 | 262K |
| Sesiones concurrentes a contexto completo | 3 |

## Requisitos de hardware

- VRAM: el checkpoint ocupa aproximadamente 66 GiB en disco; en la configuración probada se reparte entre 4 GPU de 24 GB (96 GB totales) para sostener 262K de contexto y tres sesiones simultáneas.
- GPU recomendadas: 4× RTX 3090 (24 GB, Ampere, sm86) es la configuración validada. Otras tarjetas se remiten a la matriz de hardware del motor Merlin; no hay datos publicados para A100, H100 o RTX 4090 en esta información.
- GPU de consumo: sí cabe en GPU de consumo, pero no en una sola; se requieren cuatro RTX 3090 según la model card.
- RAM de sistema: no medida.
- Almacenamiento: unos 66 GiB para los pesos, más el motor y las cachés.
- Opciones de despliegue: motor Merlin 3.0.2.5 (servidor compatible con OpenAI en 127.0.0.1:8000) mediante setup.sh; la librería declarada es vLLM y el formato compressed-tensors, pero no se documenta compatibilidad directa con llama.cpp, Ollama o TGI.
- Latencia y throughput: 152 tok/s en un stream con contexto de 4K y 106 tok/s con 262K; 522 tok/s agregados con ocho peticiones concurrentes; 4.101 tok/s de prellenado con prompt de 100K.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Ornith-1.5-122B-A10B-W4A16-Merlin | 128,3B | ~10B | 262K | Si | MIT | 4× RTX 3090, motor Merlin |
| ornith-ai/Ornith-1.5-122B (base, BF16) | 122B | ~10B | 262K (segun model card del checkpoint) | Si | MIT | Requiere aproximadamente 233 GiB, fuera de GPU de 24 GB |
| Qwen3.5-122B-A10B (modelo de origen) | 122B | ~10B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar calidad con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- Al ser una cuantización INT4/INT8, puede presentar degradación de precisión frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos; no hay documentación específica sobre tasas de error del modelo base.
- Sesgos conocidos: no disponible en la información proporcionada; el modelo base no documenta su composición de datos ni procesos de alineación.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del inglés sin evaluación previa.
- Tool calling, uso como agente y comportamiento multilingüe no están documentados; conviene validarlos antes de usarlos en producción.
- El despliegue validado depende del motor Merlin 3.0.2.5 y de cuatro RTX 3090; no se garantiza funcionamiento en otras configuraciones ni con vLLM estándar.
- La RAM de sistema requerida no está medida, lo que añade incertidumbre al dimensionar el host.
- El modelo tiene un volumen de descargas bajo (179) y un solo like, por lo que la validación comunitaria es escasa.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright; verificar además las condiciones del modelo base y de Qwen3.5.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/ornith1.5/benchmarks/2026-11-21/BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin/blob/main/LICENSE

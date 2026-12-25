# maykef/Qwen3.5-122B-A10B-W5A16-Humming

## Resumen

Qwen3.5-122B-A10B-W5A16-Humming es una conversión independiente de precisión mixta del modelo Qwen/Qwen3.5-122B-A10B, publicada por el usuario maykef en Hugging Face. El checkpoint comprime los pesos originales de 250,2 GB en BF16 hasta 87,5 GB mediante cuantización mixta (expertos enrutados a 5 bits, proyecciones de atención y expertos compartidos a 8 bits), lo que permite servir el modelo completo en una única GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB.

El modelo resuelve un problema práctico de despliegue: el Qwen3.5-122B-A10B original no cabe en una sola GPU, y esta conversión reduce tanto el espacio en disco como la memoria de vídeo necesaria sin requerir datos de calibración, entrenamiento ni ajuste fino. Emplea vLLM estándar y aprovecha la capa de predicción multi-token (MTP) nativa del modelo para decodificación especulativa.

Es relevante porque demuestra que un modelo MoE de 122B parámetros totales y 10B activos puede servirse en hardware de gama profesional (una sola tarjeta de 96 GB) con velocidades de 192 a 241 tokens/s según la tarea y un consumo energético de 1,66 a 2,06 J por token generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal DeltaNet y atención completa; 48 capas, 12.288 expertos enrutados (8 activos por token) |
| Parametros totales | 122B (según nombre del modelo; recuento del repo sin verificar) |
| Parametros activos | 10B (según nombre del modelo) |
| Longitud de contexto | 32.768 tokens por defecto (`MAX_CONTEXT`), configurable |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados a 5 bits empaquetados (escala BF16 por cada 64 pesos); expertos compartidos, proyecciones Q/K/V/output de atención completa, DeltaNet y capa MTP a 8 bits; embeddings, cabeza de salida, routers, normas y codificador de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (empaquetado de precisión mixta Humming), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base, Qwen3.5-122B-A10B, es un transformer de mezcla de expertos (MoE) con 48 capas y 12.288 expertos enrutados, de los cuales se activan 8 por token. La arquitectura combina atención lineal DeltaNet con atención completa. La conversión de maykef no modifica la arquitectura ni entrena nuevos pesos: reorganiza los tensores en representaciones empaquetadas de precisión mixta (5 bits para expertos enrutados, 8 bits para el resto de componentes sensibles) con una escala BF16 por cada 64 pesos, manteniendo las activaciones en BF16.

La innovación destacada es la inclusión de la capa MTP (multi-token prediction) nativa del modelo a 8 bits, que actúa como borrador en decodificación especulativa: propone tres tokens por paso que el modelo completo verifica. Según la model card, esto eleva el rendimiento de decodificación de 122,5 a 227,5 tokens/s con prompt de 512 tokens, y de 118,5 a 193,7 tokens/s con prompt de 16K. El backend de atención Triton, combinado con MTP, reduce la penalización por contexto largo. No hubo RLHF ni DPO adicionales durante la conversión; el modelo base conserva su entrenamiento original.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think) y opción de desactivarlo mediante `enable_thinking`.
- Razonamiento matemático y de código de alto rendimiento (241 tokens/s en matemáticas, 240 en código según la model card).
- Capacidades de visión: pipeline `image-text-to-text`, con soporte de una imagen por petición (`--limit-mm-per-prompt`). El vídeo no se ha probado.
- Tool calling y function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Decodificación especulativa mediante MTP con 3 tokens propuestos por paso (configurable con `MTP_TOKENS`).
- Razonamiento multi-paso en cadenas largas dentro de la ventana de 32.768 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Separación del texto de razonamiento mediante `--reasoning-parser qwen3`.

## Casos de uso

- Atención al cliente automatizada: el modelo maneja conversaciones multi-turno con 32.768 tokens de contexto y 192 tokens/s en modo conversacional, adecuado para diálogos largos con historial extenso en una sola GPU.
- Generación de código en producción: con 240 tokens/s en tareas de código y soporte de tool calling, puede integrarse en asistentes de IDE o pipelines que requieran invocar herramientas.
- Razonamiento matemático y análisis técnico: 241 tokens/s en matemáticas permite resolver problemas complejos en línea sin modelos externos.
- Procesamiento de imágenes con preguntas: el soporte de una imagen por petición permite tareas de descripción, extracción de información o clasificación visual en entornos de servidor único.
- Agentes autónomos con uso de herramientas: la combinación de razonamiento extendido y function calling habilita flujos multi-paso con verificación de acciones.
- Despliegue en infraestructura con restricciones de energía: el consumo de 1,66 a 2,06 J por token permite servir el modelo dentro de límites térmicos y de potencia (400 W) en centro de datos.
- Sustitución de modelos de mayor latencia en aplicaciones interactivas: 192–241 tokens/s en un solo GPU ofrece respuesta casi en tiempo real sin clústeres distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son internos de la model card:

| Metrica | Valor |
|---|---|
| Decodificación, prompt 512 tokens (paso 1: pesos mixtos) | 122,5 tokens/s |
| Decodificación, prompt 512 tokens (paso 4: MTP + Triton) | 227,5 tokens/s |
| Decodificación, prompt 16K (paso 1) | 118,5 tokens/s |
| Decodificación, prompt 16K (paso 4) | 193,7 tokens/s |
| Energía por token, 512/16K (paso 1) | 3,33 / 3,44 J |
| Energía por token, 512/16K (paso 4) | 1,71 / 2,03 J |
| Velocidad en conversación (1 petición, 400 W) | 192 tokens/s |
| Velocidad en código | 240 tokens/s |
| Velocidad en matemáticas | 241 tokens/s |

Mediana de cinco ejecuciones, una petición, 256 tokens generados.

## Requisitos de hardware

- VRAM estimada: 87,5 GB de pesos en disco; el checkpoint se sirve completo en una RTX PRO 6000 Blackwell de 96 GB con uso del 92 % de memoria GPU (`GPU_MEMORY`).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, validada). Otras GPU no han sido validadas.
- ¿Cabe en GPU de consumo? No: el tamaño de 87,5 GB excede la VRAM de cualquier GPU consumer disponible (RTX 4090 = 24 GB).
- Opciones de despliegue: vLLM estándar (imagen fijada por digest en `serve.sh`), con endpoint OpenAI-compatible en `http://127.0.0.1:8000/v1`. No requiere kernels personalizados ni parches.
- Latencia y throughput: 192–241 tokens/s de decodificación; 2,0 s hasta el primer token con prompt de 16K (backend Triton). Arranque del servidor: ~2 min la primera vez (compilación de kernels), 35–55 s posteriores.
- Entorno probado: Linux, Docker con acceso a GPU, driver 595.84, vLLM 0.36.0rc1.dev564.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-W5A16-Humming (este) | 122B totales / 10B activos | 32.768 tokens por defecto | Apache 2.0 | Hugging Face, vLLM | Cuantizado a precisión mixta, 87,5 GB, una GPU de 96 GB |
| Qwen/Qwen3.5-122B-A10B (base) | 122B / 10B activos | No disponible | Apache 2.0 | Hugging Face | 250,2 GB en BF16; no cabe en una sola GPU |
| Otros MoE de escala similar | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparables en la información |

## Limitaciones y advertencias

- Conversión independiente: el equipo de Qwen no produjo ni respalda este checkpoint; el rendimiento y la calidad pueden diferir de los del modelo base.
- Solo se ha validado en una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB con el entorno y la versión de vLLM documentados; otros hardware y versiones no están verificados.
- La cuantización a 5 bits en expertos enrutados puede degradar la calidad frente al BF16 original; la model card solo menciona que la perplejidad quedó dentro de la variación entre ejecuciones en un subconjunto pequeño, sin datos de benchmarks estándar.
- El modo de razonamiento está activado por defecto, lo que consume tokens adicionales y latencia; requiere `enable_thinking: false` para respuestas cortas.
- El vídeo no se ha probado; la multimodalidad se limita a una imagen por petición.
- Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; el archivo LICENSE proviene del modelo base y debe respetarse.
- Las configuraciones de MTP y Triton pueden afectar a la latencia de primer token en prompts largos (2,0 s frente a 1,6 s en 16K).
- El recuento de parámetros del repo no está verificado; no deben extraerse conclusiones de memoria o tamaño de pesos a partir de él.

## Enlaces

- [Hugging Face: maykef/Qwen3.5-122B-A10B-W5A16-Humming](https://huggingface.co/maykef/Qwen3.5-122B-A10B-W5A16-Humming)
- [Modelo base: Qwen/Qwen3.5-122B-A10B](https://huggingface.co/Qwen/Qwen3.5-122B-A10B)
- [Licencia Apache 2.0 del modelo base](https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE)

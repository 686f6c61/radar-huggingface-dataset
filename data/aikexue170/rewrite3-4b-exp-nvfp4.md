# aikexue170/rewrite3-4b-exp-nvfp4

## Resumen

rewrite3-4b-exp-nvfp4 es una cuantización NVFP4 (W4A4 con calibración AWQ vía NVIDIA ModelOpt) de rewrite3-exp-4B, un modelo de 4B parámetros desarrollado por aikexue170 (usuario de Hugging Face) sobre el base Qwen3.5-4B. Su tarea es la reescritura de texto narrativo generado por IA (web novels) para eliminar los patrones característicos de AIGC —fórmulas sintácticas repetitivas, explicaciones redundantes, paralelismos y exceso emocional— preservando el significado original.

La aportación técnica principal de la serie rewrite3 frente a rewrite2 es un razonamiento de cadena de pensamiento (CoT) entrenado, no inyectado por prompt: el modelo analiza cada oración (tipo de patrón, puntuación de "maldad" proporcionada por un modelo JEVnovel) antes de emitir la reescritura, separados por una etiqueta de cierre think. Se entrenó con LoRA SFT y posteriormente se le añadió una cabeza MTP (Multi-Token Prediction) en bf16 para decodificación especulativa.

Es relevante para desarrolladores que despliegan filtros de reescritura de texto generado en pipelines editoriales o herramientas interactivas de escritura: esta variante NVFP4 está pensada para minimizar huella de VRAM en GPUs de gama baja o media, y el repositorio incluye una configuración de vLLM lista para usar con decodificación especulativa MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con cabeza MTP añadida para decodificación especulativa |
| Parámetros totales | 4B (según nombre del modelo; no verificados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (valorconfigurado en el comand vLLM)
| Tipos de cuantización | NVFP4 W4A4 con calibración AWQ (ModelOpt), etiquetada como 8-bit en los tags del repo; la cabeza MTP se mantiene en bf16 |
| Idiomas soportados | Chino (según el contenido de la model card); no disponibles de forma oficial |
| Licencia | No disponible (la model card indica que los pesos siguen la licencia del base Qwen3.5, sin detallarla) |
| Formato de pesos | Safetensors (un único archivo, repo de 4,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se ha adaptado mediante LoRA SFT con un dataset construido específicamente para la tarea de reescritura anti-AIGC. El corpus original está formado por 20000 textos de novelas web escritas por humanos (con contenido SFW y NSFW), a partir de los cuales se generaron pares (original, versión degradada a AIGC) aplicando más de 100 patrones de estilo AIGC (sintaxis, ritmo, tono, imágenes, transiciones, excesos explicativos) mediante un modelo generador (deepseek v4.1 flash 1017 citado en la model card).

La versión degradada se puntuó oración por oración con un modelo profesor JEVnovel (jevnovel3 27B) para obtener una probabilidad de estilo "AIGC extremo" por oración, y un modelo de análisis (gemini 4 argon) generó las cadenas de razonamiento que explican por qué una oración está degradada, cómo puntúa y qué haría un escritor humano. La cabeza MTP, añadida tras el SFT, reporta un acierto top-1 bajo teacher forcing del 72,8 % y un accept_proxy del 83,7 %, lo que permite activar decodificación especulativa con 2 tokens candidatos sin infraestructura adicional.

Adicionalmente, la tarea de esta versión exp está definida como "modo compresión": el objetivo es reducir la longitud del texto de entrada a un rango de 0,4 a 1,0 veces el original (mediana en ~0,7), dado que los textos humanos son más densos que los generados por IA.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de significado.
- Razonamiento explícito (CoT) entrenado: analiza cada oración antes de reescribirla.
- Utilización de puntuaciones por oración proporcionadas en la entrada (formato `【0.04】` o `【NA】`) para ponderar la agresividad de la reescritura.
- Generación en una sola pasada (sin troceado del texto), con generalización a textos de varios miles de caracteres.
- Capacidad de reducir la longitud (compresión) del texto de entrada.
- Soporte de decodificación especulativa mediante la cabeza MTP embebida.
- Capacidad de seguir una instrucción de tarea suministrada en `INSTRUCTION.txt`.
- No se menciona soporte de tool calling, function calling, visión, audio ni razonamiento multi-paso generalista.
- Idiomas más allá del chino: no disponibles.

## Casos de uso

- Limpieza de manuscritos generados por IA en editoriales de novela web: el modelo reescribe por oraciones, señala los patrones AIGC y reduce la longitud del texto, encajando en una etapa de post-proceso editorial previa a la revisión humana.
- Herramienta de reescritura interactiva para autores: integrada en un frontend web (la model card cita como backend el proyecto `bei-leng/rewrite`), permite volcar un capítulo y obtener una versión reescrita con análisis por oración.
- Integración con SillyTavern: el backend citado permite conectar el modelo a esta interfaz de role-play, útil para usuarios que generan narrativa larga y quieren pulir automáticamente la salida.
- API de reescritura como servicio: el modelo puede exponerse mediante vLLM (con decodificación especulativa activada) y consumirse desde pipelines editoriales o herramientas de terceros.
- Filtrado de estilo AIGC en datasets: para limpiar corpus de entrenamiento o de evaluación generados por IA, el modelo puede aplicarse como reescritor en lote con un tutor JEVnovel externo que aporte las puntuaciones por oración.
- Compresión de texto generado: al reducir sistemáticamente la longitud a 0,4-1,0 veces la original, sirve para densificar capítulos inflados por modelos generativos antes de su publicación.
- Experimentación académica en detección y reparación de estilo generativo: el repositorio expone la cadena de análisis (patrón detectado, puntuación, propuesta de edición) que puede registrarse para estudiar patrones AIGC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

Los únicos datos de rendimiento numérico reportados por el autor son sobre la cabeza MTP:
- teacher-forced top-1: 72,8 %
- accept_proxy: 83,7 %
- Ratio de compresión objetivo: 0,4 a 1,0 (mediana 0,7)

## Requisitos de hardware

- VRAM estimada para inferencia (W4A4 NVFP4): aproximadamente 2-3 GB para los pesos cuantizados del cuerpo de 4B; la cabeza MTP en bf16 añade unos cientos de MB adicionales. El repo pesa 4,2 GB en disco.
- GPU recomendadas para cuantización NVFP4: GPUs Blackwell (B100/B200/RTX 50). GPUs Ampere/Hopper pueden cargar cuantizaciones NVFP4 con soporte parcial, pero es necesario verificar el soporte de vLLM.
- ¿Cabe en GPU de consumo? Sí, en RTX 50 con soporte NVFP4 nativo; en RTX 3090/4090 se requiere verificar la ruta de ejecución NVFP4 de vLLM (las cuantizaciones W4A4 NVFP4 están optimizadas para Blackwell).
- Despliegue: la model card indica vLLM >= 0.28 con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`, `--max-model-len 32768` y `--gpu-memory-utilization 0.85`. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda activar la decodificación especulativa MTP para mejorar el rendimiento en GPUs modestas.
- Presupuesto de tokens: se sugiere `max_tokens=6144` para la generación (la cadena de razonamiento suele consumir 3000-4000 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewrite3-4b-exp-nvfp4 (este) | 4B | 32768 | Según Qwen3.5 base (no detallada) | Safetensors NVFP4, Hugging Face |
| rewrite2-4b (versión anterior de la serie) | 4B | No disponible | No disponible | GGUF en Hugging Face (`beileng/rewrite2-4b-gguf`) |
| Qwen3.5-4B (base sin adaptar) | 4B | No disponible | Según original de Qwen | Varios formatos, Hugging Face |
| jev-novel-3-0.8b-fp8 | 0,8B | No disponible | Según original | FP8, Hugging Face |

Comparativa respecto a rewrite2-4b: rewrite3-exp añade CoT entrenada y elimina la necesidad de trocear la entrada; también reduce la longitud del texto (compresión) frente a rewrite2. El modelo se distribuye como cuantización NVFP4, orientada a GPUs Blackwell, mientras que rewrite2 se publicó en GGUF para llama.cpp.

## Limitaciones y advertencias

- Es una versión experimental (exp): el autor indica que el modelo no recibirá actualizaciones y que el próximo rewrite3 oficial tendrá mejor rendimiento.
- La tarea de esta versión es "compresión": el output será siempre igual o más corto que el input (0,4-1,0 veces). No sirve para tareas en las que se necesite preservar o ampliar la extensión del texto.
- Dependencia del formato de entrada: es necesario introducir una puntuación JEVnovel por oración (`【0.04】` o `【NA】`). Sin puntuaciones, la reescritura tiende a ser poco agresiva.
- Sin puntuaciones oficiales de benchmarks generalistas: rendimiento en MMLU, HumanEval, GSM8K, etc. no publicado.
- Riesgo de alucinación: no evaluado en la información disponible; la tarea narrativa puede introducir cambios de matiz o reinterpretaciones semánticas pese a la instrucción de preservar el significado.
- Sesgos: no evaluados. El corpus de entrenamiento incluye obras SFW y NSFW y proviene de plataformas de web novel en chino, por lo que puede heredar sesgos estilísticos de ese dominio.
- Licencia: la model card no detalla la licencia concreta de Qwen3.5 base; antes de uso comercial debe verificarse la del modelo base.
- Idioma: no hay evidencia de soporte robusto para idiomas distintos del chino.
- Advertencia de etiquetas: la salida usa etiquetas think para separar análisis y texto reescrito; cualquier integración debe parsear esta etiqueta (por ejemplo, con el campo `reasoning_content` de llama.cpp o con un split manual).
- Requiere vLLM >= 0.28 con MTP para la decodificación especulativa; entornos sin esta versión perderán la mejora de rendimiento sin dejar de funcionar.
- No hay evidencia de soporte para tool calling ni uso como agente generalista.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/aikexue170/rewrite3-4b-exp-nvfp4
- Repositorio de la model card (backend de reescritura): https://github.com/bei-leng/rewrite
- Modelo anterior / referencia de la serie: https://huggingface.co/beileng/rewrite2-4b-gguf
- Modelo JEVnovel 0.8B FP8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Documentación del base (Qwen3.5): no disponible en la información proporcionada
- Paper: no disponible
- Demo: no disponible

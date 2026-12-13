# imYChaudhary22/zen-polish-v32-3bit

## Resumen

Zen-polish-v32-3bit es la cuantización a 3 bits del modelo Kanso Satori 1.0 de BuilderHelm AI (anteriormente ZenVoice), un fine-tune de Qwen3-4B-Instruct-2507 especializado en la limpieza de dictado. Su tarea no es la generación de texto general, sino tomar la salida cruda de un sistema de reconocimiento automático del habla (ASR) y restaurar puntuación, mayúsculas, formas escritas de números, fechas, horas, importes, correos y URL, además de eliminar muletillas y reinicios falsos. Está pensado para ejecutarse íntegramente en local sobre Apple Silicon mediante MLX.

El modelo conserva los 4.022 millones de parámetros de la base, pero comprime los pesos a 3 bits con la técnica DWQ (distilled weight quantization) y tamaño de grupo 64, lo que reduce el artefacto a 1,76 GB frente a los 2,26 GB de la variante de 4 bits. Según el autor, la motivación es ofrecer el modelo de 4B por debajo de los 2 GB y ganar velocidad de decodificación (unos 58 tok/s frente a 47 en un Apple M5), a costa de cierta pérdida de calidad en dictados medios y en datos fuera de distribución.

Es relevante ahora porque demuestra un patrón de despliegue de modelos pequeños y especializados en el dispositivo, con licencia Apache-2.0 y sin dependencia de la nube, algo atractivo para aplicaciones de productividad y dictado. No obstante, el propio autor recomienda esta build solo si se necesita el 4B por debajo de 2 GB; en caso contrario, aconseja la versión de 4 bits o el modelo Lite de 1,7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits DWQ, tamano de grupo 64 |
| Idiomas soportados | ingles (limpieza de dictado en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parámetros, sobre el que se aplicó un fine-tune para la tarea de limpieza de dictado. El adaptador resultante se fusionó en los pesos bf16 (Kanso-Satori-1.0-bf16) y posteriormente se cuantizó a 3 bits con DWQ, una técnica de cuantización destilada que ajusta los pesos cuantizados contra objetivos de logits del modelo bf16 original.

El proceso de cuantización DWQ empleó 1.024 muestras de entrenamiento de hasta 512 tokens, con una tasa de aprendizaje de 1e-6 y objetivos top-1.024 de logits del modelo bf16, renderizados en el formato de entrenamiento. El fine-tune original se entrenó con un bloque think vacío al inicio de cada respuesta, por lo que es imprescindible usar la plantilla de chat incluida (chat_template.jinja); con la plantilla estándar de Qwen3-4B-Instruct-2507, las builds de 3 bits degeneran en tokens de tool_call. Los datos de entrenamiento proceden únicamente de fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0.

## Capacidades

- Limpieza de dictado: restaura puntuación y mayúsculas en la salida cruda de ASR.
- Eliminación de muletillas, titubeos y reinicios falsos del habla.
- Restauración de formas escritas: números, importes monetarios, fechas, horas, direcciones de correo electrónico y URL.
- Adaptación de estilo y tono al contexto de aplicación indicado mediante una línea "app:" en el prompt de sistema.
- Generación de texto conversacional (pipeline text-generation), heredada de la base Qwen3.
- Ejecución totalmente local en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en esta build; el bloque think se usa vacío.

## Casos de uso

- Dictado en aplicaciones de productividad: integrado en un editor de texto o app de notas, el modelo recibe la transcripción ASR y devuelve el texto con puntuación y mayúsculas correctas, manteniendo el significado y las palabras del hablante.
- Corrección de correos electrónicos dictados: al pasar una línea "app:" con el contexto de correo, ajusta mayúsculas y tono, y restaura direcciones de email y URL mencionadas oralmente.
- Normalización de importes y fechas en informes: convierte expresiones habladas como "two thousand five hundred dollars and fifty cents" en "$2,500.50", útil en herramientas de contabilidad o gestión de gastos por voz.
- Transcripción de reuniones: limpia la salida de ASR de conversaciones cortas y medianas antes de archivarlas o enviarlas, eliminando titubeos y reinicios.
- Asistentes de voz en local: al ejecutarse con MLX en Apple Silicon con 2,17 GB de memoria pico, permite un pipeline de dictado sin enviar audio ni texto a la nube.
- Prototipado de apps de accesibilidad: ayuda a usuarios que dictan para redactar texto, mejorando la legibilidad de la transcripción en tiempo real con 0,27 s por dictado según el benchmark del autor.
- Evaluación de cuantizaciones: sirve como referencia para estudiar el impacto de DWQ a 3 bits frente a 4 bits en tareas de reescritura controlada.

## Benchmarks y rendimiento

Datos publicados por el autor, decodificación greedy, Apple M5, MLX 0.32.2:

| Suite | Metrica | v3.2 3-bit DWQ | v3.2 4-bit DWQ | v2.2 Lite (1.7B) |
|---|---|---|---|---|
| eval_v500 (500, cortos) | WER / exact | 4,7% / 64,2% | 4,7% / 67,2% | 5,5% / 65,8% |
| eval_v500 | Punct F1 | 0,838 | 0,859 | 0,863 |
| Held-out v2.2 (500) | WER / exact | 9,0% / 37,0% | 8,0% / 40,6% | 8,9% / 37,0% |
| Medios, 50-99 palabras (150) | WER | 15,1% | 10,3% | 11,0% |
| Runtime app ZenVoice (eval_v500) | WER / exact | 4,0% / 65,4% | 3,9% / 64,6% | 4,0% / 65,4% |
| Runtime app ZenVoice | s medios por dictado | 0,27 | 0,32 | 0,23 |
| Runtime app ZenVoice | Memoria pico | 2,17 GB | 2,65 GB | 1,39 GB |
| Pesos | | 1,76 GB | 2,26 GB | 1,05 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,17 GB de memoria pico en runtime según el autor; pesos de 1,76 GB.
- Hardware objetivo: Apple Silicon con MLX (benchmarks en Apple M5). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior; el autor no publica requisitos mínimos formales.
- Despliegue: mlx_lm (load, generate, make_sampler); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,27 s de media por dictado en el runtime de la app ZenVoice; velocidad de decodificación de unos 58 tok/s en Apple M5.
- Decodificación recomendada: greedy (temperatura 0,0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen-polish-v32-3bit (Kanso Satori 1.0 3-bit) | 4,02B | no disponible | Limpieza de dictado, 3 bits DWQ | Apache-2.0 | Hugging Face, MLX |
| Kanso-Satori-1.0-4bit | 4,02B | no disponible | Limpieza de dictado, 4 bits DWQ | Apache-2.0 | Hugging Face, MLX |
| Kanso Satori 1.0 Lite (v2.2) | 1,7B | no disponible | Limpieza de dictado, mas pequeno y rapido | Apache-2.0 | Hugging Face, MLX |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo generalista base | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta limpieza de dictado en inglés; no se documentan otros idiomas.
- En dictados de 50-99 palabras el WER sube al 15,1%, peor que la build de 4 bits (10,3%) y que Lite (11,0%); el autor lo desaconseja frente a esas alternativas salvo necesidad de tamaño.
- En datos fuera de distribución (held-out v2.2) cae al nivel de v2.2 Lite, con exact match del 37,0%.
- Entradas de más de 300 palabras en una sola pasada pueden repetirse; la app ZenVoice divide los dictados largos en fragmentos alineados por frases.
- Es obligatorio usar la plantilla de chat incluida; con la plantilla estándar de Qwen3-4B-Instruct-2507 las builds de 3 bits degeneran en tokens de tool_call.
- Se recomienda decodificación greedy; no se documenta comportamiento con muestreo.
- Riesgo de alucinación y de alterar el significado no cuantificado por el autor; la tarea está acotada a reescritura, lo que limita pero no elimina este riesgo.
- Licencia Apache-2.0 permite uso comercial; los datos de entrenamiento proceden solo de fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0, con lista de atribuciones en el repositorio de ZenVoice.
- Dependencia del ecosistema MLX y Apple Silicon; no hay artefactos GGUF ni soporte CUDA documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imYChaudhary22/zen-polish-v32-3bit
- Modelo base cuantizado (bf16): https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-bf16
- Versión de 4 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Organización BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia de Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE

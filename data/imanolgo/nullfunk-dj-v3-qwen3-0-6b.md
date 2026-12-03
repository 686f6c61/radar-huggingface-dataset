# imanolgo/nullfunk-dj-v3-qwen3-0.6b

## Resumen

NULLFUNK NF-01 DJ v3 es un ajuste fino del modelo Qwen3-0.6B desarrollado por el autor imanolgo mediante la herramienta Distil Labs, orientado a una tarea muy concreta: actuar como DJ de una radio-síntesis autónoma y completamente offline en un contexto de ficción post-apocalíptica (proyecto NULLFUNK NF-01, equipo techno-oligarchs, BIG BERLIN HACK 2026). El modelo no es un asistente generalista, sino un generador de parámetros musicales estructurados: recibe un estado de emisión (género, BPM, tonalidad, energía, clima) y una petición en lenguaje natural, y devuelve un único objeto JSON minificado con los ajustes de síntesis.

La relevancia del modelo está en su extrema compacidad y su despliegue en el borde: 596 millones de parámetros, distribuido en dos formatos (ONNX `q4f16` de 538 MB para WebGPU en navegador y GGUF `Q4_K_M` de 378 MB para llama.cpp en CPU y ARM64). Está diseñado para ejecutarse sin conexión en dispositivos de consumo, con latencias de p50 de 2,80 s en un Intel i7-10710U de cuatro hilos.

Arquitectura heredada de Qwen3-0.6B (transformer denso), licencia Apache 2.0, idioma de entrenamiento en inglés y salida JSON estricta con un esquema compacto de 18 campos. Es un caso de uso de ajuste fino ultra-específico sobre un modelo base pequeño, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 2048`) |
| Tipos de cuantizacion | ONNX `q4f16` (538 MB), GGUF `Q4_K_M` (378 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_q4f16.onnx` + `.data`), GGUF (`q4.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros, y se ha ajustado mediante Distil Labs para la tarea de generar un objeto JSON compacto con parámetros de radio-síntesis. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente indica el proceso de ajuste con Distil Labs y el objetivo funcional (salida JSON estricta, sin vallas Markdown ni prosa).

La innovación técnica destacable no está en la arquitectura sino en el esquema de salida forzado: 18 claves compactas con límites explícitos (`s`, `l`, `g`, `b`, `k`, `e`, `m`, `fm`, `fc`, `fr`, `rs`, `tw`, `dm`, `rm`, `tb`, `mr`) y un conjunto canónico de 28 géneros. El ajuste busca reducir la verbosidad respecto a la versión v2 (de 160,4 a 118,2 tokens de media) y aumentar la adherencia a restricciones explícitas, con un 88 % de acierto en restricciones frente al 50 % de v2. La model card menciona etiquetas think en el prompt de ejemplo (`enable_thinking: false`), lo que sugiere herencia del modo de razonamiento de Qwen3, aunque el ajuste lo desactiva por defecto.

## Capacidades

- Generación de JSON estructurado y minificado con un esquema fijo de campos y límites numéricos.
- Selección de género entre 28 categorías canónicas (ambient, berlin-techno, liquid-dnb, jazz, etc.).
- Generación de líneas de locución radiofónica en el universo ficcional, sin jerga técnica DSP.
- Ajuste de parámetros de síntesis: BPM (55-180), tonalidad y modo (por ejemplo, D dorian, E phrygian, F lydian), energía, tasas de mutación, estática de radio, desgaste de cinta, mezcla de delay y reverb.
- Control de filtro (modo lp/hp/bp/nt, corte 80-18000 Hz, resonancia 0-0.85).
- Gestión de transiciones entre pistas (`transition_bars` de 1 a 8) y silenciado táctico de roles de instrumento (drums, bass, chords, pad, arp, lead, dub-stab).
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-step: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Radio-síntesis autónoma offline: el modelo genera los parámetros de la siguiente pista y la locución a partir del estado actual de la emisión, integrándose en un motor de audio en Rust sin conexión a red. Es su caso de uso original y está validado con la suite de 24 prompts offline.
- Instalación artística interactiva: una pieza de galería o hackathon puede ejecutar el modelo en el navegador vía WebGPU y traducir el JSON a parámetros de un sintetizador WebAudio, con latencias de 1,3-1,8 s por respuesta.
- Aplicación móvil Android sin conectividad: el GGUF `Q4_K_M` de 378 MB cabe en un APK y se sirve con llama.cpp en ARM64, permitiendo una radio generativa en un dispositivo de gama media sin red.
- Prototipado rápido de esquemas JSON con modelos pequeños: sirve como referencia de cómo un modelo de 0,6 B puede ajustarse para emitir JSON estricto y medir la adherencia a restricciones con una suite propia.
- Generación de contenido ficcional para juegos: un juego post-apocalíptico puede usar el modelo para producir emisoras de radio y locuciones diegéticas en tiempo real, con el esquema de géneros y parámetros como contrato de datos.
- Demostración de ajuste fino con Distil Labs: el repositorio documenta el pipeline completo (base, ajuste, cuantización ONNX y GGUF, benchmarks) y sirve como plantilla para tareas de extracción estructurada sobre modelos de menos de 1 B.
- Evaluación comparativa de formatos de despliegue: el mismo modelo en ONNX `q4f16` y GGUF `Q4_K_M` permite medir diferencias de velocidad y precisión entre WebGPU y llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

Resultados de la suite de 24 prompts offline v3, ejecutada en un Intel i7-10710U (4 hilos, solo CPU):

| Formato / Runtime | Tamano | Tokens medios | Velocidad CPU | p50 / p95 CPU | JSON v3 estricto | Sin jerga DSP | BPM autentico | Restricciones explicitas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GGUF `Q4_K_M` (llama.cpp CPU) | 378 MB | 118,2 tok | 46,1 tok/s | 2,80 s / 2,94 s | 24/24 (100 %) | 24/24 (100 %) | 24/24 (100 %) | 7/8 (88 %) |
| ONNX `q4f16` (@huggingface/transformers) | 538 MB | 113,3 tok | 9,7 tok/s (CPU) | ~1,3-1,8 s (WebGPU) | 21/24 (88 %) | 24/24 (100 %) | 21/24 (88 %) | 5/8 (63 %) |
| Baseline v2 Qwen3-0.6B (`Q4_K_M` CPU) | 378 MB | 160,4 tok | 28,2 tok/s | 6,23 s / 6,60 s | 24/24 (100 %) | 23/24 (96 %) | 22/24 (92 %) | 4/8 (50 %) |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos, el GGUF `Q4_K_M` (378 MB) y el ONNX `q4f16` (538 MB) caben en cualquier GPU con al menos 1-2 GB de memoria libre.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para la variante ONNX; para llama.cpp, CPU moderna o GPU discreta. No se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, dado el tamaño de los pesos.
- Opciones de despliegue: `@huggingface/transformers` con `dtype: "q4f16"` y `device: "webgpu"`; `llama-server` con `--jinja --reasoning off`; `@wllama/wllama` en WASM para navegador; llama.cpp en Android ARM64.
- Latencia y throughput: 46,1 tok/s y p50 de 2,80 s en un Intel i7-10710U de 4 hilos con GGUF; 9,7 tok/s en CPU con ONNX y ~1,3-1,8 s con WebGPU. En GPU se indica "menos de 1 s" para llama-server, sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NULLFUNK DJ v3 (este) | 596 M | no disponible | ONNX q4f16, GGUF Q4_K_M | Apache 2.0 | Ajuste fino para JSON de radio-síntesis; 100 % JSON estricto en GGUF |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista; en su versión v2 ajustada rinde peor en restricciones (50 %) y es más verboso (160,4 tok) |
| Otros ajustes de Qwen3-0.6B para extracción JSON | ~596 M | no disponible | variable | variable | No disponible comparativa publicada |

La comparativa más directa disponible en la model card es contra la baseline v2 del mismo autor, no contra modelos de terceros. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo genera el esquema JSON de NULLFUNK; no es un asistente generalista ni responde a preguntas abiertas.
- Idioma: únicamente inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación controlado por el esquema, pero la variante ONNX `q4f16` incumple el JSON estricto en 3 de 24 casos (88 %) y las restricciones explícitas solo en 5 de 8 (63 %), frente al 88 % del GGUF.
- La model card advierte de que la variante ONNX está pensada para WebGPU con shaders FP16; en CPU rinde a 9,7 tok/s y conviene usar el GGUF.
- No hay información sobre sesgos, composición del dataset de ajuste ni evaluación de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de la licencia del base Qwen3-0.6B (también Apache 2.0); conviene verificar los términos del proyecto NULLFUNK y de Distil Labs para el uso de la marca.
- Longitud de contexto no documentada; el ejemplo de servidor usa 2048 tokens, lo que limita prompts largos.
- Proyecto de hackathon (BIG BERLIN HACK 2026) con 679 descargas y 0 likes en el momento de la consulta; sin mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imanolgo/nullfunk-dj-v3-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Descarga del GGUF: https://huggingface.co/imanolgo/nullfunk-dj-v3-qwen3-0.6b/resolve/main/gguf/nullfunk-dj-v3-qwen3-0.6b-q4.gguf
- Distil Labs: no disponible enlace directo en la información proporcionada
- Repositorio del proyecto NULLFUNK NF-01: no disponible
- Paper o blog técnico: no disponible

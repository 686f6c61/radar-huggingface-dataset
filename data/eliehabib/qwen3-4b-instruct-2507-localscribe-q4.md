# eliehabib/qwen3-4b-instruct-2507-localscribe-q4

## Resumen

`eliehabib/qwen3-4b-instruct-2507-localscribe-q4` es una exportación cuantizada a 4 bits (group size 32) del modelo `Qwen/Qwen3-4B-Instruct-2507`, publicada por el usuario eliehabib bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino un derivado de Qwen3-4B-Instruct-2507 adaptado al formato de pesos propietario de Local Scribe, una aplicación de notas de reunión que se ejecuta en local sobre Macs con Apple Silicon.

El modelo está pensado para funcionar como motor opcional de generación de notas de reunión en el dispositivo, con un requisito mínimo de 16 GB de RAM en equipos Apple Silicon. Los pesos se distribuyen en un único fichero `weights.bin` con un layout Metal específico de Local Scribe (36 capas, dimensión 2560, 32 cabezas de atención, 8 cabezas KV, head_dim 128, FFN de 9728 y rope_theta de 5.000.000), acompañado de `index.json` y `tokenizer.json`.

Su relevancia es acotada: no aporta innovaciones de arquitectura ni de entrenamiento, pero ejemplifica un patrón creciente de distribuir modelos open source cuantizados en formatos propietarios optimizados para aceleración Metal en hardware de consumo, con verificación de integridad por SHA-256 y longitud exacta de bytes antes de la activación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), layout Metal de Local Scribe: 36 capas, dim=2560, heads=32, kv_heads=8, head_dim=128, ffn=9728, rope_theta=5000000.0 |
| Parametros totales | 4B (según el modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits, group size 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (layout Metal propietario de Local Scribe), `index.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.000 millones de parámetros con atención agrupada por consultas (32 cabezas de consulta y 8 cabezas KV), dimensión oculta de 2560, 36 capas, FFN de 9728 y `rope_theta` de 5.000.000, un valor alto que sugiere soporte de contextos extensos en el modelo original. La exportación mantiene esa topología y solo modifica el formato de almacenamiento y la precisión de los pesos.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documenta ninguna innovación técnica adicional en esta exportación más allá de la cuantización a 4 bits con group size 32 y el layout Metal optimizado para Apple Silicon. El repositorio incluye digests SHA-256 y longitudes exactas de los tres ficheros para verificación de integridad antes de la carga.

## Capacidades

- Generación de texto en el contexto de resúmenes y notas de reunión, que es el caso de uso declarado por la aplicación Local Scribe.
- Razonamiento y seguimiento de instrucciones heredados del modelo base Qwen3-4B-Instruct-2507 (variante instruct).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada para esta exportación.
- Capacidades de visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Notas de reunión en local sobre Mac: Local Scribe carga este modelo para transcribir y resumir reuniones sin enviar datos a la nube, aprovechando el layout Metal y los 16 GB de RAM mínimos en Apple Silicon.
- Resumen de transcripciones largas: el modelo base Qwen3-4B-Instruct-2507 está orientado a instrucciones, por lo que puede condensar actas, extraer acuerdos y listar tareas a partir de texto transcrito.
- Asistente de escritura offline en portátiles Apple: al ejecutarse íntegramente en el dispositivo, sirve para redactar correos, informes o documentación en entornos sin conexión o con requisitos de privacidad estrictos.
- Prototipado de aplicaciones de productividad locales: desarrolladores que quieran integrar generación de texto en apps macOS nativas pueden usar este export como referencia de integración con Metal y verificación de integridad de pesos.
- Procesamiento de documentos confidenciales: sectores con restricciones de cumplimiento (legal, sanitario, financiero) pueden resumir documentos internos sin salida de datos a servidores externos.
- Evaluación de cuantización 4-bit en Apple Silicon: investigadores pueden medir la degradación de calidad frente al modelo base en tareas de resumen y generación instructiva, dado que el export documenta el esquema exacto de cuantización (group size 32).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,5 GB, coherente con una cuantización 4-bit de un modelo de 4B parámetros; Local Scribe exige al menos 16 GB de RAM en el equipo.
- GPU recomendadas: Apple Silicon (M-series) con Metal; el layout de pesos está específicamente diseñado para Metal.
- Compatibilidad con GPU de consumo: no está confirmada para GPUs NVIDIA o AMD, ya que el formato `weights.bin` es propietario de Local Scribe y no es un GGUF ni safetensors estándar.
- Opciones de despliegue: Local Scribe (aplicación macOS). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| eliehabib/qwen3-4b-instruct-2507-localscribe-q4 | 4B | No disponible | Apache 2.0 | `weights.bin` (Metal, Local Scribe) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Apache 2.0 | Safetensors estándar | Hugging Face |
| Otras cuantizaciones 4-bit de Qwen3-4B (p. ej. GGUF Q4) | 4B | Depende del export | Apache 2.0 (heredada) | GGUF | Hugging Face / llama.cpp |

La diferencia principal frente al modelo base y a cuantizaciones GGUF es el formato: este export solo es consumible por Local Scribe, mientras que el modelo base y los GGUF son portables entre motores de inferencia.

## Limitaciones y advertencias

- Formato propietario: los pesos en `weights.bin` con layout Metal de Local Scribe no son compatibles con llama.cpp, vLLM, Ollama ni TGI, lo que limita su portabilidad.
- Cuantización agresiva: 4 bits con group size 32 introduce degradación de calidad frente al modelo base; no se publican evaluaciones que cuantifiquen esa pérdida.
- Sesgos y alucinaciones: hereda los sesgos y la tendencia a la alucinación del modelo base Qwen3-4B-Instruct-2507; no se documentan evaluaciones específicas para esta exportación.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto efectiva tras la cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la aplicación Local Scribe, que no forma parte de este repositorio.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; debe tratarse como un export experimental.
- Verificación obligatoria: la model card indica que Local Scribe comprueba longitud exacta y SHA-256 de los tres ficheros antes de activar el modelo; cualquier uso fuera de esa aplicación debe replicar esas comprobaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/qwen3-4b-instruct-2507-localscribe-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Aplicación Local Scribe: no se proporciona enlace en la información disponible.

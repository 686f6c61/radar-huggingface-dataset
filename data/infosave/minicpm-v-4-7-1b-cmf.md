# infosave/MiniCPM-V-4.7-1B-cmf

## Resumen

`infosave/MiniCPM-V-4.7-1B-cmf` es una redistribucion cuantizada en formato CMF del backbone de texto del modelo multimodal openbmb/MiniCPM-V-4.7-1B. El autor (infosave) empaqueta unicamente los pesos del decodificador de lenguaje junto con el tokenizer y la plantilla de chat, en dos perfiles de cuantizacion (`q4tp` y `q8_2f`) pensados para el runtime Rust `cortiq`. La torre de vision, el merger/proyector y la ruta de inyeccion de tokens visuales se omiten de forma deliberada.

El modelo base es un decodificador denso de 24 capas (18 de atencion lineal Gated DeltaNet y 6 de atencion completa), tamano oculto 1024, MLP de 3584 y vocabulario de 248.094 tokens, con un rango de posicion maximo declarado de 262.144 tokens. Al eliminar la parte multimodal, el paquete queda en aproximadamente 0,8 GB (`q4tp`) o 1,0 GB (`q8_2f`), lo que permite ejecutar un modelo de casi 1.000 millones de parametros en GPU de consumo, portatiles con memoria limitada o incluso CPU.

Su relevancia practica es acotada pero clara: ofrece inferencia de texto puro con un runtime nativo en Rust y soporte CUDA/Metal/Vulkan, sin dependencias de Python, sobre un modelo derivado de una licencia Apache-2.0. Es importante entender que no conserva ninguna capacidad de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (18 Gated DeltaNet de atencion lineal + 6 de atencion completa), decodificador denso `qwen3_5_text` |
| Parametros totales | No disponible de forma explicita; el modelo base se denomina 1B y el repo pesa 1,8 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens declarados en la config del checkpoint original |
| Tipos de cuantizacion | `q4tp` (cuerpo del decodificador en 4 bits; embeddings, LM head y tensores recurrentes/control en q8_2f) y `q8_2f` (matrices 2-D en 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivos `.cmf` propietarios del runtime `cortiq`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint original es un wrapper multimodal `minicpmv4_7` sobre un decodificador de lenguaje denso `qwen3_5_text`. La arquitectura combina 18 capas de atencion lineal Gated DeltaNet con 6 capas de atencion completa, un diseno hibrido que reduce el coste de atencion en contextos largos. Otras dimensiones: hidden size 1024, MLP de 3584 y vocabulario de 248.094 tokens.

El checkpoint fuente incluye 453 tensores de la torre de vision y 6 tensores del merger; esta redistribucion los omite en lugar de almacenarlos. Tampoco contiene tensores fisicos `mtp.*`, por lo que no incluye cabeza MTP ni decodificacion especulativa, a pesar de que la config original declara una capa. La model card no aporta informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La cuantizacion se aplica con una politica mixta: en `q4tp`, el embedding y la LM head permanecen en `q8_2f` para evitar un segundo error de 4 bits en los limites del vocabulario, y la ruta de control de Gated DeltaNet y las normas conservan mayor precision.

## Capacidades

- Generacion de texto y conversacion de texto mediante el tokenizer y la plantilla de chat embebidos.
- Razonamiento textual, con la opcion de desactivar el modo de razonamiento mediante `--no-think` (etiquetas think).
- Codigo y matematicas: capacidades heredadas del decodificador base, no documentadas de forma especifica en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.
- Vision y video: no soportados. No hay torre visual, proyector ni inyeccion de tokens visuales; los placeholders `<|image_pad|>` y `<|video_pad|>` se tratan como texto plano.
- Capacidades especiales: decodificacion especulativa/MTP no incluida.

## Casos de uso

- Generacion de texto en entornos con memoria muy limitada: con `q4tp` (~0,8 GB de archivo) el modelo puede cargarse en portatiles, mini-PC o contenedores con poca RAM, cubriendo tareas de redaccion, resumen y reescritura.
- Asistentes de chat locales y privados: el paquete incluye tokenizer y plantilla de chat, de modo que puede servir como asistente de texto sin conexion y sin salida de datos a terceros.
- Procesamiento de prompts largos: el rango de posicion declarado de 262.144 tokens permite tareas de resumen o extraccion sobre documentos extensos, siempre que la memoria de contexto/KV se dimensione adecuadamente.
- Integracion en aplicaciones Rust: al usar el runtime `cortiq` (crates `cortiq-core` y `cortiq-cli`), el modelo puede embeberse en servicios o herramientas de linea de comandos escritas en Rust sin pila Python.
- Evaluacion de cuantizacion en hardware objetivo: los dos perfiles (`q4tp` y `q8_2f`) permiten comparar fidelidad frente a huella en el dispositivo real antes de fijar una configuracion de produccion.
- Despliegue en GPU de consumo con CUDA o Vulkan: en una RTX A5000 (24 GB) el perfil `q4tp` alcanza 280,6-330,6 tok/s con CUDA y 117,6-174,7 tok/s con Vulkan, lo que lo hace viable para tareas interactivas de texto.
- Clasificacion, extraccion de datos y tareas de NLP en lote: el bajo coste de memoria y el alto throughput en GPU permiten ejecutar pipelines de etiquetado o extraccion estructurada sobre grandes volumenes de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no realiza afirmaciones de perplejidad, calidad o throughput no medidas, y que estas deben publicarse solo tras pruebas en el dispositivo concreto.

Si se documentan mediciones de rendimiento del runtime en una RTX A5000 (24 GB), con `cortiq 0.8.89` y `cortiq bench --tokens 64`:

| Backend | Perfil | Throughput |
|---|---|---|
| CUDA | `q4tp` | 280,6-330,6 tok/s |
| Vulkan | `q4tp` | 117,6-174,7 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB para `q4tp` y 1,0 GB para `q8_2f` solo en pesos; hay que sumar la memoria de contexto/KV en prompts largos.
- GPU recomendadas: RTX A5000 (24 GB) validada con CUDA y Vulkan; cualquier GPU NVIDIA con CUDA 12.x o GPU compatible con Vulkan deberia poder ejecutarlo, aunque no hay mediciones publicadas para otros modelos.
- GPU de consumo: cabe con holgura en cualquier GPU con 4 GB o mas de VRAM, incluida la gama RTX 40/30 y GPUs integradas compatibles con Vulkan.
- Apple Silicon: soporte Metal mediante `CMF_GPU=1`; el perfil recomendado para Mac con memoria limitada es `q4tp`. No hay cifras de rendimiento Metal publicadas.
- Opciones de despliegue: `cortiq` (CLI y crate `cortiq-core`), con backend CUDA compilado con `cargo install cortiq-cli --features cuda`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque el formato CMF es propio.
- Latencia y throughput: 280,6-330,6 tok/s en CUDA y 117,6-174,7 tok/s en Vulkan sobre RTX A5000 con `q4tp`; sin datos para CPU, Metal u otros perfiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Vision |
|---|---|---|---|---|---|
| infosave/MiniCPM-V-4.7-1B-cmf (`q4tp`) | ~1B (denso) | 262.144 | CMF | Apache-2.0 | No |
| openbmb/MiniCPM-V-4.7-1B | ~1B (denso) + torre visual | 262.144 | Originales de OpenBMB | Apache-2.0 | Si |
| Alternativas de ~1B en GGUF (p. ej. familias Qwen/Llama 1B) | ~1B | Variable | GGUF | Variable | No |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada: no hay datos de benchmarks ni de rendimiento que permitan una comparacion cuantitativa. La diferencia principal frente al checkpoint original es la ausencia total de capacidades visuales; frente a otras distribuciones cuantizadas, la diferencia es el formato CMF y su dependencia del runtime `cortiq`.

## Limitaciones y advertencias

- Sin vision: no acepta imagenes ni video. Los tokens `<|image_pad|>` y `<|video_pad|>` no activan ninguna funcionalidad visual; para capacidades multimodales hay que usar el checkpoint original con un procesador MiniCPM-V completo.
- Sin cabeza MTP ni decodificacion especulativa en este release.
- Formato propietario CMF: no es utilizable con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estandar; requiere el runtime `cortiq`.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o del chino no esta verificado.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo de ~1B, cabe esperar mayor tasa de errores facticos que en modelos de mayor tamano, aunque no hay mediciones publicadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivan de la release de OpenBMB y conviene revisar las condiciones del modelo base.
- La model card advierte de que la conversion o una prueba en CPU no constituyen un resultado de rendimiento en Metal, y de que hay que medir el archivo publicado en la maquina objetivo.
- La cuantizacion `q4tp` puede degradar la calidad frente a `q8_2f`; el autor recomienda validar en el dispositivo antes de desplegar.
- Los archivos publicados tienen hashes SHA-256 verificables; conviene comprobarlos con `cortiq verify` o `sha256sum`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MiniCPM-V-4.7-1B-cmf
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Proyecto CMF: https://github.com/infosave2007/cmf
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core

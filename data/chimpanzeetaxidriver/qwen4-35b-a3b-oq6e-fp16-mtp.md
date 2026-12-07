# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-fp16-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente chimpanzeetaxidriver. Se trata de una conversion al formato MLX (Apple Silicon) mediante la herramienta oQ (oMLX v0.8.5), que aplica precision mixta para reducir el peso del checkpoint manteniendo una calidad cercana al original. El resultado es un checkpoint de 56.823 millones de parametros reales almacenados en 49,6 GB, con un promedio efectivo de 6,984 bits por peso.

El modelo base es un MoE multimodal de la familia Qwen4 con 35.000 millones de parametros en el language model y 3.000 millones activos por token (de ahi el sufijo A3B), al que se anade una tabla de embeddings N-gram de 20.480 millones de parametros, un cabezal de vision de 447 millones y un cabezal MTP (multi-token prediction) de 859 millones. La ficha del repositorio no documenta la longitud de contexto, los idiomas ni los datos de entrenamiento del modelo original.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de gran tamano en hardware Apple Silicon mediante MLX, con la ventaja adicional del cabezal MTP para decodificacion especulativa. No obstante, requiere Trust Remote Code por el tokenizador y el renderizado de chat implementados en Python dentro del repositorio, lo que introduce un riesgo de seguridad que debe evaluarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabezal MTP y embeddings N-gram |
| Parametros totales | 56.823.261.843 (35.038B language model, 20.480B N-gram embedding, 0.447B vision, 0.859B MTP head) |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, N-gram affine 6-bit grupo 32; promedio 6,984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 49,6 GB de repositorio |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Requiere Trust Remote Code | Si (tokenizer y chat rendering en Python del repo) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros en el language model y 3.000 millones activos por token, segun el sufijo A3B. A esto se anade un codificador de vision de 447 millones de parametros que habilita la entrada image-text-to-text, y un cabezal MTP (multi-token prediction) de 859 millones que permite decodificacion especulativa para acelerar la generacion. La tabla de embeddings N-gram de 20.480 millones de parametros es una innovacion destacable: representa el 36% de los pesos logicos y se almacena con cuantizacion affine 6-bit grupo 32 (7,00 bits/peso efectivos).

La cuantizacion oQ aplica precision mixta por componente: el 58,1% de los pesos logicos (33.018B) usa affine 6-bit grupo 64, el 36,0% (20.480B, la tabla N-gram) usa affine 6-bit grupo 32, y el resto se reparte entre affine 8-bit (2.855B), FP16 (0.023B) y FP32 (0.447B, correspondiente al cabezal de vision). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card no documenta innovaciones de atencion ni detalles del preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento multi-paso y agentes: el cabezal MTP sugiere soporte nativo de decodificacion especulativa, util en pipelines de agentes con latencia critica.
- Procesamiento de imagenes: el codificador de vision de 447 millones de parametros permite tareas de comprension visual (descripcion, VQA, extraccion de informacion de documentos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Thinking mode: no documentado.
- Audio: no soportado segun la informacion disponible.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo puede recibir imagenes de facturas, formularios o capturas y extraer texto estructurado, ejecutandose integramente en un Mac con Apple Silicon gracias al formato MLX y a los 49,6 GB del checkpoint.
- Asistencia multimodal en escritorio: integracion en aplicaciones nativas de macOS que necesiten describir capturas de pantalla, imagenes o graficos sin enviar datos a la nube, aprovechando la licencia Apache 2.0 y la ejecucion local.
- Prototipado rapido de agentes visuales: el cabezal MTP permite decodificacion especulativa, lo que reduce la latencia en bucles de razonamiento multi-paso donde el modelo alterna entre observaciones visuales y acciones.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta (6-bit y 8-bit por componente) en la calidad de un MoE multimodal de 35B, comparando contra el modelo base sin cuantizar.
- Generacion de codigo asistida por capturas: el modelo puede interpretar diagramas de arquitectura o errores en pantalla y generar codigo de correccion, aunque la model card no documenta benchmarks de codigo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse offline en hardware local, es adecuado para sectores regulados donde no se permite el envio de imagenes a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint ocupa 46,203 GiB en almacenamiento; para inferencia se necesita memoria unificada suficiente para pesos mas cache KV y activaciones, estimada en torno a 50-60 GB segun longitud de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64/128 GB). No es compatible con GPUs CUDA por el formato MLX.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) ni en Mac de 32/36 GB; requiere configuraciones de 64 GB o mas.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para el language model; no compatible con vLLM, llama.cpp, Ollama ni TGI por el formato y la dependencia de Trust Remote Code.
- Latencia y throughput: no disponibles; el cabezal MTP esta disenado para acelerar la decodificacion mediante especulacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-fp16-mtp (este) | 56,8B totales (3B activos + N-gram) | no disponible | MLX safetensors | Apache 2.0 | Hugging Face, 107 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B LM (3B activos) | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Alternativas MLX multimodales de 30-40B | no disponible | no disponible | MLX | variable | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base oficial, del que este checkpoint es una cuantizacion.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan Python incluido en el repositorio, lo que supone un riesgo de seguridad; auditar el codigo antes de cargarlo.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional, lo que limita su uso a hardware Apple.
- Perdida de calidad por cuantizacion: aunque el promedio es 6,984 bits/peso, componentes como la tabla N-gram usan 6-bit, lo que puede degradar tareas que dependan de recuperacion exacta de tokens.
- Idiomas y contexto no documentados: la model card no especifica la ventana de contexto ni los idiomas soportados, lo que impide garantizar comportamiento multilingue o conversaciones largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimar la tasa de alucinacion del checkpoint cuantizado.
- Autor independiente: el checkpoint no esta validado por el equipo oficial de Qwen; la trazabilidad y el mantenimiento dependen de un unico publicador.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantenga la misma licencia y condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Libreria MLX: no disponible en la informacion proporcionada.

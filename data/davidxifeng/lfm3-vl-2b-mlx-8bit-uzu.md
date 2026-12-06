# davidxifeng/LFM3-VL-2B-MLX-8bit-uzu

## Resumen

LFM3-VL-2B-MLX-8bit-uzu es un empaquetado (repack) del modelo multimodal LiquidAI/LFM3-VL-2B-MLX-8bit, adaptado por el usuario davidxifeng para el motor de inferencia Uzu/Mirai sobre Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos del modelo base de LiquidAI en un formato consumible por el runtime Uzu, que aprovecha Metal y el ecosistema MLX para ejecutar inferencia local en chips de Apple. El modelo combina un decodificador de lenguaje de aproximadamente 1.830 millones de parametros con una torre de vision, lo que le permite procesar entradas de imagen y texto de forma conjunta (pipeline image-text-to-text).

El interes de esta ficha reside en su caracter practico: ofrece una via concreta para ejecutar un modelo vision-lenguaje de 2B en hardware de consumo Apple con cuantizacion de 8 bits (afinidad de grupo 64), manteniendo la torre de vision en BF16. El repositorio ocupa 4,2 GB y separa los pesos del decodificador de texto (unos 1,9 GB) de los de la torre de vision (unos 379 MB), lo que facilita su carga selectiva por parte del motor.

Ahora bien, la informacion publicada es escasa: no hay datos de benchmarks, ni de composicion del dataset, ni de idiomas soportados, y la licencia heredada (LFM 1.0, etiquetada como "other") impone condiciones que conviene revisar antes de un uso comercial. Esta ficha documenta lo disponible y marca explicitamente como "no disponible" todo aquello que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + torre de vision); pesos del decodificador en MLX affine 8-bit, torre de vision en BF16 |
| Parametros totales | 1.830.021.888 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX affine, grupo 64) en el decodificador de texto; BF16 en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (model.safetensors ~1,9 GB; vision.safetensors ~379 MB) |
| Tamano del repositorio | 4,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/LFM3-VL-2B-MLX-8bit |
| Motor de inferencia | Uzu / Mirai (Metal, Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un sistema vision-lenguaje de LiquidAI que acopla un decodificador de lenguaje con una torre de vision. En este repack, el decodificador conserva la cuantizacion MLX affine de 8 bits con grupo 64 del modelo base, con conversiones de formato: palabras de codigo U32 a U8, transposicion de los planos de escala y sesgo para las capas lineales OutputInput, normas convertidas de BF16 a F32, y fusion de las proyecciones `qkvg_projection` con layout `[Q|K|V|GATE]` y del MLP con layout gate|up. La torre de vision se empaqueta integra en BF16 dentro de `vision.safetensors` y la ejecuta el pipeline Metal de vision de Uzu; el archivo `vision_config.json` recoge los parametros de patchify, merge y proyector.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones arquitectonicas especificas del modelo base mas alla de la propia naturaleza multimodal y del empaquetado optimizado para Metal. Todos estos datos deben considerarse "no disponibles" a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Procesamiento conjunto de entradas de imagen y texto mediante la torre de vision y el decodificador.
- Servicio compatible con la API de OpenAI: el motor Uzu expone `/v1/chat/completions` con partes `image_url` y soporte de streaming SSE.
- Conversacion multi-turno (estructura de mensajes `role`/`content` en el endpoint compatible).
- Inferencia local en Apple Silicon mediante Metal, sin dependencia de servicios en la nube.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo recibe una imagen via `image_url` y devuelve una descripcion textual; adecuado para prototipos en un Mac con Apple Silicon sin enviar datos a terceros.
- Asistente visual de escritorio: integracion del endpoint compatible con OpenAI en una aplicacion local que permita al usuario subir capturas o fotos y formular preguntas sobre ellas en conversaciones multi-turno.
- Etiquetado y catalogacion de imagenes en pequenos flujos: generacion de descripciones o palabras clave para lotes de imagenes en un pipeline interno, aprovechando la ejecucion local y la cuantizacion de 8 bits para reducir requisitos de memoria.
- Accesibilidad: generacion de texto alternativo para imagenes en herramientas personales o internas, con el modelo ejecutandose en el propio equipo del usuario.
- Pruebas de concepto de agentes multimodales: uso del servidor Uzu como backend compatible con OpenAI para experimentar con cadenas de razonamiento que incluyan imagenes, sin coste de API.
- Evaluacion de motores de inferencia: comparar el rendimiento y la calidad de Uzu/Mirai frente a otras opciones (MLX nativo, llama.cpp) usando este repack como referencia de un modelo VL de 2B.
- Desarrollo offline en entornos sin conectividad: al ejecutarse de forma local, permite construir demos de vision-lenguaje en portatiles Apple sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos suman aproximadamente 2,3 GB (1,9 GB del decodificador en 8 bits + 379 MB de la torre de vision en BF16); a ello hay que anadir el overhead del runtime, el tokenizador y las activaciones, por lo que conviene reservar del orden de 3 a 4 GB de memoria unificada.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal; el motor Uzu esta disenado especificamente para esta plataforma.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, ya que el repack esta orientado a Metal/Apple Silicon y no se documenta soporte en CUDA.
- Cabe en GPU de consumo: si, en el sentido de que cabe en la memoria unificada de un Mac con Apple Silicon; no se indica compatibilidad con GPU discretas de consumo.
- Opciones de despliegue: servidor CLI de Uzu (`cli server --model ... --port 8000`) con API compatible con OpenAI; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repack concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MLX-8bit-uzu (este) | 1.830 M | no disponible | safetensors 8-bit / Uzu (Metal) | LFM 1.0 ("other") | Hugging Face, 73 descargas |
| LiquidAI/LFM3-VL-2B-MLX-8bit (base) | no disponible | no disponible | MLX 8-bit / MLX | LFM 1.0 | Hugging Face |
| Otros modelos VL de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un repack de un modelo base de LiquidAI, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos VL de 2B es habitual que la descripcion de imagenes complejas o con texto fino sea imprecisa.
- Longitud de contexto e idiomas soportados no declarados: no se puede garantizar un comportamiento multilingue ni conversaciones de contexto largo.
- Licencia LFM 1.0 etiquetada como "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; no se confirma que el uso comercial este permitido.
- Dependencia de plataforma: el repack esta atado al motor Uzu y a Metal/Apple Silicon; no es portable a CUDA ni a otros runtimes sin conversion adicional.
- Es un repack, no un modelo entrenado: la calidad final depende integramente del modelo base LiquidAI/LFM3-VL-2B-MLX-8bit.
- Repositorio con muy poca traccion (0 likes, 73 descargas) y sin benchmarks publicados: no hay evidencia comunitaria de su robustez en produccion.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidxifeng/LFM3-VL-2B-MLX-8bit-uzu
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Motor de inferencia Uzu / Mirai: https://github.com/trymirai/uzu

# araysuter/Sabi-Noema-1.5-MLX-4bit-Vision

## Resumen

Sabi-Noema 1.5 MLX 4-bit Vision es una distribucion comunitaria e independiente para Apple Silicon que combina el backbone de texto cuantizado a 4 bits de Sabi-Noema 1.5 con el codificador de vision original del modelo. Lo publica el usuario araysuter sobre el modelo base sabicap/sabi-noema-1.5 y la conversion de MrKingLollipop, y su proposito es habilitar inferencia multimodal (imagen y texto) en Macs con chip de Apple mediante el framework MLX.

La relevancia de esta release radica en que no existia una via oficial para ejecutar conjuntamente la vision y el mecanismo LoopRes del modelo en MLX: los cargadores genericos ignoran la carpeta de vision y omiten la segunda pasada por las capas 16 a 47. Esta version incluye un servidor propio (`serve_vision.py`) que ejecuta 96 visitas de capa con estado independiente, expone una API compatible con OpenAI y soporta decodificacion especulativa DFlash2.

No se realizo entrenamiento adicional: la release es un trabajo de integracion y empaquetado. Los 333 tensores de vision conservan precision BF16 (879 MiB) y los 23 tensores de router LoopRes mantienen FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoopRes (recorrido repetido de capas 16-47) y encoder de vision; familia qwen3_5 segun tags |
| Parametros totales | No disponible (el recuento del repo no esta verificado; tamano del repo 16,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens combinados de prompt y salida (limite del servidor incluido) |
| Tipos de cuantizacion | 4-bit para el backbone de texto; BF16 para vision (333 tensores, 879 MiB); FP32 para router LoopRes (23 tensores) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de un backbone de texto de la familia qwen3_5 convertido a MLX y cuantizado a 4 bits por MrKingLollipop. Sobre ese backbone se anade el codificador de vision original de Sabi-Noema 1.5, con los pesos preservados bajo el prefijo `model.visual.`. La innovacion estructural principal es LoopRes: el modelo no recorre las capas una sola vez, sino que ejecuta una segunda pasada por las capas 16 a 47 con estado independiente, lo que da un total de 96 visitas de capa. Los tensores de router que gobiernan ese bucle se mantienen en FP32 para no degradar el enrutado.

La integracion personalizada aporta embeddings visuales, posiciones rotatorias multimodales y verificacion consciente de LoopRes durante la decodificacion especulativa. El servidor incluido usa DFlash2 (con el drafter incoai/Qwen3.8-27B-DFlash2, descargado aparte en la primera ejecucion) para acelerar peticiones greedy con temperatura cero; el muestreo, los logprobs y algunas penalizaciones recurren a generacion solo con el modelo objetivo. No hubo entrenamiento adicional en esta release: es exclusivamente un trabajo de conversion, cuantizacion e integracion.

## Capacidades

- Generacion de texto conversacional en ingles con ventana combinada de hasta 32.768 tokens.
- Comprension de imagenes: pipeline image-text-to-text, con hasta cuatro imagenes de usuario por peticion en formato base64 PNG, JPEG o WebP.
- Razonamiento multimodal: el servidor procesa las imagenes redimensionando hacia un maximo de 1.048.576 pixeles.
- Servidor compatible con OpenAI (`/v1/chat/completions`) con autenticacion bearer mediante `SABI_API_KEY`.
- Decodificacion especulativa DFlash2 activada automaticamente con temperatura cero.
- Cache de prefijos de texto en RAM entre peticiones (las peticiones con imagen la omiten para evitar colisiones entre imagenes con los mismos tokens placeholder).
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado multimodal local en Mac: ejecutar consultas imagen-texto sobre un equipo Apple Silicon sin depender de proveedores en la nube, gracias al servidor loopback incluido y a la API compatible con OpenAI.
- Transcripcion y extraccion de informacion de imagenes cortas: el autor valido transcripcion de JPEG breves en modo streaming, un caso util para digitalizar etiquetas, recibos o capturas.
- Comparacion visual de dos imagenes en una misma peticion: el smoke test oficial envia dos PNG en un prompt y espera respuestas como "red circle" y "blue square", lo que sirve de base para tareas de verificacion visual.
- Aceleracion de generacion greedy en produccion local: con temperatura cero, DFlash2 eleva el rendimiento de decodificacion medido de 22,7 a 69,2 tokens/s en un prompt de codigo Python de 128 tokens, adecuado para asistentes de codigo en local.
- Investigacion sobre arquitecturas con reutilizacion de capas: el servidor expone el comportamiento real de LoopRes (96 visitas de capa), util para estudiar el efecto del bucle en calidad y latencia frente a un transformer estandar.
- Evaluacion de cuantizacion 4-bit con componentes en alta precision: permite medir el impacto de mantener vision en BF16 y router en FP32 mientras el backbone de texto va en 4 bits.
- Integracion en pipelines internos de CI o herramientas de escritorio: al exponer un endpoint OpenAI-compatible, puede conectarse a clientes existentes que apunten a `http://127.0.0.1:8080/v1/chat/completions`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada es de decodificacion en un unico prompt de codigo Python de 128 tokens: 22,7 tokens/s sin drafting y 69,2 tokens/s con DFlash2, con texto greedy identico en ambos casos. El autor advierte explicitamente que no es un benchmark general de velocidad ni de precision.

## Requisitos de hardware

- Entorno probado: Apple M5 Max con 64 GB de memoria unificada y Python 3.14.
- Espacio en disco: aproximadamente 15 GiB para los archivos del modelo, mas la descarga separada del drafter DFlash2 y las dependencias de Python (el repo ocupa 16,1 GB).
- VRAM/memoria unificada estimada: no disponible de forma explicita; el autor indica reservar espacio para unos 15 GiB de archivos de modelo.
- GPU compatibles: exclusivamente Apple Silicon (MLX); no hay soporte documentado para GPU NVIDIA.
- Despliegue: servidor propio `serve_vision.py` con API OpenAI-compatible; los cargadores MLX-VLM genericos no estan validados y pueden ignorar la vision y la segunda pasada de LoopRes.
- Throughput medido: 22,7 tokens/s sin drafting y 69,2 tokens/s con DFlash2 en el prompt de prueba citado.
- Recomendacion del autor: un unico flujo de generacion local simultaneo; el comportamiento con prompts de longitud maxima no ha sido probado bajo estres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema 1.5 MLX 4-bit Vision (esta release) | No disponible | 32.768 tokens (limite del servidor) | Texto + imagen | Apache 2.0 | Hugging Face, MLX |
| MrKingLollipop/Sabi-Noema-1.5-MLX-4bit | No disponible | No disponible | Solo texto | No disponible | Hugging Face, MLX |
| sabicap/sabi-noema-1.5 (original) | No disponible | No disponible | Texto + vision | No disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 (drafter) | 27B (segun nombre) | No disponible | Texto (drafting) | Terminos propios | Hugging Face |

Los datos de parametros, contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a lo documentado en la model card.

## Limitaciones y advertencias

- Es un servidor de investigacion local: el autor recomienda mantenerlo en loopback y no lo ha validado con aplicaciones MLX-VLM genericas ni con proveedores de inferencia alojados.
- Solo admite imagenes como data URLs base64 inline (PNG, JPEG, WebP); no soporta URLs remotas ni video. Maximo cuatro imagenes por peticion, cada una por debajo de 9 MB y 16 megapixeles.
- El limite de 32.768 tokens combinados de prompt y salida no se ha probado bajo estres en su extremo maximo.
- El idioma soportado es unicamente ingles.
- La decodificacion especulativa DFlash2 solo se activa con temperatura cero; el muestreo, los logprobs y algunas penalizaciones usan generacion solo con el modelo objetivo.
- El servidor requiere el drafter en el arranque; sus pesos son independientes y estan sujetos a sus propios terminos.
- La cache de prefijos de texto es solo en RAM y se desactiva en peticiones con imagen.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 para esta release, pero los pesos base y el drafter pueden tener condiciones adicionales; revisar NOTICE y los repositorios de origen antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/araysuter/Sabi-Noema-1.5-MLX-4bit-Vision
- Backbone de texto 4-bit: https://huggingface.co/MrKingLollipop/Sabi-Noema-1.5-MLX-4bit
- Modelo original con vision: https://huggingface.co/sabicap/sabi-noema-1.5
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2 (revision 015e795645c74b1a0eeef3b570031fb62e769bc5)

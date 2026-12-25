# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-Basalt

## Resumen

Inkling-2-Mini-Humanlike-Chat-Basalt es una cuantización empaquetada en un único fichero `.basalt` del modelo conversacional Inkling-2-Mini-Humanlike-Chat, desarrollado por LessThanThreeAI. El modelo base es un MoE con arquitectura "looped" (bucle de capas repetido) de 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token, orientado a conversación con estilo humano, roleplay, adherencia a instrucciones y llamadas a herramientas, además de entrada de imagen y texto.

Este paquete concreto está pensado exclusivamente para GPU NVIDIA Blackwell (`sm_120` / `sm_121`), e incluye pesos cuantizados de forma nativa en NVFP4 (expertos enrutados) y MXFP8, sin recuantización de los expertos: los códigos NVFP4 y las escalas E4M3 se copian bit a bit desde el modelo base v1.1. El fichero pesa 18,97 GB (17,67 GiB) y se sirve con el motor Basalt v0.10.0 o superior con una API compatible con OpenAI.

Su relevancia estriba en que permite ejecutar un MoE de 26,4B parámetros con visión bajo demanda, contexto de 16.384 tokens y tool calling en una única tarjeta RTX 5090 de 32 GB, con unas cifras medidas de 236,7 tok/s en decodificación y 22.315 tok/s de prefill a 16K. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" (capas bucleadas) con expertos enrutados en capas 0 a 19 y 20 a 23; multimodal imagen-texto |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B |
| Longitud de contexto | 16384 tokens en la configuracion medida del pack (`--max-context 16384`) |
| Tipos de cuantizacion | NVFP4 nativo (expertos enrutados, capas 0-19) y MXFP8 nativo; sin recuantizacion respecto al base |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero autocontenido), libreria Basalt; el mismo modelo se distribuye tambien en GGUF y en formato para vLLM |
| Tamano del repo | 37.9 GB (fichero `.basalt` de 18.97 GB / 17.67 GiB y artefactos adicionales) |
| Pipeline | image-text-to-text |
| Motor requerido | Basalt v0.10.0+, CUDA 13 cuBLAS, driver R580+ |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con mecanismo de bucleado de capas (denominado `inkling2-loop`), en la que un subconjunto de bloques se reutiliza de forma repetida. Los expertos enrutados se concentran en las capas 0 a 19 y 20 a 23, y en la cuantización se preservan de forma idéntica, bit a bit, los códigos NVFP4 y las escalas E4M3 del checkpoint original. La arquitectura es de transformers con enrutamiento disperso, no SSM ni híbrida, y añade una torre de visión para el pipeline imagen-texto.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del pipeline de alineación (RLHF, DPO o similares). Sí consta que la versión v1.1 del modelo base mejoró la implicación conversacional, el cambio entre modo charla y modo tarea (historias, reescrituras, peticiones largas), el tool calling y el conocimiento; estas mejoras se incorporan a este pack, ya que el empaquetado Basalt se construye directamente desde el v1.1 sin recuantizar los expertos.

El incrustado en el fichero `.basalt` incluye las capas y los expertos en cuantización NVFP4/MXFP8 nativas, con soporte de visión "dinámica" cargada bajo demanda (`--vision dynamic`), lo que evita reservar VRAM de visión cuando no se usa.

## Capacidades

- Generacion de texto conversacional en estilo humano, sin necesidad de system prompt, con capacidad de mantener registro casual y cambiar a tono formal o estructurado cuando se pide.
- Instrucciones estructuradas: correos formales, listas numeradas, pasos, reescrituras y generacion de prosa larga.
- Tool calling y function calling: la model card reporta BFCL simple 94,0 %, multiple 87,0 % e irrelevance 91,0 % en la version v1.1, asi como When2Call 59,0 %; existe tambien una metrica especifica de "cuando llamar" frente a "cuando responder".
- Adherencia a instrucciones medida con IFEval strict (74,7 %).
- Roleplay y roleplay de personaje: el modelo esta etiquetado para `roleplay` y `character`.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con vision activada dinamicamente en el motor Basalt.
- Multilingue limitado a ingles y ruso.
- Sin fugas de etiquetas de razonamiento en las comprobaciones de v1.1 reportadas (0 thinking leaks), aunque la model card no detalla el esquema de razonamiento.

## Casos de uso

- Asistente conversacional de atencion al cliente con tono natural: el modelo puede mantener conversaciones multiturno sin system prompt farragoso y cambiar a respuestas formales cuando el cliente lo requiere, con 16.384 tokens de contexto para historiales largos.
- Agente con function calling en produccion: con BFCL simple del 94 % y soporte de la API OpenAI-compatible de Basalt, se puede integrar en pipelines de consulta a bases de datos, control de reservas o automatizacion de tickets sin reentrenamiento.
- Roleplay y simulacion de personajes para juegos o experiencia de usuario: las etiquetas `roleplay` y `character` y el entrenamiento conversacional lo hacen adecuado para personajes persistentes con guion y memoria de conversacion.
- Atencion en ingles y ruso: el modelo cubre ambos idiomas, lo que sirve para soporte bilingue o aplicaciones de chat en mercados angloparlantes y rusoparlantes.
- Procesamiento de imagenes con pregunta-respuesta: capturas de pantalla, ticket de compra o fotografias enviadas en un chat, con la vision activada dinamicamente para no penalizar la VRAM en turnos sin imagen.
- Generacion de correos, resumenes y reescrituras dentro de un asistente de productividad: la adherencia a instrucciones (IFEval strict 74,7 %) y el cambio limpio entre chat y tarea permiten usos ofimaticos.
- Despliegue local en estacion de trabajo con una RTX 5090: 236,7 tok/s en decodificacion y 18 ms de TTFT en cache permiten un asistente local interactivo con imagen y tool calling.

## Benchmarks y rendimiento

Datos del modelo base v1.1 citados en la model card (no se publican tablas comparativas con otros modelos):

| Benchmark | v1.0 (referencia card) | v1.1 |
|---|---:|---:|
| BFCL simple | 86,0 % | 94,0 % |
| BFCL multiple | 83,0 % | 87,0 % |
| BFCL irrelevance | 86,0 % | 91,0 % |
| When2Call | 51,0 % | 59,0 % |
| IFEval strict | 74,1 % | 74,7 % |
| MMLU-Pro | 61,5 % | 64,5 % |

Rendimiento medido del pack Basalt en 1x NVIDIA GeForce RTX 5090 (32 GB, `sm_120`, driver 595.112.13, CUDA 13.0 cuBLAS, Basalt v0.10.0, `--vision dynamic --max-context 16384`, 100 % de aciertos de cache de expertos en VRAM y 0 % de spill por PCIe):

| Metrica | Valor medido |
|---|---:|
| Tiempo de carga (16,6 GiB mapeados) | 4,4 s |
| VRAM al cargar / tras codificar imagen / pico de prefill 16K | 17,69 GiB / 17,91 GiB / 18,37 GiB |
| Prefill de prompt de 16K (`basalt-bench -p 16384`, 2 ejecuciones) | 22.315 tok/s |
| Decodificacion mono-stream (conversacion / prosa / JSON estructurado, 401-512 tokens) | 236,7 / 234,5 / 230,7 tok/s |
| TTFT con cache | 18 ms |
| Comprobaciones v1.1 en `sm_120` (chat EN+RU, tool calling, imagen `--vision dynamic`, suite de implicacion) | PASS (0 fugas de pensamiento) |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 18 GiB con el pack NVFP4/MXFP8; medido 17,69 GiB al cargar a 16K y 18,37 GiB de pico en prefill de 16K.
- GPU objetivo: NVIDIA Blackwell `sm_120` o `sm_121`; verificado en RTX 5090 (32 GB) y RTX PRO 6000 Blackwell.
- Requiere driver R580 o superior y CUDA 13 cuBLAS con Basalt v0.10.0 o superior.
- No es ejecutable en Ada, Ampere, Hopper ni Mac con este pack; para ello el autor recomienda el reparto GGUF (cabe en GPUs de 16 GB con `llama.cpp`) o el modelo base para vLLM en SM90+.
- Despliegue: `bin/basalt serve` sobre el fichero `.basalt`, con API compatible con OpenAI en el puerto 8080 y `basalt_config.json` incluido.
- Latencia y throughput: TTFT con cache 18 ms; 236,7 tok/s en decodificacion de conversacion; 22.315 tok/s en prefill de 16K en RTX 5090.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de la misma categoría en la información disponible. Como alternativas del mismo autor y familia:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat-Basalt (este) | 26.4B totales / 3.4B activos | 16384 tokens (configuracion medida) | `.basalt` NVFP4/MXFP8 para Blackwell | Apache 2.0 |
| LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat (v1.1, base) | 26.4B totales / 3.4B activos | no disponible | Repo completo; vLLM en SM90+ | Apache 2.0 |
| LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF | 26.4B totales / 3.4B activos | no disponible | GGUF para `llama.cpp`; cabe en 16 GB | Apache 2.0 |

## Limitaciones y advertencias

- Restriccion de hardware: el pack `.basalt` solo funciona en NVIDIA Blackwell (`sm_120`/`sm_121`) con driver R580+ y CUDA 13; en cualquier otra GPU hay que usar las variantes GGUF o base.
- Idiomas: solo inglés y ruso; no hay soporte declarado de español ni de otros idiomas.
- Contexto: la configuración medida y recomendada es de 16.384 tokens; no se documenta una ventana mayor.
- Riesgo de alucinación: no se publican evaluaciones de veracidad factual; el MMLU-Pro de 64,5 % indica un conocimiento de mundo limitado y la advertencia de comprobar citas en usos que lo requieran.
- Sesgos: no se documenta auditoría de sesgos en la información disponible.
- Tool calling: la tasa de When2Call es del 59,0 %, es decir, el modelo decide admitir/no decidir llamar a una herramienta correctamente menos de 2 de cada 3 veces; conviene validar el enrutado a herramientas en producción.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones adicionales conocidas, pero al tratarse de un empaquetado derivado puede haber condiciones adicionales de las herramientas (Basalt, CUDA) que conviene revisar.
- Cuantización: los expertos enrutados no se recuantizan bit a bit respecto al base; no obstante, no se publica una comparativa de degradación de calidad frente al modelo en BF16/FP8.
- El pipeline de visión solo se ejecuta con `--vision dynamic`; sin esa opción no hay capacidad de imagen.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-Basalt
- Modelo base: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Variante GGUF (16 GB, `llama.cpp`): https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF
- Demo en Hugging Face Space: https://huggingface.co/spaces/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Discord del autor: https://discord.gg/jWbqEqsgAf
- Contacto/configuracion de encargos: https://discord.com/users/320486798859960322

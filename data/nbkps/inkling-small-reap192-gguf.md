# nbKPS/Inkling-Small-REAP192-GGUF

## Resumen

Inkling-Small REAP192 GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Inkling-Small, desarrollado originalmente por ThinkingMachines. La variante que nos ocupa aplica la tecnica REAP (Router-weighted Expert Activation Pruning) para reducir el numero de expertos enrutados por capa de 256 a 192, lo que disminuye el coste computacional y de memoria del modelo original manteniendo la mayor parte de su capacidad. El resultado se distribuye en dos builds de cuantizacion (IQ3_S/IQ3_XXS de 81 GiB y MXFP4 de 102 GiB) listos para su uso con llama.cpp.

El modelo base es un transformer de tipo mezcla de expertos (MoE) multimodal, con torres de vision y audio, y aproximadamente 199.220 millones de parametros totales segun los pesos safetensors del repositorio. La model card del autor del modelo base cita 276B de parametros totales con 12B activos, cifra que difiere de la reportada en el repo GGUF; esta ficha recoge ambos datos y senala la discrepancia. La poda REAP reduce el numero de expertos, lo que explica parte de la diferencia respecto al modelo sin podar.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en infraestructura local mediante llama.cpp, con soporte de contexto de hasta 131.072 tokens, tool calling y modo de razonamiento. Es una opcion practica para desarrolladores que quieren desplegar un modelo multimodal de gama alta sin depender de APIs propietarias, asumiendo los requisitos de hardware y las limitaciones de licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision + audio), con atencion y convoluciones cortas; poda REAP de expertos enrutados |
| Parametros totales | 199.220.201.514 (pesos safetensors del repo); la model card del modelo base cita 276B |
| Parametros activos | 12B (segun model card del modelo base) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | IQ3_S / IQ3_XXS (81 GiB), MXFP4 (102 GiB); tensores no-expertos en Q8_0; `attn_rel_proj` y convoluciones cortas en F32; torres vision/audio en F16 (`mmproj-inkling-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base ThinkingMachines/Inkling-Small) |
| Formato de pesos | GGUF (shards divididos, 9 shards en el build de ejemplo); BF16 disponible en `nbKPS/inkling-reap128-bf16` y `nbKPS/inkling-reap192-bf16` |

## Arquitectura y entrenamiento

El modelo base Inkling-Small es un transformer de mezcla de expertos (MoE) con capacidades multimodales: incorpora torres de vision y audio ademas del tronco de texto. La arquitectura incluye mecanismos de atencion con proyeccion relativa (`attn_rel_proj`) y convoluciones cortas, que en esta distribucion GGUF se mantienen en F32 por requisitos de precision. El modelo original cuenta con 256 expertos enrutados por capa; esta variante aplica REAP (Lasby et al., 2025) para recortar a 192 expertos, eliminando aquellos con menor activacion ponderada por el router.

La poda es "unhealed", es decir, no va seguida de un reentrenamiento o ajuste fino que recupere el rendimiento perdido, tal como indica el autor. El imatrix utilizado para la cuantizacion se calculo sobre el propio modelo podado, lo que adapta la cuantizacion a la distribucion de pesos resultante. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona soporte de modo de razonamiento (etiquetas think) y un template de chat especifico (`Inkling.patched.jinja`) que corrige una incompatibilidad del motor de plantillas de llama.cpp con `sort_keys` en peticiones con herramientas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante `--reasoning-format auto`.
- Procesamiento multimodal de imagen a traves de la torre de vision incluida en `mmproj-inkling-f16.gguf`.
- Procesamiento de audio a traves de la torre de audio incluida en el mismo fichero mmproj.
- Soporte de tool calling / function calling, con template de chat parcheado para peticiones con herramientas.
- Capacidad de agentes y razonamiento multi-paso, apoyada por el modo de razonamiento y el contexto largo.
- Contexto de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131.072 tokens) y llamar a herramientas internas mediante tool calling para consultar pedidos, estados o bases de conocimiento.
- Analisis de documentos con imagenes: al combinar vision y contexto largo, permite procesar informes escaneados, facturas o capturas y extraer informacion estructurada en un unico paso.
- Transcripcion y analisis de audio: la torre de audio habilita pipelines de resumen de reuniones o analisis de llamadas, integrando la transcripcion y el razonamiento en el mismo modelo.
- Agentes de codigo en local: con tool calling y modo de razonamiento, puede integrarse en flujos de edicion de codigo y ejecucion de comandos dentro de un entorno controlado por el desarrollador.
- Asistente de investigacion con razonamiento multi-paso: util para descomponer preguntas complejas, consultar fuentes y sintetizar respuestas, aprovechando el modo de pensamiento.
- Despliegue en infraestructura propia con llama.cpp: equipos con GPUs de gran memoria pueden servir el modelo con `llama-server`, manteniendo los datos en local y evitando dependencias de APIs externas.
- Prototipado de aplicaciones multimodales: el formato GGUF y la compatibilidad con llama.cpp facilitan experimentar con vision, audio y texto sin convertir pesos ni montar stacks de inferencia complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada: el build IQ3_S/IQ3_XXS ocupa 81 GiB y el build MXFP4 ocupa 102 GiB; se necesita al menos esa cantidad de memoria (VRAM o VRAM + RAM con offload parcial) para cargar los pesos, mas el espacio del contexto KV.
- La configuracion de ejemplo usa `-ngl 999` (todas las capas en GPU), `-c 131072`, `-ub 512` y cache K en q8_0; la cache V debe mantenerse en f16 en esta arquitectura.
- GPU recomendadas: no disponibles de forma explicita; por el volumen de pesos, se requieren configuraciones multi-GPU de gama alta (varios aceleradores con 80 GiB o mas de memoria cada uno) o servidores con gran cantidad de RAM para offload parcial.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) en su totalidad; solo seria viable con offload masivo a RAM y rendimiento muy degradado.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de mmproj para vision y audio, `--jinja`, `--reasoning-format auto` y template de chat parcheado.
- Latencia y throughput: no disponibles. La model card no proporciona mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoria (MoE multimodal de gran tamano), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La poda REAP es "unhealed": no hay reentrenamiento posterior, por lo que es esperable cierta perdida de calidad respecto al modelo base sin podar; no se han publicado mediciones de esa perdida.
- Discrepancia de parametros: los pesos safetensors del repo indican 199.220.201.514 parametros, mientras que la model card del modelo base cita 276B totales y 12B activos; conviene verificar la configuracion real antes de dimensionar infraestructura.
- Los nombres de los shards leen `inkling-reap128-...` aunque los pesos corresponden al corte de 192 expertos (`inkling.expert_count = 192`); es un detalle de nomenclatura que puede confundir.
- El template de chat upstream falla en peticiones con herramientas bajo llama.cpp; es obligatorio usar `Inkling.patched.jinja`.
- La cache V debe mantenerse en f16; usar otra precision puede degradar la calidad o provocar inestabilidad.
- Licencia "other": se aplica la licencia del modelo base ThinkingMachines/Inkling-Small; es imprescindible revisarla antes de cualquier uso comercial, ya que no se detallan aqui sus terminos.
- No se especifican idiomas soportados ni sesgos conocidos; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- El modelo base es de gran tamano y los builds requieren hardware de gama alta; el despliegue en consumer GPU no es realista en su totalidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nbKPS/Inkling-Small-REAP192-GGUF
- Modelo base: https://huggingface.co/ThinkingMachines/Inkling-Small
- Cortes BF16 (128 expertos): https://huggingface.co/nbKPS/inkling-reap128-bf16
- Cortes BF16 (192 expertos): https://huggingface.co/nbKPS/inkling-reap192-bf16
- Paper REAP (Lasby et al., 2025): https://arxiv.org/abs/2510.13999
- Contacto del publicador: info@kithps.com

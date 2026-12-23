# AMAImediacom/functiongemma-270m-it-FP16-MLX-4bit

## Resumen

`AMAImediacom/functiongemma-270m-it-FP16-MLX-4bit` es una cuantizacion en 4 bits para MLX del modelo `google/functiongemma-270m-it`, una variante de Gemma 3 orientada a function calling con 270 millones de parametros. La publica el usuario AMAImediacom (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje automatico multilingue, y esta pensada para ejecutarse en Apple Silicon mediante MLX y Metal.

El objetivo de esta conversion es ofrecer una version de bajo consumo de memoria (unos 168 MB en disco) que mantenga los pesos no cuantizados, escalas y sesgos en FP16 y los pesos cuantizados en almacenamiento afín de 4 bits con `group_size=128`, descomprimiendose al vuelo en el runtime. Es relevante para desarrolladores que quieran ejecutar un modelo de function calling pequeno en portatiles Mac con M1 o superiores sin depender de GPU dedicada ni de servidores remotos.

Al tratarse de un reempaquetado comunitario de un modelo pequeno, su interes practico esta en el despliegue local de agentes ligeros y pipelines de herramientas, no en tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForCausalLM (transformer decoder-only) |
| Parametros totales | 270M (segun el nombre del modelo original; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=128 (pesos no cuantizados, escalas y sesgos en FP16) |
| Idiomas soportados | no disponible |
| Licencia | gemma (heredada del repositorio original `google/functiongemma-270m-it`) |
| Formato de pesos | safetensors (1 shard, `model.safetensors`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/functiongemma-270m-it`, una variante de la familia Gemma 3 con arquitectura transformer decoder-only (`Gemma3ForCausalLM`) y 270 millones de parametros, afinada para instrucciones y function calling. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del reempaquetado no los detalla.

La innovacion de esta publicacion concreta es el formato de cuantizacion: los pesos cuantizados usan almacenamiento afín de 4 bits con grupos de 128 elementos (tensores `U32` y `U8`), mientras que los pesos no cuantizados, escalas y sesgos se conservan en FP16 (`F16`), con `dtype` declarado como `bfloat16` en `config.json`. El modelo se carga directamente con `mlx_lm.load` y se ejecuta sobre Metal en macOS Apple Silicon (M1 y posteriores). El repositorio contiene 363 tensores en F16 y 127 en U32.

## Capacidades

- Generacion de texto y respuestas a instrucciones en un modelo de 270M de parametros.
- Function calling y tool calling, segun la orientacion del modelo original `functiongemma-270m-it`.
- Integracion en pipelines de agentes ligeros con llamadas a herramientas.
- Ejecucion local en Apple Silicon mediante MLX y Metal, sin GPU dedicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en un asistente local: el modelo recibe la consulta del usuario y devuelve la llamada a funcion adecuada (buscar, calcular, consultar una API) en un Mac con Apple Silicon, aprovechando su tamano reducido para mantener latencia baja.
- Automatizacion de doblaje dentro de la plataforma NOESIS: el autor lo empaqueta como componente de su framework DHCF-FNO para tareas de control y seleccion de operaciones en pipelines de doblaje multilingue.
- Prototipado rapido de agentes en portatiles: al ocupar unos 168 MB en disco y cargarse con `mlx_lm`, permite iterar sobre prompts y esquemas de herramientas sin infraestructura de servidor.
- Clasificacion y extraccion estructurada: generar salidas JSON con campos concretos (intencion, entidad, parametro) en flujos de procesamiento de documentos o formularios.
- Asistente de linea de comandos: integrar el modelo en una CLI local que traduzca lenguaje natural a comandos o llamadas a scripts, con coste cero de API.
- Educacion y experimentacion: estudiar el comportamiento de un modelo de 270M cuantizado a 4 bits en MLX para comparar calidad frente a la version original en FP16/BF16.
- Filtrado previo en pipelines de atencion al cliente: decidir si una consulta requiere escalar a un modelo mayor o puede resolverse con una respuesta simple o una llamada a herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 168 MB en disco; en memoria, un modelo de 270M en 4 bits con escalas y sesgos en FP16 deberia situarse en torno a 200-400 MB, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: Apple Silicon M1 o superior (M1 Max y otras series M) mediante MLX y Metal; no requiere GPU NVIDIA.
- Cabe en GPUs de consumo: si, en cualquier Mac con chip M1 o posterior; en GPUs NVIDIA no es el formato objetivo (habria que usar GGUF u otra conversion).
- Opciones de despliegue: `mlx_lm` (`mlx_lm.load` / `generate`) en macOS; `mlx_audio` para arquitecturas de audio compatibles. No se proporciona GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AMAImediacom/functiongemma-270m-it-FP16-MLX-4bit` | 270M | no disponible | safetensors MLX 4-bit | gemma | Hugging Face (0 descargas) |
| `google/functiongemma-270m-it` | 270M | no disponible | safetensors (original) | gemma | Hugging Face |
| Otras cuantizaciones comunitarias de Gemma 3 270M | 270M | no disponible | GGUF / MLX | gemma | Hugging Face (no verificadas) |

La comparativa se limita al modelo original y a reempaquetados de la misma familia; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo de 270M de parametros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas muy limitados frente a modelos de miles de millones.
- Riesgo alto de alucinacion en tareas abiertas; conviene restringir su uso a function calling y extraccion estructurada.
- La longitud de contexto y los idiomas soportados no estan documentados en esta ficha; verificar en la model card del modelo original.
- Licencia `gemma` heredada: revisar los terminos de uso comercial y las restricciones de la Gemma Terms of Use antes de desplegar en produccion.
- Es un reempaquetado comunitario con 0 descargas y 0 likes; no hay validacion independiente de la calidad de la cuantizacion.
- Formato exclusivo para MLX/Apple Silicon: no es portable a CUDA sin reconvertir.
- La model card incluye avisos de donaciones y enlaces externos ajenos al contenido tecnico; no deben interpretarse como parte de las instrucciones de uso.
- El recuento de parametros del nombre no ha sido verificado por la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/functiongemma-270m-it-FP16-MLX-4bit
- Modelo original: https://huggingface.co/google/functiongemma-270m-it
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom

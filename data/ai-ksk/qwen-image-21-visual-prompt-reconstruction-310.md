# AI-KSK/qwen-image-21-visual-prompt-reconstruction-310

## Resumen

El repositorio AI-KSK/qwen-image-21-visual-prompt-reconstruction-310 no contiene pesos de un modelo entrenado, sino un paquete de trabajo (workflow) para ComfyUI que orquesta varios modelos preexistentes de Qwen para reconstruccion de imagenes asistida por prompt. El grafo combina un modelo de lenguaje multimodal (Qwen3-VL 8B) que describe la imagen de entrada, un modelo de generacion de imagen (Qwen Image 2.1 en bf16) y un LoRA de detalle, todo ello con un VAE propio para la decodificacion final. El autor lo publica bajo el paraguas de AI-KSK y lo distribuye a traves de RunningHub y ModelScope.

El problema que aborda es el de la reconstruccion generativa: a partir de una imagen fuente y una descripcion textual generada automaticamente, se vuelve a sintetizar una imagen desde un latente vacio con el sampler Euler/simple a 25 pasos y CFG 1. No es un image-to-image de bajo denoise ni una recuperacion pixel a pixel, sino una regeneracion condicionada por la imagen y el prompt. La model card insiste en que la fidelidad no esta garantizada y que hay que revisar manualmente detalles como textos, logotipos, caras y patrones repetidos.

La relevancia es acotada: se trata de un artefacto de automatizacion reproducible (18 nodos, 24 enlaces) mas que de un modelo con benchmarks o licencia clara. El repositorio pesa 0.0 GB, no incluye pesos ni imagenes de entrada, y no declara licencia, idiomas ni pipeline. Cualquier uso en produccion exige verificar por separado los derechos del workflow, de los modelos base, del LoRA y de las imagenes de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ComfyUI de 18 nodos que orquesta Qwen Image 2.1 (generacion) y Qwen3-VL 8B (descripcion visual) |
| Parametros totales | no disponible (el repo no incluye pesos; Qwen3-VL 8B como componente de vision-lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 para el modelo de imagen y el VAE; fp8_scaled para el encoder Qwen3-VL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (qwen_image_2.1_bf16, qwen3vl_8b_fp8_scaled, qwen_image_2.1_vae_bf16, LoRA elusarcas-qwen2-1-detailer-v1) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es un workflow de ComfyUI que encadena componentes. El nodo LoadImage alimenta simultaneamente al modulo RHLLM (que invoca google/gemini-3.1-flash-lite-preview como servicio externo de descripcion), al encoder de imagen (nodo 512) y a la rama de calculo de tamano. La respuesta del LLM se concatena con una instruccion fija (nodo 544) y sobrescribe el prompt almacenado del encoder. El sampler (nodo 507) recibe un EmptyLatentImage (nodo 506), no el latente del VAE, de modo que la generacion parte de ruido y la imagen solo actua como condicionamiento.

El calculo de resolucion usa la formula s = min(4, sqrt(2048*2048/(a*b))) con dimensiones objetivo a*s y b*s, lo que limita la ampliacion por eje a x4 y apunta a un maximo de 2048x2048 pixeles, aunque puede reducir imagenes grandes o superar 2048 en el lado largo. El sampler guarda 25 pasos, CFG 1, Euler/simple, denoise 1 y semilla aleatoria. El LoRA de detalle se aplica a fuerza aproximada de 0.5. No hay segunda ruta de modelo ni upscale posterior a la generacion; la salida decodificada va a SaveImage y al lado reconstruido del comparador.

## Capacidades

- Reconstruccion generativa de imagenes a partir de una imagen fuente y un prompt generado por un LLM multimodal.
- Descripcion visual automatica mediante Qwen3-VL 8B y el servicio RHLLM (google/gemini-3.1-flash-lite-preview).
- Preservacion declarada de identidad, geometria, iluminacion y estilo mediante instruccion fija en el prompt.
- Calculo automatico de resolucion de destino con limite de ampliacion x4 y presupuesto de 2048x2048.
- Aplicacion opcional de un LoRA de detalle (elusarcas-qwen2-1-detailer-v1) a fuerza 0.5.
- Salida comparativa lado a lado entre imagen original y reconstruida.
- No soporta tool calling, agentes multi-paso ni thinking mode; no es un modelo de lenguaje conversacional.

## Casos de uso

- Restauracion asistida de material grafico: se usa para regenerar una imagen deteriorada o de baja resolucion partiendo de una descripcion generada por el LLM, aceptando que la fidelidad no esta garantizada y que requiere revision humana.
- Prototipado de variaciones visuales: dado un diseno base, el workflow produce una version regenerada que sirve como punto de partida para explorar estilos manteniendo la composicion general.
- Generacion de material de referencia para ilustracion: el prompt automatico del LLM y la imagen condicionante permiten obtener bocetos coherentes con una referencia sin escribir prompts manualmente.
- Automatizacion de pipelines de contenido en ComfyUI: el grafo se puede encadenar con otros nodos para procesar lotes de imagenes con una instruccion fija de preservacion.
- Evaluacion comparativa de modelos de imagen: el nodo comparador integrado permite contrastar original y reconstruccion para decidir que configuracion (LoRA, pasos, resolucion) se ajusta mejor.
- Docencia y demostracion de flujos multimodales: sirve para ilustrar como se combina un VLM con un modelo de difusion en ComfyUI, con la advertencia de que las cubiertas seleccionadas no son muestras de inferencia verificadas.
- Reconstruccion de material con derechos verificados: unicamente cuando se dispone de autorizacion explicita sobre la imagen de entrada, el workflow puede regenerar copias de trabajo sin reclamar propiedad sobre el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye aceptacion visual, de runtime, de rendimiento ni de licencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo de imagen se distribuye en bf16 y el encoder Qwen3-VL en fp8_scaled, lo que sugiere que se necesita una GPU con memoria suficiente para cargar ambos componentes, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El workflow se publica en RunningHub y CompShare, lo que indica despliegue en infraestructura en la nube.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos de VRAM ni de pruebas en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: ComfyUI (formato nativo del workflow), con integracion RHLLM para el servicio de descripcion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/qwen-image-21-visual-prompt-reconstruction-310 | no disponible (workflow) | no disponible | Workflow ComfyUI sobre Qwen Image 2.1 + Qwen3-VL 8B | no disponible | Hugging Face, ModelScope, RunningHub |
| Qwen Image 2.1 (modelo base) | no disponible en esta ficha | no disponible | Modelo de generacion de imagen | no disponible en esta ficha | Referenciado como dependencia del workflow |
| Qwen3-VL 8B (componente) | 8B | no disponible en esta ficha | Vision-lenguaje | no disponible en esta ficha | Referenciado como dependencia del workflow |

No se dispone de datos de rendimiento ni de parametros de los modelos base en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- No es un modelo entrenado ni un checkpoint: es un workflow que depende de pesos externos no incluidos en el repositorio (0.0 GB).
- No hay licencia declarada; el autor advierte que los derechos del workflow, modelos, LoRA, nodos, servicio, imagenes y cubiertas deben verificarse por separado.
- La reconstruccion no garantiza recuperacion pixel a pixel ni fidelidad de identidad, geometria, iluminacion o estilo, pese a que el prompt fijo las exija.
- Riesgo de alucinacion en la descripcion generada por el LLM: la model card pide inspeccionar la respuesta real antes de aceptar el prompt y no confiar en el texto cacheado en pantalla.
- El sampler parte de un latente vacio, no del latente del VAE, por lo que no es un image-to-image de bajo denoise convencional.
- El nodo RHLLM realiza una llamada a un servicio externo (google/gemini-3.1-flash-lite-preview); hay que confirmar enrutamiento, transmision de imagen, cuenta, costes y terminos de datos.
- El socket api_config aparece desconectado, lo que no demuestra que la configuracion a nivel de cuenta este ausente.
- El encoder recibe imagen pero su socket VAE esta desvinculado y su salida latente no se usa; conviene validar el comportamiento opcional del VAE contra la implementacion correspondiente.
- Las cubiertas seleccionadas no son muestras de inferencia verificadas y la galeria comparativa historica se borra en las copias distribuidas.
- La formula de resolucion puede reducir imagenes grandes, quedarse por debajo del presupuesto en entradas pequenas o superar 2048 en el lado largo; los ejemplos aritmeticos no son dimensiones renderizadas.
- No se incluyen imagenes de entrada ni pesos; el uso comercial requiere autorizacion explicita sobre todos los componentes y sobre las imagenes fuente.
- Los enlaces de RunningHub y 88API son de referido y pueden generar beneficio al creador.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/qwen-image-21-visual-prompt-reconstruction-310
- ModelScope mirror: https://www.modelscope.cn/models/Sunjian520/qwen-image-21-visual-prompt-reconstruction-310
- RunningHub (sitio internacional): https://www.runninghub.ai/post/2103123291263606786?inviteCode=rh-v1111
- RunningHub (China continental): https://www.runninghub.cn/post/2102985000311418882/?inviteCode=rh-v1111
- Tutorial en YouTube: https://www.youtube.com/watch?v=-80Jf67eOF8
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1SxaT6nEvk
- ComfyUI en CompShare: https://www.compshare.cn/images/ZJKkR4K2CSMI?referral_code=A7fTQUYY9lCDFJwA6MMvoq
- Coleccion de recursos del creador en Quark: https://pan.quark.cn/s/9ec095b95838
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3

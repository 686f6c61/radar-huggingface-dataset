# alonewolf001/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo imagen-texto-a-texto que, segun la nomenclatura del identificador, presenta una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La cuantizacion la firma AtomicChat y la publica el usuario alonewolf001 en Hugging Face bajo licencia Apache 2.0.

El rasgo distintivo de esta variante es la edicion "uncensored" mediante tecnicas de abliteration: se eliminan o atenuan las direcciones de activacion asociadas al rechazo en el modelo base para reducir las negativas de seguridad, manteniendo la matriz de pesos original en lo demas. El proceso de cuantizacion emplea imatrix (matrices de importancia) y se distribuye en un repositorio de 517,5 GB que agrupa multiples tamanos de cuantizacion, orientados a ejecucion local con llama.cpp.

Su relevancia practica radica en que permite desplegar un modelo MoE multimodal de 35.000 millones de parametros en hardware de consumo, al coste computacional de activar solo unos 3.000 millones de parametros por token, y con las restricciones de contenido reducidas para casos de uso de investigacion, generacion creativa o evaluacion de robustez. No obstante, el repositorio no ofrece tarjeta detallada del modelo base: no hay datos de contexto, idiomas, benchmarks ni inventario exacto de cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (imagen-texto-a-texto); inferida del identificador 35B-A3B y del pipeline declarado |
| Parametros totales | 35.000 millones (segun denominacion del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | Aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en multiples tamanos (el repositorio indica "24 more GGUF sizes" en la familia GSQ-RCO); valores concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia con llama.cpp); el repositorio incluye tambien safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos con 35.000 millones de parametros totales y circa 3.000 millones activos por token, con capacidad multimodal de entrada de imagen y texto y salida de texto, tal como declara la etiqueta `pipeline_tag: image-text-to-text`. El modelo base lo desarrolla Qwen y esta derivado por AtomicChat, que aplica abliteration (ablacion de direcciones de rechazo) y cuantizacion con imatrix antes de publicar el empaquetado GGUF.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base en la documentacion proporcionada. La model card del repositorio se limita a contenido promocional sobre la aplicacion Atomic Chat y enlaces a formatos alternativos (MLX, Basalt para RTX 50, GSQ-RCO, Unlooped, Strata), sin detalle tecnico adicional.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base Qwen4-35B-A3B.
- Comprension de imagenes en flujos imagen-texto-a-texto (descripcion, respuesta a preguntas sobre imagenes), segun el pipeline declarado.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible; cabe esperarlo del modelo base, pero no hay datos que lo acrediten.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Edicion "uncensored": el filtro de rechazo se ha reducido mediante abliteration, lo que amplia el rango de respuestas aceptadas.
- Etiquetas think: no se mencionan en la model card disponible; no hay confirmacion de modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre seguridad y robustez de LLM: esta variante sirve como sujeto de estudio para medir cuanto cambia el comportamiento de un modelo abliterado frente al base en tareas de rechazo, sesgo y alineacion.
- Generacion creativa sin fricciones: escritura de ficcion, guiones o narrativas con tematicas adultas o violentas donde el modelo base declina; la ventana de contexto real debe verificarse en el modelo base antes de produccion.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio agrupa multiples tamanos, lo que facilita medir la perdida de calidad por cuantizacion en un MoE de 35B con solo ~3B activos.
- Despliegue local en equipos de desarrollo: con llama.cpp y cuantizaciones reducidas, un MoE de 35B activando ~3B es viable en GPU de consumo o incluso CPU con RAM suficiente, util para prototipos sin nube.
- Analisis de imagenes en pipelines internos: el soporte imagen-texto-a-texto permite clasificar, describir o extraer informacion de imagenes en entornos con requisitos estrictos de privacidad.
- Banck de pruebas de jailbreaks: al estar abliterado, sirve para validar filtros y clasificadores de seguridad de aplicaciones propias exponiendolos a respuestas menos restringidas.
- Generacion de codigo en CI/CD: no es un caso confirmado por la informacion disponible, ya que no hay evidencia de tool calling ni de benchmarks de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros no esta comprobado y el repositorio ocupa 517,5 GB en total por agrupar multiples cuantizaciones. Como orden de magnitud para un MoE de 35B, las cuantizaciones de 4 bits rondarian los 18-20 GB, pero debe verificarse antes de planificar despliegue.
- GPUs recomendadas: no disponibles en la informacion proporcionada. Para referencia, el ecosistema AtomicChat recomienda Basalt en RTX 50 y MLX en Apple Silicon, lo que sugiere que el autor contempla GPU de consumo y Macs.
- GPU de consumo: probablemente viable con cuantizaciones bajas en GPUs de 24 GB o mas (p. ej. RTX 4090) mas offload a RAM, pero no hay cifras oficiales.
- Opciones de despliegue: llama.cpp (biblioteca declarada); Atomic Chat como aplicacion de escritorio; API remota via aimlapi. Formatos alternativos en MLX, Basalt y Strata.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alonewolf001/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | Cuantizacion GGUF abliterada, multimodal |
| Qwen/Qwen4-35B-A3B | 35B / ~3B | No disponible | No disponible | Modelo base oficial; contexto, rendimiento y licencia no presentes en la informacion |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B / ~3B | No disponible | No disponible | Misma edicion uncensored en formato MLX para Apple Silicon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt | 35B / ~3B | No disponible | No disponible | Misma edicion uncensored para RTX 50 |

No hay datos de rendimiento comparativo en la informacion disponible; la comparativa se limita a formato y destino de hardware.

## Limitaciones y advertencias

- La abliteration degrada la alineacion de seguridad: el modelo puede producir contenido danino, ilegal o sesgado sin rechazo, lo que exige filtros externos si se expone a usuarios finales.
- La abliteration suele causar perdida de calidad en tareas generales; no hay benchmarks que cuantifiquen ese dano en esta variante.
- Riesgo de alucinacion no evaluado; no hay datos de evaluacion.
- Contexto, idiomas y rendimiento no declarados: no debe asumirse ninguna cifra del modelo base.
- Ambiguedad de licencia: la variante se publica como Apache 2.0, pero la licencia del modelo base Qwen4-35B-A3B no figura en la informacion; verificar antes de uso comercial.
- Repositorio de 517,5 GB: la descarga completa es inviable en espacios de disco habituales; se debe seleccionar una cuantizacion concreta.
- Repositorio sin descargas ni likes y con recuento de parametros sin verificar: procedencia y calidad de la conversión no auditadas.
- La model card es principalmente promocional de Atomic Chat; no incluye detalle tecnico, metodologia de abliteration ni instrucciones de uso verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alonewolf001/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Codigo de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Version MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Version Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Version GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Version Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Version Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- GGUF del autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- API remota: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X de Atomic Chat: https://x.com/atomic_chat_hq

# huiwon/vwam_robodojo_c1_hist2_fred_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_fred_c3init_fmax04_full_b64_60k es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon, publicado en Hugging Face con el pipeline `robotics`. Se trata de un ActionDiT (Diffusion Transformer de acciones) construido sobre un backbone de video con arquitectura DeepStack, en la linea del modelo RLDX-2-VWAM, entrenado especificamente sobre el dataset RoboDojo con el esquema de entrenamiento de noviembre de 2026. El modelo combina generacion de video por difusion con prediccion de acciones, lo que permite aprender representaciones espacio-temporales utiles para el control de robots.

El modelo emplea un backbone de video tipo Qwen3-VL hasta la capa 21 como codificador, con inyeccion de contexto multinivel (capas 6, 11, 16 y 21) dentro del ActionDiT, que consta de 30 bloques. Incorpora dos latentes de historial limpios delante del clip, autodestilacion FRED en su forma de dos pasadas sobre la capa 21 y filas de contexto limitadas a los dos latentes ruidosos del horizonte de accion (160 tokens). El entrenamiento se realizo en 4 GPU H200 con batch global de 64 durante 60.000 iteraciones.

La relevancia de este modelo radica en su enfoque hibrido video-accion para robotica, aunque su publicacion es muy reciente (diciembre de 2026) y no cuenta aun con descargas ni validacion externa. El repositorio ocupa 97,5 GB e incluye unicamente el checkpoint final en formato DistributedCheckpoint de PyTorch, sin estado del optimizador, lo que limita su uso directo fuera del codigo de entrenamiento especifico de la rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) de 30 bloques sobre backbone de video Qwen3-VL con DeepStack hasta capa 21 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (filas de contexto de 160 tokens para el horizonte de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 ranks), carpetas `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de video basado en Qwen3-VL (hasta la capa 21, actuando como codificador al estilo DeepStack) con un ActionDiT de 30 bloques que predice acciones mediante difusion. El bloque j del ActionDiT lee las claves y valores generados por la capa j del backbone. La salida de la capa 21 se convierte en filas de contexto dentro del ActionDiT (filas limpias en t=0 sobre los position ids del backbone); las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2. Las filas de contexto recorren los mismos 30 bloques y solo se atienden entre si, mientras que las filas de accion del bloque j leen las claves y valores que dicho bloque produce a partir de ellas, manteniendo las claves y valores de texto de la capa j del backbone. Los niveles estan desconectados, de modo que la perdida de accion no alcanza al backbone.

Sobre la receta base se anaden tres modificaciones: dos latentes de historial limpios delante del clip (History 2); la autodestilacion de FRED en su forma de dos pasadas unicamente sobre la capa 21 (el nivel desde el que arrancan las filas de contexto); y filas de contexto limitadas a los dos latentes ruidosos del horizonte de accion (160 tokens, sin fila de latente de historial ni de latente de condicionamiento, con `deepstack_skip_latents: 3`). El merger emplea un patch merger de Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear; sin fusion de tokens) con 83,9M de parametros. El entrenamiento se ejecuto en 4 GPU H200 con batch global 64 (16 clips por rango) durante 60.000 iteraciones.

## Capacidades

- Prediccion de acciones roboticas mediante difusion condicionada por video y texto.
- Modelado de mundo: generacion de video por difusion como representacion intermedia para el control.
- Razonamiento espacio-temporal a partir de latentes de video e historial de dos pasos.
- Procesamiento de contexto multimodal con backbone Qwen3-VL (vision y lenguaje).
- Integracion de historial de observaciones (dos latentes limpios previos al clip).
- Evaluacion mediante el codigo de la rama `huiwon/20261120`, servido como `release_2026_11_fred_robodojo.yaml` con `C3_VIDEO_THEN_ACTION=2:10`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especiales: no disponible.

## Casos de uso

- Manipulacion robotica guiada por video: el modelo predice acciones a partir de observaciones visuales e historial, adecuado para tareas de pick-and-place donde el contexto de dos pasos previos mejora la coherencia temporal.
- Investigacion en world models para robotica: sirve como banco de pruebas para estudiar la inyeccion DeepStack de multiples niveles en un ActionDiT y el efecto de la autodestilacion FRED.
- Evaluacion comparativa sobre RoboDojo: permite reproducir el esquema de entrenamiento de noviembre de 2026 y comparar variantes (History 2, FRED, contexto reducido) sobre el mismo dataset.
- Planificacion de trayectorias con horizonte corto: los 160 tokens de contexto correspondientes a los latentes ruidosos del horizonte de accion permiten generar secuencias de accion acotadas para control de brazos roboticos.
- Generacion de video condicionada por accion: el backbone de difusion puede emplearse para sintetizar rollouts visuales y validar politicas antes de desplegarlas en hardware real.
- Base para fine-tuning en dominios especificos: al incluir `net_ema` y el checkpoint final, es punto de partida para ajuste sobre nuevos conjuntos de demostraciones roboticas dentro del ecosistema VWAM.
- Reproduccion de experimentos academicos: el repositorio incluye `config.yaml` resuelto y `launch_info.yaml` con la linea de comandos, lo que facilita la replicacion del entrenamiento en infraestructura H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 97,5 GB e incluye pesos `net` y `net_ema`, por lo que la inferencia en precision completa requiere al menos una GPU con memoria suficiente para el backbone Qwen3-VL y el ActionDiT de 30 bloques (entorno a 80 GB o superior, estimacion no confirmada por el autor).
- GPU recomendadas: el autor entreno en 4 x H200; para inferencia se presume H200, H100 o A100 de 80 GB, aunque no se especifica.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint y la ausencia de cuantizaciones publicadas lo hacen improbable en GPUs de 24 GB o menos.
- Opciones de despliegue: el autor indica servir con el codigo de la rama `huiwon/20261120` y la configuracion `release_2026_11_fred_robodojo.yaml` (`C3_VIDEO_THEN_ACTION=2:10`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_robodojo_c1_hist2_fred_c3init_fmax04_full_b64_60k | no disponible | no disponible (160 tokens de contexto de accion) | ActionDiT + backbone video Qwen3-VL DeepStack | other | Hugging Face, checkpoint DistributedCheckpoint |
| RLDX-2-VWAM (referencia del autor) | no disponible | no disponible | ActionDiT con backbone de video | no disponible | no disponible en la informacion |
| Qwen3-VL (backbone) | no disponible | no disponible | Vision-language transformer | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin descargas ni likes en el momento de la consulta: no hay validacion externa ni reportes de la comunidad.
- Repositorio de 97,5 GB con formato DistributedCheckpoint de 4 rangos: requiere el codigo y la configuracion de la rama especifica para cargar y servir; no es directamente compatible con pipelines estandar de Hugging Face.
- No incluye estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el checkpoint.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial no esta garantizado y debe consultarse con el autor.
- Idiomas soportados no declarados: el comportamiento multilingue es desconocido.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en hardware limitado no esta soportado de forma nativa.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo de accion, los errores se manifiestan como acciones fisicas incorrectas, con riesgo en entornos reales.
- Dependencia de la configuracion de evaluacion (`C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente): un uso fuera de ese esquema puede degradar el rendimiento.
- Entrenado exclusivamente sobre RoboDojo: la generalizacion a otros dominios roboticos no esta verificada.
- Fecha de creacion muy reciente (diciembre de 2026): documentacion y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_fred_c3init_fmax04_full_b64_60k
- Rama de codigo de evaluacion: `huiwon/20261120` (referenciada en la model card, sin URL directa)
- Configuracion de entrenamiento: `vwam/configs/deepstack_fred_robodojo.yaml` (referenciada, sin URL directa)
- Configuracion de servicio: `release_2026_11_fred_robodojo.yaml` (referenciada, sin URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

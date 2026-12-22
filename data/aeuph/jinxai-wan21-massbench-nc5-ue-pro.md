# AEUPH/jinxai-wan21-massbench-nc5-ue-pro

## Resumen

AEUPH/jinxai-wan21-massbench-nc5-ue-pro es un adaptador (adapter) de tipo LoRA o similar, de solo 1,5 MB, asociado a la familia Wan 2.1 de generacion de video texto-a-video (t2v) y entrenado sobre el checkpoint base AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro, que a su vez deriva de un modelo Wan 2.1 de 1.300 millones de parametros. Lo publica el usuario AEUPH dentro de su linea "JINXAI NC5-UE-Pro" y la model card lo describe como un adaptador Wan entrenado exclusivamente a partir de nombres de fichero de un conjunto de 51 ficheros PNG del cluster "massbench", sin usar vision en el proceso.

El interes practico es limitado pero identificable: se trata de un experimento de ajuste fino muy ligero (entrenamiento verificado en una NVIDIA A16 con una reduccion de MSE del 12,94 % en 0,44 s) que demuestra un flujo de trabajo reproducible para adaptar un modelo de generacion de video con recursos minimos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o que el repo solo contiene metadatos.

Por su naturaleza (adaptador de 1,5 MB sobre un modelo t2v de 1,3B), no es un modelo autonomo: requiere cargar el checkpoint base Wan 2.1 para generar video. Su relevancia actual es mas metodologica (fine-tuning barato sobre modelos de difusion de video) que de rendimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo base de generacion de video texto-a-video (familia Wan 2.1); arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible para el adaptador (1,5 MB en disco); modelo base: 1.300 millones de parametros (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,0 GB; adaptador reportado de 1,5 MB, SHA-256 e685ca7b0acda3d6b912e101fa019b21c1cde8044a24c6c61a85b27290d1f491) |

## Arquitectura y entrenamiento

El modelo es un adaptador de ajuste fino sobre el checkpoint base AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro, que pertenece a la familia Wan 2.1 de generacion de video texto-a-video con 1.300 millones de parametros. La model card no detalla la arquitectura del adaptador (no se especifica si es LoRA, DoRA u otra variante), ni la del backbone Wan subyacente; solo indica que se trata de un adaptador "Wan" de la linea JINXAI NC5-UE-Pro.

El entrenamiento se realizo sobre 51 ficheros PNG agrupados por nombre de fichero ("filename-only clustered", cluster "massbench") y, segun la model card, sin usar vision en el proceso. La unica metrica reportada es el error cuadratico medio (MSE) en una NVIDIA A16: paso de 0,005773 a 0,005026, una reduccion del 12,94 % en 0,44 segundos. No se informa del numero de tokens, del dataset completo, ni de si hubo RLHF, DPO o tecnicas de alineacion. Tampoco se documenta ninguna innovacion tecnica destacable mas alla del propio flujo de entrenamiento ligero.

## Capacidades

- Generacion de video texto-a-video (t2v) mediante el modelo base Wan 2.1 de 1,3B sobre el que se aplica el adaptador.
- Ajuste fino ligero: el adaptador modifica el comportamiento del modelo base con solo 1,5 MB de pesos adicionales.
- Integracion con una demo publica ("Live Video Studio") alojada en Hugging Face Spaces.
- Canal remoto via MCP (https://mcp.dubwarz.live/MCP) para invocacion desde agentes o clientes compatibles con Model Context Protocol.
- Capacidades multilingues: no disponibles.
- Tool calling, razonamiento multi-paso o modo de pensamiento: no disponibles (no es un modelo de lenguaje conversacional).

## Casos de uso

- Experimentacion con fine-tuning de modelos de video: el adaptador sirve para validar pipelines de ajuste fino sobre Wan 2.1 con un coste de entrenamiento minimo (0,44 s en una A16), util para prototipar antes de invertir en entrenamientos mayores.
- Generacion de video texto-a-video en entornos con recursos limitados: al apoyarse en un backbone de 1,3B, puede ejecutarse en GPUs de gama media, a diferencia de modelos t2v de decenas de miles de millones de parametros.
- Pruebas de integracion via MCP: el canal remoto permite conectar el modelo a agentes o asistentes que consuman herramientas mediante Model Context Protocol, por ejemplo para generar clips bajo demanda en un flujo automatizado.
- Demostraciones interactivas: el Space "Live Video Studio" permite evaluar el comportamiento del adaptador sin infraestructura propia, adecuado para validar calidad antes de desplegar.
- Investigacion sobre clustering por nombre de fichero: el adaptador documenta un metodo de agrupacion de datos ("filename-clustered") que puede replicarse para estudiar como afecta la organizacion del dataset al ajuste fino de modelos de difusion de video.
- Evaluacion comparativa de adaptadores: al ser un artefacto pequeno y con SHA-256 publicado, es facil de versionar y comparar frente a otros adaptadores de la misma familia NC5-UE-Pro en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible. La unica metrica reportada por el autor es el MSE de entrenamiento:

| Metrica | Antes | Despues | Cambio | Entorno |
|---|---|---|---|---|
| MSE (entrenamiento) | 0,005773 | 0,005026 | -12,94 % | NVIDIA A16, 0,44 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador de 1,5 MB sobre un backbone Wan 2.1 de 1,3B, el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se verifico en una NVIDIA A16.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; por el tamano del backbone (1,3B) es plausible en GPUs consumer de gama alta, pero no hay datos que lo confirmen.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion de video); el autor ofrece un Space de Hugging Face y un endpoint MCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (adaptadores de generacion de video texto-a-video). Como referencia estructural, el propio checkpoint base AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro es el unico modelo relacionado identificado.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar disponibles o que el repo solo contiene metadatos; conviene verificar antes de usarlo.
- La model card no documenta la arquitectura del adaptador, el dataset completo ni el proceso de evaluacion, lo que dificulta reproducir el resultado.
- El entrenamiento se realizo sobre solo 51 ficheros PNG agrupados por nombre, sin vision; el adaptador puede estar sobreajustado a ese conjunto y generalizar mal fuera de el.
- No hay benchmarks de calidad de video (VBench u otros), por lo que no se puede afirmar que el adaptador mejore la generacion de video mas alla de la reduccion de MSE reportada.
- No se especifican idiomas soportados ni capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al derivar de un modelo base Wan 2.1 conviene revisar tambien la licencia del backbone original.
- Riesgo de alucinacion no aplica en el sentido habitual (no es un modelo de lenguaje), pero la calidad visual de los videos generados no esta evaluada.
- El endpoint MCP remoto (mcp.dubwarz.live) es un servicio de terceros; su disponibilidad y politicas de datos no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-wan21-massbench-nc5-ue-pro
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro
- Demo (Live Video Studio): https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Canal MCP: https://mcp.dubwarz.live/MCP

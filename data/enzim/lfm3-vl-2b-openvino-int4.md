# enzim/LFM3-VL-2B-OpenVINO-INT4

## Resumen

LFM3-VL-2B es un modelo vision-lenguaje de 2 mil millones de parametros desarrollado por Liquid AI, disenado para tareas de imagen-a-texto en entornos con recursos limitados. Esta ficha concreta, publicada por el usuario enzim, no es el modelo original sino una conversion a OpenVINO con cuantizacion INT4 canal a canal, pensada para ejecutar el modelo en CPUs, GPUs y NPUs de Intel mediante la libreria OpenVINO GenAI. La relevancia de esta version radica en que permite desplegar un VLM de 2B en hardware de consumo Intel y en aceleradores NPU, algo que las conversiones con cuantizacion por grupos no permiten porque las NPU de Intel no compilan grafos INT4 group-wise.

El modelo base emplea la arquitectura LFM3 de Liquid AI, orientada a eficiencia en inferencia, y soporta entrada multimodal imagen-texto con salida de texto conversacional. El repositorio ocupa 1,5 GB, lo que refleja la reduccion de precision de los pesos del modelo de lenguaje a INT4 simetrico canal a canal, manteniendo el resto de componentes en el formato convertido por optimum-intel y NNCF.

Esta ficha debe leerse como una ficha de la conversion, no del modelo original: todos los creditos de arquitectura y entrenamiento corresponden a Liquid AI, y la licencia LFM Open License v1.0 se mantiene sin cambios respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (vision-lenguaje, transformer; detalles internos del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico canal a canal para el modelo de lenguaje (group-size -1, ratio 1.0) |
| Idiomas soportados | en |
| Licencia | LFM Open License v1.0 (uso comercial limitado a entidades legales por debajo del umbral de ingresos de la licencia) |
| Formato de pesos | OpenVINO Intermediate Representation (IR) |
| Tamano del repositorio | 1,5 GB |
| Libreria | openvino |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/LFM3-VL-2B (revision 2c4698d) |
| Herramientas de conversion | optimum-intel, NNCF, OpenVINO GenAI 2026.5 o superior |
| Hardware objetivo | CPU, GPU y NPU de Intel |

## Arquitectura y entrenamiento

La arquitectura del modelo base es LFM3 de Liquid AI, un modelo vision-lenguaje que combina un codificador de imagen con un modelo de lenguaje para tareas de imagen-a-texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si LFM3 incorpora innovaciones como atencion lineal, decodificacion especulativa o modos de razonamiento extendido; estos datos corresponden a la model card del modelo original, que no se ha incluido en la informacion disponible.

La conversion realizada por enzim aplica cuantizacion INT4 simetrica canal a canal exclusivamente a los pesos del modelo de lenguaje, mediante el comando `optimum-cli export openvino` con `--weight-format int4 --sym --group-size -1 --ratio 1.0`. La eleccion de cuantizacion canal a canal en lugar de por grupos responde a una restriccion de hardware: las NPU de Intel no compilan grafos INT4 group-wise. El resultado son ficheros OpenVINO IR que funcionan indistintamente en CPU, GPU y NPU, lo que simplifica el despliegue en un unico artefacto. El proceso se apoya en NNCF para la cuantizacion y en optimum-intel para la exportacion.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Conversacion multi-turno con entrada de imagen y texto combinados.
- Inferencia en hardware Intel sin GPU dedicada: CPU, GPU integrada y NPU.
- Ejecucion mediante OpenVINO GenAI con la clase `VLMPipeline`, seleccionando el dispositivo en tiempo de ejecucion ("CPU", "GPU" o "NPU").
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede generar descripciones textuales de imagenes directamente en un portatil con CPU Intel, sin conexion a servicios en la nube, gracias a la conversion OpenVINO INT4 y al peso reducido de 1,5 GB.
- Asistencia visual en aplicaciones de escritorio: integracion mediante OpenVINO GenAI en herramientas nativas de Windows o Linux que necesiten responder preguntas sobre capturas de pantalla o fotografias, aprovechando la NPU para minimizar el consumo energetico.
- Procesamiento por lotes de imagenes en servidores con CPU: al ejecutarse en CPU Intel, permite clasificar y anotar grandes volumenes de imagenes en infraestructura sin GPU, con un coste por inferencia bajo.
- Prototipado rapido de productos multimodales: el formato OpenVINO IR y la API de `VLMPipeline` permiten validar flujos imagen-a-texto en pocas lineas de codigo antes de invertir en hardware dedicado.
- Despliegue en dispositivos de borde con NPU: al usar cuantizacion canal a canal, el modelo compila en NPU de Intel, lo que habilita casos de vision artificial en equipos embebidos o mini-PC con bajo consumo.
- Verificacion de integridad en pipelines de produccion: el servicio enzimOS comprueba cada fichero contra un digest SHA-256 fijado antes de su uso, un patron replicable para pipelines que requieran artefactos de modelo verificables.
- Educacion e investigacion: servir como ejemplo practico de conversion de un VLM a OpenVINO INT4 y de las diferencias entre cuantizacion por grupos y canal a canal para hardware NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,5 GB en disco, por lo que la huella en memoria es del orden de esa cifra mas las activaciones y el codificador de vision.
- GPU recomendadas: GPUs Intel (integradas o dedicadas) mediante OpenVINO; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en el ecosistema Intel; no hay datos sobre GPUs NVIDIA o AMD para esta conversion OpenVINO.
- Opciones de despliegue: OpenVINO GenAI 2026.5 o superior con `VLMPipeline` sobre dispositivos "CPU", "GPU" o "NPU"; la conversion se genero con optimum-intel y NNCF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-OpenVINO-INT4 (esta ficha) | 2B | no disponible | OpenVINO IR INT4 | LFM Open License v1.0 | Conversion para CPU/GPU/NPU Intel |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | safetensors (presumiblemente) | LFM Open License v1.0 | Modelo original de Liquid AI |
| Otras conversiones OpenVINO de VLMs de 2B | no disponible | no disponible | OpenVINO IR | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una conversion del modelo original, hereda los sesgos de LFM3-VL-2B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones especificas en la informacion disponible.
- Limitacion de idioma: el repositorio declara unicamente ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restriccion de licencia: la LFM Open License v1.0 limita el uso comercial a entidades legales por debajo de un umbral de ingresos; es obligatorio leer la licencia antes de cualquier uso en produccion.
- La cuantizacion INT4 canal a canal puede degradar la calidad respecto a los pesos originales en mayor medida que una cuantizacion por grupos; no se aportan metricas de degradacion.
- Esta ficha documenta una conversion de terceros, no el modelo oficial de Liquid AI; la responsabilidad sobre la calidad del artefacto recae en el autor de la conversion.
- No se especifican requisitos de version de OpenVINO distintos de GenAI 2026.5 o superior; versiones anteriores pueden no cargar el modelo.
- El repositorio no registra descargas ni likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/enzim/LFM3-VL-2B-OpenVINO-INT4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Revision del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Liquid AI: https://www.liquid.ai/
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- optimum-intel: https://github.com/huggingface/optimum-intel
- Servicio enzimOS: https://enzim.dev

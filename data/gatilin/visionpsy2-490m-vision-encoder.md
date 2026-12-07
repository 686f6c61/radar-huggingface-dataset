# gatilin/visionpsy2-490m-vision-encoder

## Resumen

VisionPsy2-490M vision encoder es un componente extraido del modelo multimodal qvac/VisionPsy2-490M, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un export independiente de la torre visual: 153 tensores que cubren el patch embedder, los bloques transformer visuales y el merger multimodal. El modelo de lenguaje y el pipeline de inferencia completo no estan incluidos, por lo que este repositorio no puede responder preguntas ni ejecutar tareas de extremo a extremo.

El componente esta pensado para desarrolladores que necesitan reutilizar el encoder visual de VisionPsy2 en sus propios pipelines, ya sea para extraccion de caracteristicas de imagen, para integrarlo con un LLM distinto o para analisis e investigacion de pesos. Se carga mediante la clase oficial Qwen3_5VisionModel de Transformers a traves de un helper incluido en el repositorio, lo que garantiza compatibilidad con la implementacion de referencia.

Con 100.592.896 parametros reales en safetensors y un tamano de repositorio de 0,2 GB, es un componente ligero que cabe con holgura en cualquier GPU consumer. La licencia Apache 2.0 y la preservacion exacta de nombres y valores de tensores del modelo fuente lo convierten en una opcion practica para experimentacion, aunque su utilidad queda acotada al ambito de la vision: no es un modelo generativo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual (clase Qwen3_5VisionModel) con patch embedder y merger multimodal |
| Parametros totales | 100.592.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Transformers) |
| Idiomas soportados | no disponible (componente sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente reproduce la torre visual del modelo VisionPsy2-490M: un patch embedder que tokeniza la imagen, una serie de bloques transformer visuales y un merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. Los 153 tensores se extrajeron de la revision `5a6e1d464f8cda4cbef532d097f936200f7da27c` del modelo fuente, conservando nombres y valores exactos en su dtype original. El loader reconstruye los buffers RoPE no persistentes, que no forman parte del checkpoint.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo etapas de RLHF o DPO en el modelo fuente. La model card del componente tampoco detalla innovaciones de atencion o decodificacion. Lo unico documentado es la comparacion de pesos con la variante de 850M: 153 tensores con nombres y formas coincidentes, de los cuales 24 son identicos y 129 difieren, con una diferencia absoluta media ponderada de aproximadamente 0,00025317 y una similitud coseno global de aproximadamente 0,99997268. Se trata de estadisticas descriptivas de pesos, no de rendimiento en tareas.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, mediante el pipeline image-feature-extraction.
- Tokenizacion de imagenes con el patch embedder y proyeccion al espacio multimodal a traves del merger.
- Integracion con la clase oficial Qwen3_5VisionModel de Transformers para construir el encoder.
- Compatibilidad con el image processor y la configuracion visual del modelo fuente (source_config.json y preprocessor_config.json).
- No incluye generacion de texto, razonamiento, codigo ni matematicas: el modelo de lenguaje no forma parte del export.
- No soporta tool calling ni function calling por si mismo.
- No soporta agentes ni razonamiento multi-paso de forma autonoma.
- No tiene capacidades multilingues propias.
- No incluye vision de video ni procesamiento de audio en el componente exportado.

## Casos de uso

- Extraccion de embeddings visuales para busqueda semantica de imagenes: el encoder genera representaciones vectoriales que pueden indexarse en una base vectorial para recuperacion por similitud, reutilizando el procesamiento de imagen del modelo fuente.
- Integracion con un LLM propio: el merger proyecta las representaciones visuales al espacio del modelo de lenguaje, lo que permite conectar este encoder a un LLM distinto del original para construir un pipeline multimodal a medida.
- Investigacion de pesos y analisis comparativo: los ficheros comparison_with_850m.json y comparison_with_850m_statistics.json permiten estudiar diferencias entre variantes del mismo modelo sin necesidad de descargar los checkpoints completos.
- Clasificacion de imagenes por transferencia: las caracteristicas extraidas pueden alimentar un cabezal de clasificacion ligero para tareas como deteccion de contenido o etiquetado automatico.
- Prototipado rapido en entornos con recursos limitados: con 0,2 GB de repositorio y aproximadamente 100M de parametros, el componente se carga en CPU o en GPUs consumer para pruebas de concepto.
- Auditoria de componentes extraidos: el repositorio incluye extraction.json, tensor_mapping.json y validation.json, utiles para verificar la procedencia y la integridad de los tensores en flujos de compliance o reproducibilidad.
- Educacion y experimentacion: sirve como ejemplo practico de como aislar la torre visual de un modelo multimodal y cargarla con la clase oficial de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es un smoke test en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 x 64, con salidas finitas. Este test no cubre el presupuesto de pixeles por defecto del image processor, video, modelo de lenguaje ni calidad de tarea de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (100,6M de parametros x 4 bytes), alrededor de 0,2 GB en FP16/BF16 y menos de 0,1 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 pueden ejecutar el encoder sin problemas.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para pruebas.
- Opciones de despliegue: Transformers con la clase Qwen3_5VisionModel y el helper component.load_visual; tambien puede servirse con TGI o vLLM si se integra en un pipeline multimodal completo, aunque el componente aislado no incluye el LLM.
- Latencia y throughput estimados: no disponibles. El smoke test documentado se ejecuto en CPU con FP32 sobre una imagen de 64 x 64, sin mediciones de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/visionpsy2-490m-vision-encoder | 100.592.896 | no aplica | Apache 2.0 | Hugging Face | Componente visual extraido, sin LLM |
| qvac/VisionPsy2-490M (modelo fuente) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo multimodal completo del que se extrajo el componente |
| Variante VisionPsy2-850M | no disponible (componente visual de 153 tensores) | no aplica | Apache 2.0 | Hugging Face (referenciada en la model card) | Torre visual comparable; 24 tensores identicos y 129 diferentes respecto al componente de 490M |

No se dispone de datos de rendimiento en tareas para ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El componente no es un modelo autonomo: no responde preguntas, no realiza recuperacion multimodal ni reproduce el comportamiento completo del modelo fuente.
- No incluye el modelo de lenguaje ni el pipeline de inferencia multimodal completo; cualquier uso generativo requiere integrarlo con un LLM externo.
- El smoke test de validacion se limito a una imagen de 64 x 64 en CPU FP32; no cubre el presupuesto de pixeles por defecto, video ni calidad de tarea final.
- La comparacion con la variante de 850M son estadisticas descriptivas de pesos, no medidas de rendimiento ni de patrones de atencion.
- Los ficheros originales completos del modelo fuente no se descargaron ni hashearon de forma independiente; la procedencia se basa en la lectura de rangos seleccionados y en los metadatos de extraction.json y tensor_mapping.json.
- Es un export independiente, no una release oficial de los autores originales de VisionPsy2.
- No se documentan sesgos conocidos ni riesgo de alucinacion porque el componente no genera texto; cualquier sesgo heredado del modelo fuente no esta caracterizado en esta model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card y el LICENSE del modelo fuente para los terminos completos.
- No hay informacion sobre idiomas soportados, cuantizaciones probadas ni latencia en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/visionpsy2-490m-vision-encoder
- Modelo fuente: https://huggingface.co/qvac/VisionPsy2-490M
- Revision fuente citada: `5a6e1d464f8cda4cbef532d097f936200f7da27c`
- Ficheros de comparacion y validacion incluidos en el repo: comparison_with_850m.json, comparison_with_850m_statistics.json, extraction.json, tensor_mapping.json, validation.json, source_config.json, preprocessor_config.json

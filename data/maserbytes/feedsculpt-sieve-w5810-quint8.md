# Maserbytes/FeedSculpt-Sieve-w5810-QUInt8

## Resumen

FeedSculpt-Sieve-w5810-QUInt8 es un artefacto ONNX de clasificacion de imagenes derivado del detector de imagenes generadas por IA Sieve v0.14.0 (obra de Sriram Kiron, Phineas1500). No es un modelo entrenado desde cero: se trata de una cuantizacion dinamica a 8 bits sin signo (QUInt8) del fichero `w5810_best_fp16.onnx` de Sieve, publicada por Maserbytes como el mismo binario que se distribuye dentro de la aplicacion de escritorio FeedSculpt v1.3.1. Su funcion es servir como una senal mas, entre varias, para marcar imagenes probablemente generadas por IA en el contexto del pipeline FeedSculpt.

El interes practico del modelo es su tamano reducido (23,8 MB) y su formato ONNX, que permite ejecutarlo en CPU o en GPUs de gama baja sin depender de frameworks de deep learning pesados, lo que encaja con un despliegue de escritorio o embebido. La licencia es MIT y el repositorio ocupa 0,0 GB, lo que confirma que solo contiene el artefacto cuantizado y los ficheros de atribucion.

La relevancia es limitada y muy especifica: no se trata de un modelo generalista ni de un detector de referencia con benchmarks propios, sino de un componente concreto de un producto. La propia model card advierte que el modelo no constituye prueba de que una imagen sea o no generada por IA y que los numeros de benchmark del modelo FP16 original no validan la precision de esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de imagenes exportado a ONNX; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | QUInt8 dinamica (unsigned 8-bit, cuantizacion dinamica ONNX) |
| Idiomas soportados | no disponible (no aplica a texto; la tarea es clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | ONNX (`sieve_w5810_uint8_dyn.onnx`, 23.820.955 bytes, SHA-256 `e43ea7da0e1d08620062d00152094ab0c670fbdc971918ef7c3307c427a55cd3`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Sieve w5810. Se sabe que el artefacto original es `w5810_best_fp16.onnx`, un modelo de clasificacion de imagenes exportado a ONNX en precision FP16, y que este repositorio contiene la version cuantizada dinamicamente a QUInt8 del mismo. La cuantizacion dinamica de ONNX Runtime aplica normalmente pesos de 8 bits y calcula los parametros de activacion en tiempo de ejecucion, lo que reduce el tamano y acelera la inferencia en CPU a costa de una posible perdida de precision.

El modelo no ha sido reentrenado para esta publicacion. Segun la atribucion de la model card, la inicializacion upstream procede de Community Forensics (Jeongsoo Park y Andrew Owens, 2025), y el detector Sieve es obra de Sriram Kiron (2026). No se especifican en la informacion proporcionada el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO, algo por otra parte poco habitual en tareas de clasificacion de imagenes.

## Capacidades

- Clasificacion de imagenes orientada a la deteccion de contenido generado por IA (etiqueta `ai-generated-image-detection`).
- Salida de una puntuacion o senal de probabilidad que debe interpretarse con el preprocesado y el scoring del release de FeedSculpt v1.3.1.
- Ejecucion mediante ONNX Runtime, con soporte para inferencia en CPU y en GPU segun el proveedor de ejecucion configurado.
- Modelo ligero (23,8 MB) apto para integrarse en aplicaciones de escritorio o pipelines locales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de modalidad de audio o video.
- No se documenta un modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: usar la puntuacion del modelo como una senal adicional para marcar imagenes sospechosas de ser generadas por IA antes de una revision humana, dado su bajo coste de ejecucion en CPU.
- Filtrado en aplicaciones de escritorio: integrar el artefacto ONNX en herramientas locales como FeedSculpt para etiquetar imagenes de un feed sin enviar datos a la nube, gracias a su tamano de 23,8 MB.
- Analisis forense preliminar de medios: emplear el modelo como primer filtro en un flujo de verificacion periodistica, combinado con otras senales y con revision manual, ya que la propia model card advierte que no es prueba definitiva.
- Investigacion sobre deteccion de contenido sintetico: servir como linea base cuantizada para comparar el impacto de la cuantizacion QUInt8 frente al modelo FP16 original en terminos de precision y latencia.
- Automatizacion de catalogos de imagenes: clasificar lotes de imagenes en un pipeline de datos para separar candidatas generadas por IA de fotografias, con el fin de revisar la procedencia antes de publicar.
- Despliegue en entornos con recursos limitados: ejecutar la inferencia en equipos sin GPU dedicada o en dispositivos edge, aprovechando la cuantizacion dinamica y el formato ONNX.
- Prototipado rapido de clasificadores de imagenes: reutilizar el artefacto en pruebas de concepto con ONNX Runtime sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los numeros de benchmark del modelo FP16 upstream no establecen la precision de este artefacto cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del fichero (23,8 MB) el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque el consumo real depende del preprocesado de imagen y del proveedor de ejecucion de ONNX Runtime.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (por ejemplo, proveedores CUDA o DirectML); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, dado el reducido tamano del artefacto; tambien puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en la aplicacion FeedSculpt v1.3.1 para escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a esta tarea.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FeedSculpt-Sieve-w5810-QUInt8 | no disponible | no aplica | ONNX QUInt8 | MIT | Hugging Face |
| Sieve v0.14.0 w5810 (FP16) | no disponible | no aplica | ONNX FP16 | MIT (segun atribucion) | Release de GitHub de Sieve |
| Community Forensics (inicializacion upstream) | no disponible | no aplica | no disponible | MIT (segun atribucion) | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es solo una senal de alerta: no constituye prueba de que una imagen sea generada por IA ni de que sea humana.
- Puede clasificar mal imagenes; la model card reconoce explicitamente este riesgo de error.
- Los benchmarks del modelo FP16 original no garantizan la precision de esta version cuantizada a QUInt8.
- Para reproducir el comportamiento de FeedSculpt es necesario usar el preprocesado y el scoring del release v1.3.1, no solo el artefacto ONNX.
- No se documentan sesgos especificos, pero al ser un detector de imagenes generadas por IA puede heredar sesgos del dataset de entrenamiento upstream, que no se detalla.
- La licencia MIT permite uso comercial, pero se deben conservar los avisos de atribucion (`SIEVE-NOTICE.txt`, `Sieve-MIT.txt`, `Community-Forensics-MIT.txt`) y respetar los derechos de Sriram Kiron y de Jeongsoo Park y Andrew Owens.
- No hay informacion sobre idiomas ni sobre el dominio de imagenes cubierto, lo que limita la evaluacion de su robustez en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maserbytes/FeedSculpt-Sieve-w5810-QUInt8
- Release de Sieve v0.14.0: https://github.com/Phineas1500/sieve-ai-image-detector/releases/tag/v0.14.0
- FeedSculpt v1.3.1 para escritorio: https://github.com/Maserbytes/x-algorithm/releases/tag/v1.3.1
- Community Forensics (inicializacion upstream): https://github.com/JeongsooP/Community-Forensics

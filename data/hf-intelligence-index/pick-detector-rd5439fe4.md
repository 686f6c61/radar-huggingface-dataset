# hf-intelligence-index/pick-detector-rd5439fe4

## Resumen

D-FINE nano layout detector for scanned German annual reports es un modelo de deteccion de objetos especializado en analisis de maquetacion documental, publicado por hf-intelligence-index. Se trata de un fine-tuning de avbiswas/dfine-nano-doclaynet sobre 40 paginas escaneadas de informes anuales alemanes (1240 x 1754 px, A4 a 150 dpi, con ligera inclinacion y ruido), anotadas manualmente con 125 cajas de tres clases: tablas (28), figuras (28) y notas al pie (69). Mantiene el espacio de etiquetas completo de DocLayNet, aunque en este dominio solo son relevantes Table, Picture y Footnote.

La arquitectura subyacente es D-FINE en su variante nano, un detector end-to-end de la familia DETR publicado con licencia Apache 2.0. El modelo pesa aproximadamente 3,75 millones de parametros y se distribuye en formato safetensors para su uso con la libreria transformers. Su mayor atractivo practico es la eficiencia: realiza la inferencia redimensionando la pagina a 1024 x 1024, dividiendo por 255 sin normalizacion media/desviacion (RTDetrImageProcessor), y procesa cada pagina en unos 0,35 segundos con solo 2 nucleos de CPU.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de adaptacion de dominios documentales muy concretos con muy pocos datos etiquetados, sin necesidad de GPU y con un coste de despliegue minimo, lo que lo hace util para pipelines de extraccion de informacion de informes financieros escaneados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE nano (detector end-to-end de la familia DETR), variante del modelo base avbiswas/dfine-nano-doclaynet |
| Parametros totales | 3.754.557 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos D-FINE en configuracion nano, heredado del checkpoint avbiswas/dfine-nano-doclaynet, que a su vez se apoya en la libreria transformers para su ejecucion. Los detalles internos de la arquitectura (backbone, mecanismo de asignacion de etiquetas, perdida) no se describen en la model card; unicamente se indica la familia DETR y el tamano de pesos.

El entrenamiento consistio en un fine-tuning sobre 40 paginas escaneadas de informes anuales alemanes, con resolucion 1240 x 1754 px (A4 a 150 dpi), ligeramente inclinadas y con ruido. Se anotaron a mano 125 cajas: 28 tablas, 28 figuras y 69 notas al pie. Se conservo el espacio de etiquetas original de DocLayNet (entre ellas las etiquetas numericas Table=8, Picture=6 y Footnote=1 usadas en el ejemplo de codigo), pero en la practica solo importan esas tres clases. No se menciona el numero de tokens, el uso de tecnicas de alineacion (RLHF, DPO) ni datos adicionales de preentrenado, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Deteccion de objetos en imagenes de paginas escaneadas, centrada en tres clases: tablas, figuras y notas al pie.
- Prediccion de cajas delimitadoras con etiquetas numericas coherentes con DocLayNet (Table=8, Picture=6, Footnote=1).
- Procesamiento de paginas de resolucion 1240 x 1754 px, redimensionadas internamente a 1024 x 1024.
- Inferencia en CPU eficiente: ~0,35 segundos por pagina con 2 nucleos.
- Integracion directa con AutoModelForObjectDetection y AutoImageProcessor de transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de deteccion.

## Casos de uso

- Extraccion de estructura de informes anuales escaneados: el modelo localiza tablas, figuras y notas al pie en cada pagina para alimentar pipelines de OCR y extraccion posterior; su especializacion en este dominio concreto y su coste de inferencia en CPU lo hacen adecuado para procesar lotes sin GPU.
- Digitalizacion masiva de archivos financieros: con ~0,35 s por pagina en 2 nucleos, se pueden procesar miles de paginas al dia en un servidor modesto antes de pasar las regiones detectadas a un OCR o a un extractor de tablas.
- Enrutamiento de paginas en aplicaciones de busqueda documental: las cajas detectadas permiten etiquetar cada pagina con presencia y posicion de tablas o figuras para indexar y priorizar resultados.
- Generacion de recortes para revision humana: las cajas de tablas y figuras se usan para recortar regiones y presentarlas en un visor de revision, reduciendo el tiempo de inspeccion manual de informes.
- Preprocesado para extraccion de tablas: la deteccion de la clase Table (etiqueta 8) delimita la region que se envia a un modelo de table structure recognition o a un OCR de rejilla.
- Analisis de notas al pie en informes: identificar las notas al pie permite asociar aclaraciones y desgloses a las tablas o figuras de la misma pagina en postprocesado.
- Integracion en pipelines de transformers: el ejemplo de la model card muestra la carga con AutoModelForObjectDetection y el postprocesado con post_process_object_detection, lo que facilita su inclusion en servicios existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos operativos de inferencia: ~0,35 s por pagina usando 2 nucleos de CPU, con redimensionado a 1024 x 1024 y division por 255 sin normalizacion media/desviacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3,75 millones de parametros y entrada de 1024 x 1024, la huella es muy reducida y no requiere GPU.
- GPU recomendadas: no disponibles; no se indica ninguna GPU en la informacion.
- Ejecucion en CPU: verificada en la model card, ~0,35 s por pagina con 2 nucleos.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers (AutoModelForObjectDetection + AutoImageProcessor) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: ~0,35 s por pagina en 2 nucleos de CPU (aproximadamente 2,8 paginas por segundo en ese hardware, calculo derivado del dato publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-intelligence-index/pick-detector-rd5439fe4 | 3.754.557 | no aplica | Informes anuales alemanes escaneados (3 clases relevantes) | Apache 2.0 | Hugging Face |
| avbiswas/dfine-nano-doclaynet (modelo base) | no disponible | no aplica | Maquetacion documental general (DocLayNet v1.2) | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el entrenamiento con solo 40 paginas de un unico tipo de documento (informes anuales alemanes) implica un dominio muy restringido y probable sobreajuste a ese formato.
- Riesgo de alucinacion: no aplica como generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en las detecciones al no haber metricas publicadas (mAP, precision, recall no disponibles).
- Limitaciones de contexto o idioma: el modelo es de vision y no procesa texto; los campos de idioma no estan disponibles aunque el dominio de entrenamiento es aleman. El numero de ejemplos etiquetados (125 cajas) es muy bajo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: solo se validan las clases Table, Picture (figura) y Footnote; el resto de etiquetas de DocLayNet no estan adaptadas a este dominio. No hay datos publicados sobre generalizacion a otras resoluciones, inclinaciones o ruido distintos de los de entrenamiento, ni sobre rendimiento en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/pick-detector-rd5439fe4
- Modelo base: https://huggingface.co/avbiswas/dfine-nano-doclaynet
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

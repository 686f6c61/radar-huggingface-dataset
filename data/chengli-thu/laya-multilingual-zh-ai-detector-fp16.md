# chengli-thu/laya-multilingual-zh-ai-detector-fp16

## Resumen

Laya multilingual zh-ai-detector-fp16 es un paquete de pesos en precisión FP16 derivado del modelo original chengli-thu/laya-multilingual-zh-ai-detector, un clasificador de texto binario especializado en detectar texto generado por IA en chino (zh) e inglés (en). Lo desarrolla Cheng Li (chengli-thu) en el marco del proyecto ZhiHuman, una extensión de navegador orientada a la detección de texto sintético. Este repositorio concreto no contiene un modelo autónomo entrenado desde cero, sino los artefactos de inferencia para el runtime de navegador de ZhiHuman: la tabla de embeddings en FP16, los pesos ONNX externos y los ficheros de tokenizador, generados a partir del modelo original en FP32.

La relevancia de este paquete es operativa: permite ejecutar la detección de texto generado por IA directamente en el navegador mediante ONNX, sin depender de una GPU o de un servidor. El modelo base es un encoder de tipo transformer (la model card referencia un grafo `encoder_graph.onnx`), con una tabla de embeddings cuantizada a FP16 y un pequeño conjunto de tensores de normalización que se mantienen en FP32 para respetar la topología del grafo ONNX. El repositorio ocupa 0,7 GB.

Al tratarse de un artefacto derivado y no de un modelo publicado con fines generales, la información disponible sobre arquitectura detallada, número de parámetros, datos de entrenamiento y benchmarks es limitada. La ficha refleja fielmente lo que la model card y los metadatos permiten afirmar, marcando como "no disponible" todo aquello que no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (grafo ONNX `models_ms/encoder_graph.onnx`); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 para tabla de embeddings y pesos externos; FP32 para un subconjunto de tensores de normalizacion |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (pesos externos) + tabla de embeddings FP16; tokenizador incluido |
| Tarea | Clasificacion de texto (text-classification), deteccion binaria de texto generado por IA |
| Modelo base | chengli-thu/laya-multilingual-zh-ai-detector (revision 9abec03ecf90d52df205b03a350b9126596a1241) |
| Revision ZhiHuman de referencia | 6ea27aebbd91c20c71750d68c781f370db360fab |
| Tamano del repositorio | 0,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El paquete se genera a partir del modelo original en FP32 mediante un proceso de conversión a FP16 de la tabla de embeddings y de los pesos externos, manteniendo en FP32 un conjunto reducido de tensores de normalización para que la salida coincida con el grafo ONNX congelado. El tokenizador y los identificadores de token no se modifican respecto al modelo base. La inferencia se realiza sobre el grafo `models_ms/encoder_graph.onnx` de la revisión de ZhiHuman indicada, y el manifiesto de la extensión (`model_manifest.json`) describe qué dos ficheros binarios FP16 y qué dos ficheros de tokenizador debe descargar el cliente.

No se documentan en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de ajuste fino supervisado, RLHF o DPO. El modelo base se describe en la cita del autor como un estudio empírico de detección de texto chino generado por IA con un enfoque de segmentos emparejados ("paired segment by segment"), pero los detalles metodológicos remiten al repositorio de GitHub y a un tech report aún en preparación. La innovación técnica destacable de este paquete concreto es la optimización para ejecución en navegador: reducción de huella mediante FP16, distribución de pesos externos y verificación de integridad mediante `SHA256SUMS`.

## Capacidades

- Clasificación de texto binaria: distingue texto generado por IA de texto humano.
- Cobertura multilingüe limitada a chino e inglés.
- Ejecución en navegador mediante ONNX Runtime (etiqueta `browser`), sin backend GPU dedicado.
- Integración con la extensión ZhiHuman a través de un manifiesto de descarga de ficheros.
- Verificación de integridad de pesos mediante hashes SHA256.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un clasificador.

## Casos de uso

- Detección de texto sintético en el navegador: la extensión ZhiHuman descarga los ficheros FP16 y ejecuta el grafo ONNX localmente para marcar contenido generado por IA en páginas web, sin enviar el texto a un servidor.
- Moderación de contenido en foros y comunidades en chino e inglés: el clasificador puede puntuar publicaciones y priorizar la revisión humana de aquellas con alta probabilidad de ser generadas por IA.
- Verificación de originalidad en entornos educativos: integrado en plataformas de entrega de trabajos, permite una primera pasada automática sobre textos en chino o inglés antes de la revisión del docente.
- Filtrado de datasets para entrenamiento: descartar muestras sintéticas de un corpus recopilado en la web antes de usarlo para ajuste fino de otros modelos.
- Auditoría de contenido editorial: revisar borradores o artículos recibidos de terceros para detectar secciones generadas automáticamente y aplicar políticas editoriales.
- Investigación sobre detección de IA: el paquete permite reproducir la inferencia del modelo base en un runtime ligero, útil para comparar detecciones y estudiar falsos positivos en corpus zh/en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un paquete para navegador, el requisito principal es un navegador con soporte de ONNX Runtime Web (WebAssembly y, opcionalmente, WebGPU).
- VRAM estimada: no disponible; el modelo se ejecuta en el contexto del navegador y el consumo depende del runtime y del tamaño del grafo, no documentado.
- GPU dedicadas: no aplica como requisito; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta compatibilidad específica; la orientación es ejecución en cliente, no en servidor.
- Opciones de despliegue: ONNX Runtime (runtime de navegador de ZhiHuman); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de modelos de detección de IA zh/en en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio modelo base chengli-thu/laya-multilingual-zh-ai-detector es la alternativa directa en FP32, mientras que este paquete es su variante optimizada para navegador.

| Modelo | Idiomas | Formato | Licencia | Orientación |
|---|---|---|---|---|
| laya-multilingual-zh-ai-detector-fp16 | zh, en | ONNX + FP16 | no disponible | Navegador |
| laya-multilingual-zh-ai-detector (base) | zh, en | PyTorch (FP32) | no disponible | Servidor / investigación |
| Otros detectores de IA zh/en | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto derivado: no debe tratarse como un modelo entrenado de forma independiente, sino como una conversión FP16 del modelo base.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producto.
- Solo cubre chino e inglés; el rendimiento en otros idiomas no está documentado.
- La detección de texto generado por IA es propensa a falsos positivos y falsos negativos; no se documentan métricas de precisión, recall ni calibración.
- El modelo base está vinculado a una revisión concreta de ZhiHuman; cambios en el grafo ONNX o en el tokenizador pueden romper la compatibilidad.
- No se documentan sesgos conocidos, pero al ser un clasificador binario sobre texto, puede heredar sesgos del corpus de entrenamiento no descrito.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- La ausencia de benchmarks y de documentación de entrenamiento limita su uso en producción sin una evaluación propia previa.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validación externa hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector-fp16
- Modelo base: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector
- Repositorio ZhiHuman (GitHub): https://github.com/LC1332/zhihuman-ai-detect

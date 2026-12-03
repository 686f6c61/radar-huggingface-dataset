# bukuroo/ZipDepth-ONNX

## Resumen

ZipDepth-ONNX es un espejo del export ONNX en FP32 del modelo ZipDepth, un estimador de profundidad monocular desarrollado por Fabio Tosi, Luca Bartolomei, Matteo Poggi y Stefano Mattoccia (Universidad de Bolonia y Universidad de Florencia). Este repositorio concreto, publicado por el usuario bukuroo, replica el fichero de Jens Duttke renombrado como `zipdepth_default.onnx` para su uso con el runtime ezonnx, sin modificar ni el grafo ni los pesos.

El modelo resuelve la estimacion de profundidad a partir de una unica imagen RGB, produciendo un mapa de profundidad inversa relativa (valores mayores indican mayor cercania). Segun la model card, ZipDepth se entrena mediante destilacion a partir de etiquetas pseudo-profundidad generadas con Depth Anything V2 Large, cuyo profesor no se distribuye en este repositorio.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye model card tecnica propia (solo instrucciones de uso del export) y no publica parametros, contexto ni idiomas. Es un artefacto de despliegue, no un modelo con documentacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad monocular; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | solo FP32 en este repositorio (el export original de Jens Duttke puede incluir otras variantes; no confirmado) |
| Idiomas soportados | no disponible (no aplica a un modelo de profundidad) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fichero `zipdepth_default.onnx` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. La model card unicamente describe la interfaz del grafo ONNX: entrada `pixel_values` en float32 RGB con rango [0, 1], formato NCHW, con altura y anchura multiplos de 32 y normalizacion ImageNet mean/std integrada en el grafo. La salida es `predicted_depth` en float32 con forma [N, 1, H, W], que representa profundidad inversa relativa, no distancias metricas.

En cuanto al entrenamiento, la unica informacion disponible es que los autores originales de ZipDepth reportan destilacion a partir de etiquetas pseudo-profundidad generadas con Depth Anything V2 Large. No se especifican numero de tokens, composicion del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de vision de este tipo). Tampoco se documentan innovaciones tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Estimacion de profundidad monocular a partir de una imagen RGB.
- Salida de mapa de profundidad inversa relativa (mayor valor = mas cercano), no metrica.
- Normalizacion ImageNet integrada en el grafo, lo que simplifica el preprocesado.
- Entrada con dimensiones flexibles siempre que sean multiplos de 32.
- El wrapper de ezonnx fija por defecto el lado mas largo a 384 pixeles.
- No soporta tool calling, agentes, texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Reconstruccion 3D aproximada: usar el mapa de profundidad inversa como entrada para tecnicas de point cloud o mallas, asumiendo que la escala es relativa y requiere calibracion externa.
- Efecto bokeh sintetico en postproduccion: generar una mascara de desenfoque a partir de la profundidad relativa para separar primer plano y fondo en fotografias.
- Segmentacion por profundidad en pipelines de vision: filtrar regiones cercanas o lejanas antes de un detector de objetos, aprovechando que el grafo acepta resoluciones multiplos de 32.
- Navegacion asistida en robots de bajo coste: usar el mapa relativo como senal auxiliar de proximidad, sin pretender distancias metricas.
- Preprocesado para modelos 3D o de novela vista: alimentar etapas posteriores que solo necesitan orden relativo de profundidad.
- Despliegue en entornos ONNX Runtime o ezonnx: al ser un grafo opset 17 en FP32, se integra en pipelines existentes sin dependencias de PyTorch, util para inferencia en CPU o en GPUs modestas.
- Analisis de escenas en video: aplicar el modelo fotograma a fotograma para obtener mapas de profundidad consistentes en orden relativo, utiles para efectos o segmentacion temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser FP32 y de tamano no documentado, la huella depende del modelo subyacente (no confirmada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; al ejecutarse via ONNX Runtime, puede correr en CPU y en GPUs consumer si el modelo cabe en memoria, pero no hay datos.
- Opciones de despliegue: ONNX Runtime, ezonnx (wrapper oficial de este repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZipDepth-ONNX (este repo) | Profundidad monocular, ONNX FP32 | no disponible | no aplica | MIT | Hugging Face (0 descargas) |
| Depth Anything V2 Large | Profundidad monocular (profesor de destilacion) | no disponible en la informacion | no aplica | no disponible | no disponible |
| Jens-Duttke/ZipDepth-ONNX | Export ONNX original | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa, no distancia metrica; no debe usarse para mediciones absolutas sin calibracion.
- No se documentan sesgos conocidos, pero al derivar de pseudo-etiquetas de Depth Anything V2 Large, puede heredar sesgos de ese profesor.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si puede producir profundidades inconsistentes en escenas ambiguas o con objetos reflectantes.
- Limitacion de resolucion: altura y anchura deben ser multiplos de 32; el wrapper de ezonnx fija 384 pixeles en el lado largo por defecto.
- Licencia MIT para el export; el profesor Depth Anything V2 Large no se incluye y su licencia no se detalla.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- No hay model card tecnica propia; la informacion sobre arquitectura, parametros y entrenamiento es escasa.
- Uso comercial permitido por MIT, pero conviene verificar la licencia del modelo original ZipDepth y del profesor antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bukuroo/ZipDepth-ONNX
- Export ONNX original: https://huggingface.co/Jens-Duttke/ZipDepth-ONNX
- Repositorio original de ZipDepth: https://github.com/fabiotosi92/ZipDepth
- Paper de ZipDepth: https://arxiv.org/abs/2607.08771
- Runtime ezonnx: https://github.com/ikeboo/ezonnx

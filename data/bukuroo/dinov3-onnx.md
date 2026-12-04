# bukuroo/DINOv3-ONNX

## Resumen

DINOv3-ONNX es una republicación de los pesos de DINOv3 (Meta AI) en formato ONNX de precisión completa, distribuida bajo el identificador bukuroo/DINOv3-ONNX. No se trata de un modelo nuevo ni de un ajuste fino: los grafos ONNX y los pesos son idénticos a los publicados por onnx-community, y el autor únicamente reorganiza los ficheros con nomenclatura de ezonnx. DINOv3 es una familia de codificadores visuales auto-supervisados (ViT) orientados a extracción de características densas, segmentación, detección y tareas de visión por computador en general, no a generación de texto.

El repositorio incluye cuatro variantes del codificador: vits16, vits16plus, vitb16 y vitl16, todas con parches de 16x16 y preentrenadas sobre el conjunto LVD-1689M. El tamaño total del repositorio es de 1,8 GB, lo que corresponde a la suma de los cuatro grafos en FP32. La relevancia actual reside en que permite desplegar el codificador sin depender de PyTorch, usando ONNX Runtime o cualquier motor compatible con ONNX.

Al ser una mera conversión y republicación, la información técnica disponible es limitada: la model card no aporta detalles sobre arquitectura interna, número exacto de parámetros por variante, datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente lo que consta en la información proporcionada y marca como "no disponible" todo lo que no aparece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches de 16x16, auto-supervisado (familia DINOv3); detalles internos no disponibles |
| Parametros totales | no disponible (variantes s16, s16plus, b16 y l16; cifras exactas no publicadas en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada por imagenes) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos de precision completa en ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (https://ai.meta.com/resources/models-and-libraries/dinov3-license) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La familia DINOv3, de la que proceden estos pesos, se basa en codificadores Vision Transformer entrenados de forma auto-supervisada. Las variantes incluidas emplean parches de 16x16 y se preentrenan sobre el conjunto LVD-1689M, según consta en los identificadores de los modelos upstream (facebook/dinov3-*-pretrain-lvd1689m). El repositorio no documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de ajuste posteriores.

La contribución de este repositorio concreto es exclusivamente de empaquetado: se republican los grafos ONNX de onnx-community sin modificar pesos ni topología, renombrándolos con el esquema de ezonnx. Por tanto, no hay innovaciones técnicas propias ni cambios en el entrenamiento respecto a los modelos originales de Meta AI.

## Capacidades

- Extracción de características visuales densas a partir de imágenes, propia de los codificadores DINOv3.
- Generación de embeddings de imagen aptos para clasificación, recuperación y comparación de similitud.
- Base para tareas de segmentación y detección al congelar el codificador y entrenar cabezas específicas.
- Ejecución sin PyTorch mediante ONNX Runtime u otros motores compatibles con ONNX.
- No dispone de generación de texto, razonamiento lingüístico, tool calling ni capacidades de agente.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- No se documentan modos especiales (thinking, visión aumentada, etc.) más allá de la inferencia estándar del codificador.

## Casos de uso

- Indexación y búsqueda visual: usar los embeddings de imagen para construir un índice vectorial y recuperar imágenes similares por proximidad, aprovechando el codificador en ONNX sin dependencia de PyTorch.
- Segmentación semántica con cabeza ligera: congelar el codificador y entrenar un decodificador sobre las características densas para separar regiones en imágenes médicas o de satélite.
- Detección de objetos en pipelines de producción: integrar el codificador ONNX en un servicio de inferencia con ONNX Runtime para extraer características y alimentar un detector aguas abajo.
- Control de calidad industrial: comparar embeddings de piezas frente a una referencia para detectar defectos visuales en línea de fabricación.
- Clasificación de imágenes a gran escala: extraer características una sola vez y entrenar clasificadores lineales o poco profundos sobre ellas, reduciendo coste de cómputo.
- Despliegue en entornos sin GPU o con requisitos de portabilidad: al ser ONNX de precisión completa, puede ejecutarse en CPU con ONNX Runtime o en aceleradores compatibles, útil para edge computing.
- Prototipado de tareas de visión por computador: servir como extractor de características listo para usar en experimentos de investigación sin reentrenar el codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1,8 GB en FP32 para las cuatro variantes, por lo que cada variante individual requiere una fracción de esa cifra (orden de cientos de MB a algo más de 1 GB según el tamaño del codificador).
- GPU recomendadas: no disponible en la informacion; al ser un ViT de visión, cabe razonablemente en GPUs de consumo, pero no se aportan cifras concretas.
- Cabe en consumer GPU: no disponible de forma documentada; por el tamaño de los pesos, es plausible, pero no se confirma en la información.
- Opciones de despliegue: ONNX Runtime (principal), y cualquier motor compatible con ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador visual).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-ONNX (este repo) | no disponible | no aplica (vision) | no disponible | dinov3-license | ONNX en HF |
| facebook/dinov3-vits16-pretrain-lvd1689m | no disponible | no aplica | no disponible | dinov3-license | Pesos originales en HF |
| onnx-community/dinov3-*-ONNX | no disponible | no aplica | no disponible | dinov3-license | ONNX en HF |

No se dispone de datos de rendimiento ni de parámetros exactos para establecer una comparación cuantitativa con alternativas como CLIP o SigLIP; la información proporcionada no los incluye.

## Limitaciones y advertencias

- Es una republicación: no aporta mejoras ni cambios respecto a los pesos originales; cualquier limitación de DINOv3 se hereda íntegramente.
- Licencia dinov3-license: es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; no debe evaluarse con métricas de LLM.
- No se documentan sesgos, pero al ser un codificador visual entrenado con datos web, puede heredar sesgos de representación presentes en el dataset LVD-1689M.
- Riesgo de alucinación no aplica en el sentido lingüístico; sí puede producir representaciones erróneas en dominios visuales alejados de la distribución de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- La model card no incluye instrucciones de uso, ejemplos de código ni detalles de preprocesado; el integrador debe consultar la documentación de los modelos upstream.

## Enlaces

- Repositorio: https://huggingface.co/bukuroo/DINOv3-ONNX
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- ONNX upstream vits16: https://huggingface.co/onnx-community/dinov3-vits16-pretrain-lvd1689m-ONNX
- ONNX upstream vits16plus: https://huggingface.co/onnx-community/dinov3-vits16plus-pretrain-lvd1689m-ONNX
- ONNX upstream vitb16: https://huggingface.co/onnx-community/dinov3-vitb16-pretrain-lvd1689m-ONNX
- ONNX upstream vitl16: https://huggingface.co/onnx-community/dinov3-vitl16-pretrain-lvd1689m-ONNX
- Modelo original vits16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Modelo original vits16plus: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Modelo original vitb16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Modelo original vitl16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m

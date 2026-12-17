# ishruq/mohona-models

## Resumen

Mohona models es un paquete de tres modelos pequenos de vision y texto disenados para ejecutarse integramente en el navegador mediante ONNX Runtime Web sobre WebAssembly y CPU. Forman parte de Mohona, una aplicacion de barrio para reportar problemas civicos, clasificar residuos y solicitar ayuda. Los tres modelos se obtuvieron por destilacion de conocimiento a partir de profesores grandes: EfficientNet-B0 destilado de ConvNeXt-Large para las dos tareas de imagen, y BanglaBERT-small destilado de XLM-RoBERTa-Large y MuRIL-Large para la clasificacion de textos de emergencia en bengali.

La relevancia de este paquete es su enfoque en despliegue en el cliente: los modelos de imagen ocupan 15,3 MB en ONNX y procesan entradas de 224x224 RGB, mientras que el modelo de texto trabaja con secuencias de hasta 128 tokens y cuantizacion de 8 bits. El modelo de triage clasifica publicaciones en bengali en nueve tipos de emergencia, y los modelos de vision clasifican fotos de problemas urbanos y de residuos domesticos. Todo el procesamiento ocurre en el dispositivo del usuario, sin envio de datos a servidores.

La licencia es mixta: los pesos de los modelos de imagen son Apache-2.0, mientras que el modelo de texto hereda CC BY-NC-SA 4.0 de BanglaBERT-small, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (vision, dos modelos) y BanglaBERT-small (texto, transformer encoder) |
| Parametros totales | 4,0 M (cada modelo de vision); no disponible para el modelo de texto |
| Parametros activos | no aplica (no son MoE) |
| Longitud de contexto | 128 tokens (modelo de texto); no aplica a vision |
| Tipos de cuantizacion | 8 bits para el modelo de texto; no disponible para los modelos de vision |
| Idiomas soportados | bn, en (el modelo de texto solo es fiable en bengali en escritura bengali) |
| Licencia | Mixta: Apache-2.0 (vision), CC BY-NC-SA 4.0 (texto) |
| Formato de pesos | ONNX (con labels.json, metrics.json y vocab.txt en triage/) |

## Arquitectura y entrenamiento

Los dos modelos de vision emplean EfficientNet-B0 como arquitectura de destilacion, partiendo de pesos `timm/efficientnet_b0.ra_in1k` (Apache-2.0) y destilados desde `timm/convnext_large.fb_in22k_ft_in1k` (196,2 M de parametros). La entrada es una imagen RGB de 224x224 con valores en 0..1 y normalizacion integrada en el grafo ONNX. El modelo de texto usa BanglaBERT-small, destilado de XLM-RoBERTa-Large y MuRIL-Large, con tokenizacion WordPiece y secuencias de hasta 128 tokens.

Los datos de entrenamiento provienen de conjuntos abiertos de Kaggle y Hugging Face: Urban Issues Dataset, Urban Community Issues, Roadway Flooding Image Dataset y Flood Area Segmentation para `civic/`; Garbage Classification V2 y RealWaste para `waste/`; y Bangla Emergency Posts para `triage/`. La division de datos es 80/10/10 manteniendo duplicados cercanos en el mismo split. Cada modelo se entreno una sola vez con una semilla aleatoria. El modelo de texto aplica cuantizacion de 8 bits, y los modelos de imagen incorporan una temperatura de calibracion (0,7 en `civic/`) y un umbral de "no estoy seguro" para la confianza calibrada.

## Capacidades

- Clasificacion de imagenes de problemas urbanos en categorias como carretera rota, senal danada, arbol caido, inundacion, basura, grafiti, animal muerto, hormigon danado y electricidad danada.
- Clasificacion de residuos domesticos en diez materiales.
- Clasificacion de publicaciones en bengali en nueve tipos de emergencia.
- Ejecucion en navegador mediante ONNX Runtime Web (WebAssembly, CPU), sin dependencias de servidor.
- Confianza calibrada con temperatura y umbral configurable para descartar respuestas poco fiables.
- Tokenizador TypeScript sin dependencias que reproduce token a token el tokenizador de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Reporte ciudadano de problemas en la via publica: el usuario sube una foto desde el movil y el modelo de `civic/` sugiere el tipo de problema (bache, arbol caido, inundacion) para que la persona confirme antes de enviar el aviso. La inferencia en navegador evita subir imagenes a un servidor.
- Clasificacion de residuos en el hogar: el modelo de `waste/` identifica el material de una foto para indicar al usuario en que contenedor depositarlo, con un umbral de confianza que descarta respuestas dudosas.
- Triage de emergencias en bengali: el modelo de `triage/` clasifica publicaciones de texto en nueve tipos de emergencia para priorizar avisos en una aplicacion comunitaria, siempre con confirmacion humana.
- Aplicaciones civicas offline o de bajo ancho de banda: al ejecutarse en WebAssembly sobre CPU, los modelos funcionan en dispositivos sin GPU y sin conexion permanente, adecuado para entornos con conectividad limitada.
- Moderacion y enrutamiento de avisos: el modelo de texto puede preclasificar publicaciones entrantes para dirigirlas al equipo o voluntario adecuado, reduciendo el tiempo de respuesta.
- Educacion y concienciacion ambiental: el modelo de residuos puede integrarse en actividades escolares o talleres para ensenar a separar materiales a partir de fotos.
- Prototipado de aplicaciones web sin backend de ML: el formato ONNX y la API de ONNX Runtime Web permiten integrar los modelos en una pagina estatica sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados del modelo de vision `civic/` sobre el split de test (5.036 ejemplos), medidos sobre el archivo ONNX exportado en CPU:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Profesor ConvNeXt-Large (196,2 M) | 99,3% | 98,2% |
| EfficientNet-B0 en navegador (4,0 M, 15,3 MB ONNX) | 98,6% | 97,8% |

Rendimiento por umbral de confianza en `civic/`:

| Umbral | Porcentaje de entradas respondidas | Accuracy sobre esas |
|---|---|---|
| 0,5 | 99,7% | 98,8% |
| 0,6 | 99,3% | 98,9% |
| 0,7 | 98,7% | 99,1% |
| 0,8 | 97,7% | 99,3% |
| 0,9 | 96,8% | 99,5% |

Error de calibracion esperado: 0,079 antes de calibrar y 0,012 despues, con temperatura 0,7.

Metricas por clase en `civic/` (precision / recall / F1 / ejemplos):

| Clase | Precision | Recall | F1 | Ejemplos |
|---|---|---|---|---|
| broken_road_sign | 100,0% | 98,1% | 99,1% | 269 |
| damaged_concrete | 98,5% | 99,4% | 98,9% | 1169 |
| damaged_electric | 98,0% | 98,3% | 98,1% | 875 |
| dead_animal | 100,0% | 92,9% | 96,3% | 28 |
| fallen_tree | 99,8% | 98,1% | 99,0% | 1149 |
| flooding | 92,5% | 98,7% | 95,5% | 75 |
| garbage | 98,8% | 98,8% | 98,8% | 409 |
| graffiti | 97,6% | 94,9% | 96,2% | 214 |

No se han publicado resultados de benchmarks para `waste/` ni para `triage/` en la informacion disponible, salvo la mencion de que las clases mas debiles de `triage/` se listan en la model card sin cifras concretas.

## Requisitos de hardware

- Inferencia en CPU via ONNX Runtime Web (WebAssembly): no requiere GPU.
- Los modelos de vision ocupan 15,3 MB en ONNX, lo que permite cargarlos en navegadores de movil y escritorio.
- El modelo de texto esta cuantizado a 8 bits, reduciendo el tamano y el coste de inferencia en CPU.
- No se dispone de datos de VRAM para GPU ni de latencia o throughput medidos en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime Web (navegador), y en servidor cualquier runtime compatible con ONNX (ONNX Runtime, entre otros); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no son modelos de generacion de texto.
- No se han publicado estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mohona `civic/` (EfficientNet-B0) | 4,0 M | no aplica | Clasificacion de imagen | Apache-2.0 | ONNX en Hugging Face |
| Profesor ConvNeXt-Large | 196,2 M | no aplica | Clasificacion de imagen | Apache-2.0 | timm |
| Mohona `triage/` (BanglaBERT-small) | no disponible | 128 tokens | Clasificacion de texto en bengali | CC BY-NC-SA 4.0 | ONNX en Hugging Face |
| BanglaBERT-small | no disponible | no disponible | Clasificacion de texto en bengali | CC BY-NC-SA 4.0 | Hugging Face |
| XLM-RoBERTa-Large | no disponible | no disponible | Clasificacion de texto multilingue | MIT | Hugging Face |

No se dispone de comparativas con otros modelos de clasificacion civica o de residuos en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos estan pensados para sugerir una categoria que una persona confirma o corrige; no deben usarse para decisiones automatizadas, sanciones ni aplicaciones criticas de seguridad.
- En una emergencia real, las personas deben llamar al numero de emergencia local; el modelo de triage no sustituye ese aviso.
- Los modelos de imagen se entrenaron con conjuntos abiertos no especificos de Bangladesh; se espera menor precision en escenas distintas a las fotos de entrenamiento, de noche o cuando el objeto ocupa una parte pequena del encuadre.
- La clase "pothole" de `civic/` cubre tambien superficie de carretera agrietada; las clases con menos de 100 fotos de entrenamiento se descartaron.
- Ninguno de los modelos de imagen tiene clase "ninguna de estas": una foto fuera de las clases recibe igualmente una de ellas, a veces con alta confianza.
- `waste/` conoce diez materiales domesticos y no tiene clase para residuos medicos ni para residuos electronicos distintos de las baterias.
- `triage/` se entreno solo con publicaciones en escritura bengali y no es fiable en ingles ni en bengali romanizado.
- Cada modelo se entreno una sola vez con una semilla aleatoria, lo que limita la estimacion de varianza.
- La licencia CC BY-NC-SA 4.0 del modelo de texto prohibe el uso comercial y exige compartir igual; los modelos de imagen son Apache-2.0.
- El error de calibracion y los umbrales deben respetarse en produccion para no presentar respuestas dudosas como seguras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ishruq/mohona-models
- Aplicacion Mohona: https://mohona-nu.vercel.app
- Dataset Bangla Emergency Posts: https://huggingface.co/datasets/NightRaven/bangla-emergency-posts
- Urban Issues Dataset: https://www.kaggle.com/datasets/akinduhiman/urban-issues-dataset
- Urban Community Issues: https://www.kaggle.com/datasets/rajeevpaudel1/urban-community-issues
- Roadway Flooding Image Dataset: https://www.kaggle.com/datasets/saurabhshahane/roadway-flooding-image-dataset
- Flood Area Segmentation: https://www.kaggle.com/datasets/faizalkarim/flood-area-segmentation
- Garbage Classification V2: https://www.kaggle.com/datasets/sumn2u/garbage-classification-v2
- RealWaste: https://www.kaggle.com/datasets/joebeachcapital/realwaste

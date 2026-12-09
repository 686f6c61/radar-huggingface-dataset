# ipsilondev/sam2.1-hiera-tiny-ONNX

## Resumen

sam2.1-hiera-tiny-ONNX es una distribucion en formato ONNX del modelo Segment Anything 2.1 (SAM 2.1) en su variante Hiera Tiny, desarrollado originalmente por Meta Platforms y convertido a ONNX por la comunidad onnx-community. Esta version concreta, publicada por el usuario ipsilondev, empaqueta los dos grafos FP16 de esa conversion como ficheros ONNX autocontenidos, sin dependencias de datos externos, con el objetivo declarado de facilitar la inferencia en movil mediante ONNX Runtime.

No se trata de un modelo de lenguaje, sino de un modelo de segmentacion de imagenes y video guiado por prompts (puntos y cajas). El flujo tipico es: el codificador de imagen procesa cada foto una sola vez y genera embeddings multiescala; despues, el codificador de prompt y el decodificador de mascaras se ejecutan una vez por cada interaccion del usuario (cada toque o caja dibujada), devolviendo tres mascaras candidatas con puntuaciones IoU.

Su relevancia actual radica en que permite integrar segmentacion de alta calidad en aplicaciones moviles y entornos con recursos limitados sin reentrenar ni exportar el modelo desde PyTorch: los pesos son identicos a los de la conversion upstream, la licencia es Apache-2.0 y el tamano del repositorio es de solo 0,2 GB. La arquitectura subyacente es Hiera (un transformer jerarquico) con los componentes de prompt encoder y mask decoder propios de SAM 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerarquico) con prompt encoder y mask decoder de SAM 2.1 |
| Parametros totales | no disponible (variante "tiny" de SAM 2.1; el repositorio pesa 0,2 GB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen fija de 1024x1024) |
| Tipos de cuantizacion | FP16 (grafos ONNX); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 18), dos grafos autocontenidos sin `onnx_data` externo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SAM 2.1: un codificador de imagen basado en Hiera que extrae embeddings jerarquicos a tres escalas (32x256x256, 64x128x128 y 256x64x64), y un modulo conjunto de prompt encoder y mask decoder que recibe puntos y cajas en el marco de 1024x1024 y produce mascaras candidatas. En esta distribucion los grafos estan exportados a ONNX en precision FP16, con entradas `pixel_values` en float32 de forma [batch, 3, 1024, 1024] y salidas de embeddings en float32. El decodificador devuelve `pred_masks` con logits de forma [1, 1, 3, 256, 256], `iou_scores` [1, 1, 3] y `object_score_logits`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre procesos de RLHF o ajuste fino en la informacion proporcionada; esos detalles corresponden a la model card original de Meta, no incluida aqui. La innovacion tecnica de esta publicacion es de empaquetado: los dos grafos FP16 se ofrecen como ficheros ONNX individuales y autocontenidos, lo que simplifica el despliegue en ONNX Runtime movil y elimina la necesidad de gestionar ficheros de datos externos. Los pesos son identicos a los de la conversion upstream, sin modificacion.

## Capacidades

- Segmentacion de imagenes guiada por prompts: puntos (foreground/background) y cajas delimitadoras.
- Generacion de multiples mascaras candidatas por prompt (tres por defecto) con puntuacion IoU estimada y logit de objeto.
- Segmentacion jerarquica multiescala gracias a los tres niveles de embeddings del codificador de imagen.
- Reutilizacion del embedding de imagen: el codificador se ejecuta una vez por foto y el decodificador por cada interaccion, lo que habilita flujos interactivos.
- Inferencia en movil y entornos ligeros mediante ONNX Runtime con grafos FP16.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- Capacidades multilingues: no aplica.

## Casos de uso

- Edicion fotografica en aplicaciones moviles: el usuario toca un objeto y el modelo devuelve la mascara para recortarlo o aplicar efectos; el codificador se ejecuta una vez por foto y el decodificador en cada toque, con latencia baja en dispositivo.
- Herramientas de borrado de objetos: seleccion con puntos o cajas para eliminar elementos no deseados de una imagen y rellenar el hueco con tecnicas de inpainting.
- Anotacion semiautomatica de datasets: preetiquetado de mascaras para tareas de vision por computador, con revision humana posterior; reduce el coste de etiquetado manual en pipelines de datos.
- Segmentacion interactiva en navegador o escritorio: integracion via ONNX Runtime Web o runtime nativo para herramientas de diseno grafico que necesitan seleccion precisa sin backend.
- Procesamiento por lotes en servidores modestos: al ser un modelo tiny en FP16, puede ejecutarse en CPU o GPU de gama baja para segmentar grandes volumenes de imagenes con cajas predefinidas.
- Funciones de realidad aumentada: separacion de primer plano y fondo en tiempo real para filtros o composicion de video, aprovechando la reutilizacion de embeddings entre fotogramas.
- Aplicaciones de accesibilidad: seleccion asistida de regiones de una imagen mediante pocos toques, con mascaras candidatas alternativas cuando la primera no es correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio completo ocupa 0,2 GB y los grafos suman aproximadamente 78 MB, por lo que la huella de pesos es muy reducida. La memoria de activaciones depende del tamano de lote y de la resolucion de entrada fija de 1024x1024.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); para movil, GPU integradas o NPU con backend ONNX Runtime Mobile.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso CPU, dado el tamano de los grafos FP16.
- Opciones de despliegue: ONNX Runtime (nativo, movil y web), con posibilidad de ejecucion en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware y del numero de prompts por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ipsilondev/sam2.1-hiera-tiny-ONNX | variante tiny (no disponible en detalle) | imagen 1024x1024 | ONNX FP16 | Apache-2.0 | Esta ficha; grafos autocontenidos para movil |
| onnx-community/sam2.1-hiera-tiny-ONNX | variante tiny | imagen 1024x1024 | ONNX | Apache-2.0 | Conversion upstream; puede requerir ficheros de datos externos |
| facebook/sam2.1-hiera-tiny | variante tiny | imagen 1024x1024 | PyTorch | Apache-2.0 | Modelo original de Meta; requiere exportacion para movil |
| Variantes mayores de SAM 2.1 (large, etc.) | mayores que tiny | imagen 1024x1024 | PyTorch/ONNX | Apache-2.0 | Mayor precision a costa de mas memoria y latencia; datos concretos no disponibles |

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto ni admite prompts en lenguaje natural; solo puntos y cajas.
- La entrada esta fijada a 1024x1024 con redimensionado estirado (sin padding), lo que puede distorsionar imagenes con relaciones de aspecto muy distintas.
- El postprocesado (sigmoide, reescalado, refinamiento de bordes) corre a cargo de la aplicacion; el modelo solo devuelve logits.
- Riesgo de mascaras imprecisas en objetos muy pequenos, oclusiones severas o bordes ambiguos; se recomienda validar con las tres mascaras candidatas y sus puntuaciones IoU.
- No se documentan sesgos especificos en la informacion disponible, pero al ser un modelo entrenado por Meta sobre datasets no descritos aqui, pueden existir sesgos de representacion en la segmentacion.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de copyright upstream (Meta y onnx-community) al redistribuir.
- Los pesos son identicos a la conversion upstream; cualquier problema de precision en FP16 respecto a FP32 no se documenta en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ipsilondev/sam2.1-hiera-tiny-ONNX
- Modelo base (conversion ONNX): https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- Modelo original de Meta: https://huggingface.co/facebook/sam2.1-hiera-tiny

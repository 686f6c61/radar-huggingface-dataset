# fastforks/pplcnet-doc-ori-fp16

## Resumen

`fastforks/pplcnet-doc-ori-fp16` es una conversion a precision mixta FP16 del modelo `PaddlePaddle/PP-LCNet_x1_0_doc_ori`, un clasificador de orientacion de documentos desarrollado por PaddlePaddle y los contribuidores de PaddleOCR. El modelo original forma parte de la familia PP-LCNet, una arquitectura de red neuronal convolucional (CNN) ligera disenada para tareas de vision por computador con un coste computacional muy reducido. Su funcion concreta es determinar la orientacion de una imagen de documento (por ejemplo, 0, 90, 180 o 270 grados) antes de pasarla a un pipeline de OCR.

La relevancia de esta ficha radica en que el autor, `fastforks`, ha aplicado una conversion sin reentrenamiento de 5 matrices del modelo original a FP16, reduciendo el tamano del componente de 6,75 MB a 5,12 MB. El modelo es extremadamente pequeno (del orden de decenas de miles de parametros, dado su tamano en disco de pocos megabytes) y esta pensado para ejecutarse en CUDA en FP16. No es un modelo de lenguaje: no genera texto ni razona, sino que realiza una clasificacion de imagen.

La validacion publicada por el autor indica que, en una RTX 5060 Ti, los archivos originales y los convertidos produjeron el mismo estado del runner CUDA FP16 y puntuaciones de orientacion de documento identicas, con 65 tensores en modo portable y 94 en modo kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera (PP-LCNet, red convolucional) |
| Parametros totales | no disponible (peso en disco de 5,12 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (conversion de precision mixta); se recomienda el original para precision completa |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato nativo de PaddlePaddle); `inference.json` como programa de inferencia |

## Arquitectura y entrenamiento

El modelo base es `PP-LCNet_x1_0_doc_ori`, una variante de la familia PP-LCNet (PaddlePaddle Lightweight CPU Network), una arquitectura de red neuronal convolucional optimizada para inferencia de bajo coste. La tarea concreta es la clasificacion de orientacion de documentos, es decir, predecir el angulo de rotacion de una imagen de documento. El modelo original fue entrenado por PaddlePaddle y los contribuidores de PaddleOCR; no se dispone de detalles sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO, ya que no es un modelo de lenguaje.

La conversion realizada por `fastforks` no implica reentrenamiento: se transformaron 5 matrices a FP16 manteniendo el programa y los metadatos originales. El proceso de reproduccion se documenta con un script `convert_paddle_fp16.py` que preserva una lista explicita de pesos convolucionales (`conv2d_*.w_0_deepcopy_*`) y una capa lineal (`linear_0.w_0_deepcopy_144`), y se verifica mediante un SHA-256 esperado del archivo `pplcnet-doc-ori-fp16.pdiparams` (`cfb701a734d4ecaec3925e597a4157244451dc261d0834b1576d73d4412a0549`). La validacion reportada compara el estado del runner CUDA FP16 antes y despues de las llamadas de referencia, con 65 tensores en modo portable y 94 en modo kernels, y confirma que las puntuaciones de orientacion coinciden.

## Capacidades

- Clasificacion de orientacion de documentos (prediccion del angulo de rotacion de una imagen).
- Inferencia en CUDA en precision FP16 con el runner de FastForks.
- Compatibilidad con el programa y los metadatos originales de PaddlePaddle.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No dispone de capacidades multilingues ni de modo de pensamiento (thinking).
- No dispone de vision generativa ni de audio; su unica modalidad es la clasificacion de imagen.

## Casos de uso

- Preprocesado en pipelines de OCR: el modelo se ejecuta antes del reconocimiento de texto para detectar y corregir la orientacion de documentos escaneados, evitando errores de lectura en PaddleOCR u otros motores.
- Digitalizacion masiva de archivos: en un flujo de escaneo por lotes, el modelo clasifica rapidamente la orientacion de cada pagina y permite rotarlas automaticamente antes de almacenarlas.
- Procesamiento en el borde (edge): dado su tamano reducido (5,12 MB en FP16), puede desplegarse en dispositivos con recursos limitados para normalizar la orientacion de documentos capturados con camara.
- Integracion en aplicaciones de captura movil: al fotografiar un documento, el modelo determina si la imagen esta girada y la corrige antes de enviarla a un servidor de OCR.
- Validacion de calidad en sistemas de gestion documental: permite detectar paginas mal orientadas en un repositorio y marcarlas para revision o correccion automatica.
- Componente de un pipeline de vision mas amplio: puede combinarse con otros modelos de PaddleOCR (deteccion, reconocimiento) para construir un sistema completo de lectura de documentos con orientacion normalizada.
- Aceleracion en GPU de bajo coste: al estar convertido a FP16 para CUDA, puede ejecutarse en GPUs consumer como la RTX 5060 Ti con un estado de runner verificado frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa: en una RTX 5060 Ti, los archivos originales y los convertidos produjeron puntuaciones de orientacion de documento identicas, con 65 tensores en modo portable y 94 en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de megabytes, dado que el peso en disco es de 5,12 MB en FP16; no se dispone de una cifra exacta publicada.
- GPU recomendadas: cualquier GPU CUDA compatible con FP16; el autor valido en una RTX 5060 Ti.
- Cabe en GPU consumer: si, incluida la RTX 5060 Ti y practicamente cualquier GPU CUDA moderna.
- Opciones de despliegue: runner de FastForks (libreria `fastforks`) en CUDA FP16; para precision completa y inferencia nativa se recomienda el modelo original de PaddlePaddle.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/pplcnet-doc-ori-fp16` | no disponible (5,12 MB en FP16) | no aplica (vision) | validacion cualitativa en RTX 5060 Ti | Apache-2.0 | Hugging Face |
| `PaddlePaddle/PP-LCNet_x1_0_doc_ori` | no disponible (6,75 MB) | no aplica (vision) | modelo original de referencia | Apache-2.0 | Hugging Face |
| Otros clasificadores de orientacion de documentos | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento, codigo ni tareas conversacionales.
- La conversion a FP16 puede introducir diferencias numericas respecto al original; el autor recomienda usar los pesos originales para precision completa y inferencia nativa en Paddle.
- La validacion se limita a una RTX 5060 Ti y a un numero reducido de llamadas de referencia (1 en modo portable, 2 en modo kernels); no se han publicado pruebas exhaustivas en otros hardware o datasets.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica en clasificacion) ni limitaciones de idioma, ya que el modelo opera sobre imagenes.
- La licencia Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de atribucion y el archivo NOTICE incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- El tamano del repo aparece como 0.0 GB en la metadata de Hugging Face, lo que puede indicar que los archivos no estan completamente indexados o que el repositorio es muy pequeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/pplcnet-doc-ori-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
- README del modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/blob/d3b95a6dff5fe8a94f2748e12b61cb26818a0df8/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/resolve/d3b95a6dff5fe8a94f2748e12b61cb26818a0df8/inference.json
- Parametros originales: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/resolve/d3b95a6dff5fe8a94f2748e12b61cb26818a0df8/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa

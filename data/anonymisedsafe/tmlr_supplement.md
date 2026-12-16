# AnonymisedSafe/TMLR_supplement

## Resumen

`AnonymisedSafe/TMLR_supplement` no es un modelo de lenguaje generativo, sino un repositorio de artefactos suplementarios para la revision por pares de un envio anonimo a TMLR (Transactions on Machine Learning Research). Contiene tres ficheros ONNX (`eyes_splitter.onnx`, `eyes_splitter_fp16.onnx` y `head.onnx`) junto con un cuaderno que verifica sus hashes SHA-256 antes de la ejecucion.

El unico componente con arquitectura identificable es `eyes_splitter`, cuyo backbone y neck derivan de SLANet+ (PaddleOCR, Baidu, licencia Apache 2.0). El proposito declarado es servir de material reproducible para revisores: el cuaderno incluido en el zip de la submission descarga estos pesos desde este repositorio y comprueba su integridad criptografica.

La relevancia es limitada fuera del contexto de revision: no hay model card con descripcion funcional, pipeline, idiomas ni licencia del modelo en la metadata de Hugging Face, y el repositorio no registra descargas ni likes. Cualquier uso productivo exigiria inspeccionar el codigo del cuaderno y los propios grafos ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX; `eyes_splitter` deriva de SLANet+ (PaddleOCR, Baidu). `head.onnx` sin descripcion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 (`eyes_splitter.onnx`) y FP16 (`eyes_splitter_fp16.onnx`); `head.onnx` sin especificar |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 (segun la model card); campo de licencia en metadata de Hugging Face: no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa tres grafos ONNX. Los dos ficheros `eyes_splitter` incorporan un backbone y un neck derivados de SLANet+, un modelo de reconocimiento de estructuras de tablas de PaddleOCR (Baidu) publicado bajo Apache 2.0. SLANet+ combina un backbone convolucional con un modulo de prediccion de estructuras y un modulo de reconocimiento de celdas, orientado a la deteccion de lineas y celdas en imagenes de tablas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, el proceso de ajuste ni si hubo etapas de refinamiento. `head.onnx` no cuenta con descripcion alguna en la model card. La model card indica que los tres ficheros son los que aparecen en el zip suplementario de la submission, bajo `weights/`, y que el cuaderno descarga y verifica su SHA-256 antes de ejecutarse.

## Capacidades

- Ejecucion de inferencia ONNX de un segmentador de ojos (`eyes_splitter`) derivado de SLANet+, presumiblemente para localizar regiones oculares o estructuras asociadas en imagenes.
- Variante FP16 del segmentador para reducir huella de memoria y latencia en hardware con soporte de media precision.
- Componente `head.onnx` sin capacidad documentada.
- Verificacion de integridad de pesos mediante SHA-256 en el flujo de reproduccion.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Reproduccion de resultados en revision por pares: un revisor descarga los tres ONNX, ejecuta el cuaderno del zip suplementario y comprueba los hashes SHA-256 antes de la inferencia, garantizando que los pesos evaluados son exactamente los de la submission.
- Auditoria de integridad de artefactos: los hashes publicados en la model card permiten verificar de forma independiente que los ficheros descargados no han sido alterados.
- Segmentacion de regiones oculares en pipelines de vision por computador: `eyes_splitter.onnx` puede integrarse en un grafo ONNX Runtime para localizar ojos en imagenes, siempre que se valide su comportamiento fuera del contexto del paper.
- Despliegue en entornos con recursos limitados: la variante `eyes_splitter_fp16.onnx` reduce el peso del grafo a la mitad respecto a FP32, adecuada para inferencia en CPU o GPU de gama media.
- Base para comparativas frente a SLANet+ original: al derivar de PaddleOCR, permite medir el efecto del ajuste realizado por los autores frente al modelo de referencia.
- Integracion en cadenas de preprocesado de imagenes: el segmentador puede actuar como etapa previa antes de un clasificador o de un modelo de reconocimiento, aunque el `head.onnx` no esta documentado y su rol exacto requiere inspeccion del cuaderno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 0,1 GB, por lo que los tres grafos ONNX en conjunto son ligeros y previsiblemente caben en cualquier GPU consumer; la cifra exacta por fichero no se detalla.
- GPU recomendadas: no disponible. Al ser grafos ONNX pequenos, deberian ejecutarse en CPU y en GPU de gama baja (por ejemplo, GTX 1650 o superiores) mediante ONNX Runtime.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano total del repositorio (0,1 GB); no hay confirmacion explicita.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte de ejecucion FP16 en `eyes_splitter_fp16.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnonymisedSafe/TMLR_supplement | ONNX (segmentador derivado de SLANet+) | no disponible | no aplica | Apache 2.0 (segun model card) | Hugging Face, 0 descargas |
| SLANet+ (PaddleOCR, Baidu) | Deteccion de estructuras de tablas | no disponible en esta ficha | no aplica | Apache 2.0 | PaddleOCR / GitHub |
| PP-Structure (PaddleOCR) | Analisis de documentos | no disponible en esta ficha | no aplica | Apache 2.0 | PaddleOCR / GitHub |
| DocLayout-YOLO | Deteccion de layout documental | no disponible en esta ficha | no aplica | no disponible | Hugging Face / GitHub |

La comparativa es aproximada: el repositorio no documenta metricas ni parametros, y su naturaleza es de material suplementario de revision, no de modelo publicado con model card funcional.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para produccion: es material suplementario de una submission anonima en revision, sin model card funcional ni pipeline declarado.
- La licencia Apache 2.0 se afirma en la model card, pero el campo de licencia de la metadata de Hugging Face figura como no disponible; conviene verificar el fichero LICENSE antes de cualquier uso comercial.
- `head.onnx` carece de descripcion: se desconoce su arquitectura, entrada, salida y proposito exacto.
- No hay informacion sobre sesgos, dominio de entrenamiento ni condiciones de evaluacion; el riesgo de alucinacion no aplica, pero si el de comportamiento inesperado fuera del dominio previsto.
- El autor es anonimo (`AnonymisedSafe`), lo que impide atribucion, soporte o trazabilidad de cambios.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.
- La fecha de creacion indicada (2026-11-25) y la de actualizacion (2026-11-29) deben tratarse con cautela, ya que no se corresponden con el momento habitual de publicacion de material de revision.

## Enlaces

- Hugging Face: https://huggingface.co/AnonymisedSafe/TMLR_supplement
- SLANet+ / PaddleOCR (origen del backbone y neck): https://github.com/PaddlePaddle/PaddleOCR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

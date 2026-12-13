# chagatai-project/chagatai-sentence-segmentation

## Resumen

Chagatai Sentence Segmentation es un modelo neuronal de deteccion de limites de oracion (sentence boundary detection, SBD) para el chagatai, una lengua literaria turkica clasica escrita en grafia perso-arabe. Lo desarrolla el proyecto chagatai-project y se distribuye bajo licencia MIT. El modelo resuelve un problema previo a cualquier procesamiento del lenguaje natural sobre corpus historicos: los textos chagatais clasicos (por ejemplo el *Baburnama* de Babur o las obras de Navoi) se escribieron sin puntuacion moderna, de modo que identificar donde termina una oracion es requisito imprescindible para el analisis sintactico, la traduccion automatica, el analisis de corpus y el preentrenamiento de modelos de lenguaje.

Tecnicamente no es un transformer generativo, sino un modelo discriminativo de etiquetado de tokens basado en la arquitectura de tokenizacion de Stanford Stanza: redes BiLSTM con caracteristicas de caracter y modelos de lenguaje de caracteres (CharLM) como contexto. Se publica como un unico fichero ONNX autocontenido con ensemble de soft-voting dentro del grafo y cuantizacion dinamica, de forma que la inferencia no requiere PyTorch ni Stanza. El artefacto principal ocupa 53,3 MB en FP32 y 13,5 MB en INT8.

Su relevancia actual radica en que aborda un escenario de recursos muy bajos y escritura historica, donde los segmentadores genericos fallan por ausencia de puntuacion y por el uso de una grafia perso-arabe sin normalizar. El modelo combina datos de chagatai con uzbeko meridional y uigur para compensar la escasez de anotacion, y declara un F1 de 74,80 % en un conjunto de test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de BiLSTM con caracteristicas de caracter y CharLM (Stanford Stanza), compilado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de caracter y parrafo; el test se evalua sobre parrafos de 2 a 5 oraciones) |
| Tipos de cuantizacion | FP32 e INT8 (cuantizacion dinamica dentro del grafo ONNX) |
| Idiomas soportados | chagatai (codigo `chg`); entrenado con datos auxiliares de uzbeko meridional y uigur |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico autocontenido) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | token-classification |
| Libreria | stanza |

## Arquitectura y entrenamiento

El modelo es un etiquetador de tokens binario (limite de oracion o no) construido sobre la pila de tokenizacion de Stanford Stanza. Cada artefacto ONNX agrupa varios submodelos en un unico grafo de ejecucion con soft-voting de probabilidades y un umbral calibrado `tau`. La variante Tri-Hybrid combina tres sesgos inductivos complementarios con pesos iguales `[1/3, 1/3, 1/3]` y `tau = 0,42`: un modelo con CharLM directo de 512 dimensiones mas BiLSTM de 3 capas (hidden 256), un modelo entrenado solo con chagatai historico con BiLSTM de 2 capas (hidden 128) y un modelo sobre corpus mixto con BiLSTM de 3 capas y perdida cross-entropy ponderada (`pos_weight = 4,0`). Todos incorporan una segunda pasada BiLSTM jerarquica. La variante BiCharLM anade un CharLM inverso de 512 dimensiones, lo que da una representacion contextual de caracteres de 1024 dimensiones, y usa `tau = 0,43`.

Los datos de entrenamiento proceden de tres conjuntos: `chagatai_uzs_uyghur_balanced` (chagatai, uzbeko meridional y uigur), `chagatai_only` (corpus historico puro) y texto chagatai sin anotar para el entrenamiento de los CharLM. El ajuste de hiperparametros y del umbral se hizo estrictamente sobre un conjunto de desarrollo de 145 muestras, manteniendo el test de 295 parrafos completamente reservado. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, ni si hubo RLHF o DPO (no aplica a un modelo discriminativo de este tipo).

## Capacidades

- Deteccion de limites de oracion en texto chagatai sin puntuacion moderna, operando a nivel de caracter.
- Segmentacion de parrafos completos en oraciones, con metrica de coincidencia exacta a nivel de parrafo.
- Manejo de grafia perso-arabe historica sin normalizacion moderna.
- Inferencia sin dependencias de PyTorch ni Stanza gracias al grafo ONNX autocontenido.
- Ejecucion en CPU con cuantizacion INT8, sin necesidad de GPU.
- Capacidad de generalizacion cruzada limitada dentro de la familia turkica por el entrenamiento con uzbeko meridional y uigur.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Preprocesado de corpus historicos: segmentar el *Baburnama*, las obras de Navoi u otros textos chagatais antes de alimentar un parser de dependencias, ya que la ausencia de puntuacion impide el analisis sintactico directo.
- Construccion de corpus paralelos para traduccion automatica: la segmentacion previa en oraciones es requisito para alinear textos chagatais con traducciones modernas a nivel de oracion.
- Analisis cuantitativo de corpus: contar oraciones, medir longitud media de frase o estudiar estructuras retoricas en poesia y prosa chagatai a partir de una segmentacion automatica.
- Preparacion de datos para preentrenamiento de modelos de lenguaje: dividir grandes volumenes de texto chagatai en unidades de oracion antes de la tokenizacion y el empaquetado de secuencias.
- Digitalizacion de bibliotecas y archivos: procesar lotes de transcripciones OCR de manuscritos perso-arabes y anadir puntuacion de oracion de forma automatica para mejorar la legibilidad y la busqueda.
- Investigacion en linguistica historica: comparar patrones de longitud y estructura oracional entre autores o periodos del chagatai clasico usando la salida del modelo como base reproducible.
- Despliegue ligero en entornos sin GPU: al ocupar 13,5 MB en INT8 y ejecutarse en ONNX, puede integrarse en servidores modestos o en pipelines por lotes sobre CPU.

## Benchmarks y rendimiento

Evaluado sobre el conjunto de test reservado de chagatai (295 parrafos, 71.673 tokens de caracter, 868 limites de oracion reales):

| Modelo | Tipo | Formato | Tamano | F1 | Precision | Recall | Exact Match |
|---|---|---|---|---|---|---|---|
| Tri-Hybrid | Ensemble (3 modelos) | FP32 | 53,3 MB | 74,80 % | 79,95 % | 70,28 % | 27,46 % (81/295) |
| Tri-Hybrid | Ensemble (3 modelos) | INT8 | 13,5 MB | 74,71 % | 79,74 % | 70,28 % | 27,12 % (80/295) |
| BiCharLM | Ensemble (3 modelos) | FP32 | 82,8 MB | 74,59 % | 79,17 % | 70,51 % | 27,80 % (82/295) |
| BiCharLM | Ensemble (3 modelos) | INT8 | 26,0 MB | 74,42 % | 78,94 % | 70,39 % | 27,80 % (82/295) |
| Standalone | Modelo unico | FP32 | 29,2 MB | 71,94 % | 71,09 % | 72,81 % | 22,37 % (66/295) |

Los resultados son los declarados por el autor y no estan verificados de forma independiente. La metrica Exact Match mide el porcentaje de parrafos completos (de 2 a 5 oraciones) segmentados sin ningun error. La cuantizacion INT8 del Tri-Hybrid pierde solo 0,09 puntos de F1 respecto a FP32, y la del BiCharLM conserva el 100 % del Exact Match.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU.
- Huella en disco y memoria: 13,5 MB (Tri-Hybrid INT8), 26,0 MB (BiCharLM INT8), 53,3 MB (Tri-Hybrid FP32), 82,8 MB (BiCharLM FP32).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime sirve, pero no aporta ventaja significativa dado el tamano.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde, por el reducido tamano del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), sin necesidad de PyTorch ni Stanza. Tambien puede integrarse en pipelines de Stanza si se desea coherencia con el ecosistema original.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo Standalone se describe como el mas rapido al no usar ensemble, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de segmentacion de oraciones para chagatai en la informacion proporcionada. Como referencia cualitativa dentro del mismo repositorio:

| Modelo | Tipo | Tamano (INT8) | F1 | Exact Match | Licencia |
|---|---|---|---|---|---|
| Tri-Hybrid (este modelo) | Ensemble 3 modelos | 13,5 MB | 74,71 % | 27,12 % | MIT |
| BiCharLM | Ensemble 3 modelos | 26,0 MB | 74,42 % | 27,80 % | MIT |
| Standalone | Modelo unico | no disponible (solo FP32, 29,2 MB) | 71,94 % | 22,37 % | MIT |

No se conocen alternativas publicas equivalentes para SBD en chagatai historico con las que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El F1 de 74,80 % y el Exact Match de 27,80 % implican que la mayoria de parrafos no se segmentan sin errores; no es adecuado para uso sin revision en contextos que exijan alta precision.
- El recall (70,28 %) es notablemente inferior a la precision (79,95 %), por lo que tiende a omitir algunos limites de oracion reales.
- Entrenado exclusivamente para chagatai con apoyo de uzbeko meridional y uigur; no se garantiza su comportamiento en otras lenguas turkicas ni en chagatai modernizado o transliterado a alfabeto latino o cirilico.
- Depende de la calidad de la transcripcion de entrada; errores de OCR en grafia perso-arabe pueden degradar la segmentacion.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica, al ser un modelo discriminativo), pero al tratarse de un corpus historico puede reflejar sesgos de la seleccion de textos de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chagatai-project/chagatai-sentence-segmentation
- Dataset de evaluacion: https://huggingface.co/datasets/chagatai-project/chagatai-sbd
- Paper asociado (arXiv:2508.14586): https://arxiv.org/abs/2508.14586
- Stanford Stanza: https://stanfordnlp.github.io/stanza/

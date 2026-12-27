# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s42

## Resumen

`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s42` es un modelo de reconocimiento de escritura manuscrita a nivel de linea (line-level handwriting recognition) entrenado por el autor `cyttic`. Se trata de una red CRNN con salida CTC que combina 5 bloques convolucionales y un BiLSTM de 3 capas, siguiendo el estilo de PyLaia. El modelo se ha entrenado sobre el split "HHD Option-B" (`cyttic/hhd-optionb-split`) como parte de un estudio de curva de aprendizaje: 500 lineas de entrenamiento procedentes de 50 escritores, con subconjuntos de escritores anidados y semilla 44.

El modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y corresponde a la ejecucion `lc_wgsaug_n500_o44_s42` con semilla 42. El mejor punto se alcanzo en la epoca 77 sobre el 20% fijo de escritores de desarrollo, sin fase 2. En test (955 lineas, decodificacion greedy, entrada con contraste estirado) obtiene CER 0,0904 y WER 0,3846. Su relevancia es documentar empiricamente el comportamiento de un CRNN CTC cuando el presupuesto de datos etiquetados es muy reducido, algo directamente aplicable a proyectos de digitalizacion de archivos historicos o formularios manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 (5,33 M) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de reconocimiento de imagen a secuencia; la longitud de salida depende de la linea de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una CRNN clasica para OCR de lineas: un extractor convolucional de 5 bloques procesa la imagen de la linea manuscrita, produce una secuencia de caracteristicas a lo largo del eje horizontal y un BiLSTM de 3 capas las modela de forma bidireccional. La salida se pasa a una capa lineal con perdida CTC, de modo que no se requiere segmentacion a nivel de caracter. El checkpoint del que parte se denomino `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, lo que indica un preentrenamiento con 50k lineas y augmentacion "human10bi" y "hhdgeom" (no se detallan estos terminos en la informacion disponible).

El entrenamiento especifico de esta ejecucion usa 500 lineas de entrenamiento de 50 escritores (subconjuntos anidados con `SUBSET_SEED` 44), con augmentacion activada (`exp42_pinkas/pinkas_augment.py`), semilla 42 y sin segunda fase de ajuste. La evaluacion en test se hizo con decodificacion greedy y preprocesado de contraste estirado sobre 955 lineas. Los datos del split HHD Option-B no se describen en la model card; el nombre del identificador sugiere lineas manuscritas historicas del dataset HHD (Handwritten Historial Documents), pero su composicion concreta no está disponible.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea: convierte una imagen de linea en una secuencia de caracteres mediante CTC.
- Decodificacion greedy integrada en el flujo de inferencia (reportada en la evaluacion de test).
- Tolerancia a variabilidad de longitud de linea y diferencias de escritura mediante convoluciones y BiLSTM.
- Entrenamiento con augmentacion especifica del proyecto (`exp42_pinkas/pinkas_augment.py`).
- No hay soporte documentado de tool calling, razonamiento multi-paso, agentes, vision generativa, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo reconoce lineas manuscritas de documentos escaneados; su entrenamiento con solo 500 lineas etiquetadas lo hace adecuado para escenarios con presupuesto de anotacion muy limitado, aunque el WER de 0,3846 exige revision humana.
- Extraccion de campos en formularios manuscritos: combinando el reconocimiento de linea con post-procesado y expresiones regulares se pueden recuperar nombres, fechas o importes de imagenes escaneadas.
- Investigacion sobre curvas de aprendizaje en OCR: el modelo junto con sus registros de entrenamiento permite replicar el efecto del tamano del conjunto etiquetado (500 lineas, 50 escritores) sobre CER y WER.
- Generacion de pseudo-etiquetas a bajo coste: con CER 0,0904, puede servir como etiquetador automatico aproximado para preentrenar o curar datasets mayores, con filtrado posterior por confianza.
- Prototipado academico de reconocimiento de lineas: al ser un CRNN PyLaia compatible con safetensors y licencia MIT, es facil reentrenarlo desde la base `exp42-...` para nuevos dominios de escritura.
- Sistemas de lectura asistida para personas con baja movilidad: integrado en una aplicacion que fotografíe o escanee una linea manuscrita y devuelva texto aproximado, con interfaz de correccion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (test de 955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,0904 |
| WER (word error rate) | 0,3846 |
| Epoca mejor | 77 (sobre 20% fijo de escritores de desarrollo) |
| Lineas de entrenamiento | 500 (50 escritores) |
| Lineas de test | 955 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, etc.) en la informacion disponible; los unicos numeros del modelo son los anteriores.

## Requisitos de hardware

- Parametros: 5.329.926 (aproximadamente 21 MB en precisión fp32 y unos 10-11 MB en fp16/bf16).
- VRAM estimada para inferencia: por debajo de 1 GB en cualquier precisión estándar; el cuello de botella sera la memoria de la imagen de entrada y el batch, no los pesos.
- GPU recomendadas: cualquier GPU moderna sobra respecto a capacidad; una RTX 3060 o incluso RTX 2080 ti pueden ejecutar el modelo con lotes grandes. En CPU tambien es viable con throughput alto en lotes.
- Cabe en cualquier GPU de consumo (y en dispositivos embebidos si se exporta a ONNX/TorchScript, no documentado).
- Opciones de despliegue: no documentadas; al ser safetensors/PyTorch se puede servir con TorchServe, FastAPI con PyTorch o exportar a ONNX Runtime. vLLM, llama.cpp, Ollama y TGI no aplican (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s42 | CRNN CTC para lineas manuscritas | 5,33 M | MIT | Hugging Face (cyttic) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | CRNN CTC (checkpoint preentrenado base) | no disponible | no disponible | Hugging Face (cyttic) |
| Kraken / modelos PyLaia publicos | CRNN/BLSTM CTC OCR | rango variable (10-20 M tipicos) | mayoritariamente abiertas | GitHub / Zenodo |
| TrOCR (Microsoft, variantes base/large) | Transformer encoder-decoder para OCR de linea | 62 M / 334 M | MIT | Hugging Face `microsoft/trocr-*` |

Comparación cualitativa: el modelo aqui descrito es mucho mas pequeno que TrOCR (5,3 M frente a 62-334 M) y su entrenamiento se limita a 500 lineas, por lo que el CER 0,0904 es el resultado de un escenario low-resource y no es comparable directamente con los resultados de TrOCR en datasets estándar (IAM, Rimes, etc.), no disponibles aqui. Los modelos de Kraken/PyLaia son la referencia arquitectonica directa, ya que este usa el mismo esquema (conv + BLSTM + CTC).

## Limitaciones y advertencias

- WER de 0,3846: casi 4 de cada 10 palabras contienen algun error; el modelo no es apto para transcripcion automatica sin revision humana.
- Entrenado con solo 500 lineas de 50 escritores: la generalizacion a nuevas manos, idiomas o estilos caligraficos no documentados es incierta.
- No se han publicado datos sobre idiomas, alfabeto de salida ni composicion del dataset HHD Option-B.
- No se documentan sesgos de genero, etnia ni otros; el riesgo de sesgo hacia los escritores del conjunto de entrenamiento es plausible pero no medido.
- Riesgo de alucinacion: en un modelo CTC la salida se restringe al vocabulario de caracteres del entrenamiento; cualquier simbolo no visto se asignara a uno cercano, produciendo errores sistematicos.
- Licencia MIT: permisiva, permite uso comercial y modificacion; sin embargo, las condiciones de uso del dataset HHD original pueden imponer restricciones adicionales no recogidas en la tarjeta.
- No se documentan pasos de preprocesado (contraste estirado, redimensionado) que, segun la model card, afectan al rendimiento en test; reutilizar el pipeline exacto es necesario para reproducir CER 0,0904.
- Modelo con 0 descargas y 0 likes en el Hub; no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s42
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split dataset: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- Archivos del repo: `model.safetensors`, `results.json`, `test_predictions.tsv`, registros de entrenamiento (en el mismo repositorio de Hugging Face)
- Script de augmentacion referenciado: `exp42_pinkas/pinkas_augment.py` (no se proporciona enlace; corresponde al repositorio del autor)

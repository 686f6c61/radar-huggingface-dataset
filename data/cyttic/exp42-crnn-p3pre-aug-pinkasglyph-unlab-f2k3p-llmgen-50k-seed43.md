# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43` es un lector de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado desde cero por el usuario cyttic con semilla 43. Forma parte del "Pinkas pilot (exp42)" y su objetivo es el reconocimiento automatico de lineas de texto manuscrito hebreo procedente del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0).

El entrenamiento utiliza un conjunto sintetico denominado `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k` y datos reales del corpus Pinkas, con paginas retenidas como validacion (por ejemplo, `pinkas:Page 112_2`, `pinkas:Page 127_2`, entre otras). Se aplica aumento de datos en tiempo de entrenamiento (rotacion A1, fold 2). En el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) el modelo obtiene un CER de 0,2637 y un WER de 0,7695.

El modelo tiene 5.329.926 parametros, se distribuye en formato safetensors y bajo licencia MIT. No es un modelo de lenguaje generativo, sino un modelo especializado de lectura de lineas (OCR/HTR) por lo que las capacidades de generacion, chat o tool calling no son aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision completa) |
| Idiomas soportados | Hebreo (manuscrito, dominio Pinkas); no disponibles como lista formal |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: capas convolucionales que extraen caracteristicas visuales de la linea de texto y capas recurrentes que modelan la secuencia, con una cabeza de salida CTC para alinear caracteres sin segmentacion previa. Se entrena desde cero (`pretrain from scratch`), sin partir de un backbone preentrenado externo.

El entrenamiento combina un conjunto sintetico (`heb-pinkasglyph-unlab-f2k3p-llmgen-50k`, 50.000 muestras segun el nombre) con paginas reales del corpus Pinkas. Se aplica aumento de datos durante el entrenamiento (rotacion A1, fold 2), lo que presumiblemente mejora la robustez frente a inclinacion del texto. Las paginas retenidas para evaluacion incluyen Pinkas 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1. No se menciona RLHF, DPO ni ajuste por preferencias. El repositorio incluye `results.json`, `dev_predictions.tsv` y un log de entrenamiento.

## Capacidades

- Reconocimiento de lineas de texto manuscrito hebreo (HTR/OCR) en formato de imagen de linea a secuencia de caracteres.
- Decodificacion CTC greedy.
- Robustez parcial frente a rotacion e inclinacion gracias al aumento de datos (A1 fold 2).
- Evaluacion sobre paginas con estirado de contraste.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni capacidades conversacionales.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles fuera del dominio hebreo Pinkas.

## Casos de uso

- Digitalizacion de libros manuscritos hebreos historicos: el modelo transforma imagenes de lineas de texto en transcripciones, util en proyectos de patrimonio documental sobre el corpus Pinkas.
- Indexacion y busqueda de archivos historicos: trasladando las transcripciones a un motor de busqueda se permite localizar terminos en documentos manuscritos previamente inaccesibles.
- Investigacion academica en reconocimiento de escritura hebrea: linea base reproducible (semilla 43, pesos y predicciones de desarrollo disponibles) para comparar tecnicas de aumento y arquitecturas CRNN.
- Preservacion cultural en bibliotecas y archivos: procesado por lotes de paginas escaneadas para generar transcripciones preliminares que luego revisa un paleografo humano.
- Generacion de datos de entrenamiento para modelos mayores: las transcripciones del modelo sirven como etiquetas iniciales (pseudo-etiquetas) para entrenar modelos de OCR hebreo a mayor escala.
- Pipelines de investigacion sobre OCR/HTR: integracion en cuadernos de evaluacion para medir CER/WER con la misma metodologia del autor (contraste estirado, decodificacion greedy).

## Benchmarks y rendimiento

| Metrica | Valor (dev: 3 paginas, 108 lineas) |
|---|---|
| CER | 0,2637 |
| WER | 0,7695 |

Condiciones: paginas de desarrollo con contraste estirado y decodificacion CTC greedy. No se han publicado resultados adicionales (por ejemplo MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para 5,3 M de parametros en precision completa; no disponible un desglose exacto.
- GPU recomendadas: cualquier GPU consumer (GTX serie 10 o superior, RTX 20/30/40) es suficiente; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier modelo moderno, e incluso en CPU.
- Opciones de despliegue: al ser un modelo safetensors de 5,3 M de parametros, requiere cargarlo con el codigo del autor (no se indica pipeline oficial en el Hub). Alternativas: PyTorch nativo, `safetensors` para carga, o exportacion a ONNX para despliegue en produccion.
- Latencia y throughput estimados: no disponibles; el coste es despreciable frente a modelos LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn... (este modelo) | 5,33 M | No disponible | OCR/HTR hebreo (lineas) | MIT | Hugging Face |
| CRNN clasico (Shi et al., 2015) | Decenas de millones asistidos | No disponible | OCR de texto impreso | Investigacion / var | No disponible como repo concreto |
| Tesseract 5 (LSTM) | No disponible | No disponible | OCR multi-idioma | Apache 2.0 | GitHub |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | 128 tokens | OCR/HTR de texto | MIT | Hugging Face |

No disponible una comparativa cuantitativa con estos modelos sobre el mismo conjunto de evaluacion Pinkas.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado especificamente sobre escritura hebrea de Pinkas; su rendimiento fuera de ese dominio o estilo caligrafico no esta validado.
- CER 0,2637 y WER 0,7695 en desarrollo indican una calidad preliminar; requiere revision humana en contextos de produccion.
- Riesgo de alucinacion menor al tratarse de un modelo OCR, pero existen errores de sustitucion, insercion y borrado de caracteres inherentes al CTC greedy.
- No se especifican idiomas soportados formalmente ni datos de composicion detallada del dataset.
- Licencia MIT: permite uso comercial y modificaciones, pero las condiciones del dataset Pinkas (CC-BY-4.0) exigen atribucion a Rabaev, Kurar Barakat y El-Sana.
- No se ha publicado pipeline oficial en el Hub; el integrador debe replicar el codigo de inferencia del autor.
- No apto para texto impreso general ni para otros idiomas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed43
- Dataset sintetico referenciado en la model card: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, CC-BY-4.0): referenciado en la model card como "Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019"
- Repositorio del autor (no se proporciona URL concreta en la informacion disponible)

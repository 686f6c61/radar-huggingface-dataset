# cyttic/exp42-crnn-p0augft-aug-k12p

## Resumen

`exp42-crnn-p0augft-aug-k12p` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental `exp42`. Está especializado en la lectura de líneas manuscritas del conjunto de datos Pinkas, un corpus histórico en hebreo publicado en Zenodo en 2019 (CC-BY-4.0). El modelo se obtiene mediante ajuste fino (*finetune*) a partir del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y 326 líneas reales extraídas de 12 páginas adaptadas.

El modelo tiene 5.329.926 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ligeros (del orden de 5 millones de parámetros), adecuado para inferencia en CPU o en GPU de consumo. Su relevancia es acotada: se trata de un artefacto de investigación reciente (creado el 5 de diciembre de 2026 y actualizado el 17 de diciembre de 2026) con cero descargas y cero *likes*, orientado a experimentación reproducible sobre OCR de manuscritos históricos y, en particular, a medir el efecto de la aumentación de datos en tiempo de entrenamiento (`pinkas_augment.py`).

La única métrica publicada corresponde al conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación voraz): CER 0.1206 y WER 0.4033. No hay información sobre longitud de contexto, idiomas declarados ni pipeline de la biblioteca Transformers, por lo que su uso práctico requiere inspeccionar el repositorio y el archivo `results.json` para reconstruir el preprocesado y la integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; tipo de capa recurrente no disponible |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es Mixture of Experts) |
| Longitud de contexto | no disponible (modelo de lectura linea a linea con CTC; no es un modelo de lenguaje autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset de entrenamiento (Pinkas) es de manuscrito hebreo historico |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`); acompanado de `results.json`, `dev_predictions.tsv` y registro de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN (Convolutional Recurrent Neural Network) con salida CTC, el estandar de facto para reconocimiento de texto manuscrito a nivel de linea: un extractor convolucional procesa la imagen de la linea, una o varias capas recurrentes modelan la secuencia de rasgos y una capa de salida con decodificacion CTC produce la transcripcion. La model card no detalla el numero de capas convolucionales ni el tipo de celda recurrente (LSTM o GRU), ni la dimension de los estados ocultos; esa informacion no esta disponible.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con 326 lineas reales de Pinkas procedentes de 12 paginas adaptadas, con semilla 42 y aumentacion de datos activada (`exp42_pinkas/pinkas_augment.py`). No se declara el numero de tokens, epocas, tasa de aprendizaje ni si existio una fase posterior de ajuste con refuerzo o preferencias; en un modelo CTC de OCR ese tipo de objetivo no aplica habitualmente. Los datos de Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0).

Los resultados en desarrollo se obtuvieron con 3 paginas (108 lineas) sometidas a un estirado de contraste (*contrast-stretched*) y decodificacion voraz, lo que da CER 0.1206 y WER 0.4033. La brecha entre CER y WER es consistente con errores en palabras o tokens multi-caracter, y conviene tratarla con cautela porque el conjunto de evaluacion es muy reducido (108 lineas).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (OCR/HWR de linea completa) mediante decodificacion CTC.
- Transcripcion de lineas manuscritas del corpus historico Pinkas.
- Funcionamiento sobre imagenes con estirado de contraste, segun la configuracion empleada en evaluacion.
- Generacion de predicciones por linea, exportables a TSV (`dev_predictions.tsv`), lo que facilita la comparacion y el analisis de errores.
- No se ha documentado soporte de *tool calling*, function calling, comportamiento de agente, razonamiento multi-paso, modo de razonamiento extendido, vision general ni audio.
- Capacidad multilingue: no disponible; los metadatos del Hub no declaran idiomas y el entrenamiento es especifico de Pinkas.

## Casos de uso

- Transcripcion de manuscritos historicos en hebreo: aplicar el modelo linea a linea sobre imagenes segmentadas de documentos del corpus Pinkas, con preprocesado de estirado de contraste, para obtener transcripciones comparables con un CER de referencia del 12 %.
- Digitalizacion de archivos con segmentacion previa: integrar el modelo en un pipeline donde un detector de lineas extrae recortes y el CRNN CTC produce el texto, aprovechando su tamano de 5,3 millones de parametros para ejecutarse en CPU.
- Investigacion en aumentacion de datos: el checkpoint sirve como punto de control reproducible (semilla 42, `train log` incluido) para medir el efecto de `pinkas_augment.py` frente a los experimentos base de la serie `exp42`.
- Analisis de errores en OCR: usar `dev_predictions.tsv` y `results.json` para trazar discrepancias CER 0.1206 / WER 0.4033 por linea y guiar futuros ajustes finos.
- Evaluacion comparativa de arquitecturas CRNN: como referencia ligera para contrastar variantes de lectura CTC con el mismo conjunto de desarrollo (3 paginas, 108 lineas).
- Prototipado en entornos limitados: al ser un modelo de ~5 M de parametros y pesar 0,0 GB en el repositorio, es viable cargarlo en portatiles o entornos sin GPU para pruebas exploratorias de OCR de linea.

## Benchmarks y rendimiento

| Metrica | Conjunto | Condiciones | Valor |
|---|---|---|---|
| CER | Dev: 3 paginas, 108 lineas | Estirado de contraste, decodificacion voraz | 0.1206 |
| WER | Dev: 3 paginas, 108 lineas | Estirado de contraste, decodificacion voraz | 0.4033 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible; esos benchmarks no son aplicables a un modelo CRNN de OCR. Tampoco se ha publicado comparativa contra modelos base de la serie `exp42`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 5.329.926 parametros, los pesos en punto flotante de 32 bits ocupan aproximadamente 21 MB, y en 16 bits unos 11 MB; el pico de memoria real dependera de la resolucion de las imagenes de entrada y de la salida, que no se documentan.
- GPU recomendadas: no disponible. Por su tamano, el modelo es compatible con cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso con CPU.
- Cabe en GPU de consumo: si, dada la huella de pesos del orden de decenas de megabytes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje autoregresivos y no a OCR CTC). El despliegue previsible sería cargar `model.safetensors` con PyTorch o un framework equivalente y ejecutar el bucle de decodificacion CTC; los detalles no estan disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-k12p` | 5.329.926 | no disponible | CER 0.1206 / WER 0.4033 en dev (108 lineas) | cc-by-nc-sa-4.0 | Hub de Hugging Face, 0 descargas |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face |
| Otros modelos OCR/HWR de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos en la informacion proporcionada; la comparativa solo puede referenciar el checkpoint base de la misma serie.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; cualquier uso derivado debe compartirse con la misma licencia y reconocimiento.
- El conjunto de evaluacion es muy reducido (3 paginas, 108 lineas), por lo que CER 0.1206 y WER 0.4033 tienen alta varianza y no garantizan el rendimiento en datos externos.
- El WER (0.4033) es sustancialmente mayor que el CER, lo que indica errores frecuentes en palabras completas; no es apto para transcripcion automatica sin revision humana.
- El entrenamiento se limita a 326 lineas reales de Pinkas con aumentacion: riesgo de sobreajuste y de escasa generalizacion a otros corpus, escribas o resoluciones.
- La evaluacion exige estirado de contraste y decodificacion voraz; no se documenta el comportamiento con otros preprocesados ni con decodificacion por haz.
- No hay informacion sobre sesgos, idiomas soportados ni robustez frente a ruido, iluminacion o rotaciones.
- Sin pipeline declarado en el Hub (`pipeline: no disponible`) ni documentacion de integracion: habra que inspeccionar el repositorio para conocer la firma de entrada y el postprocesado.
- Riesgo de alucinacion en sentido estricto bajo: en CTC el modelo emite una transcripcion a partir de la imagen, pero puede producir caracteres plausibles ausentes en el original, especialmente en zonas de bajo contraste.
- Registro de actividad nulo (0 descargas, 0 likes) y creacion muy reciente: no existe validacion de terceros ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo, 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la informacion disponible.
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (`train log`).
- Script de aumentacion citado: `exp42_pinkas/pinkas_augment.py` (ubicacion no disponible).

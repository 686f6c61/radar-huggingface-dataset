# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44` es un sistema de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. No es un modelo de lenguaje generativo: se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, disenada para transcribir lineas de texto manuscrito a partir de imagenes. Sigue el estilo de la libreria PyLaia, con cinco bloques convolucionales seguidos de una BiLSTM de tres capas.

El modelo se ha entrenado sobre la particion `cyttic/hhd-optionb-split`, en la configuracion `lc_wgsaug_n1000_s44` (curva de aprendizaje con 1000 lineas de entrenamiento de 74 escritores), con semilla 44 y partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Su relevancia es acotada: es un experimento de investigacion sobre el efecto del tamano del conjunto de entrenamiento (curva de aprendizaje) en HTR, no un modelo de proposito general.

Con 5.329.926 parametros, es un modelo muy pequeno y ligero, disenado para ejecutarse en CPU o en GPUs de gama baja. Su interes practico esta en la transcripcion de documentos historicos o manuscritos digitalizados, no en tareas de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una capa de salida con CTC (*Connectionist Temporal Classification*) para alinear la secuencia de caracteres sin necesidad de segmentacion previa. Es el esquema tipico de PyLaia, orientado a lineas de texto, no a paginas completas.

El entrenamiento se realizo sobre la particion HHD Option-B, con 1000 lineas de entrenamiento provenientes de 74 escritores (subconjuntos anidados de escritores, con `SUBSET_SEED` 42). Se partio del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se aplico aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). La mejor epoca fue la 62 sobre el 20 % fijo de escritores de desarrollo, sin fase 2. En test (955 lineas, decodificacion greedy, entrada con estiramiento de contraste) obtuvo CER 0.0851 y WER 0.3626.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (transcripcion a texto).
- Decodificacion CTC con alineamiento implicito, sin segmentacion previa de caracteres.
- Aumento de datos aplicado durante el entrenamiento (estiramiento de contraste en inferencia).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se documenta el alfabeto ni el idioma del corpus).
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Transcripcion de manuscritos historicos: el modelo puede procesar lineas de documentos digitalizados y producir transcripciones, adecuado por su arquitectura CRNN+CTC disenada especificamente para lineas manuscritas.
- Digitalizacion de archivos con escritores conocidos: al haberse entrenado sobre un conjunto acotado de escritores, es util para evaluar el rendimiento en dominios de escritura similares.
- Investigacion sobre curvas de aprendizaje en HTR: sirve como punto de referencia para estudiar como escala el CER con el numero de lineas de entrenamiento (1000 lineas, 74 escritores).
- Prototipado de pipelines de OCR manuscrito: su tamano reducido (5,3 M de parametros) permite integrarlo en entornos con recursos limitados.
- Evaluacion comparativa de aumento de datos: el checkpoint permite reproducir experimentos con y sin aumento (pinkas_augment).
- Analisis de errores en transcripcion: los archivos `test_predictions.tsv` y `results.json` facilitan la inspeccion de fallos por linea.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER | 0.0851 |
| WER | 0.3626 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo de 5,3 M de parametros; por debajo de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU e incluso en CPU.
- Opciones de despliegue: no se documentan en la model card; al ser un CRNN estilo PyLaia, lo habitual seria usar la propia libreria PyLaia o un runtime de PyTorch. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, otros sistemas HTR del ecosistema PyLaia comparten arquitectura CRNN+CTC, pero no se aportan cifras para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo | 5.329.926 | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en HTR: no es un modelo de lenguaje y no debe usarse para generacion de texto, codigo o razonamiento.
- Entrenado con solo 1000 lineas de 74 escritores: probablemente generaliza mal a escritores y dominios no vistos.
- El WER (0.3626) es notablemente alto en comparacion con el CER, lo que sugiere errores a nivel de palabra que pueden afectar a transcripciones que requieran exactitud.
- No se documenta el idioma ni el alfabeto del corpus de entrenamiento; el uso fuera de ese dominio es incierto.
- Riesgo de alucinacion: en modelos CTC la salida esta restringida al vocabulario de caracteres, pero pueden aparecer sustituciones y omisiones sistematicas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin pipeline declarado ni descargas registradas: no hay evidencia de uso en produccion ni validacion externa.
- El repositorio tiene un tamano de 0.0 GB reportado, lo que puede indicar que los pesos no estan completamente subidos o que el dato no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44
- Particion de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k

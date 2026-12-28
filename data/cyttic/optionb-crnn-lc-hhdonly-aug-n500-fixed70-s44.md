# cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-fixed70-s44` es un modelo de reconocimiento de texto manuscrito (HWR/OCR de linea) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC y decodificacion greedy, orientada a la lectura de lineas de texto manuscrito. El nombre del checkpoint indica su pertenencia a un estudio de curvas de aprendizaje (*learning curve*) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), con 500 lineas de entrenamiento procedentes de 29 escritores y una semilla fija (seed 44).

El modelo se entrena desde cero con 5 bloques convolucionales y una BiLSTM de 3 capas de estilo PyLaia, y publica resultados de test sobre 955 lineas: CER de 0,1426 y WER de 0,5535 en decodificacion greedy con entrada contrastada. Su relevancia es acotada pero util: documenta el rendimiento de un CRNN CTC en un regimen low-resource (500 lineas, ~29 escritores, sobre 5,3 millones de parametros), con datos de augmentacion activados (`exp42_pinkas/pinkas_augment.py`) y resultados trazables en `results.json` y `test_predictions.tsv`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (solo safetensors) |
| Idiomas soportados | no disponibles (datos de escritura HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

CRNN de reconocimiento de texto manuscrito con 5 bloques convolucionales para extraccion de caracteristicas visuales y una BiLSTM de 3 capas que modela la secuencia; la salida se produce con CTC y se decodifica en modo greedy. El modelo sigue el patron de PyLaia (formato de arquitectura usado en la libreria homonima de lectura de documentos historicos) y se entrena desde cero, sin pesos preentrenados.

Los datos corresponden al split HHD Option-B (`cyttic/hhd-optionb-split`). El regimen de entrenamiento es una curva de aprendizaje con 500 lineas de entrenamiento pertenecientes a 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 42), un calendario fijo de 70 epocas hasta el modelo final y sin usar los escritores de dev. La augmentacion de datos estaba activa (`exp42_pinkas/pinkas_augment.py`) y la evaluacion de test emplea entrada con contraste estirado y decodificacion greedy. No se documenta RLHF ni DPO; este es un modelo supervisado de vision-texto, no un LLM.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (OCR/HWR) con salida CTC.
- Decodificacion greedy sobre secuencias de caracteres.
- Procesamiento de imagenes con contraste estirado.
- Entrenamiento asistido por augmentacion (activada en este run).
- No se documentan capacidades de tool calling, agentes, razonamiento, matematicas ni dialogo.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision general, audio).

## Casos de uso

- Transcripcion de manuscritos historicos en proyectos de humanidades digitales: el modelo transcribe lineas de imagen de texto manuscrito y permite integrarlo en pipelines de digitalizacion junto con PyLaia o herramientas compatibles.
- Reproduccion de experimentos de curvas de aprendizaje low-resource: el repo incluye `results.json`, `test_predictions.tsv` y los logs de entrenamiento, lo que permite comparar el efecto de aumentar datos o escritores en un CRNN CTC fijo.
- Baseline de bajo coste (5,3 millones de parametros) para validar un pipeline de OCR antes de invertir en fine-tuning con mas datos.
- Deteccion de errores de reconocimiento en prototipos: el WER de 0,5535 y el CER de 0,1426 sirven como referencia para calibrar umbrales de aceptacion.
- Investigacion sobre augmentacion e impacto de escritores: el run es replicable con seed 44 y `SUBSET_SEED` 42.
- Generacion de datos etiquetados de prueba: `test_predictions.tsv` permite inspeccion y depuracion manual de predicciones.
- Enseñanza/practica de OCR con CRNN+CTC: modelo pequeño, entrenable en hardware modesto, con huella de datos clara.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor |
|---|---|---|
| HHD Option-B test (955 lineas, greedy, entrada contrastada) | CER | 0,1426 |
| HHD Option-B test (955 lineas, greedy, entrada contrastada) | WER | 0,5535 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible; este modelo no es un LLM de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25-60 MB para pesos en fp32 (5,33 M de parametros); con safetensors en fp32 el repo es de ~21 MB.
- GPU recomendadas: no disponible especificamente; por tamano, cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) y CPU son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU o en CPU.
- Opciones de despliegue: no disponible datos de vLLM, llama.cpp u Ollama (no es un LLM); contiene `model.safetensors`, por lo que el despliegue requiere el codigo de inferencia del autor o un wrapper compatible (PyLaia/CRNN+CTC).
- Latencia y throughput: no disponibles.
- Nota: el tamaño del repo aparece como 0.0 GB en los metadatos; el calculo de VRAM es una estimacion basada en el numero de parametros y no debe tomarse como dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s44 | 5,33 M | no aplica | CER 0,1426 / WER 0,5535 (HHD Option-B test) | MIT | Hugging Face (`cyttic`) |
| Modelos PyLaia oficiales | no disponible | no aplica | no disponible | no disponible | repositorios PyLaia |
| Otros runs del mismo estudio (`cyttic`, curvas de aprendizaje) | no disponible | no aplica | no disponible | MIT (segun repo) | Hugging Face (`cyttic`) |

No hay modelos comparables documentados en la informacion proporcionada mas alla de la propia familia de experimentos del autor.

## Limitaciones y advertencias

- Entrenado con solo 500 lineas de 29 escritores: generalizacion limitada a otras manos, dominios o resoluciones.
- WER alto (0,5535): no apto para produccion sin fine-tuning o aumento de datos.
- Resultados de test obtenidos con entrada contrastada y decodificacion greedy; no se documentan otras configuraciones.
- Idiomas no especificados; no asumir soporte multilingue.
- No es un LLM: no soporta tool calling, agentes, razonamiento ni contexto conversacional.
- Licencia MIT: uso comercial permitido siempre que se conserve el aviso de copyright; revisar la atribucion al autor.
- Sesgos: no documentados por el autor; al provenir de un conjunto de escritores concreto, los sesgos de escritura y estilo pueden ser importantes.
- No se han publicado evaluaciones de robustez, calibracion ni latencia; validar en el dominio objetivo antes de cualquier uso.
- Etiquetas think: no aplica; la model card no las menciona.
- Caveat de reproducibilidad: no se documenta la version de dependencias ni el codigo exacto de inferencia en el repo; la trazabilidad depende de `results.json` y los logs.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s44
- Split de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Autor: https://huggingface.co/cyttic
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion disponible.

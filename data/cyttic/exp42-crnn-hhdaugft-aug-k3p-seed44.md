# cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-k3p-seed44` es un punto de control experimental (checkpoint) de un modelo CRNN (red neuronal convolucional recurrente) con decodificacion CTC para lectura de lineas de texto manuscrito, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, entrenado sobre 83 lineas reales del Pinkas Dataset repartidas en 3 paginas de adaptacion.

El modelo pertenece a la familia de experimentos "Pinkas pilot (exp42)" del autor y su proposito es la transcripcion automatica de lineas de manuscrito historico (documentos hebreos del dataset Pinkas). Los resultados reportados por el autor son CER 0,2024 y WER 0,6080 sobre 3 paginas de desarrollo (108 lineas, con contraste estirado y decodificacion greedy). Los pesos suman aproximadamente 5,33 millones de parametros en formato safetensors.

Su relevancia es limitada a un nicho muy concreto: investigacion en reconocimiento de texto manuscrito (HTR) sobre el dominio Pinkas, con una licencia no comercial y una ficha muy escasa en metadatos. No hay informacion publicada sobre arquitectura detallada, idiomas, cuantizacion ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (acompanado de results.json, dev_predictions.tsv y train log) |
| Semilla de entrenamiento | 44 |
| Modelo base | cyttic/optionb-crnn-hhdonly-aug-s42 |
| Volumen de datos de ajuste | 83 lineas reales de Pinkas, 3 paginas de adaptacion |
| Conjunto de desarrollo | 3 paginas, 108 lineas |
| Aumento de datos en entrenamiento | activo (exp42_pinkas/pinkas_augment.py) |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con cabeza CTC: una red convolucional extrae caracteristicas de la imagen de la linea manuscrita y una capa recurrente modela la secuencia antes de la decodificacion CTC. No se detalla en la informacion disponible el numero de capas, el tipo exacto de celula recurrente (LSTM, GRU) ni las dimensiones de los mapas de caracteristicas. El numero de parametros (5.329.926) es coherente con un CRNN compacto orientado a reconocimiento de lineas de texto.

El entrenamiento consiste en un ajuste fino a partir de `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, usando 83 lineas reales del Pinkas Dataset en 3 paginas de adaptacion. Se aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se informa del numero de tokens de entrenamiento (no aplica en el sentido habitual, al ser un modelo de vision), de si hubo etapas de ajuste por retroalimentacion o preferencias, ni de innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre lineas de imagen, mediante decodificacion CTC.
- Entrenamiento y evaluacion especificos para el dominio Pinkas (documentos manuscritos historicos).
- Aumento de datos integrado en el entrenamiento (script `pinikas_augment.py`).
- Decodificacion greedy documentada en la evaluacion de desarrollo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni multilingueismo general.
- No se especifica soporte de function calling ni de razonamiento en multiples pasos.

## Casos de uso

- Transcripcion de lineas manuscritas del dominio Pinkas: el modelo toma una imagen de linea y devuelve la secuencia de caracteres prevista por la cabeza CTC, con CER 0,2024 sobre las 3 paginas de desarrollo indicadas por el autor.
- Investigacion experimental en HTR: sirve como punto de partida reproducible (semilla 44, modelo base identificado) para comparar el efecto del aumento de datos y de ajustes de dominio sobre el dataset Pinkas.
- Evaluacion comparativa de semillas: al ser un run concreto (`seed44`), permite medir la varianza de entrenamiento frente a otros runs del mismo autor con otras semillas y configuraciones k3p.
- Adaptacion de modelos HTR a pequenos conjuntos de dominio: 83 lineas de adaptacion ilustran un escenario de ajuste fino con datos muy limitados para documentos de archivo.
- Punto de partida para posters de transcripcion a nivel de linea en archivos historicos: la salida CTC puede integrarse en un pipeline de OCR/HTR que segmente paginas en lineas y transcriba cada una.
- Docencia y laboratorio en reconocimiento de secuencias: el modelo y los artefactos (results.json, dev_predictions.tsv, train log) facilitan practicas sobre decodificacion CTC y metrica CER/WER.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,2024 |
| WER | 0,6080 |
| Lineas de desarrollo | 108 |
| Paginas de desarrollo | 3 |
| Decodificacion | greedy |
| Preprocesado | contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares. No se han encontrado datos de conjuntos de prueba distintos al de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros en punto flotante de 32 bits los pesos ocupan aproximadamente 21 MB, y en 16 bits unos 11 MB, por lo que cabe con holgura en cualquier GPU de consumo y en CPU. Las activaciones dependen del tamano de la imagen de entrada, que no se especifica.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente, incluida una GTX 1050 o una iGPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 2060, RTX 3050, RTX 4090 o superiores, y previsiblemente incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan; el formato safetensors sugiere su uso con PyTorch, aunque el codigo de inferencia no esta publicado en la ficha. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CRNN-CGC de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. Un antecedente directo dentro del mismo autor es `cyttic/optionb-crnn-hhdonly-aug-s42`, del que este modelo es un finetune, pero no se dispone de sus metricas publicadas en esta ficha.

| Modelo | Parametros | Contexto | CER/WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k3p-seed44 | 5.329.926 | no disponible | CER 0,2024 / WER 0,6080 (dev) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | referenciado como base |
| Otros modelos HTR de Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial; cualquier uso derivado debe compartirse bajo la misma licencia y con atribucion.
- El modelo se ha ajustado con solo 83 lineas de 3 paginas, por lo que el sobreajuste y la escasa generalizacion a otras paginas o estilos son riesgos altos.
- El WER de 0,6080 en desarrollo indica una tasa alta de palabras erroneas; la idoneidad para produccion sin revision humana es muy baja.
- Ausencia de datos sobre idiomas: no se puede afirmar que soporte otros idiomas o alfabetos distintos del del dominio Pinkas.
- No se documentan sesgos; al entrenarse con un unico corpus historico, hereda los sesgos de dominio y de estilo de ese dataset.
- Riesgo de alucinacion en el sentido de transcripciones erroneas no detectables: la salida CTC puede producir caracteres plausibles pero incorrectos sin indicacion de confianza.
- La ficha no especifica la API de inferencia, el preprocesado exacto ni las dimensiones de entrada esperadas, lo que dificulta la reproduccion.
- Metadatos incompletos: 0 descargas, 0 likes, sin pipeline declarado, sin etiquetas de idioma; el repositorio figura con tamano 0.0 GB, lo que puede indicar que los pesos no estan realmente alojados o que el calculo de tamano no se ha actualizado.
- El numero de parametros de los pesos completos del Hub (5.329.926) debe verificarse al descargar el archivo safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44 (URL proporcionada: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44)
- Modelo base referenciado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se ha proporcionado el enlace directo; buscar en Zenodo por "The Pinkas Dataset"
- Paper del dataset: no disponible en la informacion proporcionada
- Repositorios de codigo o demos: no disponibles en la informacion proporcionada

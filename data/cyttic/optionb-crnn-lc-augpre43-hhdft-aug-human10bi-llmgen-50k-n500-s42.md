# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s42

## Resumen

Este modelo es un lector de lineas de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado con el framework de estilo PyLaia (5 bloques convolucionales seguidos de una BiLSTM de 3 capas). Lo desarrolla el usuario `cyttic` y se publica bajo licencia MIT en Hugging Face. Su proposito no es la generacion de lenguaje, sino el reconocimiento optico de escritura manuscrita (HTR) a nivel de linea completa: transformar una imagen de una linea de texto manuscrito en su transcripcion.

El checkpoint pertenece a un experimento de curva de aprendizaje: se ha entrenado con tan solo 500 lineas procedentes de 29 escritores, tomadas del split `cyttic/hhd-optionb-split` (HHD Option-B), partiendo de un modelo preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43`). El mejor epoch fue el 54, evaluado sobre un 20 % fijo de escritores de desarrollo y sin fase 2 de ajuste. Sobre el conjunto de test (955 lineas, decodificacion greedy y entrada con estirado de contraste) obtiene CER 0,1002 y WER 0,4205.

El modelo cuenta con 5.329.926 parametros y los pesos se distribuyen en formato `safetensors`. Se trata de un artefacto de investigacion de tamano muy reducido, pensado para estudiar el comportamiento de un sistema HTR en regimen de datos escasos, con aumentacion de datos activada en tiempo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: modelo de vision a secuencia para lineas de imagen; longitud de secuencia dependiente de la imagen, no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el autor no los declara; depende del conjunto de datos HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `results.json`, `test_predictions.tsv` y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de reconocimiento de texto manuscrito: una pila de 5 bloques convolucionales que reduce la imagen de la linea a un mapa de caracteristicas, seguida de una BiLSTM de 3 capas que modela el contexto secuencial en ambas direcciones. La salida se decodifica mediante perdida y decodificacion CTC, por lo que el modelo no necesita alineaciones caracter a caracter entre imagen y transcripcion. Es el esquema tipico de PyLaia, orientado a lineas de texto y no a documentos pagina completa.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y utiliza unicamente 500 lineas de 29 escritores del split HHD Option-B (`cyttic/hhd-optionb-split`), con subconjuntos anidados de escritores seleccionados con `SUBSET_SEED 42`. Se aplico aumentacion de datos en entrenamiento (script `exp42_pinkas/pinkas_augment.py`), con un esquema de nombre que sugiere aumentacion geometrica y de color/pinkas, aunque el detalle exacto de las transformaciones no esta disponible en la model card. El mejor checkpoint corresponde al epoch 54 sobre el 20 % fijo de escritores de desarrollo, sin fase 2 de refinement. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de linea (HTR): convierte una imagen de linea de texto en una secuencia de caracteres mediante CTC.
- Decodificacion greedy sobre la salida de la BiLSTM; el autor no documenta decodificacion beam search ni modelo de lenguaje externo.
- Evaluacion cuantitativa mediante CER (caracter error rate) y WER (word error rate).
- Funciona con preprocesado de entrada especifico: el resultado reportado se obtiene con estirado de contraste en la imagen de entrada.
- No ofrece generacion de texto libre, razonamiento, codigo, matematicas, tool calling, modo agente, vision general ni audio: es un modelo especializado exclusivamente en transcripcion de imagenes de lineas.
- Capacidades multilingues: no disponibles; dependen del corpus HHD y no se documentan.

## Casos de uso

- Transcripcion de colecciones historicas digitalizadas: dado un corpus de lineas manuscritas segmentadas (por ejemplo, documentos de archivo), el modelo produce transcripciones automaticas para indexacion y busqueda, con la ventaja de su licencia MIT y su bajo coste computacional.
- Estudio de regimen de datos escasos: investigar como evoluciona el CER de una CRNN con solo 500 lineas y 29 escritores permite estimar cuanto etiquetado manual hace falta para alcanzar un umbral de calidad dado.
- Linea base para nuevos experimentos HTR: al ser un checkpoint pequeno y reproducible (semilla 42, 5,3 M de parametros), sirve como referencia contra la que medir modelos HTR mas grandes o con mas datos.
- Generacion de pseudoetiquetas: el resultado (CER 0,1002 en test) puede usarse para preetiquetar de forma automatica un gran volumen de lineas manuscritas antes de una revision humana, reduciendo coste de anotacion.
- Integracion en un pipeline de digitalizacion con preprocesado de contraste: el modelo reporta mejor resultado con estirado de contraste, por lo que encaja en una cadena fija de normalizacion de imagen y transcripcion para documentos homogeneos.
- Validacion de herramientas de aumentacion de datos: comparar el efecto de distintas politicas de aumentacion sobre escritores nuevos comparando este checkpoint con variantes del mismo experimento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con estirado de contraste):

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1002 | Test de 955 lineas, greedy, contraste estirado |
| WER | 0,4205 | Test de 955 lineas, greedy, contraste estirado |
| Mejor epoch | 54 | 20 % fijo de escritores de desarrollo, sin fase 2 |

No se han publicado resultados de otros benchmarks en la informacion disponible ni comparativas directas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 5,3 M de parametros, el peso en memoria es de decenas de MB (unos 21 MB en FP32); la VRAM real la domina el tamano maximo de la imagen de linea procesada en los mapas convolucionales, estimado en menos de 1 GB en GPU o incluso ejecucion en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 10xx, RTX 20xx/30xx/40xx) o incluso CPU multinucleo es suficiente por el reducido tamano del modelo.
- Cabe en GPU consumer sin ninguna restriccion practica; tambien en entornos sin GPU.
- Opciones de despliegue: no disponibles en la model card a nivel de runtime; al ser una CRNN estilo PyLaia con pesos `safetensors`, el despliegue natural requiere el entorno PyLaia/Laia de lectura y decodificacion CTC, no estan documentados vLLM, llama.cpp ni Ollama (no son aplicables a este formato de modelo).
- Latencia y throughput: no disponibles. Dado el tamano, la latencia por linea deberia ser de milisegundos en GPU y del orden de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre43 (este modelo) | 5,33 M | no aplica | CER 0,1002 / WER 0,4205 en test de 955 lineas | MIT | Hugging Face, 0 descargas, 0 likes |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43 (preentrenado de partida) | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado en la model card) |
| Modelos HTR genericos tipo TrOCR / Kraken | no disponible en la informacion proporcionada | no aplica | no disponible | varian (MIT, Apache-2.0, otras) | publicos en Hugging Face/GitHub |

La comparativa cuantitativa con alternativas no puede elaborarse con los datos disponibles; los nombres de modelos de referencia se citan solo por categoria y no debe asumirse ninguna cifra de rendimiento.

## Limitaciones y advertencias

- El checkpoint se ha entrenado con solo 500 lineas de 29 escritores, por lo que su generalizacion a escritores, estilos y dominios no representados es incierta.
- El WER (0,4205) es alto frente al CER (0,1002): la transcripcion a nivel de caracter es razonable, pero la exactitud por palabra es limitada y puede propagar errores en busqueda por texto.
- Depende de un preprocesado especifico (estirado de contraste) para obtener las cifras reportadas; sin el, el rendimiento puede degradarse.
- Es un modelo experimental de curva de aprendizaje (sin fase 2 y con 0 descargas y 0 likes en el Hub), no un sistema en produccion.
- No declara idiomas ni composicion del vocabulario soportado; caracteres fuera del conjunto de entrenamiento no seran transcritos correctamente.
- Riesgo de alucinacion en el sentido de inserciones o sustituciones de caracteres propios de CTC, especialmente en imagenes degradadas o con ruido.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni documenta el dataset de origen para evaluar riesgos de sesgo o de derechos sobre los datos manuscritos empleados.
- No se garantiza la estabilidad de la API de carga: el uso de un runtime PyLaia concreto no esta especificado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s42
- Split de datos citado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43

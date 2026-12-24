# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44

## Resumen

optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44 es un modelo de reconocimiento de escritura manuscrita a nivel de linea (line reader) basado en una arquitectura CRNN con decodificacion CTC, desarrollado por el usuario cyttic. Combina cinco bloques convolucionales con una BiLSTM de tres capas al estilo PyLaia, y se ha entrenado sobre el particionado HHD Option-B (`cyttic/hhd-optionb-split`) en el experimento `lc_wgsaug_n500_s44` con semilla 44.

El modelo es parte de un estudio de curva de aprendizaje: se ha ajustado con solo 500 lineas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores, `SUBSET_SEED 42`), partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. En el conjunto de test (955 lineas, decodificacion greedy con entrada con estiramiento de contraste) alcanza un CER de 0,1003 y un WER de 0,4169, con la mejor epoca en la 64 sobre el 20 % fijo de escritores de desarrollo y sin fase 2.

Su relevancia es metodologica: ofrece un punto de referencia reproducible para medir cuanto rendimiento se obtiene en reconocimiento de texto manuscrito con un presupuesto de datos muy reducido y un backbone pequeno (5,33 millones de parametros), asi como los pesos y las predicciones de test para auditar el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) y decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una CRNN clasica: un extractor de caracteristicas convolucional de cinco bloques procesa la imagen de la linea manuscrita, y la secuencia resultante se modela con una BiLSTM de tres capas que emite logits por fotograma, decodificados mediante CTC en modo greedy. El diseno sigue la convencion de PyLaia para reconocimiento HTR. El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split HHD Option-B.

El experimento corresponde a una curva de aprendizaje: 500 lineas de entrenamiento de 29 escritores seleccionados mediante subconjuntos anidados (`SUBSET_SEED 42`) y evaluacion sobre el 20 % fijo de escritores de desarrollo. La mejor epoca es la 64 y no se aplica fase 2. El autor indica que la aumentacion de datos en tiempo de entrenamiento esta activa (`exp42_pinkas/pinkas_augment.py`) y que la evaluacion en test usa entrada con estiramiento de contraste y decodificacion greedy. No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo tecnicas de RLHF/DPO (no aplicables a un modelo CTC de vision).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de lineas).
- Segmentacion implicita mediante CTC, sin necesidad de segmentar caracteres.
- Modelado de secuencia bidireccional con BiLSTM de 3 capas.
- Entrenamiento robusto con aumentacion de datos activa.
- Evaluacion estandarizada con CER y WER sobre un conjunto de test fijo (955 lineas).
- No disponible: soporte de tool calling, agentes, capacidades multilingues declaradas, vision generalista, audio o modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos manuscritos historicos: el modelo transcribe lineas de documentos escaneados y proporciona CER/WER medibles, lo que permite priorizar que lotes requieren revision humana.
- Estudio de curvas de aprendizaje en HTR: sirve como punto de referencia reproducible para comparar cuanto mejora un CRNN al aumentar el numero de lineas o escritores de entrenamiento.
- Prototipado de pipelines de transcripcion con presupuesto minimo de datos: con solo 500 lineas etiquetadas de 29 escritores se obtiene un CER de 0,1003, util para validar un flujo antes de invertir en anotacion masiva.
- Revision humana asistida: las predicciones de test incluidas (`test_predictions.tsv`) permiten analizar errores por escritor y disenar interfaces de correccion.
- Investigacion en adaptacion de dominio: al partir de un preentrenado y afinar con un subconjunto pequeno, es un caso de estudio de transferencia entre splits (HHD Option-B).
- Integracion en herramientas de anotacion semi-automatica: el modelo puede precargar transcripciones para que un paleografo las corrija, reduciendo el tiempo de etiquetado.
- Docencia y reproduccion experimental: la disponibilidad de pesos, logs y `results.json` facilita replicar el resultado con semilla 44.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1003 | Test de 955 lineas, greedy, entrada con estiramiento de contraste |
| WER | 0,4169 | Test de 955 lineas, greedy, entrada con estiramiento de contraste |
| Mejor epoca | 64 | 20 % fijo de escritores de desarrollo |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos (MMLU, HumanEval, GSM8K, etc. no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,33 millones de parametros el modelo es muy ligero y cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es mas que suficiente.
- Cabe en consumer GPU: si, practicamente en cualquier GPU consumer e incluso en CPU para lotes pequenos (estimacion basada en el numero de parametros, no en datos del autor).
- Opciones de despliegue: no disponible; al ser un modelo de vision con safetensors, requeriria un wrapper de inferencia compatible con la arquitectura CRNN/BiLSTM/CTC (por ejemplo, adaptando el codigo de entrenamiento del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44 | 5.329.926 | No aplica (line reader) | CER 0,1003 / WER 0,4169 en HHD Option-B test | CC-BY-NC-SA 4.0 | Hugging Face (`cyttic`) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | No disponible | No aplica | No disponible (es el preentrenado base) | No disponible | Hugging Face (`cyttic`) |
| Otras alternativas HTR (PyLaia, Kraken) | No disponibles en la informacion | No aplica | No disponibles | No disponibles | No disponibles |

La comparacion cuantitativa con otros modelos de la misma tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: un WER de 0,4169 indica que mas del 40 % de las palabras presentan al menos un error en el test; no es adecuado para transcripcion sin revision humana.
- Entrenado con solo 500 lineas de 29 escritores: alta probabilidad de sobreajuste a esos escritores y baja generalizacion a estilos no vistos.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus HHD y la seleccion de escritores pueden introducir sesgos de estilo, epoca o lengua.
- Riesgo de alucinacion: como modelo CTC puede emitir transcripciones plausibles pero incorrectas en lineas malas o con ruido; requiere validacion.
- Limitaciones de idioma: los idiomas soportados no estan declarados.
- Restriccion de licencia: CC-BY-NC-SA 4.0 prohibe el uso comercial y exige atribucion y compartir igual; cualquier producto comercial que use estos pesos incumple la licencia.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes y no declara pipeline de inferencia; conviene validar reproducibilidad y determinismo antes de integrarlo.
- El checkpoint proviene de un experimento de investigacion (curva de aprendizaje, semilla 44) y no de un entrenamiento final optimizado; el estado "mejor epoca 64, sin fase 2" debe tenerse en cuenta al comparar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.

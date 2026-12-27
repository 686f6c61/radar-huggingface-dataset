# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s44

## Resumen

`optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s44` es un modelo de reconocimiento de texto manuscrito en linea (_CRNN CTC line reader_) desarrollado por el usuario `cyttic`. Implementa una red convolucional recurrente (CRNN) con salida CTC al estilo de PyLaia, formada por 5 bloques convolucionales y un BiLSTM de 3 capas. El modelo se entrena sobre la particion HHD Option-B (`cyttic/hhd-optionb-split`) y corresponde al tramo experimental de la curva de aprendizaje con 100 lineas de entrenamiento procedentes de 11 escritores, semilla 44, dentro de la ejecucion `lc_wgsaug43_n100_s44`.

El modelo parte del preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). Se trata de un experimento de investigacion de escala reducida (5,3 M de parametros) cuyo proposito es medir el rendimiento en un regimen de datos escasos, no un modelo de produccion generalista. Su relevancia radica en la metodologia: cuantifica la curva de aprendizaje con subconjuntos anidados de escritores y publica predicciones de test y registros de entrenamiento para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo secuencial por linea de texto manuscrito) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de CRNN para reconocimiento de texto manuscrito en linea: una torre convolucional de 5 bloques que extrae caracteristicas de la secuencia de trazos y un BiLSTM de 3 capas que modela dependencias temporales, rematado por una cabeza CTC para alinear secuencia de entrada con transcripcion sin segmentacion explicita. El diseño se inspira en la implementacion de PyLaia.

El entrenamiento se realiza sobre la particion HHD Option-B con 100 lineas de entrenamiento de 11 escritores (subconjuntos anidados de escritores, SUBSET_SEED 42) y una validacion fija del 20 % de escritores de desarrollo. La mejor epoca fue la 29 y no se ejecuto fase 2. Se aplica aumento de datos durante el entrenamiento (prefijo `augpre43` del identificador, con `pinkas_augment.py`). En evaluacion con 955 lineas de test, decodificacion greedy y entrada con contraste estirado, se obtiene CER 0,1206 y WER 0,4905. No se especifican en la informacion disponible el numero total de tokens ni si se empleo RLHF o DPO (no aplica a un modelo CTC).

## Capacidades

- Reconocimiento de texto manuscrito en linea: transcribe secuencias de trazos a texto mediante decodificacion CTC greedy.
- Modelado secuencial de longitud variable gracias al BiLSTM de 3 capas.
- Ligera huella de parametros (5,3 M) que permite entrenamiento e inferencia en equipos modestos.
- Aumento de datos integrado en el flujo de entrenamiento (`pinkas_augment.py`).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentos de curva de aprendizaje en reconocimiento de escritura: reproducir la evaluacion con subconjuntos anidados de escritores y medir el impacto de reducir el numero de lineas de entrenamiento.
- Investigacion en reconocimiento de texto manuscrito en linea (HHD): como baseline CRNN CTC de escala reducida para comparar frente a arquitecturas transformer o modelos mas grandes.
- Validacion de tecnicas de aumento de datos: evaluar el efecto de `pinkas_augment.py` frente a entrenamientos sin aumento en el mismo split.
- Pruebas de robustez con datos de escritores no vistos: el split reserva un 20 % de escritores de desarrollo, adecuado para medir generalizacion a escritores nuevos.
- Prototipado en entornos con recursos muy limitados: con 5,3 M de parametros, la inferencia puede ejecutarse en CPU para demostraciones de transcripcion de lineas individuales.
- Benchmarking reproducible de pipelines CTC: los ficheros `results.json`, `test_predictions.tsv` y los registros de entrenamiento permiten auditorias de experimentos.
- Formacion e investigacion academica: ejemplo practico de arquitectura PyLaia-style con licencia MIT para fines docentes.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible corresponde al conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Conjunto | CER | WER |
|---|---|---|
| Test (955 lineas, greedy) | 0,1206 | 0,4905 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,3 M de parametros en fp32 el peso ocupa aproximadamente 21 MB, por lo que la inferencia es viable en memoria muy reducida.
- GPU recomendadas: no disponibles de forma especifica; cualquier GPU consumer es suficiente y la inferencia en CPU es practica.
- Cabe en GPUs de consumo (RTX 3060, RTX 4090, etc.) con amplio margen.
- Opciones de despliegue: al ser un CRNN CTC cadena PyLaia-style con pesos en safetensors, el despliegue dependera del framework original del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables concretos con datos verificables en la informacion proporcionada. Como alternativas de referencia del mismo paradigma (CRNN CTC para texto manuscrito en linea) pueden mencionarse los modelos base de PyLaia y arquitecturas CTC publicas similares, pero no se dispone de cifras comparativas homologadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s44 | 5.329.926 | no disponible | MIT | Hugging Face |
| Modelos PyLaia de referencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 100 lineas y 11 escritores: el WER en test es alto (0,4905), indicativo de errores frecuentes a nivel de palabra; no es adecuado para produccion sin reentrenamiento.
- Sesgos conocidos no disponibles; al tratarse de un conjunto tan pequeno de escritores, la generalizacion a otros estilos y caligrafias es incierta.
- Riesgo de alucinacion/degeneracion en decodificacion CTC: las secuencias pueden contener inserciones o sustituciones no presentes en la imagen, reflejadas en el CER de 0,1206.
- Limitaciones idiomaticas: no se especifican los idiomas soportados.
- Licencia MIT: permite uso comercial sin restricciones contractuales, pero el estado de investigacion del modelo desaconseja su despliegue directo en produccion.
- El modelo no incluye formato GGUF ni cuantizaciones publicadas; el soporte de despliegue dependera del codigo de inferencia original.
- Los resultados de test se recogen con una configuracion concreta (greedy, contraste estirado); otras condiciones de inferencia pueden variar el CER y el WER.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s44
- Split de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia citada en la model card)
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (ubicacion exacta no disponible)
- Perfil del autor: https://huggingface.co/cyttic

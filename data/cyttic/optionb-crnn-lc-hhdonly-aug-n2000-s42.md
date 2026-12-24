# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, de estilo PyLaia, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, entrenada desde cero para leer líneas de texto manuscrito. El repositorio contiene los pesos en formato `safetensors` junto con artefactos de evaluación (`results.json`, `test_predictions.tsv`) y los registros de entrenamiento.

El modelo se enmarca en un estudio de curva de aprendizaje (*learning curve*) sobre el conjunto `cyttic/hhd-optionb-split`: la ejecución `lc_hhdonly_n2000_s42` se entrenó con 2000 líneas procedentes de 177 escritores, seleccionados mediante subconjuntos anidados de escritores con semilla 42. La mejor época fue la 55 sobre el 20 % fijo de escritores de desarrollo, sin fase 2, y con aumento de datos activado durante el entrenamiento. En el conjunto de test (955 líneas, decodificación greedy y entrada con contraste estirado) obtuvo un CER de 0,0805 y un WER de 0,3462.

Su relevancia es acotada pero útil: sirve como punto de referencia reproducible para medir cuánto rinde una CRNN CTC clásica en HTR con un presupuesto de datos reducido y un particionado por escritor, algo habitual en proyectos de digitalización de manuscritos históricos. No es un modelo de propósito general: no genera texto libre, no razona y no soporta herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes de linea completa; no hay ventana de tokens definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de lectura de lineas: una torre convolucional de 5 bloques extrae un mapa de características a partir de la imagen de la linea manuscrita, y sobre esa secuencia se aplica una BiLSTM de 3 capas que modela el contexto temporal en ambos sentidos. La salida se decodifica con CTC en modo greedy, sin modelo de lenguaje externo ni corrección posterior. La configuración sigue la convención de PyLaia, un framework habitual en HTR sobre colecciones históricas.

El entrenamiento se hizo desde cero con 2000 lineas de 177 escritores del split `cyttic/hhd-optionb-split`, empleando subconjuntos anidados de escritores (SUBSET_SEED 42) para construir la curva de aprendizaje. El conjunto de desarrollo es un 20 % fijo de los escritores; no hay fase 2 y la mejor epoca fue la 55. Se aplico aumento de datos durante el entrenamiento (referenciado como `exp42_pinkas/pinkas_augment.py`). En evaluacion, la entrada se preprocesa con estiramiento de contraste. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset linea a linea ni el uso de RLHF o DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea mediante transcripcion secuencia a secuencia con CTC.
- Decodificacion greedy de la salida de la BiLSTM, sin lexicon ni modelo de lenguaje.
- Funcionamiento sobre imagenes preprocesadas con estiramiento de contraste; sensible al preprocesado de entrada.
- Entrenado sobre un subconjunto limitado de escritores (177), lo que restringe la variedad de estilos de escritura vistos.
- No soporta generacion de texto libre ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues documentadas; los idiomas soportados figuran como no disponibles.
- No dispone de modo de razonamiento (*thinking*), vision generalista, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas segmentadas de colecciones documentales; su entrenamiento por escritor permite medir la degradacion cuando llegan escribas no vistos, util para planificar campanas de etiquetado.
- Linea base en investigacion HTR: sirve como referencia cuantitativa (CER 0,0805 / WER 0,3462 con 2000 lineas) frente a la que comparar modelos entrenados con mas datos o arquitecturas mas modernas.
- Estudio de curvas de aprendizaje: al haberse entrenado con subconjuntos anidados de escritores y semilla fija, permite extrapolar cuantas lineas etiquetadas hacen falta para alcanzar un CER objetivo.
- Prototipado de pipelines de transcripcion de archivos: puede integrarse en un flujo que segmenta lineas, aplica estiramiento de contraste y pasa cada imagen por el modelo para obtener transcripciones preliminares que luego revisa un humano.
- Validacion de preprocesado: al depender la evaluacion del estiramiento de contraste, es util para comparar tecnicas de normalizacion de imagen en un corpus concreto.
- Docencia y reproduccion: el repositorio incluye logs y predicciones de test, lo que facilita reproducir el experimento en asignaturas o talleres de aprendizaje profundo aplicado a documentos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del propio conjunto de test:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0805 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER | 0,3462 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes HTR como IAM o RIMES) en la informacion disponible, ni comparaciones numericas con otros modelos del mismo autor o de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros en precision de 32 bits los pesos ocupan aproximadamente 21 MB, por lo que el consumo dominante sera el de las activaciones de los mapas convolucionales y la secuencia de la BiLSTM.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas GPU de consumo.
- Cabe en GPU de consumo: si, por el numero de parametros, aunque no se documenta el pico de memoria real ni el tamano de lote empleado.
- Opciones de despliegue: no disponibles en la model card; al ser pesos `safetensors` de una CRNN estilo PyLaia, el despliegue natural seria el propio framework PyLaia o una carga directa en PyTorch, no vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota: el tamano del repositorio figura como 0.0 GB en los metadatos del Hub, coherente con un modelo de 5,33 millones de parametros.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, las CRNN CTC de estilo PyLaia con 5 bloques convolucionales y BiLSTM son la familia habitual en HTR de manuscritos historicos, pero no hay cifras publicadas aqui para comparar parametros, contexto, rendimiento ni licencia con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s42` | 5.329.926 | no disponible | CER 0,0805 / WER 0,3462 en test propio (955 lineas) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; para produccion comercial no es apta sin permiso del autor.
- Entrenado con solo 2000 lineas de 177 escritores: la generalizacion a escribas y dominios no representados en ese subconjunto es incierta y previsiblemente peor.
- CER de 0,0805 y WER de 0,3462 implican que aproximadamente una de cada tres palabras del test contiene al menos un error; no es adecuado para transcripcion automatica sin revision humana.
- Depende del preprocesado (estiramiento de contraste) y de la segmentacion previa de lineas; cambios en ese flujo alteran los resultados.
- No dispone de modelo de lenguaje ni lexicon, por lo que los errores de CTC no se corrigen semanticamente.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento con alfabetos distintos al del corpus de entrenamiento.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero erroneas en pasajes degradados, inherente a la decodificacion CTC greedy sin verificacion.
- Repositorio sin descargas ni likes y con pipeline no definido: no hay evidencia de uso en produccion ni soporte del autor.
- Metadata incompleta: parametros activos, cuantizacion, latencia y contexto figuran como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s42
- Conjunto de datos referenciado en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia textual `cyttic/hhd-optionb-split`; no se ha verificado la URL)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.

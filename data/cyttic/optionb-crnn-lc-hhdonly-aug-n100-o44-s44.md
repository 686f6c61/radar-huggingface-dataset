# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-o44-s44` es un modelo de reconocimiento de texto sobre manuscrito (HTR, handwriting text recognition) desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con salida CTC, al estilo de PyLaia: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. El modelo se entrena desde cero y su objetivo experimenta es medir el rendimiento con un regimen de datos muy reducido: 100 lineas de entrenamiento procedentes de 7 escritores, dentro del split `cyttic/hhd-optionb-split`.

La nomenclatura del repositorio (`lc_hhdonly_n100_o44_s44`, seed 44) indica que forma parte de una curva de aprendizaje (learning curve) sobre el conjunto HHD Option-B, con subconjuntos anidados de escritores. El mejor checkpoint se alcanza en la epoca 47 sobre el conjunto fijo de 20% dev writers, sin fase 2. En el test (955 lineas, decodificacion greedy, entrada con contraste estirado) obtiene CER 0,2401 y WER 0,7616.

Su relevancia es metodologica mas que de estado del arte: sirve para caracterizar cuanto texto manuscrito necesita un CRNN-CTC tipo PyLaia antes de degradar, y como referencia reproducible para experimentos de low-resource HTR. Cuenta con unas 5,33 M de parametros de peso, licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision secuencial, procesa imagenes de linea, no secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los datos de entrenamiento proceden de un corpus de escritura manuscrita HHD; el idioma no se especifica en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de reconocimiento de lineas manuscritas: un backbone convolutional de 5 bloques extrae una secuencia de mapas de caracteristicas de la imagen de linea, y una BiLSTM de 3 capas modela las dependencias temporales antes de una capa CTC que produce la transcripcion. Es una arquitectura no autorregresiva: decodifica en una pasada (greedy en la evaluacion reportada) sin modelo de lenguaje externo.

El entrenamiento se realiza desde cero (`from scratch`) sobre `cyttic/hhd-optionb-split`, en el experimento `lc_hhdonly_n100_o44_s44`: 100 lineas de entrenamiento pertenecientes a 7 escritores, muestreadas con subconjuntos anidados de escritores (`SUBSET_SEED 44`, seed 44). Se mantiene un 20% fijo de escritores como dev y no se aplica fase 2. El mejor checkpoint corresponde a la epoca 47. Se activa aumento de datos (augmentation) segun `exp42_pinkas/pinkas_augment.py`. En test sobre 955 lineas, con entrada contrast-stretched y decodificacion greedy, el sistema registra CER 0,2401 y WER 0,7616. No se menciona entrenamiento por RLHF ni ajuste por refuerzo (no aplica a este tipo de tarea).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea: transcribe imagenes de lineas de escritura a texto.
- Modelado secuencial con BiLSTM de 3 capas y decodificacion CTC greedy.
- Entrenamiento reproducible en low-resource: 100 lineas y 7 escritores.
- Aumento de datos activado en entrenamiento (`pinkas_augment.py`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponibles (no se documentan).
- Capacidades especiales (vision, audio, thinking): vision sobre imagenes de texto; sin modo think, sin audio.

## Casos de uso

- Linea base de bajo recurso en investigacion HTR: utilizar este checkpoint como referencia en estudios de curva de aprendizaje para medir el efecto de reducir el numero de lineas y escritores en un CRNN-CTC.
- Validacion de pipelines PyLaia/CRNN: comprobar la integracion de safetensors + decodificacion CTC en flujos de evaluacion sobre conjuntos de test de 955 lineas.
- Experimentos de sensibilidad a apertura de contraste: el propio autor evalua con entrada contrast-stretched; sirve para estudiar el impacto del preprocesado en CER/WER.
- Prototipado de transcripcion de documentos historicos: aplicar el modelo a lineas manuscritas como punto de partida, asumiendo CER 0,2401 y WER 0,7616 como techo de calidad.
- Estudio de ablaciones de augmentation: comparar `pinkas_augment.py` activado frente a modelos sin augmentacion del mismo split.
- Practicas de reproducibilidad: el repo incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento, utiles para auditar experimentos y reconstruir metricas.
- Generacion de datos sinteticos anotados: usar predicciones por linea como pseudoetiquetas en experimentos de semi-supervision, con revision previa dado el WER elevado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del propio autor:

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,2401 | Test HHD Option-B (955 lineas) | Greedy, entrada contrast-stretched |
| WER | 0,7616 | Test HHD Option-B (955 lineas) | Greedy, entrada contrast-stretched |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas tipo MMLU, HumanEval o GSM8K (no aplican a un modelo HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 M de parametros, el modelo ocupa del orden de decenas de megabytes en fp32 (aprox. 21 MB solo en pesos); el coste dominante es la memoria de activaciones de la CNN sobre imagenes de linea. No disponible como cifra medida.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; incluso CPU resulta viable para inferencia por lotes pequenos. No disponible una lista recomendada por el autor.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer reciente (GTX/RTX); no disponible una recomendacion especifica.
- Opciones de despliegue: PyLaia/CRNN en PyTorch cargando `safetensors`; el autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de arquitectura). No disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables (por ejemplo, otros CRNN/PyLaia o transformers HTR como TrOCR) sobre el mismo conjunto de test, por lo que no se puede elaborar una comparativa numerica fiable.

## Limitaciones y advertencias

- Calidad limitada: CER 0,2401 y WER 0,7616 sobre test implican aproximadamente 1 de cada 4 caracteres erroneos y la mayoria de palabras mal reconocidas; el modelo no es apto para transcripcion de produccion sin revision humana.
- Regimen low-resource: entrenado con solo 100 lineas de 7 escritores, por lo que la generalizacion a escritores y dominios nuevos es debil.
- Sesgos de escritor: al proceder de 7 escritores del conjunto HHD, la prediccion puede degradar en estilos, epocas o idiomas no representados. No se documentan sesgos explicitos.
- Dependencia del preprocesado: la evaluacion usa entrada contrast-stretched; sin ese preprocesado el rendimiento puede variar.
- Idioma no especificado: los idiomas soportados figuran como no disponibles, lo que impide asegurar cobertura multilingue.
- Licencia MIT: permite uso comercial y modificacion con obligacion de conservar el aviso de copyright, aunque el corpus subyacente (`cyttic/hhd-optionb-split`) puede tener condiciones propias no documentadas aqui.
- Caveat de produccion: sin modelo de lenguaje de correccion, los errores CTC greedy no se filtran; para despliegue real se deberia anadir post-procesado o un LM.
- Repositorio sin descargas ni likes en la informacion del Hub; modelos de validacion por la comunidad inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s44
- Split de datos citado en la model card: `cyttic/hhd-optionb-split` (URL directa no disponible en la informacion proporcionada)
- Script de augmentation citado: `exp42_pinkas/pinkas_augment.py` (URL directa no disponible)
- Archivos del repo: `model.safetensors`, `results.json`, `test_predictions.tsv`, logs de entrenamiento
- Papers, blogs, demos adicionales: no disponibles

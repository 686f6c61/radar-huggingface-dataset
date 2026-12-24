# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s42

## Resumen

`optionb-crnn-hhdft-human10bi-llmgen-50k-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en linea desarrollado por el usuario cyttic y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, de estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. No es un modelo de lenguaje generativo pese a la etiqueta `llmgen` en el nombre, sino un reconocedor de lineas manuscritas entrenado sobre el split HHD Option-B (`cyttic/hhd-optionb-split`).

El modelo parte del checkpoint pretrain `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se afina en dos fases: primero con el 80 % de los escritores de entrenamiento, seleccionando la mejor epoca (46) sobre el 20 % restante, y despues durante 46 epocas sobre las 4821 lineas de entrenamiento completas. En el conjunto de test (955 lineas, decodificacion greedy con entrada con contraste estirado) obtiene un CER de 0,0753 y un WER de 0,3220.

Su relevancia es acotada pero concreta: sirve como referencia reproducible (semilla 42) para transcripcion automatica de lineas manuscritas en corpus historicos o documentales, con pesos publicados en safetensors y predicciones de test incluidas para auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una cabeza de clasificacion entrenada con perdida CTC. El decodificado en evaluacion es greedy, aplicado sobre imagenes con contraste estirado.

El entrenamiento se realizo en dos fases sobre el split HHD Option-B. La fase 1 uso el 80 % de los escritores de entrenamiento y selecciono la epoca 46 evaluando sobre el 20 % restante de escritores. La fase 2 continuo durante 46 epocas sobre las 4821 lineas de entrenamiento completas. El checkpoint de partida fue `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y nombre de ejecucion `crnn_wgs_hhdft_s42`. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas de ajuste por preferencias, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (transcripcion linea a linea).
- Decodificacion CTC greedy sobre la salida de la BiLSTM.
- Funcionamiento con imagenes de entrada con contraste estirado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No dispone de modo de razonamiento, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas de documentos escaneados, lo que permite indexar y buscar contenido en corpus de archivo sin transcripcion manual.
- Procesamiento de formularios manuscritos: integrado en un pipeline OCR, puede leer lineas de campos rellenados a mano en encuestas o registros, con un CER de 0,0753 en el conjunto de test del propio corpus.
- Evaluacion reproducible de HTR: al publicar pesos, logs y predicciones de test, sirve como linea base con semilla fija (42) para comparar variantes de arquitectura o preprocesado sobre el split HHD Option-B.
- Investigacion en reconocimiento de escritura: la combinacion de CRNN + BiLSTM + CTC es un punto de partida estandar para experimentar con aumentos de datos, normalizacion de contraste o decodificacion con modelo de lenguaje.
- Extraccion de texto en proyectos de humanidades digitales: permite generar transcripciones preliminares de colecciones manuscritas que despues se corrigen manualmente, reduciendo el esfuerzo de anotacion.
- Componente de sistemas de lectura de documentos completos: combinado con un detector de lineas y un modelo de layout, puede formar parte de un pipeline de OCR para documentos con texto manuscrito.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0753 |
| WER | 0,3220 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un modelo PyTorch con pesos safetensors, la inferencia se realizaria con el codigo del autor o un framework compatible con CRNN/CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, la arquitectura CRNN + BiLSTM + CTC de estilo PyLaia es la empleada por modelos HTR como los publicados por el proyecto Transkribus/PyLaia, pero no se han facilitado metricas de esos modelos para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdft-human10bi-llmgen-50k-s42 | 5.329.926 | No aplica | CER 0,0753 / WER 0,3220 (test propio) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas HTR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- El modelo esta especializado en el corpus HHD Option-B; su rendimiento fuera de ese dominio (otras manos, idiomas o resoluciones) no esta documentado.
- El WER de 0,3220 indica una tasa de error por palabra elevada, aunque el CER sea bajo; conviene revision humana en produccion.
- Riesgo de alucinacion en el sentido de transcripciones erroneas o caracteres espurios inherente a la decodificacion CTC greedy, especialmente con entradas de baja calidad.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- No se documentan sesgos conocidos ni restricciones adicionales mas alla de la licencia.
- El modelo no es un LLM pese a la etiqueta `llmgen` del nombre; no debe usarse para generacion de texto ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint pretrain: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k

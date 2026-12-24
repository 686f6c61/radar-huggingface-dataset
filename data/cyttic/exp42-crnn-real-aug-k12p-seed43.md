# cyttic/exp42-crnn-real-aug-k12p-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-k12p-seed43` es un modelo de reconocimiento de texto manuscrito (lector CTC) publicado por el usuario de Hugging Face `cyttic`. Forma parte del "piloto Pinkas" (experimento denominado `exp42`), en concreto de la ejecucion `crnn_real_aug_k12_s43`: una red convolucional recurrente (CRNN) con salida CTC entrenada "from scratch" sobre lineas manuscritas reales del conjunto de datos Pinkas, correspondiente a 12 paginas de adaptacion.

El modelo ocupa un nicho muy concreto: reconocimiento de lineas de texto manuscrito con un presupuesto de datos reducido (326 lineas reales) y aumento de datos activado en tiempo de entrenamiento. La model card reporta un CER de 0,1427 y un WER de 0,4592 sobre tres paginas de desarrollo (108 lineas) con decodificacion greedy.

Es relevante ahora como artefacto de investigacion reproducible para estudios de adaptacion de bajo recurso en reconocimiento de escritura manual: incluye el peso (`model.safetensors`), resultados (results.json), predicciones de desarrollo (dev_predictions.tsv) y el log de entrenamiento. No es un modelo de proposito general ni un LLM: no hay utilidades de generacion de texto, codigo o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza de decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen de linea de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; el autor no indica cuantizaciones) |
| Idiomas soportados | no disponibles (la tarea es lectura de texto manuscrito del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN empleado habitualmente en reconocimiento de texto de linea: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea manuscrita y esas caracteristicas se alimentan a una etapa recurrente que modela la secuencia, sobre la que se aplica una cabeza de conexion temporal (CTC) para alinear la prediccion con el texto sin segmentacion a nivel de caracter. El entrenamiento se indica como "finetune from scratch", es decir, no se parte de un checkpoint previo del lector, con semilla 43.

Datos: 326 lineas reales del conjunto de datos Pinkas, tomadas de 12 paginas de adaptacion, con aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La propia model card cita la fuente del corpus: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, con licencia CC-BY-4.0. No se indica en la informacion disponible si hubo RLHF, DPO ni ninguna otra etapa de alineacion; en un modelo de reconocimiento optico de caracteres esta etapa no aplicaria del modo habitual en LLM.

## Capacidades

- Lectura de lineas de texto manuscrito en imagenes, con decodificacion CTC.
- Decodificacion greedy reportada en la evaluacion de desarrollo (CER 0,1427; WER 0,4592).
- Aumento de datos aplicado durante el entrenamiento para robustez frente a variaciones de la escritura, segun se indica en la model card.
- Reproducibilidad de la ejecucion: se publican pesos, resultados, predicciones de desarrollo y el log de entrenamiento.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible; la model card no documenta cobertura de idiomas y el corazon del dato es el corpus Pinkas.
- Capacidades de thinking, vision generativa, audio o generacion de codigo: no disponibles (el modelo es un lector OCR/HTR de una sola tarea).

## Casos de uso

- Investigacion en adaptacion de bajo recurso: el modelo sirve como linea base cuantificada para evaluar cuanto rinde un CRNN CTC entrenado desde cero con solo 326 lineas reales frente a arquitecturas con preentrenamiento.
- Ablacion de aumento de datos: comparar esta ejecucion (aumento activado, semilla 43) con ejecuciones hermanas de `cyttic` para medir el efecto del aumento y de la semilla sobre CER y WER en dominios de validad.
- Prototipado de lectura de documentos historicos manuscritos: dada su licencia CC-BY-NC-SA-4.0, encaja en proyectos de humanidades digitales sin explotacion comercial, donde el CER objetivo no exige precision industrial.
- Generacion de pseudo-etiquetas sobre lineas de tablas/registros manuscritos para ampliar corpus de entrenamiento, con revision humana posterior a la luz del WER reportado (0,4592), alto para uso sin supervision.
- Validacion de pipelines de decodificacion CTC: por su tamano reducido (5,3 millones de parametros) permite probar rapidamente variantes de decodificacion (greedy frente a haz o lexicos restringidos) sin coste de GPU elevado.
- Integracion en aplicaciones de archivo y transcripcion asistida: el modelo puede clasificar y pretranscribir lineas, y el rendimiento actual lo situa como paso de pre-procesado antes de un transcriptor humano.
- Benchmark interno de despliegue: util para comparar infraestructura de inferencia de modelos de vision y OCR de pocos parametros en CPU, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los de la propia model card, sobre desarrollo:

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,1427 | 3 paginas de desarrollo, 108 lineas, contraste estirado | Greedy |
| WER | 0,4592 | 3 paginas de desarrollo, 108 lineas, contraste estirado | Greedy |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con MMLU, HumanEval, GSM8K ni con metricas de OCR de terceros. No se han inventado cifras.

## Requisitos de hardware

- Con 5,3 millones de parametros, la inferencia cabe con holgura en CPU; una GPU consumer de gama baja acelera el procesado por lotes de lineas.
- VRAM estimada: inferior a 1 GB por proceso de inferencia en cualquiera de las cuantizaciones comunes; no se publican cuantizaciones.
- GPU recomendadas: no se indica por parte del autor; por tamano, una RTX 3060 o superior es mas que suficiente y tambien caben GPUs de portatiles.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no encaja en esas herramientas, rapidamente identificables por su formato de pesos y su arquitectura CRNN). Requiere una implementacion de inferencia propia (PyTorch) o exportacion a ONNX.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No hay modelos comparables en la informacion proporcionada; la model card no cita ninguna linea base y no se dispone de resultados de benchmarks publicos para modelos CRNN CTC entrenados sobre el corpus Pinkas. Comparativa:

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-real-aug-k12p-seed43` | 5.329.926 | no disponible | CER 0,1427; WER 0,4592 en dev (108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas, 0 likes |
| Alternativas CRNN de bajo recurso | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial, y cualquier obra derivada debe compartirse con la misma licencia. Impide llevarlo a productos o servicios de produccion.
- No es un modelo general: es un lector OCR/HTR de una sola tarea; no permite generacion de texto, conversacion, tool calling ni razonamiento.
- Desempeno alto en WER (0,4592) sobre desarrollo, lo que implica un riesgo importante de errores de transcripcion si se usa sin supervision humana.
- Evaluacion muy limitada: tres paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy; no hay particion de test ni evaluacion ciega documentada.
- Entrenado sobre 326 lineas reales del corpus Pinkas (12 paginas): no hay evidencia de generalizacion a otras lenguas, estilos de escritura o periodos historicos.
- Sesgo de dominio: el corpus Pinkas proviene de un tipo especifico de documentos manuscritos, por lo que puede degradarse en manuscritos ajenos.
- Alucinacion de texto: en sistemas OCR, el riesgo habitual es la invencion de caracteres o la reordenacion de la secuencia; no hay analisis de tipos de error publicado en la informacion disponible.
- Artefacto de investigacion: 0 descargas y 0 likes, sin pipeline declarado en el Hub; conviene verificarlo antes de usarlo y no hay garantia de mantenimiento.
- El conjunto de datos base tiene licencia CC-BY-4.0, distinta de la licencia del modelo; hay que conciliar ambas al redistribuir derivados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p-seed43
- Model card del modelo: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p-seed43/blob/main/README.md
- The Pinkas Dataset (Zenodo, 2019; Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3587405 (referencia citada en la model card; no se ha verificado la ruta exacta)
- Repositorio o demo adicionales: no disponibles en la informacion proporcionada.

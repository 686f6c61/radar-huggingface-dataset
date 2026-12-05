# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-s42` es un modelo de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo PyLaia (5 bloques convolucionales seguidos de una BiLSTM de 3 capas) y entrenada desde cero sobre el *split* HHD Option-B del propio autor (`cyttic/hhd-optionb-split`).

El interés de esta publicación no reside en su rendimiento, sino en su carácter experimental: forma parte de una curva de aprendizaje (*learning curve*) en la que se entrena el mismo modelo con subconjuntos crecientes de datos. En esta ejecución concreta (`lc_hhdonly_n100_s42`, semilla 42) solo se utilizaron 100 líneas de entrenamiento procedentes de 11 escritores, y el resultado reportado en el conjunto de test (955 líneas) es un CER de 1.0000 y un WER de 1.0000, es decir, el modelo no produce ninguna predicción correcta a nivel de carácter.

Por tanto, debe interpretarse como un punto de control de un estudio de escalado de datos para HTR, no como un modelo utilizable en producción. Su valor es metodológico: documenta el comportamiento de una arquitectura CRNN-CTC en el régimen de datos extremadamente escasos, con aumento de datos activado y sin fase 2 de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (entrenado sobre el corpus HHD; el idioma no se declara en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clasico de PyLaia para HTR: una pila de 5 bloques convolucionales que extrae caracteristicas de la imagen de la linea de texto, seguida de una BiLSTM de 3 capas que modela la secuencia y una capa densa con decodificacion CTC. El modelo se entrena desde cero (*from scratch*), sin inicializacion a partir de pesos preentrenados.

El entrenamiento se realizo sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`) con un subconjunto anidado de escritores (SUBSET_SEED 42): 100 lineas de entrenamiento procedentes de 11 escritores, con un 20 % de escritores reservados para desarrollo. Se activo aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La mejor epoca fue la 1 y no se ejecuto una segunda fase de entrenamiento. La evaluacion se hizo con decodificacion greedy sobre entrada con contraste estirado (*contrast-stretched*).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea de imagen mediante CTC.
- Salida de secuencia de caracteres con decodificacion greedy.
- Entrenamiento con aumento de datos (pipeline `pinkas_augment.py`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo *thinking* ni capacidades de vision generales mas alla de la lectura de lineas.
- Capacidades multilingues: no disponibles; el modelo se limita al corpus HHD y no declara idiomas.
- En la practica, con el checkpoint publicado no produce transcripciones correctas (CER y WER de 1.0000 en test).

## Casos de uso

- Estudio de curvas de aprendizaje en HTR: sirve como punto de referencia del regimen de 100 lineas para comparar con ejecuciones con mas datos del mismo *split* y semilla.
- Reproducibilidad de experimentos: al incluir `results.json`, `test_predictions.tsv` y logs, permite auditar y replicar el resultado exacto del entrenamiento.
- Validacion de pipelines de aumento de datos: util para comprobar el efecto de `pinkas_augment.py` frente a ejecuciones sin aumento en el mismo subconjunto.
- Analisis de fallo en CTC: sus predicciones en `test_predictions.tsv` documentan el comportamiento degenerado del decodificador con datos insuficientes.
- Baseline negativo en evaluaciones internas: sirve para fijar el suelo de rendimiento esperado cuando el volumen de datos es minimo.
- Docencia e investigacion: ejemplo didactico de arquitectura CRNN-CTC estilo PyLaia y de como el subentrenamiento afecta al CER/WER.
- No es adecuado para transcripcion real de manuscritos, atencion al cliente, generacion de codigo ni ninguna tarea de produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 1.0000 | Test HHD Option-B (955 lineas, greedy, contraste estirado) |
| WER | 1.0000 | Test HHD Option-B (955 lineas, greedy, contraste estirado) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,33 M de parametros (los pesos ocupan aproximadamente 21 MB); el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060 o superior resulta holgada.
- Cabe en GPU de consumo y tambien en CPU para inferencia por lineas.
- Opciones de despliegue: al ser un modelo PyLaia-style, lo natural es cargarlo con la libreria PyLaia o con PyTorch directamente a partir de `model.safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision por secuencia).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n100-s42 | 5,33 M | no aplica | 1.0000 | MIT | Hugging Face |
| Otros checkpoints de la curva `lc_hhdonly` del mismo autor | no disponible | no aplica | no disponible | MIT (previsible) | Hugging Face |
| Modelos HTR preentrenados tipo PyLaia/Transkribus | no disponible | no aplica | no disponible | varía | repositorios publicos |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada; la comparativa cuantitativa con modelos HTR de referencia queda como no disponible.

## Limitaciones y advertencias

- Rendimiento inutilizable: CER y WER de 1.0000 en test indican que el modelo no transcribe correctamente ninguna linea.
- Entrenado con solo 100 lineas de 11 escritores; la mejor epoca fue la 1, lo que sugiere subentrenamiento severo y ausencia de convergencia.
- Sesgo hacia los escritores y el dominio del corpus HHD; no se declara generalizacion a otras manos ni a otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el decodificador CTC puede emitir secuencias degeneradas o vacias.
- Licencia MIT: permite uso comercial y modificacion, pero el estado del checkpoint hace inviable cualquier uso en produccion.
- No se documentan limitaciones de contexto por tratarse de un modelo de lineas de imagen; no obstante, la longitud de linea soportada no se especifica.
- No hay informacion sobre composicion del corpus HHD, posibles sesgos demograficos ni calidad de las anotaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Perfil del autor: https://huggingface.co/cyttic
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

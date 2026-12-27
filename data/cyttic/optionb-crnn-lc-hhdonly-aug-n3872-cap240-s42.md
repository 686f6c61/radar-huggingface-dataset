# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n3872-cap240-s42` es un modelo de reconocimiento de escritura manuscrita a nivel de linea (line reader) entrenado por el usuario cyttic. Se trata de una red convolucional recurrente (CRNN) de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, al estilo de la arquitectura utilizada por PyLaia, entrenada con pérdida CTC. El modelo tiene 5.329.926 parámetros y se ha entrenado desde cero sobre el split "Option-B" del conjunto HHD (`cyttic/hhd-optionb-split`).

Su interes radica en que forma parte de un experimento de "curva de aprendizaje" (learning curve): se entrena con 3872 lineas de 343 escritores extraidos de subconjuntos anidados (`SUBSET_SEED 42`) y se evalua con un 20% fijo de escritores de desarrollo. La mejor epoca fue la 88, sin fase 2, y con aumento de datos activo durante el entrenamiento. El test (955 lineas, decodificacion greedy, entrada con estiramiento de contraste) obtiene CER 0.0759 y WER 0.3255.

Es relevante porque sirve como punto de referencia reproducible (semilla 42) para estimar el rendimiento de sistemas HTR con pocos datos, y su licencia MIT facilita su reutilizacion. El archivo de pesos ocupa tan poco que el repo reporta 0.0 GB en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas, con pérdida CTC (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de line reader, procesa imagenes de linea completas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el README indica `lc_hhdonly`, sin detallar idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompañado de results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN para lectura de lineas: 5 bloques convolucionales que extraen caracteristicas de la imagen de la linea, seguidos de una BiLSTM de 3 capas que modela la secuencia temporal, y una capa de salida con perdida CTC. Es el patron habitual en herramientas de HTR como PyLaia, y procesa la imagen completa de una linea de texto entrecerrada para devolver la transcripcion.

El entrenamiento se realizo desde cero con el script `exp42_pinkas/pinkas_augment.py` sobre el split `cyttic/hhd-optionb-split`, usando 3872 lineas de entrenamiento de 343 escritores (subconjuntos anidados con `SUBSET_SEED 42`). Se activo aumento de datos durante el entrenamiento. La mejor epoca fue la 88 sobre el 20% fijo de escritores de desarrollo, sin fase 2. No se documentan en la informacion disponible datos sobre RLHF, DPO ni decodificacion especulativa, dado que es un modelo de reconocimiento, no generativo de lenguage.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (HTR), mediante decodificacion CTC (greedy en la evaluacion reportada).
- Entrada con preprocesado de imagen; la evaluacion menciona "contrast-stretched input".
- Funcionamiento con un preset de 5 bloques convolucionales y BiLSTM de 3 capas, adecuado para transcripcion de lineas aisladas.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, tool calling, agentes, vision general ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de lineas manuscritas aisladas: dado un recorte de linea, el modelo devuelve la cadena de caracteres; con CER 0.0759 en el test es util para la transcripcion de manuscritos con preprocesado controlado.
- Referencia para experimentos de curvas de aprendizaje: el modelo fija un punto reproducible (3872 lineas, semilla 42) para comparar el efecto del numero de lineas de entrenamiento en la CER/WER.
- Reconstruccion de archivos handscritos con pipelines de recorte por linea: al estar pensado para lineas, encaja en un flujo de segmentacion mas reconocimiento.
- Estudio de datos de entrenamiento: el split por escritores (nested writer subsets) permite analizar como varía el rendimiento segun el numero de escritores, y este modelo aporta un punto de esa curva.
- Integracion en pipelines de investigacion academicas: la licencia MIT y el peso en safetensors permiten cargarlo y reentrenarlo sin restricciones de propietario del peso.
- Comparacion de aumentos de datos: al estar entrenado con augmentation activo y reportar logs, sirve de linea base para medir la mejora de otras tecnicas de aumento en HTR.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.0759 | Test de 955 lineas, decodificacion greedy, entrada con contrast stretch |
| WER | 0.3255 | Test de 955 lineas, decodificacion greedy, entrada con contrast stretch |
| Epoca mejor | 88 | Sobre el 20% fijo de escritores de desarrollo, sin fase 2 |
| Datos de entrenamiento | 3872 lineas, 343 escritores | Split HHD Option-B, `SUBSET_SEED 42` |

No se han publicado otros resultados de benchmarks (p. ej. MMLU, HumanEval, GSM8K) en la informacion disponible; son irrelevantes para un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros, los pesos en fp32 ocupan aproximadamente 21 MB y en fp16 unos 11 MB, sin contar activaciones, por lo que cabe en cualquier GPU moderna y tambien en CPU.
- GPU recomendadas: no se documenta ninguna; por tamano, cualquier GPU de gama baja es suficiente.
- Cabe en GPU de consumo: si, dada su pequena huella (el repo ocupa 0.0 GB en el Hub).
- Opciones de despliegue: no se especifican; al ser un CRNN con CTC y pesos en safetensors, conlleva cargarlo con el framework de entrenamiento usado (PyLaia/prendo) en lugar de motores generativos como vLLM, llama.cpp u Ollama, que no son aplicables.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables del mismo autor ni de la misma tarea, por lo que no se puede construir una comparativa fiable con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos: no disponibles; al entrenar con 343 escritores del conjunto HHD, el modelo puede generalizar peor a escritores fuera de la distribucion de entrenamiento.
- Riesgo de error en reconocimiento: el WER de 0.3255 en test es alto, aunque la CER de 0.0759 es moderada; conviene no sobreinterpretar palabras completas a partir del WER.
- Dependencia del preprocesado: los resultados reportados se obtienen con decodificacion greedy y entrada con estiramiento de contraste; sin ese preprocesado, el rendimiento puede variar.
- Cobertura de idioma: no se documenta el idioma del conjunto HHD en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay clausulas adicionales documentadas.
- Modelo de investigacion: con 0 descargas y 0 likes en el Hub en la fecha de consulta, no hay evidencia de uso en produccion ni de soporte del autor.
- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento, codigo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s42
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorio y scripts de entrenamiento mencionados en la model card: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL en la informacion disponible)

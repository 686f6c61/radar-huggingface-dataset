# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-s44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, de estilo PyLaia, formada por 5 bloques convolucionales y una BiLSTM de 3 capas. El modelo se entrena desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) y forma parte de un experimento de curva de aprendizaje con solo 100 lineas de entrenamiento procedentes de 11 escritores.

La relevancia de este modelo es experimental y metodologica: sirve para medir el rendimiento de un lector de lineas CRNN en regimen de datos escasos (100 lineas de entrenamiento), con aumento de datos activado y sin fase 2 de ajuste. En el conjunto de test fijo de 955 lineas obtiene CER 0,2271 y WER 0,7563 en decodificacion greedy sobre entrada con contraste estirado.

Cuenta con aproximadamente 5,33 millones de parametros y se distribuye en formato `safetensors` bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial. No es un modelo de lenguaje: no genera texto libre ni soporta instrucciones, sino que transcribe imagenes de lineas manuscritas a cadenas de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto; no tiene ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de reconocimiento de lineas manuscritas: una pila de 5 bloques convolucionales que extraen caracteristicas de la imagen de la linea, seguida de una BiLSTM de 3 capas que modela la secuencia y una cabeza de salida con decodificacion CTC. El diseno sigue el esquema de PyLaia, un framework habitual en HTR. El modelo se entrena desde cero, sin inicializacion desde un checkpoint previo.

El entrenamiento se realiza sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con una curva de aprendizaje de 100 lineas de entrenamiento procedentes de 11 escritores, seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). El mejor epoch es el 45 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. Se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se dispone de informacion sobre el numero total de tokens, la composicion completa del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican en este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante decodificacion CTC.
- Transcripcion de imagenes de lineas con entrada normalizada mediante estirado de contraste (*contrast-stretched input*).
- Salida a nivel de caracteres, evaluada con CER y WER.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo de razonamiento (*thinking mode*), vision general ni audio; su unica modalidad de entrada es la imagen de una linea de texto.

## Casos de uso

- Transcripcion de manuscritos historicos en proyectos de investigacion HTR: el modelo puede procesar lineas segmentadas de documentos historicos y devolver la transcripcion en caracteres, siendo adecuado para experimentos de bajo recurso con 100 lineas de entrenamiento.
- Evaluacion de curvas de aprendizaje en HTR: sirve como punto de referencia para medir como escala el CER/WER de una CRNN al aumentar el numero de lineas y escritores de entrenamiento.
- Prototipado de lectores de lineas con PyLaia: al seguir el esquema PyLaia, puede integrarse en pipelines existentes de segmentacion y reconocimiento de lineas.
- Investigacion sobre aumento de datos en manuscritos: permite comparar el efecto del aumento (`pinkas_augment.py`) frente a configuraciones sin aumento en el mismo split.
- Benchmarking de modelos HTR en regimen de datos escasos: su conjunto de test fijo de 955 lineas y sus metricas publicadas (CER 0,2271, WER 0,7563) permiten comparaciones reproducibles con otras configuraciones del mismo split.
- Analisis de errores en transcripcion: los archivos `test_predictions.tsv` y los logs de entrenamiento facilitan la inspeccion de predicciones y la identificacion de patrones de error por caracter o palabra.
- Docencia y formacion en arquitecturas CRNN-CTC: el modelo y sus logs sirven como ejemplo completo de entrenamiento desde cero con decodificacion CTC.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,2271 | Test HHD Option-B (955 lineas) | Greedy, entrada con contraste estirado |
| WER | 0,7563 | Test HHD Option-B (955 lineas) | Greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un modelo PyLaia/CRNN con pesos `safetensors`, el despliegue habitual seria mediante el propio framework PyLaia o una implementacion equivalente en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n100-s44 | 5.329.926 | no aplica | CER 0,2271 / WER 0,7563 (test 955 lineas) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras configuraciones del split HHD Option-B | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos HTR PyLaia genericos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Entrenado con solo 100 lineas de 11 escritores, por lo que su capacidad de generalizacion a escritores y dominios nuevos es limitada; el WER de 0,7563 indica un rendimiento bajo en transcripcion a nivel de palabra.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo CTC, puede producir sustituciones, inserciones y omisiones de caracteres, especialmente en escrituras no vistas.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo esta ligado al dataset HHD y a su alfabeto.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Requiere entrada preprocesada (lineas segmentadas y contraste estirado) para reproducir las metricas publicadas.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, instrucciones ni tareas conversacionales.
- El tamano del repositorio aparece como 0.0 GB en los metadatos del Hub, lo que puede indicar que los pesos no estan subidos o que el calculo de tamano no se ha actualizado; conviene verificar la disponibilidad real de `model.safetensors`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s44
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

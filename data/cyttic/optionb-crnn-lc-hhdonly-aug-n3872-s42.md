# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal recurrente convolucional (CRNN) con capa CTC y decodificacion voraz. Lo publica el usuario `cyttic` en Hugging Face, asociado al conjunto de datos derivado `cyttic/hhd-optionb-split`, probablemente una division del corpus HHD (*Historical Handwritten Documents*). El modelo esta entrenado desde cero con 3872 lineas de entrenamiento procedentes de 343 escritores distintos, con semilla 42.

La relevancia tecnica reside en que documenta una curva de aprendizaje concreta (*learning curve*): cuantifica el rendimiento de un lector de lineas CRNN cuando solo se dispone de 3872 lineas anotadas, con un 20 % de escritores reservados para desarrollo. En test (955 lineas, decodificacion voraz, entrada con estirado de contraste) alcanza un CER de 0,0691 y un WER de 0,2993, cifras utiles como referencia para proyectos de transcripcion de manuscritos historicos con datos escasos.

El artefacto pesa aproximadamente 5,33 millones de parametros (metadatos del Hub) y se distribuye en `safetensors`. No hay informacion publicada sobre pipeline, idiomas soportados ni benchmarks comparativos externos. La licencia es CC BY-NC-SA 4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con 5 bloques convolucionales + BiLSTM de 3 capas y cabeza CTC (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo tambien incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de lector de lineas: cinco bloques convolucionales que extraen caracteristicas visuales a partir de una imagen de linea de texto normalizada en altura, seguidos por una bicapa recurrente bidireccional (BiLSTM) de tres capas que modela la secuencia temporal y una capa de salida con funcion de perdida CTC para alinear sin segmentacion a nivel de caracter. El diseno es el habitual de la herramienta PyLaia, orientada a HTR sobre manuscritos historicos.

El entrenamiento se realizo desde cero con las 3872 lineas de entrenamiento (343 escritores, subconjuntos anidados de escritores con `SUBSET_SEED=42`) de la division Option-B del corpus HHD. El mejor epoch fue el 120, evaluado sobre el 20 % de escritores reservados para desarrollo, sin una segunda fase de ajuste. Se aplico aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). La inferencia de test usa decodificacion voraz sobre entradas con estirado de contraste. No hay informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (transcripcion caracter a caracter con alineamiento CTC).
- Modelado secuencial bidireccional sobre la linea, adecuado para cursivas y escrituras conectadas.
- Manejo de vocabulario abierto a nivel de caracter: no depende de un lexico cerrado, aunque el WER se resiente en palabras ambiguas.
- Robustez parcial gracias al aumento de datos activado en entrenamiento.
- No dispone de soporte de tool calling, function calling, agentes, vision general (mas alla de OCR de lineas), audio ni modo de razonamiento extendido.
- Capacidades multilingues: no documentadas; no disponible.

## Casos de uso

- Transcripcion de manuscritos historicos: el modelo convierte imagenes de lineas en texto alineado a nivel de caracter, con CER 0,0691 sobre la particion de test del split HHD Option-B, lo que resulta adecuado para digitalizacion asistida de archivos con revision humana posterior.
- Generacion de transcripciones iniciales para proyectos de humanidades digitales: al estar entrenado sobre 343 escritores, sirve para producir borradores rapidos que los paleografos corrigen, reduciendo el tiempo de transcripcion manual.
- Linea base en investigacion de HTR con datos escasos: la inclusion de curvas de aprendizaje y particiones por escritor permite reutilizar el modelo como referencia de comparacion de tecnicas de aumento, preprocesado o cambio de arquitectura.
- Evaluacion de pipelines de preprocesado OCR: con `test_predictions.tsv` publicado, es posible medir el impacto de cambios como estirado de contraste o normalizacion de altura sobre el CER/WER.
- Prototipado de lectores de lineas para nuevas colecciones: el modelo se puede adaptar por fine-tuning a dominios cercanos siempre que la licencia lo permita (uso no comercial).
- Deteccion de lineas problematicas: el WER de 0,2993 sugiere que se puede usar como pre-filtro para senalar lineas con alta incertidumbre y priorizar su revision manual.
- Demostraciones educativas: la arquitectura CRNN+CTC y los artefactos publicados permiten explicar en cursos de vision por computador como funciona un lector de lineas, entrenado desde cero con solo 5,3 M de parametros.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CER (test, 955 lineas, greedy, contraste estirado) | 0,0691 |
| WER (test, 955 lineas, greedy, contraste estirado) | 0,2993 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 5.329.926 parametros, la inferencia en precision completa ronda los 21 MB de pesos (sin contar activaciones); las activaciones por secuencia dominan el consumo, que previsiblemente se mantiene por debajo de 1-2 GB con batch pequeno (estimacion orientativa; no se especifica en la documentacion).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3050, RTX 3060, RTX 4070, RTX 4090, A10, L4, A100 y H100 pueden ejecutarlo sin problemas.
- Si cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (incluso integradas modernas).
- Opciones de despliegue: el artefacto se publica en `safetensors`, por lo que la carga mas directa es via la libreria de PyLaia o PyTorch; no hay conversiones a GGUF ni integraciones con llama.cpp, Ollama o vLLM documentadas. TGI no es aplicable a este tipo de modelo.
- Latencia y throughput: no disponibles. Al ser un CRNN de 5,3 M de parametros, la inferencia por linea es del orden de milisegundos en GPU consumer, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Estado |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42 | 5,3 M | CRNN CTC (PyLaia) | CC BY-NC-SA 4.0 | Publicado, 0 descargas |
| Modelos PyLaia entrenados en HHD completos | no disponible | CRNN CTC | Tipicamente no comercial | Disponibles como checkpoints en PyLaia/Transkribus; resultados no verifiables aqui |
| Modelos Kraken / Calamari en HHD | no disponible | CRNN o hybrid CNN+RNN CTC | Mix (AGPL/GPL/CC) | Repos abiertos; datos concretos no disponibles en esta ficha |

No se ha encontrado en la informacion proporcionada una comparativa numerica directa con otros modelos del mismo split o de tamano equivalente; los datos anteriores son referencias de categoria, no de rendimiento verificado.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier obra derivada debe compartirse con la misma licencia (ShareAlike).
- Entrenado solo con 3872 lineas de 343 escritores: el WER de 0,2993 indica que las palabras completas presentan elevada tasa de error, aunque el CER sea bajo.
- No hay informacion sobre sesgos, dominios de escritura, alfabeto o idioma; no disponible.
- Riesgo de alucinacion a nivel de caracter: los modelos CTC con vocabulario abierto pueden emitir caracteres erroneos en imagenes degradadas o con ruido.
- No hay pipeline declarado en el Hub y el repo pesa 0,0 GB segun metadatos, lo que puede indicar artifacto mal documentado o carga parcial; conviene verificar los archivos antes de integrarlo.
- Sin conversiones a formatos de inferencia ligeros (ONNX, GGUF), lo que obliga a un entorno PyTorch/PyLaia para produccion.
- Sin informacion sobre normalizacion de entrada exigida (altura, contraste, color), salvo la mencion al estirado de contraste en test; puede haber divergencia entre train y test si no se replica el preprocesado.
- Zero descargas y zero likes en el Hub: no hay comunidad que valide su uso ni su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42
- Conjunto de datos asociado (referenciado en la model card): https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Script de aumento de datos citado en la model card: `exp42_pinkas/pinkas_augment.py` (no hay URL publica directa)
- No se han proporcionado otros enlaces (paper, blog, demo, repositorio de codigo) en la informacion disponible.

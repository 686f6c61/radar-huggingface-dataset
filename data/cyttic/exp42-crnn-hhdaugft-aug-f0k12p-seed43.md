# cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed43

## Resumen

El modelo `exp42-crnn-hhdaugft-aug-f0k12p-seed43`, publicado por la organizacion `cyttic`, es un lector CRNN con decodificacion CTC destinado al reconocimiento de texto manuscrito en lineas del dataset Pinkas. Se trata de un fine-tuning del modelo previo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 428 lineas reales de Pinkas correspondientes a 12 paginas adaptadas, con aumento de datos activado durante el entrenamiento.

El modelo es de pequeno tamano (5.329.926 parametros) y formato `safetensors`, orientado a un caso de uso muy especifico: el reconocimiento de lineas manuscritas historicas en hebreo del corpus Pinkas. La relevancia actual radica en que documenta una iteracion concreta de una linea de experimentos (exp42) centrada en la mejora del reconocimiento sobre manuscritos historicos mediante aumento de datos y ajuste fino controlado.

La ficha se apoya unicamente en la informacion disponible en el Hub y en la model card del autor; los datos no publicados (arquitectura detallada, idiomas, benchmarks, requisitos de hardware) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no especificados en la model card; el dataset Pinkas contiene texto manuscrito en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN, un modelo de reconocimiento de texto en lineas que combina fases convolucionales para la extraccion de caracteristicas visuales con fases recurrentes y una cabeza de decodificacion CTC. El modelo es un fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 428 lineas reales del dataset Pinkas procedentes de 12 paginas adaptadas. Durante el entrenamiento se aplico aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`.

La validacion se realizo con un esquema de validacion cruzada por paginas (A1 rotation fold 0), reservando las paginas `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1` como conjunto held-out. Sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) se obtuvo un CER de 0,1076 y un WER de 0,3562. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de tarea.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de lineas).
- Decodificacion CTC directa sobre la salida de la red recurrente.
- Reconocimiento sobre un dominio especifico: lineas manuscritas del corpus Pinkas.
- Evaluacion con metrica CER y WER sobre paginas reservadas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla del dominio del dataset de entrenamiento.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo puede procesar lineas segmentadas de paginas del corpus Pinkas para transcribir su contenido a texto, aprovechando su entrenamiento especifico sobre 428 lineas reales y su evaluacion con CER de 0,1076 en el conjunto de desarrollo.
- Extraccion de texto en proyectos de humanidades digitales: integrado en un pipeline de transcripcion de archivos historicos, permite convertir lineas manuscritas en texto plano para su indexacion y busqueda, con la ventaja de estar adaptado al dominio Pinkas.
- Investigacion en reconocimiento de escritura historica: el checkpoint sirve como punto de partida para experimentos de fine-tuning con aumento de datos o validacion cruzada por paginas, dado que el autor documenta el script de aumento y el esquema de folds.
- Evaluacion comparativa de lectores CRNN-CTC: al ser una iteracion con semilla fija (seed 43) y conjunto held-out definido, permite reproducir comparaciones controladas frente a otros checkpoints de la misma familia.
- Prototipado de OCR especializado: por su tamano reducido (5,3 millones de parametros) y formato safetensors, puede desplegarse como componente de un pipeline de OCR en entornos con recursos limitados para validar hipotesis sobre aumento de datos.
- Generacion de conjuntos de datos etiquetados: las predicciones del modelo sobre nuevas paginas pueden emplearse como preetiquetado para revision humana en tareas de transcripcion asistida.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas del conjunto de desarrollo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1076 | Dev, 3 paginas, 108 lineas |
| WER | 0,3562 | Dev, 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.329.926 parametros, el checkpoint en `safetensors` en precision completa ocuparia aproximadamente 21 MB en pesos (4 bytes por parametro), lo que sugiere un consumo de VRAM muy reducido, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. Por el tamano del modelo, cabria esperar ejecucion en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible de forma confirmada; el tamano de pesos lo hace plausible, pero no se documenta.
- Opciones de despliegue: no disponibles. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed43 | 5.329.926 | no disponible | CER 0,1076 / WER 0,3562 en dev | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Referenciado como checkpoint base del fine-tuning |
| Otros lectores CRNN-CTC para manuscritos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia `cc-by-nc-sa-4.0` prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, lo que restringe su aplicacion en productos o servicios comerciales.
- El modelo esta entrenado sobre un dominio muy acotado (428 lineas reales de Pinkas, 12 paginas adaptadas), por lo que su generalizacion fuera de ese corpus no esta documentada.
- El CER de 0,1076 y el WER de 0,3562 se midieron sobre un conjunto de desarrollo pequeno (3 paginas, 108 lineas) con estirado de contraste y decodificacion greedy; los resultados pueden variar con otras condiciones de imagen o decodificacion.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma; al ser un OCR de lineas, el riesgo principal es la transcripcion erronea de caracteres, cuantificada por el CER y el WER.
- No se especifican idiomas soportados, aunque el dataset Pinkas contiene manuscritos en hebreo; el uso con otros alfabetos o idiomas no esta respaldado por la informacion disponible.
- No se publican requisitos de hardware, frameworks de inferencia ni instrucciones de uso, lo que dificulta su despliegue en produccion sin trabajo adicional.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed43
- Checkpoint base referenciado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset citado en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
- Repositorio o paper adicionales: no disponibles en la informacion proporcionada.

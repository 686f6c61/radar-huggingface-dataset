# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` es un reconocedor de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el autor `cyttic` en el marco de su serie experimental "exp42" sobre el corpus historico Pinkas. No es un modelo de lenguaje generativo pese al sufijo `llmgen` de su nombre: ese sufijo identifica el conjunto de datos sinteticos de entrenamiento (`cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`), generado a partir de glifos hebreos del Pinkas. El modelo se ha entrenado desde cero (pretrain from scratch) con semilla 42 y aumento de datos activado.

Con 5.329.926 parametros, es un modelo muy pequeno, disenado especificamente para la transcripcion de lineas de manuscritos hebreos del corpus Pinkas. Su relevancia es acotada: se trata de un artefacto de investigacion reproducible dentro de una campana experimental mas amplia (folds A1 de rotacion, paginas retenidas para validacion), no de un modelo de proposito general.

La model card reporta un rendimiento en el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy) de CER 0.3197 y WER 0.8442, cifras que reflejan la dificultad del dominio y el caracter preliminar del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, orientada al reconocimiento de lineas de texto manuscrito (lector CTC). El entrenamiento parte de cero (pretrain from scratch) sobre el conjunto sintetico `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado a partir de glifos hebreos ("pinkasglyph") con el identificador de fold `f0k3p`. Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, y la semilla fijada fue 42.

El protocolo experimental corresponde al fold A1 de rotacion, con un conjunto de paginas retenidas para evaluacion: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo empleado para las metricas reportadas consta de 3 paginas y 108 lineas, procesadas con estiramiento de contraste y decodificacion greedy. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion o refinamiento posteriores.

## Capacidades

- Reconocimiento optico de texto manuscrito (HTR) sobre lineas de manuscritos hebreos del corpus Pinkas.
- Decodificacion CTC con modo greedy para la generacion de transcripciones.
- Entrenamiento con aumento de datos sinteticos de glifos hebreos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo thinking, vision general ni audio; su entrada es imagen de linea de texto y su salida es una secuencia de caracteres.
- No es un modelo de generacion de texto libre pese al sufijo `llmgen` del identificador del dataset.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos historicos: el modelo puede procesar lineas de paginas del corpus Pinkas y producir transcripciones candidatas que un paleografo revise manualmente, dado su CER de 0.3197 en desarrollo.
- Investigacion en HTR historico: sirve como linea base reproducible (semilla 42, fold A1, paginas retenidas documentadas) para comparar variantes de aumento de datos y arquitecturas CRNN.
- Generacion de datos sinteticos para HTR: el pipeline asociado (`heb-pinkasglyph-f0k3p-llmgen-50k`) puede reutilizarse para aumentar corpus de entrenamiento de otros lectores CTC.
- Evaluacion de preprocesado de imagen: el uso de estiramiento de contraste en desarrollo permite estudiar el impacto de tecnicas de normalizacion sobre el CER en manuscritos de bajo contraste.
- Prototipado de pipelines de digitalizacion de archivos: integrable como etapa de reconocimiento en flujos que segmentan paginas en lineas antes de la transcripcion.
- Docencia y experimentacion: su tamano reducido (5,3 M de parametros) permite entrenarlo y desplegarlo en hardware modesto para practicas de HTR y CTC.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.3197 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.8442 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas HTR sobre el corpus Pinkas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (5,3 M de parametros, aproximadamente 21 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lineas.
- Opciones de despliegue: al ser un modelo safetensors de arquitectura CRNN personalizada, requiere el codigo del proyecto `exp42_pinkas` para cargarlo; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k | 5,3 M | no aplica | CER 0.3197 / WER 0.8442 (dev propio) | MIT | Hugging Face |
| Kraken / eScriptorium (HTR generico) | variable | no aplica | no disponible | segun modelo | codigo abierto |
| Transkribus (comercial) | no disponible | no aplica | no disponible | propietaria | servicio comercial |

No se dispone de datos publicados que permitan una comparacion cuantitativa directa con otros sistemas HTR sobre el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- El CER de 0.3197 y el WER de 0.8442 en desarrollo indican un rendimiento bajo para produccion sin revision humana; el WER superior al 80 % sugiere transcripciones muy fragmentarias a nivel de palabra.
- El modelo esta especializado en un unico dominio (manuscrito hebreo del corpus Pinkas) y no generaliza a otros idiomas, scripts o tipografias sin reentrenamiento.
- Riesgo de alucinacion y de sustituciones de caracteres propio de la decodificacion CTC greedy en dominios de bajo contraste.
- No se han documentado sesgos especificos, pero el entrenamiento sobre datos sinteticos de glifos puede no reflejar la variabilidad real de los escribanos.
- La licencia MIT permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), lo que exige atribucion al reutilizar datos derivados.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de validacion por terceros.
- El pipeline no esta declarado en Hugging Face, y la carga del modelo requiere el codigo del proyecto original.
- La fecha de creacion registrada (2026-12-05) resulta anomala y conviene verificarla antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k3p-llmgen-50k
- The Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/2574223

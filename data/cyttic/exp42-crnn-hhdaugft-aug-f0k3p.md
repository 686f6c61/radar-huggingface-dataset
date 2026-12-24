# cyttic/exp42-crnn-hhdaugft-aug-f0k3p

## Resumen

`exp42-crnn-hhdaugft-aug-f0k3p` es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) basado en una arquitectura CRNN (red convolucional recurrente) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un *finetune* del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) especializado en lineas manuscritas del dataset Pinkas, un corpus de registros historicos hebreos procedente de la Peninsula Iberica.

El modelo resuelve la transcripcion de lineas de texto manuscrito a secuencia de caracteres mediante CTC, sin necesidad de segmentacion previa a nivel de caracter. El ajuste se ha realizado sobre 108 lineas reales de Pinkas procedentes de 3 paginas de adaptacion, con aumentacion de datos activada (rotacion A1, *fold* 0). El checkpoint ocupa 5.329.926 parametros y su repo en el Hub es practicamente vacio en terminos de tamano (0.0 GB reportado).

Su relevancia es acotada pero concreta: es un modelo de investigacion ligero, entrenado para una tarea especifica de HTR historico en hebreo, con metricas de validacion publicadas (CER 0.1682, WER 0.5082) y trazabilidad completa del proceso de entrenamiento y de las paginas de *hold-out*. No es un modelo de proposito general ni dispone de soporte multilingue ni de capacidades de generacion de texto abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de contexto extendido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo historico (inferido del dataset Pinkas; no declarado en la model card) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de CRNN para HTR: una columna de capas convolucionales extrae caracteristicas espaciales de la imagen de la linea manuscrita, una capa recurrente modela la dependencia temporal a lo largo del eje horizontal y una cabeza lineal con perdida CTC produce la secuencia de caracteres sin alineamiento explicito. La decodificacion empleada en evaluacion es *greedy* (sin beam search) sobre imagenes con contraste estirado.

El entrenamiento es un *finetune* sobre `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, usando 108 lineas reales del dataset Pinkas extraidas de 3 paginas de adaptacion. La aumentacion de datos (`exp42_pinkas/pinkas_augment.py`) incluye rotacion A1 con *fold* 0. Las paginas de validacion retenidas son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se declara uso de RLHF ni DPO, dado que la tarea es de transcripcion supervisada con CTC.

## Capacidades

- Reconocimiento optico de escritura manuscrita (HTR) a nivel de linea.
- Decodificacion de secuencias sin segmentacion previa de caracteres, mediante CTC.
- Especializacion en manuscritos historicos hebreos del dataset Pinkas.
- Tolerancia parcial a variaciones de orientacion gracias al entrenamiento con aumentacion por rotacion (A1, fold 0).
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No soporta vision generativa, audio ni generacion de texto libre.
- No dispone de capacidades multilingues declaradas.

## Casos de uso

- Digitalizacion de registros historicos hebreos: el modelo transcribe lineas de manuscritos del corpus Pinkas, acelerando la catalogacion de archivos frente a la transcripcion manual.
- Pipelines de HTR en proyectos de humanidades digitales: se integra como etapa de reconocimiento despues de un detector de lineas, alimentando una base de datos indexable.
- Investigacion en reconocimiento de escritura historica: sirve como punto de partida (*baseline* ajustado) para experimentos de aumentacion de datos o de decodificacion, dado su reducido tamano (5,3 M de parametros).
- Prototipado en entornos con recursos limitados: al ser un modelo de 5,3 M de parametros cabe en CPU y en GPU de consumo, permitiendo experimentar sin infraestructura dedicada.
- Evaluacion comparativa de tecnicas de aumentacion: el registro de rotacion A1 y fold 0 junto con las metricas de validacion permite reproducir y comparar variantes de data augmentation.
- Limpieza y verificacion asistida de transcripciones: combinado con un corrector lexico o un modelo de lenguaje externo, se usa para proponer transcripciones candidatas que un revisor humano valida.
- Analisis de colecciones archivisticas a escala de pagina: procesando pagina a pagina con el detector de lineas y este lector CTC se obtiene una primera transcripcion para busqueda por palabras clave.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1682 | Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) |
| WER | 0.5082 | Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que la tarea no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en fp32 (5,3 M de parametros), completamente viable en CPU.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es mas que suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch/ONNX a partir de los pesos safetensors; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-hhdaugft-aug-f0k3p` | 5,3 M | no disponible | CER 0.1682 / WER 0.5082 (dev Pinkas) | CC-BY-NC-SA-4.0 | Hugging Face (`cyttic`) |
| `cyttic/optionb-crnn-hhdonly-aug-s42` | no disponible | no disponible | no disponible | no disponible | Hugging Face (`cyttic`) |
| Otros modelos HTR para Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables de la misma categoria con datos de rendimiento publicados para el mismo conjunto de validacion.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obliga a compartir igual cualquier obra derivada; ademas exige atribucion.
- El modelo esta ajustado a un dominio muy concreto (manuscritos hebreos del corpus Pinkas) y no generaliza a otros idiomas ni a escritura impresa sin reentrenamiento.
- La tasa de error por palabra (WER 0.5082) es alta, por lo que la salida requiere revision humana en cualquier flujo de produccion.
- Las metricas se han medido con decodificacion greedy y contraste estirado; la decodificacion con beam search o la ausencia de preprocesado pueden alterar el rendimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al proceder de un corpus historico concreto, hereda sus particularidades ortograficas y estilisticas.
- Riesgo de alucinacion: propio de los modelos CTC (inserciones, omisiones y sustituciones de caracteres), no de generacion libre.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe emplearse fuera de la tarea de transcripcion.
- El modelo se ha entrenado con tan solo 108 lineas reales, lo que limita su robustez frente a variaciones de caligrafia, tinta o soporte no vistas.
- El tamano del repo reportado es 0.0 GB, lo que puede indicar que los pesos no estan realmente accesibles o que el reporte del Hub es impreciso; conviene verificarlo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible como URL directa en la informacion proporcionada
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada

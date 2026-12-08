# FraniaChettiar/codet5p-220m-repodoc

## Resumen

FraniaChettiar/codet5p-220m-repodoc es un ajuste fino completo (full fine-tuning) del modelo Salesforce/codet5p-220m, un encoder-decoder T5 especializado en codigo. El modelo resultante se ha entrenado para una tarea concreta de resumen de codigo (code summarization): generar un resumen de una frase a partir del codigo de una funcion Python, con la docstring eliminada. Forma parte de RepoDoc, un proyecto de curso (CS6120) cuyo objetivo es documentar automaticamente funciones de un repositorio.

El modelo conserva la arquitectura original CodeT5+ de 220M de parametros (222.882.048 parametros reales segun los pesos safetensors) y una ventana de entrada de hasta 256 tokens con salida de hasta 128 tokens, suficiente para funciones Python de tamano medio. Se ha entrenado sobre 30.000 ejemplos del split compartido de CodeXGLUE code-to-text (Python) durante 5 epocas en 2 GPU T4, guardando la epoca 3 por mejor BLEU de validacion.

Es relevante como ejemplo de especializacion ligera y reproducible: un modelo pequeno (0,9 GB de repo) que obtiene BLEU-4 de 18,63 en el test completo de CodeXGLUE Python, lo que lo hace apto para pipelines de documentacion automatica en entornos con recursos limitados. No obstante, es un modelo de autor individual, sin licencia declarada ni resultados de benchmarks generales publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (CodeT5+) |
| Parametros totales | 222.882.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada hasta 256 tokens; salida hasta 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor indica cargar en float32 porque el checkpoint base es float16) |
| Idiomas soportados | no disponible (la tarea es codigo Python; resumenes presumiblemente en ingles, no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text2text-generation |
| Modelo base | Salesforce/codet5p-220m |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Salesforce/codet5p-220m, que a su vez es un T5 encoder-decoder adaptado a codigo dentro de la familia CodeT5+. La tarea es text2text-generation: recibe codigo Python (sin docstring) y emite un resumen de una frase. La entrada se trunca a 256 tokens y el objetivo a 128 tokens.

El entrenamiento uso 30.000 ejemplos del split compartido de CodeXGLUE code-to-text (Python), con AdamW, learning rate 5e-5, decaimiento lineal con 5% de warmup, batch efectivo de 32 (16 x 2 pasos de acumulacion) y 5 epocas en 2 GPU T4 con bf16, en 1 h 41 min. Se guardo la epoca 3, la mejor por BLEU de validacion. En inferencia se emplea busqueda por haces con 4 beams. No se documenta RLHF, DPO ni innovaciones arquitectonicas adicionales; el valor esta en el ajuste fino especializado, no en cambios estructurales.

## Capacidades

- Generacion de resumenes de una frase para funciones Python a partir de su codigo.
- Tarea de code summarization (code-to-text) entrenada sobre CodeXGLUE.
- Generacion de texto condicionada a codigo mediante encoder-decoder (text2text-generation).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking ni vision ni audio.
- Capacidades multilingues: no declaradas; el entrenamiento es solo Python.
- No es un modelo de generacion de codigo: su salida es lenguaje natural descriptivo.

## Casos de uso

- Documentacion automatica de repositorios Python: dado el codigo de cada funcion, generar una docstring de una frase para insertarla en el codigo o en un README, reduciendo el trabajo manual de documentacion.
- Generacion de resumenes para revision de codigo: en un pipeline de CI, resumir funciones modificadas en un pull request para facilitar la revision por parte de otros desarrolladores.
- Indexacion y busqueda semantica de codigo: generar resumenes de funciones para alimentar un indice de busqueda o un sistema de recuperacion que permita encontrar funciones por descripcion en lenguaje natural.
- Construccion de bases de conocimiento internas: procesar un monorepo y producir un catalogo de funciones con descripciones, util para onboarding de nuevos miembros del equipo.
- Preprocesamiento para modelos mayores: usar los resumenes como contexto comprimido que se pasa a un LLM de mayor tamano en tareas de analisis o refactorizacion, ahorrando tokens.
- Docstrings en entornos con recursos limitados: al ser un modelo de 220M y 0,9 GB, puede desplegarse en una sola GPU consumer o incluso en CPU para lotes pequenos, sin depender de APIs externas.
- Generacion de changelogs tecnicos: resumir automaticamente funciones nuevas o modificadas entre versiones para redactar notas de release orientadas a desarrolladores.

## Benchmarks y rendimiento

Resultados publicados en la model card (busqueda por haces con 4 beams):

| Test set | Ejemplos | BLEU-4 | ROUGE-L | BERTScore F1 |
|---|---|---|---|---|
| Muestra de test compartida | 2.000 | 19,04 | 36,13 | 89,25 |
| Test completo CodeXGLUE Python | 14.918 | 18,63 | 36,06 | 89,23 |

El BLEU es el BLEU-4 suavizado oficial de CodeXGLUE. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable dado que el modelo esta especializado en una unica tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,9 GB solo para pesos, mas memoria de activaciones; en la practica cabe en cualquier GPU con 4 GB o mas.
- En float16 el modelo base ocupa menos, pero el autor recomienda cargar en float32 por la precision del checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento se hizo en 2 x T4.
- Cabe en GPU consumer sin problema e incluso puede ejecutarse en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (tag endpoints_compatible), y potencialmente ONNX o conversiones a GGUF no documentadas.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento de 5 epocas sobre 30.000 ejemplos en 2 T4 tardo 1 h 41 min, lo que sugiere inferencia rapida por ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FraniaChettiar/codet5p-220m-repodoc | 222,9M | 256 entrada / 128 salida | Code summarization Python | no disponible | Hugging Face (0 descargas, 0 likes) |
| Salesforce/codet5p-220m | 220M | 512 tokens (modelo base) | Preentrenamiento code understanding/generation | BSD-3-Clause (habitual en Salesforce CodeT5+) | Hugging Face, ampliamente usado |
| CodeT5-base | 220M | 512 tokens | Multiples tareas de codigo | BSD-3-Clause | Hugging Face |

La comparativa se limita al modelo base y a CodeT5-base por ser de la misma familia y tamano. No se dispone de datos de benchmarks comparativos directos entre este ajuste fino y otras alternativas de code summarization en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal para produccion.
- Modelo de curso (CS6120) con 0 descargas y 0 likes: sin validacion externa ni mantenimiento conocido.
- Entrenado solo sobre Python y sobre 30.000 ejemplos; el rendimiento en otros lenguajes o en funciones muy largas (mas de 256 tokens) no esta garantizado.
- Ventana de entrada limitada a 256 tokens, lo que trunca funciones largas y puede degradar la calidad del resumen.
- Riesgo de alucinacion: puede generar descripciones plausibles pero incorrectas del comportamiento de la funcion.
- Posibles sesgos heredados del dataset CodeXGLUE y del modelo base, no documentados.
- El tokenizer requiere pasar los tokens `<extra_id_N>` como cadenas adicionales por incompatibilidad con transformers 5; hay que seguir el codigo de la model card para cargarlo correctamente.
- Cargar en float32 por indicacion del autor; usar float16 puede dar resultados inconsistentes.
- No apto para generacion de codigo ni para tareas generales; su uso esta acotado a resumen de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FraniaChettiar/codet5p-220m-repodoc
- Modelo base: https://huggingface.co/Salesforce/codet5p-220m
- Dataset CodeXGLUE: https://github.com/microsoft/CodeXGLUE
- Paper CodeT5+: https://arxiv.org/abs/2305.07922
- Repositorio CodeT5+: https://github.com/salesforce/CodeT5

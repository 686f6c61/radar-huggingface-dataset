# LordNeel/Mference-Pico-3.7B-GGUF

## Resumen

Mference Pico 3.7B es un ajuste fino (fine-tune) de K2-Horizon 3.7B de IFM, publicado por el usuario LordNeel en formato GGUF. Su objetivo es servir como asistente generalista y fiable dentro de la aplicacion Mference en Macs con Apple Silicon, orientado a preguntas rapidas, reescrituras y resumenes. El modelo se distribuye con licencia Apache 2.0 y esta preparado para inferencia conversacional en local.

La relevancia de esta version radica en su empaquetado en GGUF con cuantizacion generada mediante imatrix, lo que facilita su ejecucion en memoria unificada de equipos Apple Silicon y en otros entornos compatibles con llama.cpp. El ajuste fino mejora ligeramente tareas de codigo (HumanEval+), matematicas (MATH-500) e instrucciones (IFEval) respecto al modelo base, a costa de una ligera perdida en MMLU-Pro.

El modelo tiene 5.058.255.360 parametros segun los metadatos del Hub, pese a la denominacion comercial de 3.7B, y se publica como repositorio de 13.9 GB con 1.485 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, inferida del modelo base y de la libreria GGUF; no detallada en la model card |
| Parametros totales | 5.058.255.360 (metadatos del Hub); denominacion comercial 3.7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con generacion mediante imatrix; variantes concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 13.9 GB, libreria gguf) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna ni el proceso de entrenamiento. Se trata de un fine-tune sobre IFM/K2-Horizon-3.7B, segun los metadatos `base_model: IFM/K2-Horizon-3.7B` y `base_model_relation: finetune`. El autor indica que Mference modifico los pesos originales y que la conversion a GGUF se realizo despues de evaluar ambos modelos en BF16.

El paquete GGUF se genero con imatrix, una tecnica de cuantizacion que utiliza informacion de activaciones para mejorar la fidelidad de las matrices cuantizadas. No se indican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a asistente generalista.
- Preguntas rapidas, reescritura y resumen de textos.
- Generacion y resolucion de codigo, evaluada en HumanEval+ con un 81.71% de pass@1.
- Razonamiento matematico, evaluado en MATH-500 con un 91.00%.
- Razonamiento cientifico y de sentido comun, evaluado en GPQA Diamond (56.57%) y MMLU-Pro (59.14%).
- Seguimiento de instrucciones estrictas, evaluado en IFEval strict con un 82.07%.
- Ejecucion local en Apple Silicon mediante el ecosistema GGUF y Mference.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de preguntas rapidas en escritorio: el modelo esta disenado para responder consultas breves dentro de Mference en Macs con Apple Silicon, con un tamano que permite mantenerlo residente en memoria unificada.
- Reescritura y edicion de texto: su ajuste fino orientado a asistente generalista y el rendimiento en IFEval (82.07% strict) lo hacen adecuado para transformar, corregir o reformular parrafos en herramientas de escritorio.
- Resumen de documentos cortos: puede generar resumenes de notas o articulos en flujos locales sin enviar datos a la nube, gracias al formato GGUF y la licencia Apache 2.0.
- Asistencia de programacion ligera: con un 81.71% en HumanEval+ pass@1, es util para autocompletar funciones, explicar fragmentos o proponer correcciones en entornos de desarrollo integrados.
- Apoyo en ejercicios matematicos: el 91.00% en MATH-500 lo hace viable para resolver problemas de nivel escolar y universitario con verificacion manual posterior.
- Prototipado de aplicaciones conversacionales con endpoints compatibles: la etiqueta `endpoints_compatible` permite integrarlo en infraestructuras de inferencia estandar para pruebas de concepto.

## Benchmarks y rendimiento

| Benchmark | Intentos | K2-Horizon | Pico |
|---|---:|---:|---:|
| IFEval · strict | 541 | 81.33% | 82.07% |
| GPQA Diamond | 198 | 53.54% | 56.57% |
| MATH-500 | 500 | 89.80% | 91.00% |
| MMLU-Pro | 350 | 62.29% | 59.14% |
| HumanEval+ · pass@1 | 164 | 79.27% | 81.71% |

Los datos proceden de la model card del autor. Ambos modelos en BF16 se evaluaron una sola vez sobre las mismas preguntas antes de la conversion a GGUF, y las puntuaciones incluyen los cortes (cutoffs). En GPQA, 80 de 198 respuestas de Pico y 89 de 198 de K2-Horizon alcanzaron el limite de salida, por lo que el autor considera que la diferencia en ese benchmark no es concluyente. No se proporcionan comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma explicita. Con 5,06 mil millones de parametros y cuantizaciones GGUF habituales (4-8 bits), el peso del modelo rondaria entre aproximadamente 3 y 6 GB, aunque el autor no publica cifras por variante.
- GPU recomendadas: no disponibles. El modelo esta orientado explicitamente a Apple Silicon.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada, aunque el formato GGUF permite ejecucion en CPU y GPU compatibles con llama.cpp.
- Opciones de despliegue: Mference en Apple Silicon y el ecosistema GGUF (llama.cpp y derivados) por el formato y la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mference Pico 3.7B (GGUF) | 5.058.255.360 | no disponible | HumanEval+ 81.71%; MATH-500 91.00% | Apache 2.0 | Hugging Face, GGUF |
| IFM K2-Horizon 3.7B | no disponible | no disponible | HumanEval+ 79.27%; MATH-500 89.80% | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos adicionales de la misma categoria en el material proporcionado, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El rendimiento en MMLU-Pro empeora 3,14 puntos porcentuales respecto al modelo base, lo que sugiere una ligera perdida en conocimiento general.
- En GPQA Diamond, el 40,4% de las respuestas de Pico (80 de 198) alcanzaron el limite de salida, por lo que la comparacion en razonamiento cientifico no es fiable.
- Los benchmarks se obtuvieron con una unica evaluacion en BF16 antes de la conversion a GGUF; no hay datos sobre el rendimiento de las variantes cuantizadas.
- La longitud de contexto no esta publicada, lo que dificulta planificar tareas de contexto largo.
- Los idiomas soportados no estan documentados; aunque el modelo parece orientado al ingles, no hay confirmacion.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- El ajuste fino es especifico para un asistente ligero local; no hay informacion sobre tool calling, agentes o capacidades multimodales.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que Mference modifico los pesos originales y no se detalla la naturaleza de ese ajuste.

## Enlaces

- Repositorio del modelo: https://huggingface.co/LordNeel/Mference-Pico-3.7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Aplicacion Mference: https://mference.app/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

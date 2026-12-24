# cyttic/hmt-htrvt-stroke1-s43

## Resumen

cyttic/hmt-htrvt-stroke1-s43 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic como parte de un estudio de aumento de datos denominado htr-metrics-transfer. El modelo emplea una arquitectura basada en Vision Transformer (htrvt) con entrenamiento mediante Connectionist Temporal Classification (CTC), una combinacion habitual para la transcripcion de lineas de texto manuscrito sin necesidad de alineaciones a nivel de caracter.

El modelo se entrena sobre el conjunto cyttic/hhd-optionb-split (train menos los escritores de desarrollo) con la aumentacion "stroke1" y semilla 43, y se evalua sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje, obteniendo un CER de 0,0622 y un WER de 0,2855. Su relevancia radica en ser una variante experimental controlada que permite medir el impacto de tecnicas de aumentacion en la transferencia de metricas HTR.

Con 13,8 millones de parametros y un peso de repositorio de 0,1 GB, es un modelo ligero orientado a investigacion en reconocimiento de escritura manuscrita en hebreo, con licencia CC-BY-NC-SA-4.0 que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer para HTR (htrvt) con cabeza CTC |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura htrvt, una variante de Vision Transformer adaptada a reconocimiento de texto manuscrito que procesa imagenes de lineas de texto y produce secuencias de caracteres mediante decodificacion CTC. La cabeza CTC permite entrenar con pares imagen-transcripcion sin alineamiento explicito a nivel de caracter, lo que simplifica el pipeline de datos en corpus manuscritos.

El entrenamiento corresponde a un estudio de aumento de datos (htr-metrics-transfer): modelo base `htrvt`, aumentacion `stroke1` y semilla `43`. Se entrena sobre el split de entrenamiento de cyttic/hhd-optionb-split excluyendo los escritores de desarrollo, y se evalua sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. No se proporcionan datos sobre numero de tokens, composicion del dataset, pasos de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de lineas de texto.
- Decodificacion CTC greedily sin modelo de lenguaje externo.
- Entrenamiento especifico para transferencia de metricas bajo aumentacion de datos (stroke1).
- Capacidad de evaluacion controlada frente a variantes del mismo estudio (mismo backbone htrvt, distintas aumentaciones y semillas).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo thinking.

## Casos de uso

- Transcripcion de manuscritos hebreos historicos: el modelo convierte imagenes de lineas manuscritas en texto, adecuado para digitalizacion de archivos con CER de 0,0622 sobre el conjunto de evaluacion.
- Investigacion en aumentacion de datos HTR: sirve como punto de comparacion controlado (aumentacion stroke1, semilla 43) para medir el efecto de tecnicas de aumento en la transferencia de metricas.
- Evaluacion reproducible de pipelines CTC: al publicarse con semilla y configuracion concretas, permite reproducir el CER/WER reportado con decodificacion greedy y sin LM.
- Prototipado de OCR/HTR en entornos de bajo recursos: con 13,8 millones de parametros y 0,1 GB de pesos, es viable en GPU consumer para experimentos academicos.
- Generacion de datasets etiquetados: puede usarse para pre-anotar lineas manuscritas en hebreo y acelerar la creacion de corpus supervisados.
- Estudio comparativo de backbones htrvt: permite aislar el efecto de la semilla y la aumentacion frente a otras variantes del mismo estudio htr-metrics-transfer.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el test HHD Option-B (decodificacion greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0,0622 |
| WER | 0,2855 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,8 millones de parametros en safetensors (repo de 0,1 GB), la huella en memoria es muy reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por tamano; no se especifican GPU de datacenter.
- Cabe en GPU consumer: si, por el tamano reducido de los pesos.
- Opciones de despliegue: no disponible; al ser un modelo HTR/CTC y no un LLM, no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-stroke1-s43 | 13,8 M | no disponible | CER 0,0622 / WER 0,2855 (HHD Option-B) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer (distintas aumentaciones/semillas) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR generales para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Idioma unico: entrenado y evaluado solo en hebreo (he); no hay evidencia de generalizacion a otros idiomas.
- Rendimiento dependiente del dominio: las metricas (CER 0,0622, WER 0,2855) se reportan sobre HHD Option-B con decodificacion greedy sin modelo de lenguaje; con LM o en otros corpus los resultados pueden variar.
- Riesgo de errores de transcripcion en caracteres ambiguos y palabras poco frecuentes, derivado del WER relativamente alto (0,2855) frente al CER.
- Orientado a investigacion: es una variante experimental de un estudio de aumentacion, no un modelo validado para produccion.
- No se documentan sesgos, datos de entrenamiento ni procedimientos de evaluacion fuera del split indicado.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke1-s43
- Dataset de entrenamiento citado: cyttic/hhd-optionb-split (referencia en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

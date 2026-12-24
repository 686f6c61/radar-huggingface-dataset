# cyttic/hmt-htrvt-photo3-s43

## Resumen

`cyttic/hmt-htrvt-photo3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura de tipo Vision Transformer para HTR, con cabecera de decodificacion CTC, desarrollado por cyttic. Se enmarca en un estudio de aumentacion de datos llamado "htr-metrics-transfer" y combina el backbone `htrvt` con la politica de aumentacion `photo3` y la semilla 43. Cuenta con aproximadamente 13,8 millones de parametros y un tamano de repositorio de 0,1 GB, lo que situa al modelo en la gama ligera propia de los sistemas HTR clasicos mas que en la de los modelos fundacionales.

El modelo se entrenó sobre el conjunto de entrenamiento derivado de `cyttic/hhd-optionb-split`, excluyendo los escritores de validacion, y se evaluo sobre el conjunto de test "HHD Option-B" con decodificacion greedy y sin modelo de lenguaje. El resultado reportado es CER 0,0636 y WER 0,2859. Es relevante como evidencia sobre la transferencia de metricas al cambiar determinados tipos de aumentacion en un pipeline de HTR moderno, no como modelo de proposito general. El idioma de trabajo es el hebreo (`he`) y se distribuye bajo licencia CC BY-NC-SA 4.0, exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer adaptado a HTR (backbone `htrvt`) con cabecera CTC |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a un estudio de aumentacion denominado "htr-metrics-transfer", en el que se varia la politica de aumentacion de datos (`photo3`) manteniendo el backbone de HTR basado en Vision Transformer con decodificacion CTC. La semilla indicada es 43. Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que forman el conjunto de desarrollo, lo que sugiere una configuracion orientada a evaluar generalizacion entre escritores.

Los detalles de la configuracion de entrenamiento (taxa de aprendizaje, epocas, resolucion de imagen, tamano de secuencia) no estan disponibles en la informacion proporcionada; el autor remite a un archivo `results.json` del repositorio para los detalles. No se indica uso de RLHF, DPO ni ningún otro esquema de alineacion, lo cual es coherente con un modelo discriminativo de transcripcion.

## Capacidades

- Transcripcion de texto manuscrito en hebreo a partir de imagenes de documento (linea o region).
- Decodificacion CTC con decodificacion greedy en el protocolo de evaluacion publicado.
- Estadisticas de rendimiento medidas sin modelo de lenguaje adicional.
- Eficiencia en parametros: 13,8 millones de parametros y pesos de 0,1 GB, aptos para CPU.
- No dispone de capacidades generativas en lenguaje natural, tool calling, agentes, vision generica, audio ni modo de razonamiento (thinking mode).
- No hay evidencia de soporte multilingue: los metadatos declaran unicamente `he`.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas con un CER del 6,36 % en el protocolo reportado, util para primeras pasadas sobre fondos documentales digitalizados.
- Pipeline de transcripcion asistida con revision humana: al ser ligero (13,8 M de parametros), puede desplegarse sobre lotes masivos en CPU y reservar la revision humana para los documentos con mayor tasa de error.
- Investigacion sobre aumentacion de datos en HTR: sirve como punto de comparacion de una configuracion concreta (`photo3`, semilla 43) dentro del estudio "htr-metrics-transfer".
- Reproduccion y validacion experimental: al publicarse el `results.json` y los pesos en safetensors, permite reproducir la metrica CER/WER reportada sobre HHD Option-B.
- Integracion en aplicaciones de anotacion de manuscritos hebreos: el modelo puede alimentar interfaces de etiquetado con sugerencias de transcripcion para acelerar el proceso.
- Prototipado de OCR/HTR en entornos de investigacion academicos: la licencia CC BY-NC-SA 4.0 lo hace utilizable en experimentos no comerciales.
- Procesamiento en dispositivos con recursos limitados: su tamano permite inferencia en CPU sin infraestructura de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0636 | HHD Option-B test, decodificacion greedy, sin LM |
| WER | 0,2859 | HHD Option-B test, decodificacion greedy, sin LM |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo es un sistema de transcripcion y no un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,8 millones de parametros (0,1 GB de pesos) es viable en CPU y en practicamente cualquier GPU.
- GPU recomendadas: no disponibles; cualquiera con al menos 1 GB de memoria libre seria suficiente para los pesos.
- Compatibilidad con GPU consumer: si, con cualquier GPU consumer actual (RTX 3060/4060 o superiores); el modelo cabe ampliamente.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el formato safetensors exige un cargador compatible con PyTorch/transformers o un script propio, no se menciona conversión a ONNX o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables concretos en la informacion proporcionada. Los detalles de arquitectura (`htrvt`), dataset (`cyttic/hhd-optionb-split`) y metricas son especificos de los repositorios de cyttic, y no hay datos suficientes para establecer una comparativa cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-photo3-s43 | 13.821.574 | no disponible | CER 0,0636 / WER 0,2859 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier derivado debe compartirse bajo la misma licencia.
- Idiomas: unicamente hebreo (`he`); no se declara soporte para otros idiomas.
- Riesgo de alucinacion inherente en CTC: la decodificacion sin modelo de lenguaje puede producir errores en caracteres ambiguos o escritura degradada; el WER del 28,59 % sobre el conjunto de test indica una tasa de error apreciable a nivel de palabra.
- La evaluacion se realizo con decodificacion greedy sin LM; el rendimiento real en produccion dependera del conjunto de documentos y del postprocesado aplicado.
- Excluyendo los escritores de validacion del entrenamiento, no hay informacion sobre el comportamiento del modelo con escritores fuera del dominio observado en el split.
- Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay una comunidad que haya validado su robustez.
- No se detalla la configuracion de entrada (resolucion, normalizacion, vocabulario), lo que puede complicar su reutilizacion directa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo3-s43
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card)
- Detalles/resultados: `results.json` en el repositorio del modelo (referenciado en la model card)
- No se encontraron paper, blog, repositorio adicional ni demo en la informacion disponible.

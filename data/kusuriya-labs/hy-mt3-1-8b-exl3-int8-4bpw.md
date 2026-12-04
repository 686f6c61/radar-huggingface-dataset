# kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw

## Resumen

Hy-MT3-1.8B-EXL3-INT8-4bpw es una version cuantizada del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por el usuario kusuriya-labs. El modelo original es un transformer denso orientado a traduccion automatica, y esta variante lo comprime a 4 bits por peso mediante el formato propietario EXL3-INT8, reduciendo el repositorio a unos 1,5 GB. La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de cuantizacion con un formato de pesos muy especifico. Segun la model card, el formato EXL3-INT8 con multiplicador mul24 solo es compatible con Shelf, un motor de inferencia del propio autor orientado a GPUs AMD RDNA4 con ROCm. Ni Transformers, ni vLLM, ni ExLlamaV3 pueden cargarlo directamente, lo que limita su uso a ese ecosistema concreto.

El nombre comercial indica 1.8B de parametros, pero el recuento real de safetensors es de 727.586.816 parametros, un dato que conviene tener en cuenta al planificar el despliegue. La informacion publica disponible es escasa: no hay idiomas declarados, no hay benchmarks y la model card se limita a describir el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, segun tag de Hugging Face) |
| Parametros totales | 727.586.816 (dato real de safetensors); el nombre indica 1.8B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8, 4.0 bits por peso en decoder, head_bits 6, out_scales siempre activo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8, multiplicador mul24 `0x00DCD12D`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B es un transformer denso de la familia Hunyuan, segun el tag hunyuan_v1_dense, especializado en traduccion automatica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card del derivado no los reproduce.

Esta variante no reentrena nada: aplica cuantizacion post-entrenamiento en formato EXL3-INT8 con 4.0 bits por peso en el decoder y 6 bits en la cabeza, calibrada con 250 filas de 2048 columnas. El resultado ocupa 1.455.286.247 bytes en safetensors. La innovacion tecnica, si se puede llamar asi, es el uso del multiplicador mul24 propio de Shelf, que impide la carga en los runtimes habituales.

## Capacidades

- Traduccion automatica: es la tarea declarada en el pipeline (translation) y la unica documentada.
- Generacion de texto derivada de la tarea de traduccion, sin detalles publicados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en la ficha de Hugging Face).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Traduccion por lotes en infraestructura AMD: con una GPU RDNA4 y el motor Shelf, el modelo cabe en memoria y puede procesar documentos de forma secuencial; es el escenario para el que existe este artefacto.
- Prototipado de pipelines de traduccion en ROCm: util para equipos que ya trabajan con el stack de AMD y quieren validar un traductor de bajo coste de memoria antes de invertir en modelos mayores.
- Traduccion en entornos con VRAM limitada: los 1,5 GB del repositorio permiten cargar el modelo en GPUs de gama media, siempre que sean RDNA4 y usen Shelf.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de EXL3-INT8 frente al modelo base en tareas de traduccion.
- Traduccion de documentacion tecnica interna: para equipos con hardware AMD que necesiten un traductor local sin dependencia de APIs externas.
- Investigacion sobre formatos de cuantizacion: el par modelo-motor es un caso de estudio de formatos propietarios y su impacto en la portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5 GB para los pesos en el formato EXL3-INT8; el overhead del runtime de Shelf no esta documentado.
- GPU recomendadas: exclusivamente AMD RDNA4 (serie RX 9000 y equivalentes) con ROCm, segun la model card.
- GPU consumer: si, en tarjetas RDNA4 de gama media, pero no en NVIDIA ni en generaciones AMD anteriores.
- Opciones de despliegue: solo Shelf (https://github.com/kusuriya-labs/shelf). Transformers, vLLM y ExLlamaV3 no pueden cargarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-EXL3-INT8-4bpw | 727,6 M reales | no disponible | EXL3-INT8 (solo Shelf) | Apache-2.0 | Hugging Face, 24 descargas |
| tencent/Hy-MT3-1.8B (base) | no disponible en esta ficha | no disponible | safetensors estandar | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | GGUF / otros | Apache-2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato EXL3-INT8 con mul24 solo funciona en Shelf sobre RDNA4; no es portable a NVIDIA, a ROCm en otras arquitecturas ni a los runtimes estandar.
- Discrepancia de parametros: el nombre indica 1.8B pero el recuento real es de 727,6 M; conviene verificar el modelo base antes de asumir capacidades.
- Idiomas no declarados: no hay lista oficial de lenguas soportadas, lo que impide garantizar cobertura para un par concreto.
- Sin benchmarks: no hay evidencia publicada de la perdida de calidad frente al modelo original tras la cuantizacion a 4 bits.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede manifestarse como omisiones o invenciones de contenido, y no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; dependen del dataset del modelo base, que no se describe.
- Licencia: Apache-2.0 permite uso comercial, pero el autor incluye el LICENSE.txt original y recomienda revisarlo; la dependencia de Shelf anade una capa de software de terceros cuyo licenciamiento conviene comprobar por separado.
- Madurez: 24 descargas y cero likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Motor de inferencia Shelf: https://github.com/kusuriya-labs/shelf

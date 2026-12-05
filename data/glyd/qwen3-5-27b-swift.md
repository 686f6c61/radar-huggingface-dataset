# glyd/Qwen3.5-27B-swift

## Resumen

Qwen3.5-27B-swift, publicado en Hugging Face bajo el nombre de repositorio `linnet`, es una cuantizacion de tipo lossy del modelo Qwen/Qwen3.5-27B realizada por el usuario glyd, autor del motor de inferencia Glyd. Se trata de un checkpoint empaquetado a aproximadamente 5,5 bits por peso que reduce el tamano de descarga de 53,8 GB en bf16 a 18,6 GB, un 65% menos, manteniendo la licencia Apache-2.0 del modelo original.

El modelo base Qwen3.5-27B es un transformer denso de Qwen con 26.895.998.464 parametros; el checkpoint cuantizado contiene 18.525.438.770 parametros empaquetados en safetensors. La cuantizacion se realizo una sola vez a partir de los pesos bf16 originales (commit `fc05daec`), con una divergencia KL respecto a bf16 de 0,0173 medida sobre WikiText-2, lo que lo situa como una opcion mas agresiva en compresion que la variante `kestrel` del mismo autor (22,0 GB, KL 0,00789).

Su relevancia practica es que permite ejecutar un modelo de casi 27.000 millones de parametros en una unica GPU consumer de 24 GB, incluyendo contextos de hasta 32k tokens, con un throughput medido de 46 tokens/s en una RTX 4090. La contrapartida es que depende exclusivamente del motor propietario de Glyd y no es compatible con vLLM ni transformers en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (modelo base); 18.525.438.770 en el checkpoint cuantizado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32k tokens verificado en RTX 4090, L40S y RTX A6000 |
| Tipos de cuantizacion | Cuantizacion lossy a ~5,5 bits por peso (formato linnet de Glyd) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y motor Glyd) |
| Formato de pesos | safetensors (empaquetado propietario de Glyd, libreria `glyd`) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Qwen/Qwen3.5-27B, un transformer denso de la familia Qwen3.5 con 26.895.998.464 parametros. No se dispone de informacion en la model card sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo base incorpora fases de RLHF, DPO u otras tecnicas de alineacion; esos datos corresponden a la model card del modelo original, no incluida en la informacion proporcionada.

La innovacion tecnica de este repositorio es el esquema de cuantizacion `linnet` de Glyd, que empaqueta los pesos a aproximadamente 5,5 bits por peso en una unica pasada desde bf16. La model card advierte que las etiquetas del Hub de "8-bit precision" y "Model size" cuentan bytes empaquetados y no reflejan la precision efectiva. La cuantizacion es explicitamente lossy, con una divergencia KL de 0,0173 frente a bf16 sobre WikiText-2. El modelo es solo de texto: la parte de vision del modelo original no esta incluida en el checkpoint.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` y tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B, aunque no se detallan en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida; el checkpoint es solo texto.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Contexto largo: maneja hasta 32k tokens en GPUs con 24 GB o mas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion de trabajo con GPU consumer: ejecutar un modelo de ~27B en una RTX 4090 con 20,8 GB de memoria a contexto de 4k y 46 tokens/s, adecuado para prototipado local de asistentes conversacionales sin depender de la nube.
- Procesamiento de documentos largos: con 32k tokens de contexto en una unica GPU de 24 GB, permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Generacion de codigo en local: integrable en editores o scripts de desarrollo para autocompletado y explicacion de codigo, siempre que el pipeline acepte el motor Glyd en lugar de vLLM o transformers.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 32k tokens, con latencia de primer token de 482 ms en RTX 4090.
- Investigacion sobre cuantizacion: util como referencia empirica para estudiar el impacto de la compresion a ~5,5 bits (KL 0,0173 frente a bf16) en tareas de generacion.
- Evaluacion comparativa de motores de inferencia: permite medir throughput y memoria de Glyd frente a otras soluciones sobre el mismo modelo base.
- Entornos con restricciones de almacenamiento o ancho de banda: el tamano de 18,6 GB frente a 53,8 GB en bf16 reduce tiempos de descarga y requisitos de disco en despliegues repetidos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son de rendimiento y fidelidad de cuantizacion:

| Metrica | bf16 (original) | Qwen FP8 | kestrel | linnet (este repo) |
|---|---|---|---|---|
| Tamano | 53,8 GB | 29,5 GB | 22,0 GB | 18,6 GB |
| Reduccion vs bf16 | – | 45% | 59% | 65% |
| KL vs bf16 (WikiText-2) | 0 | no disponible | 0,00789 | 0,0173 |
| Tokens/s en RTX 4090 | no disponible | no disponible | 40 | 46 |

Rendimiento por GPU (glyd 0.29.4, contexto de 4k, una GPU):

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---|---|---|---|
| RTX 4090 | 46 | 482 ms | 20,8 GB | Si |
| L40S | 36 | 428 ms | 20,9 GB | Si |
| RTX A6000 | 34 | 725 ms | 20,7 GB | Si |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,8 GB en RTX 4090 a contexto de 4k; 20,9 GB en L40S; 20,7 GB en RTX A6000.
- GPU recomendadas: RTX 4090 (24 GB), L40S (48 GB), RTX A6000 (48 GB). Cabe en GPU consumer de 24 GB como la RTX 4090; no cabe en GPUs de 16 GB o menos.
- Contexto largo: soporta 32k tokens en las tres GPUs anteriores.
- Sistema operativo y driver: Linux con GPU NVIDIA y driver 580 o superior.
- Motor de despliegue: exclusivamente Glyd (`glyd run`, version 0.35.1 o superior). No compatible con vLLM ni transformers en el momento de la publicacion.
- Latencia y throughput: 46 tokens/s y 482 ms hasta el primer token en RTX 4090; 36 tokens/s y 428 ms en L40S; 34 tokens/s y 725 ms en RTX A6000.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | KL vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-27B bf16 | 26,9B | 53,8 GB | no disponible | 0 | Apache-2.0 | Hugging Face, compatible con ecosistema estandar |
| Qwen FP8 | 26,9B | 29,5 GB | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-27B-kestrel | 26,9B | 22,0 GB | no disponible | 0,00789 | Apache-2.0 | Hugging Face, motor Glyd |
| Qwen3.5-27B-swift (linnet) | 26,9B | 18,6 GB | 32k | 0,0173 | Apache-2.0 | Hugging Face, solo motor Glyd |

Frente a la version bf16 y a la cuantizacion FP8 oficial, este checkpoint ofrece el menor tamano de descarga a costa de mayor divergencia respecto a bf16 y de dependencia del motor Glyd. Frente a `kestrel`, del mismo autor, gana 3,4 GB de tamano y 6 tokens/s en RTX 4090, pero duplica aproximadamente la KL (0,0173 frente a 0,00789). No se dispone de datos de benchmarks de calidad para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion lossy: la divergencia KL de 0,0173 frente a bf16 implica degradacion en la distribucion de probabilidades del siguiente token; puede afectar a tareas sensibles a la precision.
- Dependencia de motor: solo funciona con Glyd 0.35.1 o superior; no es compatible con vLLM ni transformers, lo que limita su integracion en infraestructuras existentes.
- Plataforma: requiere Linux con GPU NVIDIA y driver 580 o superior; sin soporte documentado para otras plataformas.
- Solo texto: la capacidad de vision del modelo base no esta incluida.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la model card; deben evaluarse especificamente antes de un uso en produccion.
- Etiquetas del Hub: las etiquetas de "8-bit precision" y "Model size" no reflejan la precision real (~5,5 bits por peso); conviene no usarlas para estimar calidad.
- Licencia: Apache-2.0 permite uso comercial de los pesos y del motor, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y de las dependencias del motor Glyd.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.5-27B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/fc05daec18b0a78c049392ed2e771dde82bdf654
- Variante kestrel del mismo autor: https://huggingface.co/glyd/Qwen3.5-27B-kestrel
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh

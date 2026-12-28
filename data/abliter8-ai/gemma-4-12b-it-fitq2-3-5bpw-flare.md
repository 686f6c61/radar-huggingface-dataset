# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-FLARE es una cuantizacion en formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 3,5 bits por peso (bpw) del checkpoint `google/gemma-4-12B-it` de Google, distribuida por el usuario abliter8-ai junto con el kit de integracion Hyperflare/`b12x` para GPU NVIDIA Blackwell (SM120/SM121a). El modelo subyacente es multimodal (entrada de texto, imagen y audio; pipeline `image-text-to-text`), tiene 11,96 mil millones de parametros y una ventana de contexto de 262.144 tokens.

El interes de esta version es el compromiso velocidad/memoria: a 3,5 bpw el modelo cabe en 8,09 GiB de pesos y alcanza velocidades de decodificacion altas (91,2 tok/s en una RTX 5070 Ti con el binario `s8`), a costa de una divergencia elevada frente al modelo original (KLD media de 0,3646 y PPL de 22,5146 frente a 20,8800 en BF16). El propio autor advierte de que, si hay VRAM suficiente, conviene usar la variante de 4,5 bpw (KLD 0,0703).

Este repositorio no contiene un nucleo `.flare` autonomo, sino los pesos FITQ 2.0 en safetensors junto con kernels CUDA compilados y parches de carga; no consta ninguna ejecucion registrada en el registro del autor para esta revision concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `gemma4_unified`); el repo no documenta detalles internos |
| Parametros totales | 11.960 millones en el modelo original; 3.302.972.464 parametros en los pesos publicados segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 con asignacion trellis a 3,5 bpw sobre 328 matrices (codigos `fitq_fq2`: 121, `fitq_q3k5`: 72, `fitq_q4k6`: 69) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 segun la etiqueta del Hub; la model card enlaza la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | Safetensors FITQ 2.0 + biblioteca de kernels CUDA `.so` (7 archivos grandes, 8,09 GiB, 41 archivos en total) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer instructivo de 11,96 mil millones de parametros con entrada multimodal (texto, imagen y audio) y contexto de 262.144 tokens. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta distribucion es el esquema de cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato abierto de pesos y cuantizador desarrollado por Morrowmake (especificacion del formato CC BY 4.0, cuantizador Apache-2.0). La cuantizacion trellis agrupa pesos en lugar de redondearlos individualmente, lo que permite asignar codigos de distinta precision (`fitq_fq2`, `fitq_q3k5`, `fitq_q4k6`) a cada matriz segun su sensibilidad. El kit FLARE anade kernels CUDA compilados con `opt2` y parches de cargador para sm_120 (RTX 5070 Ti y 5060 Ti), sm_121a (DGX Spark GB10) y sm_86 (RTX 3090).

## Capacidades

- Generacion de texto conversacional con plantilla de instrucciones (variante `-it`).
- Comprension de imagenes y audio como entrada (pipeline `image-text-to-text`).
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos.
- Razonamiento y matematicas: en la evaluacion uniforme de 4K del modelo base se reportan MATH 3/10 y MMLU 9/10.
- Generacion de codigo: LCB 3/10 en la misma evaluacion; el autor advierte de que el ruido por debajo de 4,5 bpw degrada matematicas y codigo.
- Seguimiento de instrucciones: IFEval 7/10 en el modelo base.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.

## Casos de uso

- **Asistente multimodal de escritorio en GPU de consumo**: con 8,09 GiB de pesos, una RTX 5070 Ti o 5060 Ti puede ejecutar el modelo en local con Hyperflare y procesar texto e imagen con 262.144 tokens de contexto, sin depender de la nube.
- **Analisis de documentos largos**: el contexto de 262.144 tokens permite resumir o consultar informes extensos; hay que tener en cuenta que la cuantizacion a 3,5 bpw introduce ruido medible (KLD 0,3646), por lo que conviene limitar los casos de alta precision.
- **Prototipado en equipos DGX Spark (GB10)**: el kernel `aarch64_sm121a_opt.so` esta verificado para sm_121a con 0 spills y 495,9 GB/s; se reportan 51,3/59,9 tok/s en configuracion `s8` y 1.615 pp/s de prefill.
- **Generacion de codigo y matematicas con baja exigencia**: util para autocompletado y borradores, pero el rendimiento en LCB (3/10) y MATH (3/10) del base sugiere no usarlo como unico verificador; debe combinarse con tests.
- **Seguimiento de instrucciones en asistentes conversacionales**: IFEval 7/10 en el base es razonable para chatbots multi-turno con moderacion de errores.
- **Evaluacion comparativa de cuantizaciones**: como punto intermedio de la familia FITQ2 (junto a 4,5 bpw y Heretic), permite medir el impacto de bajar de 4,5 a 3,5 bpw en tareas concretas.
- **Despliegue en infraestructura sin internet**: el kit incluye kernels CUDA y parches de cargador ya compilados, lo que simplifica instalaciones aisladas en Blackwell.

## Benchmarks y rendimiento

El repositorio no registra ejecuciones propias. Los datos siguientes provienen de la revision anterior de la model card, no de mediciones nuevas sobre esta revision:

| Metrica | Valor | Referencia |
|---|---|---|
| PPL (FITQ2 3,5 bpw) | 22,5146 | 20,8800 en BF16 |
| KLD media | 0,3646 | 0,0703 a 4,5 bpw |
| KLD mediana | 0,1779 | — |
| KLD p90 | 0,8523 | — |
| Uniforme 4K (base) | 55,0% (22/40) | LCB 3/10, MATH 3/10, MMLU 9/10, IFEval 7/10 |
| Velocidad RTX 5070 Ti `s8` | 91,2 / 140,2 tok/s | Ancho de banda opt2 1.283,0 GB/s |
| Velocidad RTX 5060 Ti `s8` | 54,9 / 84,4 tok/s | Ancho de banda opt2 696,9 GB/s |
| Velocidad Spark GB10 `s8` | 51,3 / 59,9 tok/s | 1.615 pp/s; C12 146,6 en modo plain |
| RTX 3090 (sm_86) | kernel verificado | 678,1 GB/s, 0 spills |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible, mas alla de las fracciones de 10 indicadas.

## Requisitos de hardware

- **VRAM estimada**: los pesos suman 8,09 GiB; hay que anadir la cache de contexto y los buffers de trabajo del motor. Para un contexto completo de 262.144 tokens el requisito crece de forma significativa y no se documenta cifra exacta.
- **GPU objetivo**: NVIDIA Blackwell sm_120 (RTX 5070 Ti, RTX 5060 Ti) y sm_121a (DGX Spark GB10). El kernel universal `universal_opt2.so` esta verificado en RTX 3090 (sm_86).
- **GPU AMD Strix Halo**: no es compatible con este repositorio (envia kernels CUDA); el autor remite a los repositorios hermanos `.faf` / `-STRATA`.
- **Cabe en GPU de consumo**: si, en RTX 5070 Ti y RTX 5060 Ti con el binario `opt2` de Hyperflare.
- **Opciones de despliegue**: Hyperflare / `b12x` es el motor previsto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: ver tabla de benchmarks; el autor advierte de que, si el presupuesto de VRAM permite unos 8,6 GiB, conviene pasar a la variante 4,5 bpw por su mucho menor KLD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3,5 bpw FLARE) | 11,96B base | 262.144 | KLD 0,3646; PPL 22,5146 | Apache-2.0 (etiqueta Hub) / Gemma 4 license (enlace card) | Hugging Face |
| Gemma-4-12B-it-FITQ2-4,5bpw | 11,96B base | 262.144 | KLD 0,0703; 80,0% | Apache-2.0 | Hugging Face |
| Gemma-4-12B-it-Heretic-FITQ2-4,5bpw | 11,96B base | 262.144 | 82,5% | Apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (BF16) | 11,96B | 262.144 | PPL 20,8800 (referencia) | Gemma 4 license | Hugging Face |

No se han incluido modelos de otras familias por no disponer de datos comparables en la informacion suministrada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw eleva la KLD a 0,3646, mas de cinco veces la de la variante de 4,5 bpw; el autor desaconseja usarla si hay VRAM para 4,5 bpw.
- Se degradan tareas de matematicas y codigo, segun el propio aviso de la card.
- No consta ninguna ejecucion registrada de este repositorio en el registro del autor; las cifras proceden de una revision anterior y deben tratarse como no verificadas.
- La licencia presenta ambiguedad: la etiqueta del Hub indica Apache-2.0, pero la model card enlaza la licencia propietaria de Gemma 4; conviene revisar ambas antes de uso comercial.
- El kit solo trae kernels CUDA para NVIDIA (Blackwell y sm_86 universal); no es ejecutable en AMD Strix Halo.
- No se documentan sesgos, idiomas soportados ni comportamiento frente a alucinacion; al derivar de un modelo abliterado del ecosistema, estas consideraciones deben evaluarse empiricamente antes de produccion.
- El repositorio no contiene un `.flare` autonomo: requiere aplicar los parches de cargador incluidos y el entorno Hyperflare/`b12x`.
- No hay soporte documentado para vLLM, llama.cpp u otros motores estandar, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it (revision enlazada: `43c9d014b2`)
- Modelo base cuantizado: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Variante 4,5 bpw recomendada: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Coleccion FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Revision de archivos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE/tree/7adfd67c282a
- Repositorio del cuantizador FITQ: https://github.com/Morrowmake/fitq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

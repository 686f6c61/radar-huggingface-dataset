# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE

## Resumen

`Gemma-4-12B-it-FITQ2-3.5bpw-FLARE` es una cuantizacion de 3,5 bits por peso (bpw) del checkpoint instruccional Gemma 4 12B de Google, publicada por abliter8-ai mediante el formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation) junto con el kit de kernels CUDA que necesita Hyperflare/`b12x` en GPUs NVIDIA Blackwell. El modelo base tiene 11,96 mil millones de parametros, acepta texto, imagen y audio como entrada y declara una ventana de contexto de 262.144 tokens.

El paquete ocupa 8,09 GiB en 41 ficheros (7 de ellos grandes en Git LFS) y esta pensado para ejecutarse en tarjetas con poca VRAM: la model card cita 91,2 tok/s de decodificacion en una RTX 5070 Ti y 140,2 tok/s en el mejor caso. Es relevante ahora porque combina un modelo multimodal de 12B con una cuantizacion agresiva y kernels especificos para SM120/SM121a, una combinacion poco comun que permite inferencia multimodal de contexto muy largo en GPU de consumo.

La advertencia principal del autor es el coste de calidad: la divergencia KL media frente al modelo en BF16 sube a 0,3646 y la perplejidad pasa de 20,8800 (BF16) a 22,5146, frente a KLD 0,0703 en la variante de 4,5 bpw. El autor recomienda explicitamente usar 4,5 bpw si la VRAM permite unos 8,6 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (transformer multimodal, segun la etiqueta de arquitectura del Hub); detalles internos no disponibles |
| Parametros totales | 11.960.000.000 en el modelo de partida (`google/gemma-4-12B-it`); el checkpoint cuantizado declara 3.302.972.464 en los metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3,5 bpw FITQ 2.0 con asignacion trellis (328 matrices); codigos `fitq_fq2` (121), `fitq_q3k5` (72), `fitq_q4k6` (69) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el campo `license` del repo); el enlace de licencia apunta a la licencia de Gemma 4 de Google |
| Formato de pesos | safetensors (shards FITQ 2.0) mas binarios CUDA `.so` compilados y parches de cargador |

Datos adicionales del repo: tamano total 8,09 GiB (8.687.373.616 bytes), revision `ac93c8450e11`, pipeline `image-text-to-text`, libreria `fitq2`, 170 descargas y 0 likes.

## Arquitectura y entrenamiento

La arquitectura heredada corresponde a Gemma 4 12B de Google, con soporte multimodal de texto, imagen y audio. La model card no detalla el numero de capas, la atencion, la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; toda esa informacion figura como no disponible.

La innovacion destacable esta en la cuantizacion: FITQ 2.0, formato y cuantizador abiertos de Morrowmake (especificacion del formato bajo CC BY 4.0, cuantizador bajo Apache-2.0). El metodo parte de la codificacion trellis, que en lugar de redondear cada peso de forma independiente almacena grupos de pesos de forma conjunta, y aplica una asignacion por matriz (`3.5 bpw · 328 matrices`). Sobre el modelo se aplica un kit de compilacion Hyperflare/`b12x` con binarios `.so` CUDA para SM120 y SM121a, parches de cargador y tres comprobaciones de paridad en proyecciones SM120. No es un archivo `.flare` autonomo: lleva incluidos los safetensors FITQ 2.0 y los kernels universales y ARM64.

Segun la model card, la variante en BF16 de referencia tiene PPL 20,8800 y esta cuantizacion alcanza PPL 22,5146, con KLD medio 0,3646, KLD mediano 0,1779 y p90 0,8523. La evaluacion "Uniform 4K" del modelo base no abliterado da 55,0 % (22/40): LCB 3/10, MATH 3/10, MMLU 9/10, IFEval 7/10. El propio autor advierte que el ruido de cuantizacion por debajo de 4,5 bpw degrada matematicas y codigo.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`conversational`), orientada a instrucciones.
- Entrada multimodal: texto, imagen y audio, con salida de texto (`image-text-to-text`).
- Ventana de contexto de 262.144 tokens, apta para conversaciones y documentos extensos.
- Razonamiento de varios pasos y uso como agente: la model card remite a un `AGENTS.md` antes de la puesta en marcha y las etiquetas incluyen `agents`.
- Ejecucion sobre GPU NVIDIA Blackwell (SM120/SM121a) con kernels CUDA optimizados; tambien hay kernel universal para SM86.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no disponible.

Conviene tratar todas estas capacidades como declaradas en la model card anterior: el autor indica que no hay ninguna ejecucion registrada en su registro para esta revision y que las cifras se arrastran de una revision previa.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta texto, imagen y audio, de modo que puede recibir capturas, fotos de producto o notas de voz junto al texto y responder en la misma conversacion. Los 262.144 tokens de contexto permiten mantener historiales largos sin truncar.
- Asistencia sobre documentacion extensa: analisis de contratos, manuales o informes con muchas paginas en una sola pasada, aprovechando el contexto de 262K; adecuado cuando se busca un modelo de 12B que quepa en GPU de consumo.
- Procesamiento de imagenes en flujo de trabajo local: clasificacion, extraccion de datos de capturas o validacion de imagenes en un pipeline offline sobre una RTX 5070 Ti o 5060 Ti, con los kernels `b12x` optimizados para SM120.
- Prototipado de agentes en estaciones DGX Spark: el repo incluye `aarch64_sm121a_opt.so` verificado a nivel de kernel (495,9 GB/s, 0 spills), lo que permite desplegar el modelo en un equipo GB10 sin recompilar.
- Inferencia de baja latencia en escritorio: con 91,2 tok/s de decodificacion en RTX 5070 Ti (opt2, 1.283,0 GB/s de ancho de banda efectivo), es viable para asistentes interactivos locales y demos en tiempo real.
- Experimentacion academica con cuantizacion trellis: el repo sirve como referencia reproducible para medir el compromiso entre bits por peso, KLD y velocidad, dado que publica PPL, KLD medio, mediano y p90 junto con los codigos de cuantizacion empleados.
- Evaluacion comparativa de tier de bits: util para decidir entre 3,5 bpw (mas velocidad, KLD 0,3646) y 4,5 bpw (KLD 0,0703) en funcion de la VRAM disponible.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad (PPL) | 22,5146 | 20,8800 en BF16 |
| KLD medio | 0,3646 | 0,0703 en la variante 4,5 bpw |
| KLD mediano | 0,1779 | no disponible |
| KLD p90 | 0,8523 | no disponible |
| Uniform 4K (modelo base, 40 items) | 55,0 % (22/40) | no disponible |
| LiveCodeBench (LCB) | 3/10 | no disponible |
| MATH | 3/10 | no disponible |
| MMLU | 9/10 | no disponible |
| IFEval | 7/10 | no disponible |

Rendimiento declarado: RTX 5070 Ti `s8` 91,2/140,2 tok/s; RTX 5060 Ti `s8` 54,9/84,4 tok/s; Spark GB10 `s8` 51,3/59,9 tok/s y `C12 146,6 plain` con 1.615 pp/s de prefill. No se han publicado resultados de benchmarks estandar adicionales (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano de descarga: 8,09 GiB en 41 ficheros. Es tamano de descarga, no requisito de memoria: la cache de contexto y los buffers de trabajo del motor se suman por encima.
- Blackwell (SM120): RTX 5070 Ti y RTX 5060 Ti, con el `.so` opt2 de Hyperflare/`b12x` en estado `parity-ok`; ancho de banda optimizado de 1.283,0 GB/s y 696,9 GB/s respectivamente.
- DGX Spark (GB10, SM121a): kernel `aarch64_sm121a_opt.so` verificado, 495,9 GB/s y 0 spills.
- RTX 3090 (SM86): kernel `universal_opt2.so` verificado, 678,1 GB/s y 0 spills.
- AMD Strix Halo: la card indica usar `faf` / `-STRATA` en su lugar, porque FLARE distribuye kernels CUDA.
- Consumo VRAM estimado: no disponible de forma explicita; el autor menciona que la variante de 4,5 bpw requiere aproximadamente 8,6 GiB si la VRAM lo permite.
- Motores de despliegue: el repo esta pensado para Hyperflare/`b12x` con los binarios CUDA incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla anterior. No hay datos registrados de ejecucion de esta revision concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Velocidad | Licencia |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-FLARE | 11,96B (base) | 262.144 | KLD 0,3646; PPL 22,5146 | 91,2/140,2 tok/s en RTX 5070 Ti | apache-2.0 en el repo |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96B (base) | 262.144 | KLD 0,0703; 80,0 % | 80,0 % recogido en la card, sin tok/s | apache-2.0 en el repo |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96B (base) | 262.144 | 82,5 % | no disponible | apache-2.0 en el repo |
| `google/gemma-4-12B-it` | 11,96B | 262.144 | BF16 de referencia (PPL 20,8800) | no disponible | licencia de Gemma 4 de Google |

No se dispone de comparativas con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad cuantitativa notable: KLD medio 0,3646 es mas de cinco veces la de la variante de 4,5 bpw (0,0703); el autor recomienda subir a 4,5 bpw si hay VRAM suficiente.
- Degradacion en matematicas y codigo: la propia card senala que el ruido de cuantizacion por debajo de 4,5 bpw perjudica estas tareas; MATH y LCB quedan en 3/10 sobre la evaluacion Uniform 4K del modelo base.
- Movilizacion de datos de idioma: los idiomas soportados no estan disponibles, por lo que no se puede asumir cobertura multilingue verificada.
- Sin ejecuciones registradas para esta revision: las cifras publicadas proceden de una revision anterior del repositorio, asi que no hay evidencia medida del rendimiento real de estos ficheros concretos.
- Restriccion de hardware: los `.so` incluidos son para SM120/SM121a; en otras arquitecturas hay que recurrir al kernel universal o a otros repositorios de la familia (`,faf`, `-STRATA` para AMD).
- Ambiguedad de licencia: el campo del repo declara apache-2.0, pero el autor enlaza la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de producción.
- Riesgo de alucinacion y sesgos: no hay informacion especifica publicada en la model card; debe evaluarse empiricamente antes del despliegue.
- Uso de contexto largo: los 262.144 tokens declarados son ventana nominal; el autor no publica mediciones de degradacion con contextos largos en esta cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE
- Revision analizada: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE/tree/ac93c8450e116b9fc610ee6cadcccdad7e868e65
- Modelo base cuantizado: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Modelo de partida: https://huggingface.co/google/gemma-4-12B-it
- Coleccion FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Variante 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Repositorio de FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de configuracion de agentes: ./AGENTS.md (en el propio repositorio)

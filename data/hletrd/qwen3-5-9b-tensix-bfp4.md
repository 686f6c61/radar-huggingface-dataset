# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion empaquetada de Qwen/Qwen3.5-9B publicada por el usuario hletrd (proyecto comunitario Xylolabs) para su ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante el stack tt-metal, ttnn y tt-forge. El modelo base es un transformer multimodal de 9B de parametros de la familia Qwen3.5, con pipeline image-text-to-text, y esta version redistribuye sus pesos en formato block floating point (bfloat4_b y bfloat8_b) almacenados como tiles Tensix.

El objetivo es reducir el peso en disco y el coste computacional de la inferencia en hardware Tensix: la variante bfp4-packed ocupa 9,374 GB empaquetados frente a los 12,833 GB de bfp8-packed, con un impacto medido en calidad (KL media de 0,03473 frente a 0,00074 sobre 16.312 posiciones en ingles y coreano). No es un modelo nuevo, sino una transformacion de pesos del checkpoint original, por lo que hereda arquitectura, contexto e idiomas del modelo base.

Su relevancia radica en habilitar el despliegue de un LLM de 9B en tarjetas Tenstorrent con consumo y latencia medidos: 60,48 tokens/s en decode con un solo chip Blackhole p300c en bfp4-packed, y hasta 124,11 tokens/s con TP4, con cifras de energia por token (1,214 J/tok en 1 chip) publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-9B; incluye modulos Attention, DeltaNet y MLP segun la model card) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: bfloat4_b (bfp4-packed) y bfloat8_b (bfp8-packed); resto de capas en BF16/FP32 |
| Idiomas soportados | no disponible en la metadata; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors en el repo); despaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-9B, un modelo multimodal de 9.000 millones de parametros con pipeline image-text-to-text. La model card de esta version cuantizada menciona bloques de atencion, DeltaNet y MLP como las secciones cuantizadas a bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en BF16/FP32. Los pesos se almacenan como tiles Tensix, el formato nativo de los aceleradores de Tenstorrent, y se generan con la herramienta tensix-bfp-gptq del proyecto Xylolabs.

No se proporciona informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento de cuantizacion mas alla de la referencia a block floating point y a la herramienta tensix-bfp-gptq. La evaluacion de la cuantizacion se realiza mediante divergencia KL frente al modelo original sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat: 0,03473 para bfp4-packed y 0,00074 para bfp8-packed. La model card indica paridad greedy 32/32 en Blackhole con tensix-runner.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text en la metadata del repo).
- Procesamiento de imagenes y texto combinados, heredado del modelo base Qwen3.5-9B.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte multilingue: no documentado en la model card; la evaluacion KL incluye ingles y coreano.
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c) mediante tensix-runner, con decodificacion de texto trazada (traced text decode) y MTP desactivado en las mediciones publicadas.
- Compatibilidad con tensor parallelism (TP2 y TP4) para escalar throughput en configuraciones multi-chip.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole: ejecutar un LLM de 9B en TT-QuietBox 2 con tensix-runner, usando bfp4-packed para maximizar tokens/s y eficiencia energetica (60,48 tok/s y 1,214 J/tok con un chip).
- Servicio de inferencia multimodal en edge: el pipeline image-text-to-text permite procesar imagenes y texto en un entorno de bajo consumo (74,3 W medidos en un chip Blackhole en bfp4-packed).
- Escalado horizontal con tensor parallelism: configuraciones TP2 y TP4 elevan el throughput de decode de 60,48 a 83,41 y 124,11 tok/s respectivamente, adecuado para servir varios usuarios concurrentes.
- Evaluacion de calidad de cuantizacion: usar las dos variantes (bfp4 y bfp8) para medir el compromiso entre tamano (9,374 GB frente a 12,833 GB) y fidelidad (KL 0,03473 frente a 0,00074) antes de fijar una configuracion de produccion.
- Investigacion en formatos block floating point: el repo sirve como referencia reproducible para estudiar el impacto de bfloat4_b/bfloat8_b en un transformer multimodal de 9B.
- Prototipado de asistentes conversacionales en ingles y coreano: los idiomas evaluados en la medicion de KL son los candidatos naturales para validar la calidad de la cuantizacion en chat.
- Integracion en pipelines de CI para validacion de modelos: la paridad greedy 32/32 y las metricas PCC publicadas permiten comprobar regresiones tras cambios en tensix-runner o en los kernels.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decode de texto trazado, MTP desactivado, ttnn 0.83.0, `--kernels`, tensix-runner ce67aea):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| bfp4-packed | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| bfp4-packed | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| bfp8-packed | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| bfp8-packed | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| bfp8-packed | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Calidad de cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| bfp4-packed | 9,374 | 0,03473 |
| bfp8-packed | 12,833 | 0,00074 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c en TT-QuietBox 2; los tags incluyen tambien Wormhole). No es un checkpoint para GPU convencional sin despaquetar.
- Tamano en disco: 9,374 GB (bfp4-packed) y 12,833 GB (bfp8-packed); el repo completo ocupa 16,7 GB.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4), con consumos de 74,3 W, 131,5 W y 202,3 W en bfp4-packed.
- No hay datos de VRAM para GPU consumer; el modelo esta empaquetado para Tensix y requiere el runtime tensix-runner.
- Despliegue: tensix-runner (>= ce67aea) con `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download`. Para despaquetar a BF16 se usa `tensix_bfp.packed unpack` de tensix-bfp-gptq.
- Throughput y latencia: ver tabla de benchmarks (pp512, tg128, d0/d4096 y steady state por configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Tensix-BFP4 (este) | 9B (sin verificar) | no disponible | Tiles Tensix bfloat4_b/bfloat8_b; Blackhole/Wormhole | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Safetensors BF16; GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-9B (GPTQ, AWQ, GGUF) | 9B | no disponible | Formatos estandar para GPU/CPU | Apache 2.0 (heredada) | Ecosistema Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de otros checkpoints Tensix comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad en bfp4-packed: KL media de 0,03473 frente a 0,00074 en bfp8-packed; para tareas sensibles conviene validar con bfp8 o con el modelo base.
- Dependencia de hardware y software especificos: requiere Tenstorrent Tensix y tensix-runner >= ce67aea; no es ejecutable directamente en GPU con transformers pese a la libreria declarada en la metadata.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Idiomas soportados no documentados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Contexto maximo no disponible en la informacion proporcionada.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta ficha.
- Licencia Apache 2.0 heredada del modelo base; los cambios se documentan en NOTICE y se debe citar Qwen/Qwen3.5-9B.
- Las cifras de rendimiento corresponden a una configuracion concreta (batch 1, MTP desactivado, kernels activados) y pueden variar con otras versiones de ttnn o tensix-runner.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md

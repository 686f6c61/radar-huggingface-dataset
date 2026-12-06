# ginger-of-east/Qwen4-35B-A3B-Heretic-DFlash2-Apex-Q8_0

## Resumen

Qwen4-35B-A3B-Heretic-DFlash2-Apex-Q8_0 es un modelo borrador (draft model) de decodificacion especulativa destilado especificamente para acelerar la inferencia de Qwen4-35B-A3B-Heretic en el motor Strata Apex. Lo desarrolla el usuario ginger-of-east y no es un modelo generativo autonomo: se trata de un pack de pesos en formato propietario DF2P v1 (420 MB) que se acopla a un backbone objetivo para proponer tokens candidatos que el modelo grande verifica despues. Su relevancia reside en que eleva el throughput de un modelo MoE de 35B parametros hasta 376,6 tok/s en tareas de razonamiento sobre una unica RTX 3090 de 24 GB.

El artefacto contiene una red troncal de 5 capas GQA cuantizadas en Q8_0, un selector de candidatos Viterbi de vocabulario completo (248.320 tokens) y un mecanismo de ventana deslizante de 2048 tokens con RoPE de theta 10.000.000. No almacena cabeza LM ni embeddings propios: los enlaza directamente a los del backbone objetivo, eliminando VRAM duplicada. El entrenamiento se hizo por destilacion on-policy sobre 1,60 millones de tokens generados por el propio modelo objetivo.

La ficha describe un componente de infraestructura de inferencia, no un modelo de proposito general. Cualquier evaluacion de sus capacidades debe entenderse como evaluacion de su tasa de aceptacion como borrador, no de su calidad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2: red troncal de 5 capas GQA (hidden=2048, heads=16, kv_heads=2, head_dim=128, inter=6144) con convoluciones causales y selector Viterbi |
| Parametros totales | No disponible de forma explicita; el pack ocupa 420.180.992 bytes en Q8_0 |
| Parametros activos | No aplica (es un modelo borrador denso de 5 capas; el MoE es el modelo objetivo Qwen4-35B-A3B) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el borrador; soporta contexto objetivo de 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (matrices lineales y codebooks), Q6_K (cabeza LM enlazada del objetivo), f32 (normas y kernels de convolucion) |
| Idiomas soportados | No disponible |
| Licencia | qwen4-dflash2-derivative (license: other); modelo base Qwen4-35B-A3B bajo Apache-2.0; pipeline y motor Strata Apex bajo MIT |
| Formato de pesos | DF2P v1 (.pack), alineado a 4096 bytes, 81 tensores |
| Tamano del repositorio | 0,4 GB |
| Libreria | strata |
| Modelo base | Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2 |

## Arquitectura y entrenamiento

El borrador es una red de 5 capas con atencion GQA (16 cabezas de consulta, 2 de clave/valor, dimension de cabeza 128) y dimension oculta 2048, con capas de convolucion causal tanto en atencion como en MLP (conv_group=16, conv_kernel=2). Incorpora tomas de contexto de las capas 19, 23, 27, 31 y 35 del modelo objetivo mediante una proyeccion fc de 2048 x 10240. La ventana deslizante es de 2048 tokens con RoPE relativo a ventana y theta de 10.000.000. Un CandidateSelector con proyeccion oculta de 256 x 2048 y dos codebooks (predecesor y sucesor) de 248.320 x 256 cada uno (top_k=16, rank=256) genera el arbol de candidatos Viterbi.

El entrenamiento consistio en tres ciclos alternos de volcado, entrenamiento y borrado sobre 1,60 millones de tokens on-policy generados por Qwen4-35B-A3B-Heretic-IQ3_M en matematicas (con etiquetas think), codigo, JSON, uso de herramientas, razonamiento tecnico y prosa. Se inicializo desde los pesos BF16 limpios de RadixArk/Qwen4-35B-A3B-Dflash2. El objetivo combina Total Variation Distance annealing (alpha de 0,20 a 0,50 a 0,75) sobre el soporte top-32 del objetivo, entrenamiento conjunto del selector (0,65 CE dura + 0,35 KL suave sobre top-16) y QAT con estimador straight-through sobre bloques ggml de 32 en Q8_0. Los resultados de validacion retenida muestran una aceptacion del arbol Viterbi W=8 de 2,53 a 3,89 tok/ronda (+53,8%) y un acierto top-1 en posicion 1 (d1) del 52,3% al 74,4% (+22,1 pp).

## Capacidades

- Aceleracion de decodificacion especulativa: propone tokens candidatos que el modelo objetivo verifica, con perdida matematica nula (cualquier token discrepante se rechaza).
- Soporte de razonamiento con etiquetas think en el modelo objetivo: 376,6 tok/s medidos y 4,61 tok/ronda de aceptacion.
- Soporte de generacion de codigo en vivo sobre HTTP: 341,7 tok/s y 4,00 tok/ronda.
- Contexto largo: mantiene 206-223 tok/s a 1.048.576 tokens de contexto, con 4/4 de recuperacion en prueba de aguja en pajar a 1M.
- Cero deriva codiciosa: 0 de 512 tokens de discrepancia greedy frente a la verificacion del objetivo.
- Enlace de cabeza LM y embeddings del objetivo sin VRAM adicional (0,0 MiB extra).
- Compatible con otros fine-tunes de Qwen4-35B-A3B ademas de Heretic, con mayor tasa de aceptacion en los checkpoints Heretic.
- No dispone de capacidades generativas propias, vision, audio ni tool calling autonomo: hereda el comportamiento del modelo objetivo que verifica.

## Casos de uso

- Servicio de razonamiento interactivo de baja latencia: desplegar Qwen4-35B-A3B-Heretic con este borrador permite sostener 376,6 tok/s en tareas de matematicas y razonamiento con etiquetas think sobre una sola RTX 3090, lo que hace viable un asistente conversacional con respuesta casi instantanea.
- Generacion de codigo en produccion: con 341,7 tok/s en peticiones HTTP en vivo, el par objetivo-borrador puede alimentar autocompletado o generacion de parches en editores y pipelines de CI/CD sin cuellos de botella perceptibles.
- Analisis de repositorios y documentos extensos: el soporte de 1M de contexto a 206-223 tok/s permite procesar codebases completas o expedientes largos manteniendo la aguja recuperable (4/4 en prueba de 1M), adecuado para resumen y busqueda semantica sobre corpus grandes.
- Agentes multi-paso con uso de herramientas: el borrador fue destilado sobre trazas de tool-use y JSON del objetivo, por lo que acelera bucles de agente donde cada paso exige generar llamadas estructuradas y razonamiento intermedio.
- Despliegue en hardware de consumo: al eliminar la VRAM de cabeza y embeddings duplicados, el conjunto cabe en 24 GB (RTX 3090, y presumiblemente 4090) con cuantizacion IQ3_M del objetivo, abaratando la operacion frente a alternativas que exigen A100 o H100.
- Evaluacion y benchmarking de decodificacion especulativa: investigadores pueden usar el pack y el conversor incluido para medir tasas de aceptacion, deriva greedy y throughput en distintos checkpoints de Qwen4-35B-A3B, comparando configuraciones de arbol Viterbi.
- Servicio de atencion al cliente multi-turno: el contexto largo y la baja latencia permiten mantener conversaciones con historial extenso y respuestas rapidas, aunque la calidad final depende del checkpoint objetivo Heretic.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Throughput matematicas con etiquetas think (RTX 3090 24 GB, 238-250 W) | 376,6 tok/s (4,61 tok/ronda) |
| Throughput codigo en vivo HTTP | 341,7 tok/s (4,00 tok/ronda) |
| Throughput a 1M de contexto (prueba de aguja) | 223,3 tok/s (4/4 de recuperacion) |
| Throughput a 1M de contexto (codigo) | 206,0 tok/s |
| Aceptacion arbol Viterbi W=8 | 2,53 a 3,89 tok/ronda (+53,8%) |
| Acierto top-1 en posicion 1 (d1) | 52,3% a 74,4% (+22,1 pp) |
| Deriva greedy | 0/512 tokens |
| Falsa poda de la compuerta L23 opcional (validacion) | 0,89% con tau=-1,700 |

No se han publicado resultados de benchmarks de calidad generativa (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un borrador y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del borrador: 420 MB en Q8_0, sin VRAM adicional por cabeza LM ni embeddings (enlazados al objetivo).
- VRAM total del conjunto: requiere el checkpoint objetivo Qwen4-35B-A3B-Heretic en IQ3_M, IQ4_XS o Q4_K_M; el autor reporta funcionamiento en una RTX 3090 de 24 GB con KV autoajustada a aproximadamente 894K tokens, y contexto completo de 1M en GPUs de 32 GB o mas.
- GPUs recomendadas: RTX 3090 (validada, 238-250 W), RTX 4090 (sm86, compatible por arquitectura), y GPUs de 32 GB o mas (A100 40 GB, H100) para contexto completo de 1M.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con el objetivo cuantizado en IQ3_M.
- Opciones de despliegue: motor Strata Apex (script run-apex-1m.sh) con el pack DF2P; el conversor pack_dflash2.py permite generar packs compatibles desde el BF16 upstream.
- Latencia y throughput: 376,6 tok/s en razonamiento, 341,7 tok/s en codigo y 206-223 tok/s a 1M de contexto, medidos en una unica RTX 3090.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput reportado | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-DFlash2-Apex-Q8_0 | Borrador especulativo DFlash2 | Pack de 420 MB (5 capas) | Ventana 2048; objetivo 1M | 376,6 tok/s (razonamiento) | qwen4-dflash2-derivative |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 upstream | No disponible | No disponible | No disponible | No declarada |
| Qwen4-35B-A3B (objetivo) | MoE generativo | 35B totales, 3B activos | 1M | No disponible sin borrador | Apache-2.0 |

La informacion disponible no incluye comparaciones con otros borradores especulativos (EAGLE, Medusa, Lookahead) ni sus metricas, por lo que la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone Qwen4-35B-A3B y el motor Strata Apex no genera texto util.
- La tasa de aceptacion es maxima en checkpoints Heretic; en otros fine-tunes de Qwen4-35B-A3B funciona pero con menor rendimiento.
- Las mediciones de throughput proceden de una unica configuracion (RTX 3090, 238-250 W, Gate 5.5) y pueden no reproducirse en otro hardware o con otras cuantizaciones del objetivo.
- La licencia qwen4-dflash2-derivative no es una licencia estandar: el autor remite a los terminos de Qwen/Qwen4-35B-A3B y del repositorio upstream para redistribucion comercial, lo que introduce incertidumbre legal.
- El formato DF2P v1 es propietario del motor Strata; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- La compuerta L23 opcional (tau=-1,700) tiene un 0,89% de falsa poda en validacion y viene desactivada por defecto; activarla puede degradar la aceptacion en dominios no cubiertos.
- Los idiomas soportados no estan declarados; la cobertura linguistica depende del modelo objetivo.
- Riesgo de alucinacion y sesgos: heredados del checkpoint objetivo, no del borrador, ya que la verificacion descarta tokens discrepantes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ginger-of-east/Qwen4-35B-A3B-Heretic-DFlash2-Apex-Q8_0
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paper de referencia TVP: arXiv:2611.00588

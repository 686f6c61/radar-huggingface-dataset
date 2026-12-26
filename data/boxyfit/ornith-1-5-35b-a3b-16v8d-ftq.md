# BoxyFit/Ornith-1.5-35B-A3B-16V8D-FTQ

## Resumen

Ornith-1.5-35B-A3B-16V8D-FTQ es una cuantizacion en formato GGUF del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por BoxyFit el 22 de diciembre de 2026. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parametros totales en pesos y 3B de parametros activos por token, segun se deduce del sufijo A3B del nombre. La cuantizacion FTQ emplea un esquema Trellis adaptativo (TQ2_T en las proyecciones gate/up y TQP5 en las proyecciones down) que reduce el modelo a 10,4 GiB en disco y 14,8 GiB de VRAM, manteniendo las capas de atencion en alta precision.

La principal relevancia de esta publicacion es su enfoque de encaje en hardware de consumo: el pack esta disenado para una GPU de 16 GB (RTX 5070 Ti) con solo 8 GB de RAM del sistema, mediante la ubicacion del pool completo de expertos enrutados en VRAM (8,82 GiB). Segun la model card, esto permite una decodificacion de 155,1 tokens/s a 11K de contexto y 21,4 tokens/s a 261K, sostenida incluso con un limite de cgroup de 4 GiB de RAM y swap desactivado. El contexto maximo operativo documentado es de 262.144 tokens.

Un caveat tecnico importante: el pack depende del engine Strata (version >= 0.1.75) y no carga en llama.cpp, LM Studio ni Ollama, lo que restringe su portabilidad. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (inferido del sufijo A3B y del pool de expertos enrutados) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (inferido del sufijo A3B; no disponible como dato explicito) |
| Longitud de contexto | 262.144 tokens (261K documentado en la card) |
| Tipos de cuantizacion | FTQ con Trellis adaptativo: TQ2_T en gate/up, TQP5 en down, atencion en alta precision; etiqueta de fichero Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (exclusivo para engine Strata) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer con arquitectura Mixture of Experts: 35.505 millones de parametros totales con un pool de expertos enrutados que ocupa 8,82 GiB en VRAM y 3B de parametros activos por token. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion de arquitectura como atencion lineal o SSM.

La innovacion destacable de esta publicacion es la cuantizacion FTQ, descrita como un "quant Trellis adaptativo eficiente": las proyecciones gate y up usan TQ2_T, las proyecciones down usan TQP5 y la atencion permanece en alta precision. La perplexity medida sobre wikitext-2 (llama-perplexity -c 512 --chunks 11, protocolo de flota, a nivel de fichero) es de 8,90 +/- 0,45. El pack incluye la cabeza de draft del modelo base para decodificacion especulativa (MTP): con `--mtp 2` las rafagas de chat alcanzan 298,5 tokens/s de mediana en entornos sin limite, lo que supone una mejora de 1,40x, a costa de rendimiento en contexto largo (75,8 frente a 89,0 tokens/s a 47K; 44,8 frente a 55,9 a 94K).

## Capacidades

- Generacion de texto conversacional, pipeline declarado como text-generation.
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base; no detalladas en la card).
- Decodificacion especulativa mediante cabeza de draft propia (MTP) incluida en el pack.
- Contexto largo: hasta 262.144 tokens, con rendimiento medido hasta 261K.
- No se documentan en la informacion disponible: soporte de tool calling, capacidad de agentes, capacidades multilingues, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de conversaciones largas en escritorio de 16 GB: el pack sostiene 55,0 tokens/s a 94K de contexto y 21,4 a 261K, lo que permite mantener hilos de conversacion o documentos extensos en una RTX 5070 Ti sin depender de RAM del sistema.
- Servicio local con pocos recursos de memoria: al necesitar solo 8 GB de RAM (y funcionar incluso con cgroup de 4 GiB y swap desactivado), es adecuado para maquinas con Windows de 16 GB donde el sistema operativo consume la mayor parte de la RAM.
- Razonamiento por lotes de codigo o texto con prompts cortos: la model card reporta ~202 tokens/s en prompts de longitud de chat en ese entorno, lo que permite procesamiento interactivo de alta velocidad en un unico acelerador.
- Evaluacion comparativa de cuantizaciones: la perplexity de 8,90 +/- 0,45 sobre wikitext-2 y el sha256 publicado permiten reproducir y comparar esta cuantizacion con otras variantes del mismo modelo base.
- Despliegue en entornos de investigacion con contexto masivo: el ladder de rendimiento medido hasta 261K hace viable experimentar con tareas de recuperacion o analisis de documentos muy largos en hardware de consumo.
- Decodificacion especulativa en aplicaciones de chat de baja latencia: activando `--mtp 2` se alcanzan 298,5 tokens/s de mediana en rafagas, util para asistentes interactivos donde el contexto permanece por debajo de 47K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento de inferencia publicados son los siguientes:

| Contexto | Decode (t/s) | Prefill (t/s) | Tiempo de prefill | VRAM (GiB) | RAM (GiB) |
|---|---|---|---|---|---|
| 11K | 155,1 | 1712 | 6,2 s | 14,8 | 8 |
| 47K | 86,7 | 1369 | 34 s | 14,8 | 8 |
| 94K | 55,0 | 850 | 1,8 min | 14,8 | 8 |
| 261K | 21,4 | 159 | 27 min | 14,8 | 8 |

Condiciones de medida: RTX 5070 Ti (16 GB VRAM), cgroup de 8 GiB de RAM, swap desactivado, decodificacion greedy (temperatura 0), 5 repeticiones para rafagas, dispersion <= 0,5 t/s, engine strata 0.1.75 build-q4lite-86 con `--kv q4_0 --prefill auto`, mtp 0. Perplexity: 8,90 +/- 0,45 en wikitext-2.

## Requisitos de hardware

- VRAM: 14,8 GiB para el pack completo; el pool de expertos enrutados (8,82 GiB) cabe integro en la tarjeta.
- GPU recomendadas: RTX 5070 Ti de 16 GB (medida en la card); cualquier GPU con 16 GB de VRAM deberia encajar teoricamente, pero no se documentan mediciones en otras.
- RAM del sistema: 8 GB (la card reporta decodificacion identica con limites de 16, 12, 8, 6 y 4 GiB de RAM y swap off; el working set del engine es de ~2 GiB y el fichero de 10,4 GiB se lee una vez al arranque con cache desalojable).
- Opciones de despliegue: exclusivamente engine Strata >= 0.1.75 con `strata --serve --native Ornith-1.5-35B-A3B-16V8D-FTQ-Q2_0.gguf --max-context 262144 --kv q4_0 --prefill auto`. No carga en llama.cpp, LM Studio ni Ollama por los tipos Trellis adaptativos; la card menciona un "FIQ twin" alternativo bajo peticion.
- Throughput: 155,1 tokens/s a 11K; ~202 tokens/s en prompts de longitud de chat (212,6 sin limite); 298,5 tokens/s de mediana con `--mtp 2` en rafagas cortas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La propia card menciona packs alternativos de 8 GB de tarjeta (donde el pool de expertos desborda a RAM y esta se convierte en el limite de velocidad) y un "FIQ twin" para llama.cpp, pero sin cifras publicadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-16V8D-FTQ | 35,5B (3B activos) | 262.144 | MIT | Hugging Face (GGUF, solo Strata) |
| Packs FTQ de 8 GB de tarjeta (mencionados, sin datos) | no disponible | no disponible | no disponible | no disponible |
| "FIQ twin" (mencionado, sin datos) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base y el autor no documentan analisis de sesgos; no disponible.
- Riesgo de alucinacion: la perplexity de 8,90 sobre wikitext-2 indica cierta degradacion respecto al modelo base en precision completa (no se publica la perplexity del original para comparar); usar con validacion en tareas sensibles.
- Limitaciones de portabilidad: el pack es exclusivo del engine Strata; en llama.cpp, LM Studio u Ollama no carga, lo que complica produccion y limita el ecosistema de herramientas estandar.
- Cuantizacion agresiva: las proyecciones gate/up y down estan en 2 bits (Trellis adaptativo), lo que puede afectar a tareas de razonamiento y codigo; no se publican benchmarks de calidad por tarea.
- Idioma: no se especifican idiomas soportados; el rendimiento en castellano no esta verificado.
- Decodificacion especulativa MTP: mejora las rafagas cortas pero degrada el contexto largo (75,8 frente a 89,0 tokens/s a 47K); no activarla en despliegues con ventanas grandes.
- Licencia MIT permite uso comercial, pero es necesario verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B y del engine Strata, cuyas licencias no se detallan en la informacion disponible.
- Reproducibilidad: el sha256 del fichero esta publicado (7e25928c59d4b940c54cf49f608367bc46ca15eae925003328c67a8959a7a103) y conviene verificarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/BoxyFit/Ornith-1.5-35B-A3B-16V8D-FTQ
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Pagina del autor: https://boxy.fit (referenciada en la card)
- Engine Strata: no disponible (sin enlace en la informacion proporcionada)

# mitmul/Muse-Glimmer-1.5-30B-Metal-Q8

## Resumen

Muse-Glimmer-1.5-30B-Metal-Q8 es un paquete de pesos cuantizados en formato propietario para Apple Silicon, derivado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs. Lo publica el desarrollador mitmul y esta disenado especificamente para el motor de inferencia LOM (LLMs Optimized for Metal), con el objetivo de ejecutar el modelo en memoria unificada de chips Apple M-series sin degradacion medible de calidad respecto a la referencia en BF16.

El modelo base combina un LLM denso de 29,8 mil millones de parametros con 52 capas y arquitectura hibrida SWA/NoPE (sliding window attention y ausencia de codificacion posicional en capas seleccionadas) con un codificador visual ViT-G/14 de 50 capas. La cuantizacion aplicada es `Q8_sym_g64` con escalado por grupo de 64 elementos, manteniendo embeddings y cache KV en FP16 exacto y el flujo residual en FP32. El repositorio ocupa 33,9 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra que un modelo multimodal de ~30B puede ejecutarse en un equipo de sobremesa con Apple M1 Max (64 GB de memoria unificada) saturando el 95-96% del ancho de banda DRAM disponible, con una paridad numerica verificada frente a la referencia BF16 (coseno de similitud de 0,9999926 y divergencia KL de 0,000000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM denso de 52 capas hibrido SWA/NoPE + Vision Encoder ViT-G/14 de 50 capas |
| Parametros totales | 29,8B (LLM) + ViT-G/14 (tamano no especificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_sym_g64 (8 bits simetrico, escalas por grupo de 64); embeddings y KV cache en FP16; flujo residual en FP32 |
| Idiomas soportados | Ingles (en), japones (ja), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario LOM (`muse_glimmer_core.bin`, `muse_glimmer_vision.bin`) con `manifest.json`; tokenizer en JSON + plantilla Jinja |

## Arquitectura y entrenamiento

El LLM es un transformer denso de 52 capas que alterna mecanismos de atencion con ventana deslizante (SWA) y capas sin codificacion posicional (NoPE). El codificador visual es un ViT-G/14 de 50 capas con interpolacion bilineal de codificacion posicional (`use_ij_pos_encoding=true`), atencion SDPA variable-length con ventanas de 32x32, RoPE axial 2D, `pixel_shuffle` 2x2 y normalizacion `perception_emb_norm` sin escalas. El paquete incluye adaptador y proyeccion que conectan el espacio visual con el del LLM.

La cuantizacion Q8_sym_g64 usa escalas `amax` en FP16 por grupo de 64 pesos, aplicando el factor `1/127` una sola vez en el epilogo FP32 para evitar errores de redondeo en subnormales. Los RMSNorms sandwich llevan el termino `1+w` precalculado. El repositorio incluye una tabla de paridad numerica verificada: coseno de similitud de 0,9999926 y KL de 0,000000 frente a la referencia BF16 en las 52 capas de texto, coincidencia exacta de Top-5, y coherencia prefill frente a decodificacion M=1 con coseno 1,0000001. La torre visual alcanza coseno 0,99998 en 336x336 y 0,99993 en 336x504 frente a referencia FP32.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF o DPO. El paquete soporta decodificacion especulativa PLD (Prompt Lookup Decoding) sin pesos adicionales, con ganancia de 1,06x y verificacion bit-exacta.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`): el ViT-G/14 procesa imagenes de hasta al menos 336x504 con 216 tokens visuales codificados en 1.239 ms.
- Modo de razonamiento con niveles configurables (`Low=8`, `Med=32`, `High=256`, `XHigh=512`), gestionado por el motor LOM.
- Soporte multilingue limitado a ingles, japones y otros idiomas no detallados.
- Cache de prefijo KV bit-exacto (`max|diff| = 0.00000000`) para conversaciones multi-turno con reutilizacion de contexto.
- Decodificacion especulativa bit-exacta mediante PLD para tareas de edicion de codigo.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el paquete esta disenado para ejecutarse en `LOM.app` sin pasos de conversion, permitiendo conversaciones texto-imagen en un Mac con M1 Max y 64 GB de memoria unificada. Es adecuado porque toda la pila (pesos, tokenizer, configuracion) viene autocontenida y auto-descubrible por el motor.
- Analisis de imagenes en flujo de trabajo de escritorio: el ViT-G/14 con atencion variable-length procesa imagenes de distintos tamanos (336x336, 336x504) y genera descripciones o respuestas contextuales en local, sin depender de API externa.
- Edicion de codigo asistida con decodificacion especulativa: el modo PLD acelera tareas de edicion de codigo un 6% manteniendo salida bit-exacta, util en iteraciones rapidas sobre ficheros fuente.
- Razonamiento multi-paso con presupuesto de pensamiento configurable: los niveles Low/Med/High/XHigh permiten ajustar el coste computacional segun la tarea, desde respuestas rapidas hasta razonamiento extendido.
- Procesamiento de documentos en japones e ingles: el modelo declara soporte para ambos idiomas, adecuado para pipelines de extraccion de informacion o resumen de documentos bilingues en local.
- Investigacion en cuantizacion de modelos multimodales: el repositorio documenta paridad numerica detallada (coseno, KL, coincidencia Top-5) que sirve como referencia reproducible para estudiar el impacto de Q8_sym_g64 frente a BF16.
- Prototipado de agentes conversacionales con cache KV persistente: la capacidad de guardar y restaurar estado KV bit-exacto permite mantener contexto de sesiones largas sin recomputar el prefijo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del paquete cuantizado en Apple M1 Max (GPU de 32 nucleos, 64 GB de memoria unificada, techo de lectura DRAM de 356,23 GB/s), no benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) que no se han publicado en la informacion disponible.

| Medicion | Resultado | Notas |
|---|---|---|
| Paridad de texto 52 capas vs BF16 | CosSim 0,9999926, KL 0,000000 | Coincidencia exacta Top-5 |
| Consistencia prefill vs decodificacion M=1 | CosSim 1,0000001 | Coincidencia exacta Top-1 |
| Guardado/restauracion de estado KV | max\|diff\| = 0,00000000 | Cache de prefijo bit-exacto |
| ViT-G/14 Metal vs FP32 (336x336) | CosSim 0,99998 | 216 tokens visuales en 1.239 ms |
| ViT-G/14 Metal vs FP32 (336x504) | CosSim 0,99993 | - |
| Pipeline 2-deep en vivo (T=1,0, top_p=0,95, top_k=64) | 12,50 tok/s wall, 12,51 tok/s GPU | 341,8 GB/s, 95,9% del techo DRAM |
| Quick bench sincrono M=1 | 12,53 tok/s | 342,6 GB/s, 96,2% |
| Quick bench 2-deep pipeline | 12,41 tok/s | 339,4 GB/s, 95,3% |
| Prefill 512 tokens | 124,6 tok/s (4.108 ms) | HMMA `simdgroup_half8x8` |
| Decodificacion especulativa PLD (edicion de codigo) | 1,06x (11,16 a 11,83 tok/s) | 100% bit-exacta |

Trafico activo por token decodificado: 27,343 GB/tok. Memoria fijada en GPU via `MTLResidencySet`: 30,52 GB de 64,42 GB disponibles.

## Requisitos de hardware

- VRAM/memoria estimada: 30,03 GB (pesos LLM) + 3,85 GB (torre visual) = 33,88 GB de pesos; el paquete completo ocupa 33,9 GB en disco. Con `MTLResidencySet` se fijan 30,52 GB en memoria unificada.
- GPU recomendadas: Apple M1 Max de 32 nucleos GPU con 64 GB de memoria unificada es la plataforma de referencia verificada. No se proporcionan datos para otros chips Apple ni para GPU NVIDIA/AMD.
- Cabe en GPU consumer: si, en Apple Silicon con al menos 64 GB de memoria unificada. No hay datos para configuraciones de 32 GB o 48 GB.
- Opciones de despliegue: exclusivamente LOM (LLMs Optimized for Metal), con `LOM.app` auto-descubriendo el paquete desde `~/Models/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato binario propietario y el `manifest.json` con `"arch": "muse_glimmer"` implican dependencia del motor LOM.
- Latencia y throughput: 12,5 tok/s en decodificacion, 124,6 tok/s en prefill de 512 tokens, 1.239 ms para codificar 216 tokens visuales, todo en M1 Max de 32 nucleos GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos alternativos en la informacion proporcionada. La unica comparacion interna es frente a la referencia BF16 del propio modelo base (`meta-models/Muse-Glimmer-1.5-30B`), con la que el paquete Q8 mantiene paridad numerica verificada.

| Aspecto | Muse-Glimmer-1.5-30B-Metal-Q8 | Muse-Glimmer-1.5-30B (BF16, referencia) |
|---|---|---|
| Parametros | 29,8B denso + ViT-G/14 | 29,8B denso + ViT-G/14 |
| Formato | Binario LOM Q8_sym_g64 | Pesos originales BF16 |
| Licencia | Apache 2.0 | Apache 2.0 |
| Motor | LOM (Metal) | No disponible en la informacion |
| Paridad | CosSim 0,9999926 vs BF16 | Referencia |

## Limitaciones y advertencias

- Dependencia total del motor LOM: los pesos en formato binario propietario con `manifest.json` no son cargables por vLLM, llama.cpp, Ollama ni TGI, lo que restringe el despliegue a Apple Silicon y al software de mitmul.
- Plataforma verificada unica: todos los datos de rendimiento corresponden a Apple M1 Max de 32 nucleos GPU y 64 GB; no hay mediciones en M2, M3, M4 ni en configuraciones con menos memoria.
- Benchmarks de calidad ausentes: no se publican resultados en MMLU, HumanEval, GSM8K ni similares, por lo que la calidad absoluta del modelo base no puede verificarse desde esta ficha.
- Cobertura idiomatica limitada: solo se declaran ingles, japones y "multilingue" sin detalle; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no se proporcionan tasas de alucinacion ni evaluaciones de fidelidad en tareas generativas.
- Sesgos no documentados: la model card no incluye informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Contexto desconocido: no se especifica la longitud maxima de contexto, dato critico para planificar aplicaciones de documentos largos.
- Licencia y politica de uso: aunque la licencia es Apache 2.0, el repositorio incluye un `USAGE_POLICY.md` adicional de Meta Superintelligence Labs cuyas restricciones no se detallan en la informacion disponible y conviene revisar antes de uso comercial.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Sin soporte documentado de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mitmul/Muse-Glimmer-1.5-30B-Metal-Q8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor LOM (LLMs Optimized for Metal): https://github.com/mitmul/lom

# IntrinsicBitsResearch/QuantFirefly

## Resumen

QuantFirefly es una colección de cuatro checkpoints cuantizados en formato EXL3 (ExLlamaV3) desarrollada por Intrinsic Bits Research. Deriva de modelos MoE de Qwen (Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B) y su objetivo es permitir ejecutar modelos de clase 80B y 122B en una única GPU de consumo o de centro de datos pequeña, manteniendo todos los expertos enrutados en memoria local.

La clave técnica es la codificación trellis EXL3 de las proyecciones gate, up y down de cada experto, logrando ratios de compresión de 6,35× a 7,85× frente a BF16 (por ejemplo, 154,62 GB en BF16 se reducen a 19,71 GB en Q80). Incluye dos variantes orientadas a contexto largo (Q80 y Q122, con caché KV de 2 y 3 bits y escalado YaRN) y dos variantes "Thinking" (Q80T y Q122T, con caché KV de 4 bits y 262.144 tokens de contexto).

Es relevante porque demuestra inferencia de modelos MoE de gran escala con contexto de hasta 1,57 millones de tokens en hardware modesto (RTX 4090 modificada a 48 GB o L40S), con un impacto medido en precisión de −2,71 y −0,56 puntos porcentuales frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B) |
| Parametros totales | Q80/Q80T: ~80B; Q122/Q122T: ~122B |
| Parametros activos | Q80/Q80T: 3B; Q122/Q122T: 10B (10 de 512 expertos enrutados por token en la capa de 80B) |
| Longitud de contexto | Q80: 262.144 base × 3,25× YaRN; Q122: ×6 YaRN; Q80T/Q122T: 262.144 tokens |
| Tipos de cuantizacion | EXL3 (trellis), 2 a 4 bits por peso + caché KV de 2, 3 o 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, ExLlamaV3) |

Variantes concretas:

| Checkpoint | Bits por peso | Caché KV | Notas |
|---|---|---|---|
| Q80 | 2 bits en todas las capas | 2 bits | 262.144 × 3,25 YaRN |
| Q122 | 4 bits (1.ª capa), 3 bits (3 siguientes), 2 bits (resto) | 3 bits | 262.144 × 6 YaRN |
| Q80T | 2,5 bits (primeras y últimas 4 capas), 2 bits (40 centrales) | 4 bits | Requiere adaptador rank-16 en `head/` |
| Q122T | 2,5 bits en todas las capas | 4 bits | Adaptador ya fusionado en los 6 shards |

## Arquitectura y entrenamiento

Cada checkpoint es una cuantizacion post-entrenamiento en EXL3 (ExLlamaV3) del modelo base correspondiente. El proceso codifica las proyecciones gate, up y down de los expertos enrutados como codigos trellis antes de la inferencia; la GPU lee los expertos seleccionados de su propia memoria cuando la ruta cambia, manteniendo el conjunto completo de expertos en una sola GPU. Segun la model card, en BF16 almacenar los expertos de 48 capas ocuparia 154,62 GB, mientras que Q80 ocupa 19,71 GB y Q80T 20,51 GB (compresion 6,35×–7,85×).

No se detalla en la informacion disponible el entrenamiento de los modelos base (tokens, composicion del dataset, RLHF/DPO), ya que procede de los modelos Qwen preexistentes. Para las variantes T ("Thinking") se introducen adaptadores de salida rank-16 (requeridos en Q80T y fusionados en Q122T) y configuraciones de caché KV de 4 bits. Las variantes Q80 y Q122 sacrifican precision de caché KV (2 y 3 bits) a cambio de extender el contexto mediante escalado YaRN.

## Capacidades

- Generacion de texto en modelos de hasta 122B con 10B activos (MoE).
- Razonamiento en modo thinking en las variantes Q80T y Q122T (etiquetas think en las respuestas).
- Manejo de contexto extremadamente largo: hasta 1.572.352 tokens de entrada recuperados en Q122 y 851.944 en Q80 durante pruebas de recall.
- Recuperacion multi-clave y tareas RULER a 512K (13 tareas reportadas).
- Generacion de codigo y resolucion de problemas (evaluados en el conjunto de preguntas Thinking).
- Inferencia en una sola GPU con todos los expertos residentes.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card).

## Casos de uso

- Analisis de repositorios y documentacion extensa: con contexto de hasta 512K–1,5M tokens se puede pasar un codebase completo o una coleccion documental en una sola ventana, util para auditoria, refactorizacion o preguntas de alto nivel sobre el proyecto.
- Atencion al cliente con memoria de historial extendido: un asistente puede retener conversaciones y ficheros de cliente de cientos de miles de tokens sin trocear, apropiado para cuentas con historial largo.
- Revisoria de contratos o cumplimiento normativo: procesar conjuntos de documentos legales largos y buscar clausulas o inconsistencias mediante retrieval sobre el propio contexto.
- Generacion de codigo en produccion: las variantes Thinking resuelven problemas de programacion con hasta 64K tokens de salida; el checkpoint Q122T agrega dos problemas de codigo frente a su padre BF16 en esa longitud.
- Investigacion y resumen de articulos cientificos o datasets largos: aprovechar la ventana de contexto para extraer conclusiones sin recuperacion externa, con calidad RULER a 512K cercana a BF16 (79,74% vs 81,15%).
- Despliegue en una sola GPU de consumo (RTX 4090 48 GB): escenarios de servidor de inferencia de baja concurrencia (24–64 solicitudes) para modelos de 80B/122B, con throughput agregado documentado.
- Prototipado de agentes multi-paso: combinacion de razonamiento largo en Q80T/Q122T y capacidad de mantener estado de contexto prolongado en tareas iterativas.

## Benchmarks y rendimiento

Long context y Thinking:

| Metrica | Q80 / Q122 | Q80T / Q122T | BF16 (referencia) |
|---|---|---|---|
| Recuperacion maxima de objetivo | 851.944 tokens (Q80, RTX 4090); 1.572.352 tokens (Q122, L40S) | no disponible | no disponible |
| RULER 13 tareas a 512K | Q122: 79,74% | no disponible | 81,15% (H100 sharded) |
| Preguntas resueltas a 32K out (1.441) | no disponible | Q80T: 1.094; Q122T: 1.212 | 1.133 (Q80); 1.220 (Q122) |
| Diferencia vs BF16 (puntos porcentuales) | no disponible | −2,71 (Q80T); −0,56 (Q122T) | — |

Throughput (1.024 input / 256 output, ExLlamaV3 1.7.0, 2026-12-19):

| Modelo | GPU | KV · C · rq | Wall (tok/s) | Decode (tok/s) | Span (tok/s) |
|---|---|---|---:|---:|---:|
| Q80 | RTX 4090 48 GB | Q2 · 24 · — | 588,75 | — | 1.066,65 |
| Q80T | RTX 4090 48 GB | Q2 · 24 · — | 573,19 | — | 1.028,15 |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 2048 | 407,41 | 487,58 | — |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 4096 | 407,53 | 484,43 | — |
| Q122T | RTX 4090 48 GB | Q2 · 48 · 2048 | 365,90 | 433,07 | — |
| Q122 | L40S 45 GB | Q2 · 48 · 4096 | 365,50 | 428,00 | — |

## Requisitos de hardware

- VRAM: Q80 (19,71 GB de expertos) y Q80T (20,51 GB), mas tensores auxiliares y caché KV; los benchmarks se ejecutan en una RTX 4090 modificada a 48 GB. Q122 y Q122T se ejecutan en la misma GPU y en L40S de 45 GB. El tamaño total del repositorio es 121,3 GB porque contiene los cuatro checkpoints.
- GPU recomendadas: RTX 4090 48 GB, L40S 45 GB; H100 multi-GPU (sharded) para BF16 de referencia.
- Consumo: no cabe en GPU de consumo de 24 GB; requiere al menos ~45–48 GB para las configuraciones documentadas.
- Despliegue: ExLlamaV3 1.7.0 (formato EXL3); otros frameworks no estan indicados en la informacion disponible.
- Latencia/throughput: segun la tabla de benchmarks (hasta 588,75 tok/s en Q80 a 24 solicitudes y 607,53 tok/s en Q122 a 64 solicitudes con Q2 · 64 · 4096).
- Configuracion de runtime: existen ficheros de configuracion de contexto largo en `long-context/README.md` y `long-context/README.zh.md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80/Q80T | ~80B (3B activos) | 262K–852K+ | Q80T: −2,71 pp (32K out) | Apache-2.0 | Hugging Face |
| QuantFirefly Q122/Q122T | ~122B (10B activos) | 262K–1,57M | Q122: 79,74% vs 81,15% RULER; Q122T: −0,56 pp | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Next-80B-A3B-Instruct (base, BF16) | 80B | no disponible en la informacion | referencia | no disponible | Hugging Face |
| Qwen/Qwen3.5-122B-A10B (base, BF16) | 122B | no disponible en la informacion | referencia | no disponible | Hugging Face |

Otras alternativas cuantizadas comparables (por ejemplo, variantes GPTQ de modelos de 70–120B) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Perdida de precision frente a BF16: −2,71 pp en Q80T y −0,56 pp en Q122T en el conjunto Thinking a 32K; en RULER 512K, Q122 pierde 1,41 pp y empeora tareas de agregacion de palabras y seguimiento de variables.
- Las cuantizaciones de 2 bits pueden degradar tareas finas; las pruebas de recall a 852K/1,57M son sondas puntuales, no evaluaciones exhaustivas.
- Q80T requiere un adaptador de salida rank-16 (en `head/`) que debe cargarse correctamente o los resultados quedan invalidados.
- La caché KV de 2 bits (Q80/Q122) limita la calidad en contextos muy largos; las variantes T usan 4 bits.
- Riesgo de alucinacion habitual en modelos MoE grandes y de contexto largo; no se documentan mitigaciones.
- Idiomas soportados no declarados en la model card: el soporte multilingue debe validarse antes de produccion.
- Requiere ExLlamaV3; no hay compatibilidad documentada con vLLM, llama.cpp u otros motores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y pruebas de terceros limitados.
- Licencia Apache-2.0 declarada, pero conviene verificar las condiciones de los modelos base Qwen heredados.

## Enlaces

- Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Configuracion de contexto largo (ingles): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Configuracion de contexto largo (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
- Demo: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/release/demo.py
- Graficas interactivas: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench
- Informe tecnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Documentacion EXL3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Modelo base 1: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base 3: https://huggingface.co/Qwen/Qwen3.5-122B-A10B

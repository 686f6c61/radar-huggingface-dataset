# infosave/Qwen3.6-35B-A3B-Escha-W2cmf

## Resumen

`infosave/Qwen3.6-35B-A3B-Escha-W2cmf` es una transcode de un modelo MoE de 35B parámetros (3B activos) de Qwen, ya cuantizado a 2 bits por Escha Labs, reempaquetado en el contenedor CMF para ejecutarse con el motor `cortiq` (Rust, sin Python). El objetivo es hacer viable un MoE de 35B en tarjetas de 24 GB o incluso menos, con un único fichero de 12,87 GB y carga por `mmap`.

El modelo base es `EschaLabs/Qwen3.6-35B-A3B-Escha-W2`, que a su vez deriva de `Qwen/Qwen3.6-35B-A3B`. La arquitectura combina 40 capas (10 de atención completa y 30 GatedDeltaNet lineales), 256 expertos enrutados con top-8 más un experto compartido, dimensión oculta 2048 y vocabulario de 248 320 tokens. El repo no re-cuantiza desde bf16: reconstruye los pesos a bf16 a través del kernel de Escha y los vuelve a empaquetar en el perfil mixto `q2tp`/`q4tp` de CMF.

Su relevancia práctica es el rendimiento medido: 145-147 tok/s de decode en una RTX A5000 de 24 GB con CUDA, y 136 tok/s en una RTX PRO 6000 Blackwell vía Vulkan, con perplejidad idéntica (4,971) entre ejecución en CPU y en GPU completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (10 full attention + 30 GatedDeltaNet lineal), 256 expertos enrutados top-8 + 1 experto compartido, hidden 2048, vocab 248 320 |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados y compartidos `gate`/`up` a 2 bits (`q2tp`, 4 niveles ±0,5/±1,5 con escala por fila); expertos `down` y esqueleto completo a 4 bits (`q4tp`); capas densas en int8 en el build de Escha |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (`qwen36-35b-a3b-escha-w2-q2tp.cmf`, 12 866 141 998 bytes, un único fichero) |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido de 40 capas que alterna atención completa (10 capas) con capas GatedDeltaNet lineales (30 capas), un patrón típico de los modelos Qwen recientes orientado a reducir el coste de atención en contextos largos. El bloque MoE tiene 256 expertos enrutados con top-8 más un experto compartido, con dimensión oculta de 2048 y vocabulario de 248 320 tokens. El build de Escha no incluye cabeza MTP (multi-token prediction), y esta transcode tampoco.

El proceso de cuantización es en dos etapas: primero se reconstruyen los pesos bf16 a través del kernel `PackedScaledExpertLinear` de Escha (identity probe) y se des-cuantizan las capas densas int8 con sus escalas almacenadas; después se aplica `cortiq convert --quant q2tp`, un perfil mixto que pone `gate`/`up` de expertos enrutados y compartidos a 2 bits y `down` más el esqueleto a 4 bits. El layout `q2tp` es nuevo en CMF: rejilla simétrica de 4 niveles óptima en RMS para pesos gaussianos, con escala predicha por fila y 8 bytes por grupo de 32 pesos; el nivel 0 de la escalera es un cero exacto para evitar ruido en grupos podados. No se dispone de datos sobre el dataset de entrenamiento original ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modo autoregresivo con decodificación greedy (el motor garantiza paridad greedy frente a CPU en contexto corto).
- Razonamiento y generación de código heredados del modelo base Qwen3.6-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente; el servidor OpenAI-compatible de `cortiq serve` acepta contenido en formato block-array estilo Cline/Roo.
- Ejecución como servidor con API compatible con OpenAI (`cortiq serve`).
- Ejecución en CUDA, Vulkan, Metal (wgpu) y CPU desde el mismo fichero.
- Carga dinámica de expertos: tantas capas como quepan permanecen en GPU y el host ejecuta el resto, con un cruce de frontera por token.
- No incluye cabeza MTP ni capacidades de visión o audio documentadas.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24 GB: el modelo completo cabe en 12,87 GB y rinde 145-147 tok/s en una RTX A5000, lo que permite usarlo como asistente de código interactivo sin depender de la nube.
- Despliegue en hardware de gama media (8-12 GB de VRAM): con carga dinámica de expertos se obtienen 32,3 tok/s en 8 GB y 88,3 tok/s en 12 GB, suficiente para chat multi-turno en portátiles con GPU discreta.
- Servidor OpenAI-compatible para herramientas tipo Cline/Roo: `cortiq serve` expone una API compatible con OpenAI y acepta contenido en block-array, encajando en flujos de agentes de edición de código.
- Inferencia en Apple Silicon: 13,3 tok/s en un M4 de 24 GB vía Metal (wgpu) y 7,3 tok/s en CPU con 8 hilos, útil para desarrollo local en macOS.
- Procesamiento por lotes en CPU: la perplejidad es idéntica (4,971) entre CPU y GPU completa, así que se puede usar CPU para validación o entornos sin GPU manteniendo la misma calidad de salida.
- Evaluación de cuantizaciones de 2 bits: el repo sirve como referencia reproducible para comparar el impacto de `q2tp`/`q4tp` frente al build original de Escha, con la misma perplejidad declarada en todos los niveles de descarga.
- Integración en pipelines CI/CD sin Python: al ser un binario Rust único con backend CUDA/Vulkan/Metal/CPU, se puede empaquetar en contenedores mínimos para tareas de generación o resumen automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia y perplejidad:

| Metrica | Hardware | Valor |
|---|---|---|
| Decode | RTX A5000 (24 GB), CUDA 0.8.96 | 145,5-147,2 tok/s |
| Decode tras prompt de 4096 tokens | RTX A5000, CUDA | 138,0 tok/s |
| Prompt de 4096 tokens | RTX A5000, CUDA | 2287 tok/s, primer token 1,8 s |
| Decode | RTX PRO 6000 Blackwell, Vulkan 0.5.49 | 136,2 tok/s |
| Decode | Apple M4 24 GB, Metal (wgpu) | 13,3 tok/s |
| Decode | Apple M4, CPU 8 hilos | 7,3 tok/s |
| Perplejidad | CPU y grafo completo | 4,971 (idéntica) |

Rendimiento con carga dinámica de expertos en RTX PRO 6000 con presupuesto de VRAM limitado (referencia CPU 15,6 tok/s, 48 núcleos):

| VRAM | 4 GB | 6 GB | 8 GB | 12 GB | 16 GB+ |
|---|---|---|---|---|---|
| tok/s | 20,5 | 24,5 | 32,3 | 88,3 | 136,2 (grafo completo) |
| Capas en GPU | 8/40 | 16/40 | 23/40 | 37/40 | todas |

## Requisitos de hardware

- VRAM mínima práctica: 4 GB con carga dinámica de expertos (20,5 tok/s); 8 GB da 32,3 tok/s; 12 GB da 88,3 tok/s; 16 GB o más permite el grafo completo a 136,2 tok/s.
- Tamaño en disco: 12,87 GB (un único fichero CMF, carga por `mmap`).
- GPU recomendadas: RTX A5000 (24 GB) con CUDA para máximo throughput (145-147 tok/s); RTX PRO 6000 Blackwell con Vulkan (136,2 tok/s); cualquier GPU con 8-12 GB para uso interactivo.
- Cabe en GPU de consumo: sí, con 8 GB se obtienen 32,3 tok/s y con 12 GB 88,3 tok/s; en Apple M4 de 24 GB vía Metal se obtienen 13,3 tok/s.
- Opciones de despliegue: motor `cortiq` (CLI y servidor OpenAI-compatible), con backends CUDA (`--features cuda`, driver NVIDIA y librerías CUDA 12.x), Vulkan, Metal (wgpu) y CPU. Requiere `cortiq 0.5.43+` por el layout `q2tp`; la carga dinámica de expertos y la autodetección de VRAM llegan en `0.5.48+`.
- Latencia y throughput: primer token en 1,8 s con prompt de 4096 tokens en RTX A5000 con CUDA; en Vulkan sobre la misma tarjeta el prompt de 4096 tokens tarda 23,1 s hasta el primer token y el decode baja a 93,7-97,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Escha-W2 (base de Escha) | 35B MoE, 3B activos | no disponible | 2 bits originales de Escha | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B en 4 bits (referencia del autor) | 35B MoE, 3B activos | no disponible | 99,6 tok/s en el mismo motor | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B denso 27B (referencia del autor) | 27B denso | no disponible | 39,1 tok/s en el mismo motor | Apache-2.0 | Hugging Face |

La comparativa se limita a los datos aportados por el autor: el build de 2 bits de Escha es el origen de los pesos y esta transcode no declara mejoras de calidad sobre él; el modelo en 4 bits rinde 99,6 tok/s frente a los 145-147 tok/s de esta versión de 2 bits en la RTX A5000, y el denso de 27B rinde 39,1 tok/s.

## Limitaciones y advertencias

- La cuantización a 2 bits en los expertos enrutados y compartidos introduce pérdida de calidad no medida con benchmarks en la información disponible; la única métrica de calidad publicada es la perplejidad (4,971).
- Requiere `cortiq 0.5.43+` por el layout `q2tp`; versiones anteriores del runtime no pueden leer el fichero.
- El repo no re-cuantiza desde bf16 y no reclama mejoras de calidad sobre el build de Escha; los pesos dependen del codec `eschamoe` de Escha Labs.
- En prompts largos, la decodificación greedy puede elegir una continuación diferente pero coherente en empates de probabilidad por orden de coma flotante, como ocurre con cualquier offload a GPU.
- El modelo base no incluye cabeza MTP, por lo que no hay decodificación especulativa multi-token.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `PATENTS.md` del repositorio de CMF y del modelo base.
- El rendimiento en Vulkan sobre la misma tarjeta es notablemente inferior al de CUDA (93,7-97,7 tok/s frente a 145-147 tok/s), y el primer token con prompt de 4096 tokens pasa de 1,8 s a 23,1 s.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.6-35B-A3B-Escha-W2cmf
- Modelo base de Escha Labs: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave

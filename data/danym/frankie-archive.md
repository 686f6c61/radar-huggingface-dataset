# danym/frankie-archive

## Resumen

Frankie Wave-5 & Wave-6 Private Milestone Archive (repositorio `danym/frankie-archive`) es un archivo privado de checkpoints de investigación del proyecto Frankie, centralizado por el autor `danym`. No es un modelo listo para inferencia en produccion, sino un repositorio de 1020 GB que conserva pesos `.pt` y metadatos (`meta/registry.tsv`, `meta/ledger.tsv`, `meta/frankie-plan-v2.1.md`, `meta/tokenizer_32k.json`) de 17 ejecuciones de entrenamiento de las olas Wave-5 y Wave-6.

Los checkpoints archivados abarcan modelos de ~150M-600M de tokens entrenados (valores de "Tokens" en la tabla del README: 149.9M a 999.1M), con nombres de arquitectura que apuntan a variantes como `prod16l24e`, `kda`, `pkda`, `infigrow`, `eigenswa` y configuraciones MoE con `top4`. Las métricas reportadas son de validacion en formato BPB (bits per byte), con valores entre 0.88062 y 1.08663. El entrenamiento se realizo mayoritariamente en hardware de consumo y semiprofesional: RTX 5090 32 GB a 449 W en BF16 y GPUs V620 (AMD Radeon Pro V620) a 180 W en FP16 con paralelismo de datos distribuido (DDP) sobre 1, 2 o 4 GPUs.

Su relevancia ahora es acotada: se trata de un artefacto de investigacion interno archivado automaticamente el 2026-12-21, con licencia `other` y sin idiomas declarados. Para desarrolladores e investigadores es util como registro reproducible de experimentos (checksums SHA256, sizes y manifiestos completos), no como checkpoints publicados para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; los nombres de ejecucion sugieren transformadores/variantes con mezcladores KDA/PKDA, capas de atencion `eigenswa` y configuraciones MoE (`top4`) |
| Parametros totales | No disponible; los tamanos de checkpoint oscilan entre 0.465 GiB y 6.735 GiB por fichero `rank00.pt` |
| Parametros activos | No disponible (algunas ejecuciones son MoE `top4`, pero no se indica el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los checkpoints se almacenan en `.pt` (BF16 en RTX 5090, FP16 en V620) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | `.pt` (checkpoints PyTorch), ficheros `rank00.pt`; metadatos en `.tsv`, `.md` y `tokenizer_32k.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma explicita. Los nombres de las ejecuciones contienen claves que apuntan a decisiones experimentales: `prod16l24e` (posiblemente 16 capas y 24 expertos), codigos de mezclador `kda`, `pkda3`, `kdaplus3`, `kdaplus4`, `pkda4`, capas de atencion `eigenswa` (eigen-sliding-window attention, por la nomenclatura), estrategias de crecimiento `infigrow` con transiciones 8→12→16, y configuraciones MoE `top4`. El tokenizador archivado (`tokenizer_32k.json`, 2.3 MB) sugiere un vocabulario de 32.000 tokens.

El entrenamiento se ejecuto sobre dos entornos: RTX 5090 32 GB en BF16 (449 W) para la ola Wave-6 de produccion a 16 capas y 24 expertos, y GPUs Radeon Pro V620 en FP16 (180 W) con DDP sobre 1, 2 o 4 GPUs para experimentos comparativos de mezcladores y crecimiento. Los modelos consumen entre 149.9M y 999.1M tokens durante el entrenamiento evaluado. Se reportan metricas de validacion en BPB: el mejor resultado archivo es 0.88062 (`w6_5090_v21_soak_1b_s1337_clean`, 999.1M tokens, 12.28 GiB de checkpoints), mientras que las ejecuciones de 179.8M tokens la Wave-6 se agrupan en torno a 1.085-1.087 BPB.

## Capacidades

- Generacion de texto autoregresiva: los checkpoints son modelos de lenguaje con metricas BPB de validacion, adecuados para continuar texto en el dominio de entrenamiento.
- Entrenamiento y evaluacion reproducible: incluye manifiestos SHA256 y snapshots de ledger/registry para auditar experimentos.
- Comparacion arquitectonica: presencia de variantes con mezcladores KDA/PKDA y atencion `eigenswa` para estudiar alternativas al transformer estandar.
- Configuraciones MoE: ejecuciones con `top4` expertos permiten estudiar enrutamiento disperso a escala de laboratorio.
- Estrategias de crecimiento: `infigrow` 8→12→16 capas documenta entrenamiento incremental de profundidad.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o multilingue: no disponible; la model card no declara ninguna de estas capacidades.

## Casos de uso

- Auditoria y reproduccion de experimentos: usar los ficheros `meta/registry.tsv` y `meta/ledger.tsv` junto con los SHA256 para verificar integridad y reproducir curvas BPB de cada ejecucion.
- Analisis comparativo de mezcladores de atencion: cargar checkpoints `w5_5090_stack_pkda3_*` frente a `w5_5090_stack_kdaplus3_*` y medir divergencia en BPB bajo un protocolo de evaluacion comun.
- Estudio de escalado en contexto de laboratorio: aprovechar las series de 149.9M, 299.9M y 999.1M tokens en `w6_5090_*` para ajustar leyes de escalado empiricas.
- Investigacion de MoE de bajo presupuesto: las ejecuciones `w5_v620ddp2_moe_*_top4_*` permiten estudiar enrutamiento de 4 expertos activos en hardware de 180 W.
- Entrenamiento incremental de profundidad: reproducir `w5_v620ddp4_infigrow_8to12to16_eqwall_lr015_noncomm_v2` para evaluar el efecto de crecer capas frente a entrenar desde cero.
- Tokenizacion y prototipado de pipelines: el `tokenizer_32k.json` archivado sirve para construir conjuntos de datos y tokenizar corpus antes de entrenar variantes derivadas.

## Benchmarks y rendimiento

La informacion disponible no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Las unicas metricas publicadas son valores de validacion en BPB por ejecucion:

| Run ID | Tokens | Val BPB | Hardware | Checkpoints (GiB) |
|---|---:|---:|---|---:|
| `w6_5090_v21_soak_1b_s1337_clean` | 999.1M | 0.88062 | RTX 5090 32GB (449W BF16) | 12.28 |
| `w6_5090_v21_champ_300m_elem_s1337_clean` | 299.9M | 0.96842 | RTX 5090 32GB (449W BF16) | 12.28 |
| `w5_5090_stack_pkda3_bca_ple_s2_muongs_600m` | 599.4M | 0.97578 | RTX 5090 32GB (449W BF16) | 0.70 |
| `w5_5090_stack_kdaplus3_early_bca_ple_s2_muongs_600m` | 599.4M | 0.97823 | RTX 5090 32GB (449W BF16) | 0.72 |
| `w5_5090_stack_pkda3_bca_ple_s2_muongs` | 299.7M | 1.01487 | RTX 5090 32GB (449W BF16) | 0.70 |
| `w5_5090_stack_kdaplus3_bca_ple_s2_muongs` | 299.7M | 1.01698 | RTX 5090 32GB (449W BF16) | 0.72 |
| `w6_v620ddp4_ig8to16_eqwall_335m_clean` | 334.8M | 1.03121 | 4x V620 DDP (180W FP16) | 0.75 |
| `w6_5090_prod16l24e_pkda4_lr015_150m_clean` | 149.9M | 1.03623 | RTX 5090 32GB (449W BF16) | 4.19 |
| `w5_v620ddp2_moe_kda_bca_ple_s2_muongs_lr015_360m_noncomm_v2` | 359.6M | 1.03931 | 2x V620 DDP (180W FP16) | 0.47 |
| `w5_v620ddp4_infigrow_8to12to16_eqwall_lr015_noncomm_v2` | 209.9M | 1.04733 | 4x V620 DDP (180W FP16) | 0.75 |
| `w5_v620ddp4_16l_muongs_lr015_ctrl_180m_noncomm_v2` | 179.8M | 1.05824 | 4x V620 DDP (180W FP16) | 0.75 |
| `w5_v620ddp2_moe_8l24e_top4_muongs_lr015_180m_noncomm_v2` | 179.8M | 1.07697 | 2x V620 DDP (180W FP16) | 0.65 |
| `w6_v620_8l24e_kda_multiscale_init_256_lr015_clean` | 179.8M | 1.08543 | 1x V620 (180W FP16) | 0.65 |
| `w6_v620ddp2_8l24e_all_eigenswa_lam0_clean` | 179.8M | 1.08559 | 2x V620 DDP (180W FP16) | 1.30 |
| `w6_v620ddp4_8l24e_ea_pool_48e_2l_clean` | 179.8M | 1.08567 | 4x V620 DDP (180W FP16) | 0.73 |
| `w6_v620ddp2_8l24e_sel_eigenswa_lam0_clean` | 179.8M | 1.08599 | 2x V620 DDP (180W FP16) | 0.65 |
| `w6_v620ddp2_8l24e_kda_muongs_clean_anchor` | 179.8M | 1.08663 | 2x V620 DDP (180W FP16) | 0.65 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Entrenamiento registrado: RTX 5090 32 GB en BF16 a 449 W (Wave-6 de produccion) y GPUs Radeon Pro V620 en FP16 a 180 W, en configuraciones de 1, 2 o 4 GPUs con DDP.
- Checkpoints individuales (formato `.pt`): entre 0.465 GiB y 6.735 GiB por fichero `rank00.pt`, por lo que la mayoria de ejecuciones caben en una GPU de 24-32 GB de VRAM para carga directa en FP16/BF16.
- La ejecucion `w6_5090_v21_champ_300m_elem_s1337_clean/final_raw/rank00.pt` ocupa 6.735 GiB y la `w6_5090_v21_soak_1b_s1337_clean` acumula 12.28 GiB de checkpoints; cargar una de ellas requiere al menos 16 GB de VRAM en FP16.
- Despliegue: el repositorio no aporta scripts de servicio (vLLM, llama.cpp, Ollama o TGI). Los ficheros son `.pt` compatibles con PyTorch y requieren el codigo del proyecto Frankie para instanciar la arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|
| danym/frankie-archive | No disponible (checkpoints 0.47-6.74 GiB) | No disponible | other | `.pt` | Repositorio Hugging Face, archivado privado |
| Modelos comparables publicos de 150M-1B (por ejemplo, familias open source tipo Pythia/SmolLM) | No disponibles en esta busqueda | No disponibles en esta busqueda | No disponibles en esta busqueda | No disponibles en esta busqueda | No disponibles en esta busqueda |

No se han localizado comparativas fiables en la informacion proporcionada; el repositorio no presenta resultados publicos frente a modelos similares.

## Limitaciones y advertencias

- Se trata de un archivo privado con 0 descargas y 0 likes, sin model card de inferencia, tokenizer de configuracion ni instrucciones de uso; no es un modelo listo para produccion.
- La licencia es `other` sin texto adjunto en la informacion disponible; el uso comercial requiere consultar al autor.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El tamano del repositorio (1020 GB) incluye manifiestos y checkpoints `final_raw`; no todos los checkpoints referidos en la tabla de ejecuciones estan presentes fisicamente (cuatro runs de Wave-6 sin `.pt` local segun la model card).
- El modelo puede alucinar como cualquier LM autoregresivo de ~150M-1B tokens de entrenamiento; no se han publicado evaluaciones de seguridad o sesgo.
- No existen benchmarks estandar publicados, por lo que no se recomienda usar estos checkpoints fuera de contextos de investigacion controlados.
- Algunos nombres de fichero y configuraciones sugieren experimentos incompletos (`noncomm_v2`, `lam0`, `soak`) sin estatus de produccion documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danym/frankie-archive

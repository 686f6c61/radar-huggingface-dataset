# karwin7664/vx-p6-ko-dmtp

## Resumen

`vx-p6-ko-dmtp` es un drafter especulativo bilingüe (coreano e inglés) desarrollado por el usuario karwin7664 para el modelo objetivo Qwen3.8-Flash-Next. No se trata de un modelo generativo autónomo, sino de una cabeza de decodificación especulativa de tipo DMTP (Diffusion-MTP) que predice varios tokens en paralelo para acelerar la inferencia del modelo base. Con 616 millones de parámetros y 1,2 GB de pesos en BF16, su función es proponer continuaciones que el modelo objetivo verifica después de forma exacta.

Técnicamente es un transformer de 5 capas con atención bidireccional que opera sobre un bloque de 8 posiciones (`block_size = 8`) y se condiciona con el token `T1` predicho por la cabeza MTP nativa del modelo base, junto con su estado oculto `h_MTP`. Incorpora un `CandidateSelector` de dos etapas que reduce un espacio de 248K candidatos a los 16 mejores antes de la verificación. Está diseñado específicamente para el runtime VoltaXceed (v0.1.7+) sobre GPUs V100, un nicho muy concreto de despliegue.

Su relevancia es acotada pero clara: en el escenario verificado por el autor (6× Tesla V100-SXM2-16GB con NVLink 2.0), consigue 299,32 tok/s en petición única (3,05× frente a no usar MTP) y reduce el TTFT de 12K tokens de 26,25 s a 5,89 s mediante el prefill S4 con taps en tensor cores. No es un modelo para usar con llama.cpp, vLLM ni Ollama: requiere el stack propietario VoltaXceed y un GGUF del modelo base Qwen3.8-Flash-Next.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas bidireccional, DMTP (Diffusion-MTP) con condicionamiento `T1` |
| Parámetros totales | 616.177.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como drafter; el target opera con `--ctx 16384` en el ejemplo de despliegue |
| Tipos de cuantización | Pesos en BF16 (84 tensores); el runtime usa GEMV Q8 fusionado en `linear_fc` |
| Idiomas soportados | Coreano (ko), inglés (en); entrenado también para código y salida estructurada |
| Licencia | qwen-community-1.0 (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (BF16), vocabulario auxiliar `vocab64k_ko_en.txt` |
| Tamaño del repo | 1,2 GB |
| Block size | 8 |
| Capas objetivo (taps) | [5, 15, 25, 35, 45] |
| Modelo base | Qwen/Qwen3.8-Flash-Next y orcarouter/Qwen3.8-Flash-Next-Uncensored |

## Arquitectura y entrenamiento

El drafter funciona en dos fases dentro de VoltaXceed. Primero, la cabeza MTP nativa de una capa del modelo objetivo (`mtp.vxd`) predice el token `T1` y su estado oculto post-normalización `h_MTP`, que se transmite de forma asíncrona a la GPU auxiliar mediante `VX_DMTP_P2P`. Después, `vx-p6-ko-dmtp` fusiona `[T1_embedding, h_MTP]` a través de un `mtp_prefix_conditioner` (con `norm1`, `norm2` y `linear_fc` implementado como GEMV Q8 fusionado con residual en Volta) y predice `T2..T7` de forma simultánea en una única pasada bidireccional de 5 capas. Un `CandidateSelector` de dos etapas reduce 248K candidatos a los 16 mejores antes de la verificación exacta contra el target, lo que garantiza cero discrepancias.

El entrenamiento se realizó en dos etapas sobre 1.200 prompts estratificados KO+EN (`prose_ko` 480, `code` 300, `struct` 240, `en_replay` 180), con trayectorias objetivo emparejadas mediante `D2TAP02` (`t_match = 99,53%`) y `MTPHID1`. La etapa 1 (5 épocas, DDP sobre 6× V100, 88% Soft-KL + 12% CE) redujo la KL de validación de 2,4586 a 2,3693 y subió la precisión p1 en coreano del 55,08% al 58,75% (+3,67 puntos) sin olvido en inglés (81,62% → 82,69%). La etapa 2 (4 épocas, selector 248K→top-16) bajó la `sel_loss` de 0,8715 a 0,7875 y elevó la precisión de reranking del 72,52% al 74,44%.

## Capacidades

- Decodificación especulativa paralela: predice hasta 7 tokens de continuación (`T2..T7`) por ventana a partir del `T1` del modelo base.
- Condicionamiento nativo MTP: aprovecha el estado oculto `h_MTP` del target para alinear las propuestas con la distribución del modelo objetivo.
- Cobertura bilingüe coreano-inglés, con especial énfasis en prosa coreana (KO prose Avg 209,5 tok/s en el benchmark del autor).
- Soporte de código y salida estructurada (categorías `code` y `struct` en el dataset de entrenamiento).
- Prefill S4 con taps en tensor cores (`VX_DFLASH2_S4_PREFILL=1`), que acelera el TTFT en contextos largos.
- Concurrencia multi-slot con `N = 1..8` y fallback automático a MTP nativa a partir de `N >= 4` (`VX_DMTP_BATCH_MIN_CAP=4`).
- Verificación exacta contra el target con cero discrepancias en las pruebas de invariancia.
- No soporta tool calling, agentes, visión ni audio por sí mismo; esas capacidades dependen del modelo objetivo Qwen3.8-Flash-Next.

## Casos de uso

- Servicio de inferencia de baja latencia sobre V100: el drafter permite alcanzar 299,32 tok/s en petición única frente a 98,03 tok/s sin MTP, un 3,05× de mejora. Es adecuado cuando el parque de GPUs es Volta y no se puede migrar a hardware más reciente.
- Reducción de TTFT en prompts largos: con el prefill S4 activado, el TTFT de 12K tokens baja de 26,25 s a 5,89 s (4,46×), lo que hace viables asistentes con contexto largo en GPUs de 16 GB.
- Chat bilingüe coreano-inglés en producción: el entrenamiento estratificado con 480 prompts de prosa coreana y 180 de replay en inglés mantiene la calidad en ambos idiomas sin olvido cruzado.
- Generación de código asistida: la categoría `code` (300 prompts) del dataset de entrenamiento y el soporte de salida estructurada lo hacen apto para autocompletado en editores o pipelines de CI/CD que ya sirvan Qwen3.8-Flash-Next con VoltaXceed.
- Despliegue multi-usuario con slots concurrentes: a `N=2` alcanza 398,57 tok/s en modo Strict y a `N=4` cae a la MTP nativa con 500,40 tok/s, lo que permite atender varias sesiones sin degradación.
- Aceleración de pipelines de evaluación o benchmarking: la invariancia verificada (`0 mismatches` en `N=1,2,4,8`) permite usar el drafter en entornos donde la reproducibilidad exacta es requisito, como pruebas de regresión de modelos.
- Fine-tuning de cabezas MTP para otros idiomas: la receta de destilación en dos etapas (Soft-KL + CE, luego selector) es replicable para adaptar el drafter a nuevos pares de idiomas sobre el mismo target.

## Benchmarks y rendimiento

Datos verificados por el autor en 6× Tesla V100-SXM2-16GB (4× NVLink 2.0 TP+EP + 1× PIX Aux, 1.053 MHz HBM, `NL3-CNY256`), petición única `#120` con 12 prompts de EOS natural (Relax 0,30, `chain7c0.5`):

| Configuración | Overall (tok/s) | vs No-MTP | τ media (tok/win) | EN Avg | KO Avg | KO Prose |
|---|---:|---:|---:|---:|---:|---:|
| Sin MTP (S1) | 98,03 | 1,00× | no disponible | no disponible | no disponible | no disponible |
| MTP nativa (4× NV2) | 285,56 | 2,91× | 3,832 | 311,27 | 268,07 | 209,7 |
| DFlash2 Gen3 (B=16) | 301,09 | 3,07× | 4,116 | 334,17 | 276,65 | 211,7 |
| **vx-p6-ko-dmtp (B=8)** | **299,32** | **3,05×** | **4,294** | **343,56** | 268,62 | 209,5 |

Rendimiento en contexto largo y concurrencia:

| Escenario | Resultado |
|---|---|
| S4 6 rangos (512..12K), media Relax | 222,07 tok/s |
| 512 tokens | 339,2 tok/s |
| 12K tokens | TTFT 5,89 s, decode 226,0 tok/s |
| N=1 Relax / Strict | 299,32 / 268,95 tok/s |
| N=2 Relax / Strict | 410,88 / 398,57 tok/s (+7,2% vs MTP nativa 377,52) |
| N=4 Relax / Strict (fallback) | 500,40 / 459,86 tok/s (a menos del 0,1% de MTP nativa) |
| Invariancia `N=1,2,4,8` | 0 mismatches |

## Requisitos de hardware

- VRAM estimada para el drafter: 1,2 GB en BF16, más el espacio del vocabulario auxiliar y buffers del selector.
- GPU verificadas: Tesla V100-SXM2-16GB en configuración de 6 GPUs (4 principales con NVLink 2.0 en TP+EP y 1 auxiliar por PIX).
- El modelo objetivo Qwen3.8-Flash-Next requiere su propio GGUF y memoria adicional; el ejemplo de despliegue usa 4 stages, `--ctx 16384` y 4 slots.
- No cabe ni está pensado para GPUs consumer (RTX 4090, etc.); el stack VoltaXceed está orientado a V100 con NVLink.
- Opciones de despliegue: exclusivamente VoltaXceed v0.1.7 o superior mediante `vx serve`, con `--drafter ./mtp.vxd` y variables `VX_DFLASH2_MODEL`, `VX_DFLASH2_DEV`, `VX_DFLASH2_S4_PREFILL` y `VX_DFLASH2_VOCAB`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks; el TTFT en 12K tokens es de 5,89 s y el decode de 226,0 tok/s en la configuración verificada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (tok/s, petición única) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vx-p6-ko-dmtp | Drafter DMTP 5 capas | 616 M | no disponible (target 16K) | 299,32 (τ=4,294) | qwen-community-1.0 | Hugging Face |
| MTP nativa de Qwen3.8-Flash-Next | Cabeza MTP 1 capa | no disponible | no disponible | 285,56 (τ=3,832) | la del modelo base | incluida en el target |
| DFlash2 Gen3 (B=16) | Drafter especulativo | no disponible | no disponible | 301,09 (τ=4,116) | no disponible | no disponible |

La comparativa se limita a los tres sistemas medidos por el autor en el mismo hardware. No se dispone de datos frente a drafters especulativos de otros ecosistemas (EAGLE, Medusa, Lookahead) porque no son compatibles con el runtime VoltaXceed ni se han publicado resultados en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el target Qwen3.8-Flash-Next y el runtime VoltaXceed no puede generar texto por sí mismo.
- Dependencia fuerte de hardware: el rendimiento verificado es sobre V100 con NVLink 2.0; no hay datos para A100, H100 ni GPUs consumer.
- Cobertura lingüística limitada a coreano e inglés; no se ha entrenado para otros idiomas y el rendimiento fuera de ese par no está medido.
- El rendimiento en prosa coreana (209,5 tok/s) es ligeramente inferior al de DFlash2 Gen3 (211,7 tok/s), por lo que la elección entre ambos depende del perfil de carga.
- A partir de `N >= 4` el sistema hace fallback a MTP nativa, de modo que la ventaja del drafter desaparece en escenarios de alta concurrencia.
- Riesgo de alucinación: aunque la verificación exacta contra el target garantiza cero discrepancias en los tokens aceptados, el drafter no añade ninguna garantía de veracidad sobre el contenido generado por el modelo base.
- La licencia `qwen-community-1.0` impone condiciones específicas de la comunidad Qwen; es necesario revisar el archivo `LICENSE` antes de un uso comercial.
- El modelo base alternativo `orcarouter/Qwen3.8-Flash-Next-Uncensored` puede tener implicaciones adicionales de uso responsable que no se detallan en la información disponible.
- El repositorio tiene 403 descargas y 0 likes, con fecha de creación en diciembre de 2026; se trata de un artefacto muy reciente y de un único autor, sin validación independiente publicada.
- El vocabulario auxiliar `vocab64k_ko_en.txt` debe coincidir exactamente con el del target; una discrepancia rompería la verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base alternativo (uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored

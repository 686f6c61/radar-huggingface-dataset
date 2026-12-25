# Muoniolalusta/NemoChonk-Flash-422B-A24B-Derisked-Radiance-IQ8R-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-Derisked IQ8R + MXFP4 es un contenedor de cuantizacion en formato Radiance (RAD2) del checkpoint Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked, a su vez derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview. Se trata de un modelo de mezcla de expertos (MoE) multimodal de 422.000 millones de parametros totales con 24.000 millones activos, orientado a tareas de imagen-texto-a-texto (image-text-to-text) con capacidades de vision heredadas de Pixtral. El autor del contenedor es Muoniolalusta y la licencia es la mistral-5-ecosystem-open-weight-license.

El contenedor aplica cuantizacion IQ8R (8 bits rotados con transformada FWHT de 128) sobre el tronco del modelo (198 + 77 + 1 tensores cuantizados de un total de 39.175 pesos), mientras que los expertos enrutados de la MoE (512 x 37), el modulo MTP de 3 tokens y el codificador visual Pixtral en BF16 permanecen sin tocar en su formato nativo OCP-MXFP4. El resultado es un archivo RAD2 de 226,72 GiB repartido en 6 partes, pensado para ejecutarse en dos AMD Radeon AI PRO R9700 (gfx1201, RDNA 4, 2 x 31,86 GiB de VRAM, TP=2) junto a dos Intel Xeon Platinum 8160.

Su relevancia radica en que demuestra una via de despliegue de un modelo MoE de 422B en hardware consumer/prosumer AMD con cuantizacion mixta y decodificacion especulativa (MTP), aunque con una dependencia fuerte de un motor concreto (fork de Radiance) que lo aleja de los ecosistemas habituales como llama.cpp, vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tronco Mistral Large 5 con vision Pixtral) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | Hasta 262.144 tokens (configuracion recomendada 32K/16K con KV en fp8) |
| Tipos de cuantizacion | IQ8R (8 bits rotados, FWHT-128) en tronco; MXFP4 nativo en expertos; BF16 en ViT Pixtral y normas |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Radiance RAD2 (.rad), 6 particiones (5 x 40,00 GiB + 1 x 26,72 GiB = 226,72 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 422B de parametros totales y 24B activos por token, segun los tags del repositorio. Integra un codificador visual Pixtral en BF16 para tareas de imagen-texto-a-texto, manteniendo el pipeline de vision sin cuantizar. La arquitectura incluye geometria SDSA 5632/32/8, un mecanismo MTP (multi-token prediction) de 3 tokens para decodificacion especulativa, y un router de MoE con espacio de logits (`moe.router_bias_space = "logit"`) y `gdp.decay.lower_bound = -20.0`, detalles que el motor Radiance debe soportar especificamente.

El proceso de cuantizacion parte del checkpoint Derisked (revision 8ab2dd94) derivado del Preview de Mistral (revision 5941d164). Se cuantizaron 276 tensores de 39.175 totales: 198 tensores del tronco (gdp_in, attn_qkv, attn_output, attn_idx_wq_b, ffn_up/down, ffn_latent_in, ffn_up/down_shexp) con IQ8R group=256 y w8a8_fwht128, 77 tensores (gdp_out, ffn_latent_out) con group=128 para compatibilidad TP4, y el lm_head con 8 bits simetricos. Los 38.899 tensores restantes (expertos enrutados, MTP, ViT Pixtral, normas) permanecen byte-identicos al checkpoint Derisked. La conversion se realizo con `rad-convert` y la receta `nemochonk-flash-tier0-iq8r-mxfp4.recipe` en 915 segundos, con un error relativo de Frobenius de aproximadamente 6,3e-03 a 7,4e-03 en los tensores cuantizados. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multilingue en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el codificador Pixtral.
- Razonamiento de multiples pasos con modo de esfuerzo configurable (`reasoning_effort: low`) y cierre suave de etiquetas think (`THINK_SOFT_CLOSE_FRAC=0.70`).
- Decodificacion especulativa mediante MTP de 3 tokens con profundidad de borrador configurable (`K=3`, `draft-depth-stop: 0.85`).
- Enrutamiento MoE con perfil de expertos capturado (`nemochonk-expert-profile.json`) y vocabulario de borrador de 49.152 filas.
- Capacidades orientadas a ciberseguridad (tag `cybersecurity`, variante Derisked).
- Soporte de contexto largo hasta 262.144 tokens con KV en fp8.
- No se menciona explicitamente soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o PDFs escaneados junto a texto gracias al codificador Pixtral y a una ventana de hasta 262K tokens, adecuado para extraccion de informacion en flujos documentales.
- Razonamiento de contexto largo: con 262K tokens y KV en fp8, es util para analisis de repositorios de codigo extensos o expedientes legales completos en una sola pasada.
- Generacion multilingue: cubre 10 idiomas, lo que permite atencion al cliente o traduccion tecnica en entornos europeos y asiaticos sin modelos auxiliares.
- Investigacion en ciberseguridad: la variante Derisked y el tag de ciberseguridad sugieren uso en analisis de vulnerabilidades o clasificacion de incidentes, aunque no se detallan capacidades concretas.
- Experimentacion con cuantizacion mixta: sirve como referencia para estudiar el impacto de IQ8R en tronco con expertos MXFP4 nativos sobre calidad y throughput.
- Despliegue en hardware AMD RDNA 4: caso de uso especifico para equipos con doble Radeon AI PRO R9700 y CPU Xeon con AVX-512, donde el motor Radiance aprovecha el reparto GPU/CPU (`CPU-TAIL`).
- Evaluacion de decodificacion especulativa: el MTP de 3 tokens permite medir ganancias de throughput en entornos de baja concurrencia (`c=1`, `c=2`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son del motor Radiance en la configuracion objetivo:

| Metrica | v2.1.0 | v2.0.0 | v1.1.0 | v1.0.0 |
|---|---|---|---|---|
| Throughput c=1 | 48,56 med / 55,91 pk tok/s | 46,47 tok/s | 46,58 / 50,15 tok/s | 47,70 tok/s |
| Throughput c=2 | 61,19 tok/s | no disponible | no disponible | no disponible |
| Throughput a 130K contexto | 1.881,3 tok/s | no disponible | 1.510,6 tok/s | no disponible |
| Tiempo de pared | no disponible | 123,86 s | no disponible | 141,73 s |

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 226,72 GiB en disco; la configuracion de referencia usa 2 x 31,86 GiB de VRAM (dos Radeon AI PRO R9700) con reparto GPU/CPU (`GPU_SHARE=1`, `CPU-TAIL`), apoyandose en 754,5 GiB de DDR4 del sistema.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA 4) en TP=2. No hay datos para A100, H100 ni RTX 4090.
- No cabe en GPU consumer convencional (RTX 4090 de 24 GiB) sin descarga masiva a CPU o cuantizacion adicional no documentada.
- CPU de referencia: dual Intel Xeon Platinum 8160 (48C/96T, AVX-512BW/F, sin VNNI ni BF16), con Dual-NUMA y THP de 2 MiB.
- Opciones de despliegue: exclusivamente el motor `drwolfen/nemochonk-flash-422b-r9700-radiance` (fork de StillDeadcode/radiance), version recomendada v2.1.0, imagen `ghcr.io/drwolfen/nemochonk-flash-422b-r9700-radiance:v2.1.0`. No carga en llama.cpp, vLLM ni SGLang.
- Latencia y throughput: segun la tabla de benchmarks, entre 46 y 56 tok/s en c=1 y hasta 61,19 tok/s en c=2 en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Derisked IQ8R+MXFP4 (este) | 422B totales / 24B activos | 262K | mistral-5-ecosystem-open-weight-license | Solo motor Radiance (fork) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked | 422B / 24B activos | no disponible | no disponible | Hugging Face (checkpoint Derisked) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Radiance en su fork `drwolfen/nemochonk-flash-422b-r9700-radiance`: no es compatible con llama.cpp, vLLM, SGLang ni con Radiance upstream sin los parches de soporte `mistrallarge5`.
- Requiere hardware muy especifico (doble Radeon AI PRO R9700 gfx1201 y CPU Xeon con AVX-512) y una configuracion NUMA concreta; el rendimiento fuera de ese entorno no esta documentado.
- El modelo es una cuantizacion de terceros (Muoniolalusta) sobre un checkpoint Derisked de Blackfrost-Research, no un modelo oficial de Mistral; la calidad tras IQ8R solo esta respaldada por el error de Frobenius reportado, sin evaluaciones de tarea.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de tasas de alucinacion.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- El tag `derisked` y `cybersecurity` sugiere ajustes de seguridad, pero no se documentan los riesgos residuales ni los sesgos conocidos.
- El contenedor se reparte en 6 archivos y exige archivos auxiliares (vocabulario de borrador, perfil de expertos, radiance.yaml) para funcionar; su ausencia impide la carga.
- El contexto maximo de 262K depende de KV en fp8 y de la configuracion del motor; no se garantiza en todas las versiones (v1.0.0 usaba 8K).

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/NemoChonk-Flash-422B-A24B-Derisked-Radiance-IQ8R-MXFP4
- Checkpoint Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo base Preview: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio del motor: https://github.com/drwolfen/nemochonk-flash-422b-r9700-radiance
- Release v2.1.0: https://github.com/drwolfen/nemochonk-flash-422b-r9700-radiance/releases/tag/v2.1.0
- Fork de Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen GHCR: ghcr.io/drwolfen/nemochonk-flash-422b-r9700-radiance:v2.1.0

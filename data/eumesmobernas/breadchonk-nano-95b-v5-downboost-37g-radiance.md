# eumesmobernas/Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance

## Resumen

Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance es una cuantizacion asimetrica en formato Radiance (`.rad`) del modelo `chleba/breadchonk-nano-95b` v5.0, un fine-tune MoE derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La desarrolla el usuario `eumesmobernas` y esta optimizada para ejecutarse integramente en una GPU de consumo AMD Radeon RX 9070 XT (16 GB de VRAM) junto con 32 GB de RAM DDR5, sin swap.

El contenedor ocupa 37,04 GiB (37,13 GiB incluyendo metadatos) y aplica una reduccion asimetrica de precision ("down-boost") sobre 88 tensores BF16 modificados respecto a la v4.0, manteniendo el resto de pesos (512 x 28 expertos MoE enrutados, capas GDP, ViT de vision Pixtral y drafter MTP-3) bit a bit identicos a la version anterior. El modelo apuesta por decodificacion especulativa MTP-3 acoplada, KV cache SDSA de 512K nativo y vision con carga en disco, lo que permite contexto largo en hardware de gama media.

Su relevancia actual radica en que demuestra que un MoE de 95B parametros totales, con 7B activos, puede alcanzar un 86,4% (76/88) en OpenEvals Terminal-Bench 2.1 ejecutandose 100% en local con 16 GB de VRAM, superando al NemoChonk base en H200 (79,5%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con MTP, atencion DSA/SDSA, capas GDP y vision Pixtral ViT |
| Parametros totales | 95B |
| Parametros activos | 7B (según A7B del nombre del base) |
| Longitud de contexto | 512K nativo con KV cache i6r SDSA |
| Tipos de cuantizacion | Mixta: INT8 (72 pesos densos), u3/u4 EXPCALIB, IQ2R-XL, u2 MTP-3; w8a8_fwht128 |
| Idiomas soportados | Ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Radiance (.rad), 37,04 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 x 28 expertos enrutados y 7B parametros activos, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La version v5.0 de `chleba/breadchonk-nano-95b` introduce la tecnica "MoJEPA v5 8-Focus-Master Lossless Rank-64 Orthogonal Weight Soup" (soup de pesos ortogonales sin perdida), que afecta solo a 88 tensores BF16 en el shard 1: 32 proyecciones de atencion DSA globales y 56 matrices de expertos compartidos. El resto del modelo (expertos MoE enrutados, capas GDP, ViT de vision Pixtral de 30 capas y drafter MTP-3) permanece identico a la v4.0.

La cuantizacion usa 72 pesos densos en INT8 (`attn_qkv`, `attn_output`, `ffn_up_shexp`, `ffn_down_shexp`, `fwht128` con error Frobenius relativo de 6,34e-03) y 30.673 pesos restantes en formatos comprimidos: `ffn_down_exps` con calibracion EXPCALIB u3/u4 en 16 de 28, `ffn_gate_up_exps` en IQ2R-XL y MTP-3 en u2 acoplado. El contenedor incluye la plantilla `mistrallarge5.jinja` con soporte completo para `reasoning_effort`, `enable_thinking`, etiquetas think, tool calls y vision. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto con modo de razonamiento configurable (`reasoning_effort`, `enable_thinking`).
- Razonamiento multi-paso y soporte de agentes, acreditado con 76/88 superados en Terminal-Bench 2.1 con el agente Pi de Harbor.
- Tool calling y function calling mediante etiquetas `[TOOL_CALLS]` en la plantilla de chat.
- Generacion y edicion de codigo, con pruebas especificas en Python, infraestructura y sistemas HIP/C++.
- Vision via ViT Pixtral de 30 capas con carga en disco (no residente en VRAM).
- Contexto largo de hasta 512K con recall exacto verificado a 350K (3/3) y 500K (2/3).
- Decodificacion especulativa MTP-3 acoplada para acelerar generacion.
- Capacidades multilingues limitadas al ingles (idioma declarado).

## Casos de uso

- Agentes de automatizacion de tareas en terminal: con 86,4% en Terminal-Bench 2.1, el modelo puede ejecutar tareas multi-paso de shell y DevOps en local sin depender de API en la nube.
- Edicion de codigo de infraestructura: con la configuracion `reasoning_effort=high` obtiene 100/100 en el conjunto interno `infra-code-v1` (50 de codigo y 50 de infraestructura) a 100,5 tokens/s de decodificacion, adecuado para pipelines CI/CD locales.
- Analisis de repositorios o documentos largos: el KV cache i6r de 512K permite procesar hasta 500K tokens con recall exacto verificado, util para auditorias de codigo o documentacion extensa.
- Asistente de programacion en estacion de trabajo con GPU de 16 GB: el modelo cabe en una RX 9070 XT con 32 GB de RAM sin swap (delta de 0 MiB), con carga en 15,2 s y 4,5-5,0 GiB de RAM libre, ideal para desarrolladores sin acceso a datacenter.
- Procesamiento de capturas o diagramas en flujos de documentacion: la vision Pixtral con carga en disco permite incluir imagenes sin consumir VRAM permanente.
- Evaluacion e investigacion local de modelos MoE grandes: investigadores pueden validar tecnicas de cuantizacion asimetrica y MTP sin hardware H100/H200, usando el modelo como banco de pruebas reproducible.

## Benchmarks y rendimiento

| Metrica | Stock IQ2R-XL (34,71 GiB) | v3.0 37G | v4.0 37G | v5.0 37G (esta build) |
|---|---:|---:|---:|---:|
| Swap delta (512K i6r + Vision) | 0 MiB | 0 MiB | 0 MiB | 0 MiB (15,2 s carga) |
| Perplejidad OOD (7 dominios, 27.775 pos) | 2,7359 | 2,7076 | 2,6667 | 2,6562 |
| Perplejidad con KV 512K i6r en produccion | no disponible | no disponible | 2,6673 | 2,6567 |
| `infra-code-v1` high, T=1.0, 32K | no disponible | no disponible | no disponible | 100/100, 100,5 t/s |
| `infra-code-v1` low, T=1.0, 16K | 100/100 | 100/100 | 95/100 | 90/100, 99,0 t/s |
| Recall 350K | no disponible | 3/3 | 3/3 | 3/3 (55,9 t/s) |
| Recall 500K | no disponible | 3/3 | 2/3 | 2/3 (57,3 t/s) |

En Terminal-Bench 2.1 (n=88, Harbor Pi, contexto 262.144, 32.768 tokens de salida):

| Modelo | Tamano | Pass rate | IC Wilson 95% | Timeouts |
|---|---:|---:|---|---:|
| DeepSeek-V4.1-Flash FP8 (cloud) | Cloud | 89,8% (79/88) | — | 0 |
| NemoChonk-Nano-95B UD-Q4_K_XL (H200) | ~58 GB | 87,5% (77/88) | 78,8-93,0% | 0 |
| Breadchonk v5.0 37G (RX 9070 XT) | 37,04 GiB | 86,4% (76/88) | 77,7-92,0% | 0 |
| NemoChonk-Nano-95B MXFP4 stock (H200) | ~55 GB | 79,5% (70/88) | 69,9-86,7% | 0 |
| Muse-Glimmer-1.5-30B Q8_0 (H200) | ~32 GB | 80,7% (71/88) | 72,3-... (truncado) | — |

## Requisitos de hardware

- VRAM: 16 GB para los pesos residentes en una RX 9070 XT; el modelo usa carga asimetrica con pesos parcialmente en RAM (32 GB DDR5 recomendados). Delta de swap verificado de 0 MiB.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GB, RDNA4, ROCm) como plataforma objetivo. Otras GPUs AMD con ROCm o NVIDIA con suficiente VRAM pueden ejecutar el modelo, aunque no se han publicado mediciones.
- No cabe en GPUs de consumo con menos de 16 GB de VRAM ni en configuraciones con menos de 32 GB de RAM, segun los requisitos declarados.
- Despliegue: runtime Radiance (`rad`/Radiance v2.13.0 o superior), con soporte ROCm y flags `copyless-residents: true`. No se indican adaptaciones a vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 100,5 tokens/s de decodificacion (pico 119,9) en `infra-code-v1` high; 55,9-57,3 tokens/s en contexto 350K-500K; carga del modelo en 15,2 s.
- Ejecucion de Terminal-Bench 2.1 completa: 11,0 horas de muro con 1,62M tokens de salida y 96,6% de cache hit, en un Ryzen 5 7600X con 6 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Breadchonk v5.0 37G (esta build) | 95B totales / 7B activos | 512K | mistral-5-ecosystem-open-weight-license | .rad en Hugging Face |
| NemoChonk-Nano-95B MXFP4 stock | 95B / 7B | no disponible | licencia del base | pesos en Hugging Face |
| NemoChonk-Nano-95B UD-Q4_K_XL | 95B / 7B | no disponible | licencia del base | GGUF (~58 GB) |
| Muse-Glimmer-1.5-30B Q8_0 | 30B | no disponible | no disponible | ~32 GB |

En Terminal-Bench 2.1, esta build (86,4%) queda a 1,1 puntos del NemoChonk UD-Q4_K_XL en H200 (87,5%) usando 21 GB menos de almacenamiento y hardware de consumo, y 6,9 puntos por encima del NemoChonk MXFP4 stock. Frente a Muse-Glimmer-1.5-30B (80,7%), la ventaja es de 5,7 puntos con un modelo de triple tamano pero cuantizado.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas no estan garantizados.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Al ser una cuantizacion agresiva (INT8 denso + IQ2R-XL/u3-u4 en expertos), la perplejidad OOD (2,6562) es ligeramente superior a la del techo de referencia IQ3R-S (2,6476), que no cabe en 32 GB de RAM.
- Se observo una degradacion en `infra-code-v1` con `reasoning_effort=low` respecto a v4.0 (90/100 frente a 95/100); la configuracion `high` es la recomendada para produccion.
- En contexto 500K, el recall exacto baja a 2/3 frente a 3/3 en 350K; para tareas de recuperacion exacta en contextos muy largos conviene acotar a 350K o validar con datos propios.
- El modelo depende del runtime Radiance y de ROCm; no hay adaptaciones publicadas a otros servidores de inferencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los sesgos no se detallan.
- El uso de vision carga el ViT Pixtral desde disco, lo que anade latencia en la primera inferencia con imagen.

## Enlaces

- Hugging Face: https://huggingface.co/eumesmobernas/Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance
- Modelo base: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base original: mistralai/NemoChonk-Nano-95B-A7B-Preview
- Suite de evaluacion: harborframework/terminal-bench-2.1@3e235dff68

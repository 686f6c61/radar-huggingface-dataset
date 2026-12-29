# MattBright/Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF es un paquete de cuantizacion y parches de runtime publicado por MattBright sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` de Meta. No es un modelo entrenado desde cero: redistribuye los pesos en formato GGUF (`Q4_K`) junto con un drafter DFlash-2 para decodificacion especulativa, scripts de empaquetado de pesos, parches de kernels CUDA para `llama.cpp` (commit `8fc66207115f6d567061819b19b01c632b1d4de9`) y 14 perfiles de configuracion orientados a agentes de programacion.

El objetivo es reducir la latencia de prefill y de decodificacion en flujos de trabajo con prompts largos y repetitivos (system prompt mas definiciones de herramientas), tipicos de harnesses como Claude Code, Codex, Cline o Aider. Para ello combina tres tecnicas: fusion de las matrices de atencion Q, K, V y gate en una sola proyeccion (de 731 a 575 tensores y de 208 a 52 proyecciones de grafo), version aligerada del drafter DFlash-2 (10 proyecciones de convolucion cuantizadas a Q4_K, con un ahorro de 151,83 MiB) y fijado en VRAM de prefijos de prompt en tiempo de arranque.

Es relevante ahora porque el modelo base declara 27,85 mil millones de parametros de texto, una ventana de contexto de 1.048.576 posiciones y decodificacion especulativa nativa, y esta publicacion demuestra que es posible ejecutarlo en una GPU profesional de 48 GB (RTX 6000 Ada) con mejoras medidas de hasta un 9,15 % en prefill y un 6,18 % en decodificacion con el kernel sparse opcional. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion GQA en proporcion 16:1 y `head_dim=128`; no se detalla la arquitectura completa en la informacion disponible |
| Parametros totales | 27,85 mil millones (parametros de texto del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 posiciones (1M) |
| Tipos de cuantizacion | Q4_K para los pesos del modelo objetivo y del drafter; KV cache configurable con `q8_0` global y `f16` SWA (cache de ventana deslizante) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe el proceso de entrenamiento del modelo base (datos, numero de tokens, composicion del corpus ni si hubo RLHF o DPO). Lo que si se documenta es una arquitectura de atencion de tipo grouped query attention con proporcion 16:1 y dimension de cabeza de 128, sobre la que se han anadido optimizaciones especificas: plantillas de FlashAttention con `ncols2=16`, fusion del softcap de logits final en el kernel `fused softcap` de `ggml-cuda`, y soporte de cache KV separada para capas de ventana deslizante y globales.

Las innovaciones tecnicas principales de esta publicacion son de runtime. Se empaquetan las cuatro matrices `Q`, `K`, `V` y `gate` de cada capa en una sola matriz, lo que reduce el numero de tensores de 731 a 575 y las proyecciones del grafo de 208 a 52 con payload identico byte a byte. El drafter DFlash-2 se adelgaza cuantizando sus 10 proyecciones de convolucion en BF16 a Q4_K (todos los demas 71 tensores verificados como identicos byte a byte), se elimina trabajo inutil de `lm_head` en la fila 0 y se sustituyen esperas de eventos CUDA bloqueantes en host por `event_wait` en dispositivo. Adicionalmente se anade un kernel FFN block-sparse opcional (52 kernels fusionados en lugar de 364 lanzamientos, con omision de superbloques cero en Q4_K), fijado en VRAM de prefijos de skill (`--skill-pack`) compatible con decodificacion especulativa (`--spec-type draft-dflash2`) y una cache de tokenizacion HTTP de prompt con reconocimiento de prefijo en `llama-server`.

## Capacidades

- Generacion de texto en formato GGUF con `llama.cpp` y `llama-server`.
- Decodificacion especulativa mediante el drafter DFlash-2 integrado.
- Soporte de tool calling y function calling, con 14 perfiles de prompt Jinja verificados byte a byte para harnesses de agentes.
- Orientado a agentes de programacion multi-turno: perfiles para `opencode`, `claude-code`, `codex`, `cline`, `cursor`, `aider`, `continue`, `windsurf`, `kilo-code`, `generic-mcp`, `radsim-blood`, `oh-my-pi`, `openclaw` y `hermes`.
- Contexto largo de hasta 1.048.576 posiciones con cache KV hibrida (ventana deslizante mas global).
- Reutilizacion de prefijos de sistema y herramientas fijados en VRAM desde el primer request (0 ms de prefill de skill en prefijos coincidentes).
- Capacidad de razonamiento, matematicas, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion en terminal: el modelo se integra en harnesses como Claude Code o Codex mediante los perfiles Jinja incluidos, que reproducen exactamente la plantilla nativa de `llama.cpp`; el contexto de 1M y el fijado de prefijos en VRAM reducen la latencia cuando el system prompt y las definiciones de herramientas se repiten en cada turno.
- Asistentes de codigo en IDE: los perfiles de Cline, Cursor, Continue y Windsurf permiten conectar el modelo a extensiones que invocan la API de `llama-server` con function calling, manteniendo conversaciones multi-turno con repositorios de tamaño medio.
- Edicion autonoma de repositorios con MCP: el perfil `generic-mcp` facilita el uso con servidores Model Context Protocol, aprovechando el tool calling y la decodificacion especulativa DFlash-2 para reducir el tiempo por bucle de accion.
- Despliegue en GPU profesional de 48 GB: la configuracion de referencia en RTX 6000 Ada con Q4_K (14,61 GiB de pesos y 1,61 GiB de drafter) permite servir el modelo junto con cache KV hibrida `q8_0`/`f16` para contextos largos.
- Evaluacion de tecnicas de aceleracion en inferencia: los script `install_gpu.sh`, `launch_gpu.sh`, los parches CUDA y el verificador de 12 casos `verify_skills_and_tools.py` permiten reproducir y comparar el stack stock frente al stack V2.
- Investigacion sobre decodificacion especulativa y kernel sparse: el FFN block-sparse opcional (`--sparse`, con 70 % o 60 % de mantener bloques) ofrece un banco de pruebas controlado para medir ganancias de throughput con impacto en calidad aun no evaluado.
- Integracion en pipelines de CI/CD como asesor de codigo: el soporte de tool calling y la cache de tokenizacion de prompt con reconocimiento de prefijo en `llama-server` amortizan prompts largos repetidos entre peticiones.

## Benchmarks y rendimiento

Los datos siguientes proceden de registros historicos del autor en una NVIDIA RTX 6000 Ada (48 GB, `sm_89`, CUDA 12.8) y comparan el stack stock (`llama.cpp` commit `8fc6620` con los GGUF oficiales) frente al stack V2 (Fused QKVG mas drafter aligerado). El propio autor advierte de que los registros corresponden a un parche anterior (`ed281f98`) y no validan el parche consolidado actual (`cf27bad4`).

| Prueba | Stock (`8fc6620` + GGUF oficiales) | Stack V2 (Fused QKVG + Lean Drafter) | Diferencia medida |
|---|---|---|---|
| Tamano GGUF (objetivo + drafter) | 14,61 + 1,75 = 16,36 GiB | 14,61 + 1,61 = 16,22 GiB | -151,83 MiB en el archivo (-151,84 MiB de payload) |
| Cold `pp512` | 2.740,74 ± 37,98 tok/s (`-ub 512`) | 2.822,38 ± 25,24 tok/s (`-ub 2048`) | +2,98 % con ajuste (`-ub 512` igual: 2.636,42, -3,81 %) |
| Cold `pp2048` | 2.723,76 ± 10,80 tok/s (`-ub 512`) | 2.972,86 ± 32,35 tok/s (`-ub 2048`) | +9,15 % con ajuste (`-ub 512` igual: 2.676,72, -1,73 %) |
| Dense `tg128` | 53,40 ± 0,01 tok/s | 53,23 ± 0,01 tok/s | -0,32 % |
| Sparse FFN `tg128` opcional (70 % keep) | 53,40 ± 0,01 tok/s | 55,45 ± 0,02 tok/s | +3,84 % |
| Sparse FFN `tg128` opcional (60 % keep) | 53,40 ± 0,01 tok/s | 56,70 ± 0,03 tok/s | +6,18 % |
| DFlash-2 Code (`max_tokens=256`) | 103,48 tok/s (56,3 % acc) | 109,64 tok/s (61,0 % acc) | +5,95 % (prosa 102,45 a 103,17; json 123,28 a 120,16; tools 122,71 a 121,55) |

No hay resultados de benchmarks estandar publicados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La medicion de perplejidad en WikiText-2 aparece iniciada en la model card pero sin cifras disponibles. El autor indica que no se ha evaluado la calidad del modo sparse ni se sostiene una afirmacion universal de perdida cero de calidad.

## Requisitos de hardware

- VRAM estimada: los pesos en Q4_K ocupan 14,61 GiB y el drafter DFlash-2 aligerado 1,61 GiB, es decir, 16,22 GiB solo en pesos; a ello hay que sumar la cache KV, configurada por defecto para contexto largo con `q8_0` global y `f16` SWA, cuyo consumo exacto depende de la longitud de contexto y no se detalla en la informacion disponible.
- GPU de referencia: NVIDIA RTX 6000 Ada de 48 GB (`sm_89`, CUDA 12.8) con la que se obtuvieron todas las cifras reportadas.
- Encaje en GPU de consumo: no se documenta. Con 16,22 GiB en pesos, cabe tecnicamente en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto corto y cache KV moderada, pero ese escenario no esta medido en la informacion disponible.
- Despliegue: `llama.cpp` en el commit `8fc66207115f6d567061819b19b01c632b1d4de9`, con `llama-server` (cache de tokenizacion HTTP con reconocimiento de prefijo), `llama-bench`, `llama-perplexity`, el lanzador `launch_muse_gpu.sh` con opciones `--profile`, `--sparse` y `--hybrid-kv`, y el instalador `install_gpu.sh` que impone los SHA256 de `gguf-manifest.json`.
- Solo CUDA: los parches de kernel descritos son de `ggml-cuda`; el modo sparse y las plantillas FlashAttention descritas requieren GPU NVIDIA.
- Latencia y throughput medidos (RTX 6000 Ada): prefill `pp512` en frio 2.822,38 tok/s y `pp2048` 2.972,86 tok/s; generacion densa 53,23 tok/s; con drafter DFlash-2 en codigo 109,64 tok/s (acierto 61,0 %) y sparse FFN a 60 % de mantener bloques 56,70 tok/s.

## Comparativa con modelos similares

Comparacion con el modelo base del que deriva. No se dispone de datos de otros modelos GGUF alternativos del mismo autor o del mismo modelo base en la informacion proporcionada.

| Aspecto | Muse-Glimmer-1.5-30B (GGUF oficial, stock) | Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF (stack V2) |
|---|---|---|
| Parametros de texto | 27,85B | 27,85B (modelo base) |
| Tamano en disco (objetivo + drafter) | 16,36 GiB | 16,22 GiB |
| Contexto | 1.048.576 posiciones | 1.048.576 posiciones |
| Runtime | `llama.cpp` commit `8fc6620` sin parches | `llama.cpp` commit `8fc6620` mas parches CUDA V2 |
| Throughput de generacion | 53,40 tok/s (densa, `tg128`) | 53,23 tok/s densa; 55,45 a 56,70 tok/s con sparse; 109,64 tok/s con DFlash-2 en codigo |
| Prefill `pp2048` | 2.723,76 tok/s (`-ub 512`) | 2.972,86 tok/s (`-ub 2048`) |
| Perfiles de harness | No disponible | 14 perfiles Jinja para agentes |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Los resultados de rendimiento son registros historicos del autor correspondientes al parche `ed281f98`, no al parche consolidado actual `cf27bad4`; el propio autor indica que los checksums solo acreditan consistencia de ficheros, no rendimiento ni correccion, y que no queda identificado con certeza el binario final probado.
- El modo sparse (`--sparse`) no tiene evaluacion de calidad publicada. Aunque usa omision de superbloques cero y un FFN block-sparse, no se cuantifica el impacto en perplejidad ni en tareas aguas abajo.
- El autor rechaza explicitamente cualquier afirmacion universal de perdida cero de calidad: la muestra de perplejidad densa es limitada.
- La capacidad y calidad reales de la ventana de 1.048.576 posiciones no estan medidas para cada configuracion de VRAM y de cache KV; no hay resultados de contexto completo.
- La model card no declara idiomas soportados, por lo que el comportamiento multilingue, y en particular en castellano, no esta documentado.
- El stack depende de un commit concreto de `llama.cpp` (`8fc66207115f6d567061819b19b01c632b1d4de9`) y de parches CUDA propios; actualizar `llama.cpp` puede invalidar los parches, los perfiles Jinja o la compatibilidad del formato empaquetado.
- Los parches descritos son de `ggml-cuda`; no se documenta soporte para otras plataformas (CPU, Metal, ROCm) con las optimizaciones incluidas.
- Riesgo de alucinacion y sesgos: no se proporcionan evaluaciones de seguridad, sesgo o fiabilidad de respuestas del modelo base en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el paquete hereda la licencia y las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no verificadas en esta informacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial publico de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MattBright/Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Registro de resultados (ruta referida en la model card): `results/` del repositorio
- Estado de validacion (ruta referida en la model card): `VALIDATION_STATUS.md` del repositorio
- Informe visual de benchmarks (ruta referida en la model card): `results/visual_benchmark_report.html` del repositorio
- Scripts referidos en la model card: `fuse_qkvg_gguf.py`, `lean_drafter.py`, `install_gpu.sh`, `launch_muse_gpu.sh`, `scripts/verify_skills_and_tools.py` y directorio `profiles/`
- Commit de `llama.cpp` documentado: `8fc66207115f6d567061819b19b01c632b1d4de9`
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios adicionales ni demos.

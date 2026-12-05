# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF es una cuantización GGUF del modelo multimodal MiMo-V2.6-Distill-Qwen-9B de XiaomiMiMo, publicada por el usuario kingjones777. Se trata de un destilado de 9B parámetros (8.953.803.264 exactos) con capacidades de imagen-texto-a-texto, empaquetado específicamente para GPUs integradas AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S) mediante el formato propietario ROCmFP4 y tipos de tensor ggml 100-106.

La relevancia de este checkpoint es doble. Por un lado, demuestra la viabilidad de ejecutar un modelo multimodal de 9B en hardware consumer AMD con memoria unificada de 128 GiB, alcanzando 40-43 tok/s de decodificación. Por otro, documenta un resultado negativo reproducible: la matriz de importancia (imatrix) empeora la perplejidad en wikitext-2 respecto a las compilaciones sin calibrar, con incrementos de +0,111 y +0,115 en las variantes STRIX_LEAN y FAST respectivamente.

El autor publica estos ficheros explícitamente como material de evaluación, no como la opción recomendada para uso general. Para producción, remite al repositorio hermano con las compilaciones estándar. La licencia es MIT y el modelo base es un destilado orientado a uso agéntico y tool-use sobre la arquitectura Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (destilado de Qwen, vision + texto); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el quick start con `-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | Q4_0 con ROCmFP4 en dos variantes: STRIX_LEAN (ftype 106, ~5,25 GB) y FAST (ftype 103, ~4,77 GB); tensores de salida en q6_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); requiere build con soporte ROCmFP4 (ggml types 100-106) |

## Arquitectura y entrenamiento

El modelo base es un destilado de 9B parámetros de la familia MiMo de Xiaomi, construido sobre una arquitectura tipo Qwen con torre de visión, según indican los tags `vision`, `multimodal` e `image-text-to-text`. Se trata de un destilado orientado a cargas agénticas y de tool-use, aunque la model card no detalla la composición del dataset de destilación, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de este checkpoint concreto no está en el modelo sino en el pipeline de cuantización. El autor emplea los cuantizadores ROCmFP4 del fork ROCmFPX (commit 85d8f7e8), que ramifican según la presencia de imatrix: sin ella aplican `rocmfp4_quantize_row_q4_0_ref` (sin ponderar) y con ella `rocmfp4_quantize_row_q4_0_weighted`. La calibración v2 publicada combina `calibration_datav3.txt` con `wiki.train.raw` de wikitext-2 (11,2 MB, 200 chunks) y se ejecuta con `llama-imatrix` a contexto 4096. La evaluación usa `wiki.test.raw` disjunto del corpus de calibración, con 40 chunks. El resultado es que la ruta ponderada funciona pero no mejora la perplejidad en prosa.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla Jinja (`--jinja`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), mediante el proyector multimodal `mmproj` en F16 alojado en el repositorio hermano.
- Razonamiento y tool-use: el modelo base es un destilado orientado a cargas agénticas, aunque no se publican benchmarks que lo cuantifiquen.
- Soporte de function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas está vacío en la ficha de Hugging Face.
- Modo thinking: la model card menciona que el checkpoint no incluye cabeza MTP (multi-token prediction), aunque el texto está truncado; no se confirma soporte de etiquetas think.
- Ejecución en GPU integrada AMD con memoria unificada, sin necesidad de GPU discreta.

## Casos de uso

- Evaluación de cuantizaciones en hardware AMD Strix Halo: el checkpoint sirve para reproducir el experimento de imatrix y comparar perplejidad frente a las compilaciones planas en un Ryzen AI Max+ 395, con el `.imatrix` incluido para evitar recalibrar.
- Asistente multimodal local en un mini-PC: con 128 GiB de memoria unificada y 5,25 GB de pesos, permite desplegar un modelo imagen-texto en un equipo de sobremesa sin GPU dedicada, atendiendo consultas sobre capturas o documentos escaneados.
- Prototipado de agentes con tool-use: el modelo base es un destilado agéntico, y la ventana de 32K tokens permite mantener historiales de herramientas y resultados intermedios en una sola sesión.
- Generación de código en local: aunque no hay benchmark publicado, el autor sugiere que la calibración mixta con código podría beneficiar esta carga, por lo que es un candidato para probar en pipelines de revisión o autocompletado sobre hardware AMD.
- Investigación sobre cuantización ponderada: el par de ficheros con y sin imatrix, junto con las instrucciones de reproducción y los hashes SHA-256, permite estudiar el efecto de la matriz de importancia en un modelo multimodal concreto.
- Despliegue con `llama-server` en entornos ROCm: la integración con llama.cpp y la flag `-dev ROCm0` facilitan montar un endpoint compatible con la API de chat en un servidor doméstico con GPU integrada.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad en wikitext-2 y de velocidad de decodificación. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de visión.

| Metrica | STRIX_LEAN-imatrix | FAST-imatrix | STRIX_LEAN plano | FAST plano | BF16 referencia |
|---|---:|---:|---:|---:|---:|
| Perplejidad wikitext-2 | 8,3485 ±0,081 | 8,7748 ±0,086 | 8,2378 ±0,079 | 8,6603 ±0,084 | 8,4921 ±0,084 |
| Delta vs plano | +0,111 | +0,115 | — | — | — |
| Tamano (bytes) | 5.251.552.672 | 4.771.354.016 | 5.251.552.384 | 4.771.353.728 | 17.920.693.376 |
| Decodificacion (tok/s) | 40,75 | 43,45 | 40,97 | 43,46 | no disponible |

| Calibracion | Corpus | PPL STRIX_LEAN | PPL FAST |
|---|---|---:|---:|
| ninguna | — | 8,2378 | 8,6603 |
| v1 | calibration_datav3, 0,3 MB, 16 chunks | 8,3266 | 8,6764 |
| v2 (publicada) | calibration_datav3 + wiki.train.raw, 11,2 MB, 200 chunks | 8,3485 | 8,7748 |

La perplejidad se midió con 40 chunks a contexto 4096. El autor advierte que es suficiente para separar estas compilaciones pero no para afirmaciones finas sobre BF16.

## Requisitos de hardware

- VRAM/memoria: 5,25 GB para STRIX_LEAN-imatrix y 4,77 GB para FAST-imatrix, más el `mmproj` F16 y la caché KV para 32K de contexto.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con 128 GiB de memoria unificada. Requiere `HSA_OVERRIDE_GFX_VERSION=11.5.1`.
- GPU discretas: no se documenta soporte en A100, H100 ni RTX 4090; el formato ROCmFP4 depende de un fork de llama.cpp (ROCmFPX) con tipos ggml 100-106, que el llama.cpp estándar rechaza.
- Cabe en hardware consumer AMD con memoria unificada; no se confirma en GPUs consumer NVIDIA.
- Despliegue: `llama-server` del fork ROCmFPX compilado con `-DGGML_HIP=ON -DGGML_VULKAN=ON -DGPU_TARGETS=gfx1151`. No se mencionan vLLM, TGI ni Ollama.
- Rendimiento medido: 40,75 tok/s (STRIX_LEAN-imatrix) y 43,45 tok/s (FAST-imatrix) en decodificación; idéntico a las compilaciones planas dentro del ruido (control de deriva del 0,19 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad wikitext-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MiMo-V2.6-Distill-Qwen-9B ROCmFP4 imatrix (este) | 8,95B | 32K (uso documentado) | 8,35 / 8,77 | MIT | GGUF para ROCmFPX |
| MiMo-V2.6-Distill-Qwen-9B ROCmFP4 plano | 8,95B | 32K (uso documentado) | 8,24 / 8,66 | MIT | GGUF para ROCmFPX |
| MiMo-V2.6-Distill-Qwen-9B BF16 | 8,95B | no disponible | 8,49 | MIT | safetensors |
| Otros modelos multimodales de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye alternativas de otros desarrolladores con datos verificables.

## Limitaciones y advertencias

- La imatrix empeora la perplejidad en prosa respecto a las compilaciones planas (+0,111 y +0,115), y aumentar la calibración de v1 a v2 también la empeora; el autor lo documenta y recomienda las compilaciones planas para uso general.
- Solo se midió perplejidad en prosa; no hay benchmarks de código, tool-use ni visión, por lo que el efecto de la calibración mixta en cargas agénticas queda sin cuantificar.
- La medición de perplejidad usa 40 chunks a contexto 4096, insuficiente para conclusiones finas sobre la calidad del BF16.
- El checkpoint no incluye cabeza MTP según la model card (texto truncado en la información disponible).
- Requiere un fork no estándar de llama.cpp (ROCmFPX); el llama.cpp oficial rechaza los tipos de tensor 100-106, lo que limita la portabilidad.
- El `mmproj` de visión no está en este repositorio sino en el hermano, lo que añade un paso de descarga.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera del inglés.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha; al ser un destilado de 9B, la fiabilidad en razonamiento complejo es inferior a la de modelos mayores.
- Licencia MIT permite uso comercial, pero la dependencia del fork ROCmFPX y del hardware gfx1151 condiciona el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Repositorio hermano con compilaciones planas y mmproj: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX (commit 85d8f7e83499e434c24993e6e1f3800568b5adfd)
- Revisión del modelo base usada: 2367e865d009c13ac81713a2878291d33ab28177

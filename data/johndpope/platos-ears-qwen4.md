# johndpope/platos-ears-qwen4

## Resumen

Plato's Ears — Qwen4-35B-A3B Independent Port (`johndpope/platos-ears-qwen4`) es un puerto independiente de la adaptación cross-modal "Plato's Ears" (originalmente desarrollada sobre GLM-5.3-Flash con dimensión 4096) hacia un modelo receptor congelado de la familia Qwen4-35B-A3B en formato NVFP4, de 2048 dimensiones y 40 capas. El autor, johndpope, entrena únicamente un módulo de proyección de audio ("UnitNormPolyphonicEar") mediante Procrustes ortogonal y atención cruzada, sin actualizar ningún parámetro del modelo receptor (zero-backprop).

El repositorio no distribuye un modelo de lenguaje completo, sino los pesos del puente de audio (218 MB), sondas auxiliares, scripts de entrenamiento y evaluación, un arnés en C++ sobre `qwengine` y trazas JSON de benchmarks. El objetivo es inyectar embeddings de audio en las cuatro corrientes residuales del transformer receptor para tareas de comprensión musical (acordes, arco dinámico, contorno melódico, tempo, cambios de sección) y honestidad ante preguntas sin respuesta.

Su relevancia es metodológica: demuestra que es posible transferir capacidades de audio a un modelo congelado mediante alineamiento cross-modal sin reentrenamiento, con una tasa de acierto del 97,06% en el puente L00 frente al profesor GLM-5.3 (100%) sobre 204 casos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente cross-modal (Procrustes ortogonal + atención cruzada Dual-Stream Cochlea-v3) sobre receptor Qwen4-35B-A3B congelado; 40 capas, 4 corrientes residuales con hyper-connections restringidas a variedad y PLE n-gram hashing en capa 1 |
| Parametros totales | No disponible (el repositorio contiene 218 MB de pesos del puente y 639 KB de sondas auxiliares; el receptor Qwen4-35B-A3B no se distribuye aquí) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Receptor en NVFP4 (según la model card); no se detallan otras cuantizaciones del puente |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); arnés en C++ sobre `qwengine` |

## Arquitectura y entrenamiento

El sistema consta de un módulo `UnitNormPolyphonicEar` de dimensión 2048 que proyecta embeddings de audio al espacio del receptor Qwen4-35B-A3B. La alineación se realiza mediante Procrustes ortogonal en las capas L04, L08 y L12 (con `anc_cos=0.8091` en L04) y atención cruzada Dual-Stream Cochlea-v3. El puente se entrena contra los pesos congelados de `embed_tokens.weight` del receptor durante 6000 pasos (238,9 s en una RTX 5090), sin actualizar ningún parámetro del receptor (zero-backprop).

Los datos provienen de un conjunto SVD de 2600 anclas sin fuga, 1108 clips de entrenamiento (3160 ventanas) y 204 clips de test retenidos del `music_theory_gauntlet`. El arnés C++ `qwengine_ear.cpp` inyecta los embeddings de audio L00 en las cuatro corrientes residuales (`ws.X`) con opción de anulación de PLE en capa 1 (`zero_ple`). El script `export_donor.py` fusiona 240 pares LoRA donantes en `Qwen/Qwen2.5-Omni-7B` y trunca a L00..L12 con `max_abs_diff = 0.00e+00`.

## Capacidades

- Comprensión musical cross-modal: clasificación de acordes, arco dinámico, contorno melódico, tempo y cambios de sección sobre clips de audio.
- Honestidad ante preguntas sin respuesta (métrica `honesty` en el gauntlet).
- Inyección de embeddings de audio en las cuatro corrientes residuales del receptor con control de escala (`alpha`) y renormalización unitaria.
- Anulación selectiva de PLE (`zero_ple`) para ablación en inferencia.
- Modo de razonamiento con etiquetas think (hasta 768 tokens en la configuración `best_unit_think`).
- Verificación de paridad textual bit-exacta (`splices=[]`, `zero_ple=True` vs `False`): 3/3 prompts con `gen_ids` idénticos.
- No se documentan capacidades de tool calling, agentes ni multilingüismo.

## Casos de uso

- Análisis armónico automatizado: el puente L00 clasifica acordes con un 88,33% en el gauntlet retenido, adecuado para etiquetado de acordes en catálogos musicales.
- Detección de cambios de sección en pistas largas: 100% en `mt_section_shift` en el puente L00, útil para segmentación estructural en plataformas de streaming.
- Estimación de tempo: 100% en `mt_musical_tempo` tanto en el puente como en inferencia live, aplicable a sincronización de DJ y análisis de BPM.
- Seguimiento de contorno melódico: 96,88% en L00 y 93,75% en `unit_a20`, útil para transcripción melódica asistida.
- Evaluación de honestidad en asistentes musicales: la métrica `honesty` alcanza el 100% en L00 y en `best_unit_think`, relevante para sistemas que deben rechazar preguntas fuera de dominio.
- Investigación en transferencia cross-modal sin reentrenamiento: el repositorio incluye scripts de exportación, entrenamiento, ablación y barrido de precisión reutilizables para reproducir el método sobre otros receptores.
- Ablación de componentes en producción: el arnés C++ permite comparar `zero_ple`, `alpha` y renormalización unitaria con trazas JSON versionadas.

## Benchmarks y rendimiento

Puente L00 frente al profesor GLM-5.3 (204 casos retenidos):

| Sistema | Acorde (60) | Arco (32) | Contorno (32) | Tempo (32) | Sección (24) | Honestidad (24) | Global (204) | Controles song-harness |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| GLM-5.3 4096-d L00 | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 5/5 (+0,01899) |
| Qwen4 2048-d L00 | 88,33% | 100,0% | 96,88% | 100,0% | 100,0% | 100,0% | 97,06% | 5/5 (+0,10178) |

Inferencia live con `Qwen4-35B-A3B-NVFP4` vía `qwengine_ear` en RTX 5090 (`QWENGINE_PLE_VRAM=0`):

| Configuración | Renorm | zero_ple | alpha | think | Acorde | Arco | Contorno | Tempo | Sección | Honestidad | Global | A/B live |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| arm0 | No | Off | 1,0 | No | 43,33% | 84,38% | 87,50% | 100,0% | 54,17% | 100,0% | 73,53% | 3/5 |
| arm1_zero_ple | No | On | 1,0 | No | 43,33% | 87,50% | 93,75% | 100,0% | 50,00% | 91,67% | 73,53% | 2/5 |
| arm2_zero_ple_alpha15 | No | On | 1,5 | No | 61,67% | 90,62% | 93,75% | 100,0% | 54,17% | 91,67% | 79,90% | 2/5 |
| unit_a15 | Sí | On | 1,5 | No | 78,33% | 93,75% | 90,62% | 100,0% | 62,50% | 75,00% | 83,82% | 3/5 |
| unit_a20 | Sí | On | 2,0 | No | 78,33% | 93,75% | 90,62% | 100,0% | 58,33% | 91,67% | 85,29% | 2/5 |
| unit_a25 | Sí | On | 2,5 | No | 76,67% | 87,50% | 90,62% | 100,0% | 62,50% | 83,33% | 83,33% | 2/5 |
| best_unit_think | Sí | On | 2,0 | 768 tok | 80,00% | 100,0% | 87,50% | 100,0% | 50,00% | 100,0% | No disponible (truncado en la información) | No disponible |

## Requisitos de hardware

- El puente de audio ocupa 218 MB en disco y requiere un receptor Qwen4-35B-A3B en NVFP4, no incluido en el repositorio.
- VRAM estimada para el receptor: no disponible (depende de la cuantización NVFP4 y del backend `qwengine`).
- GPU de referencia documentada: RTX 5090 para entrenamiento del puente (238,9 s, 6000 pasos) y para inferencia live con `QWENGINE_PLE_VRAM=0`.
- No se documenta compatibilidad con GPUs consumer inferiores ni con A100/H100.
- Despliegue: arnés C++ propietario sobre `qwengine`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dimension | Rol | Global (204) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GLM-5.3-Flash L00 (profesor) | 4096 | Profesor original | 100,0% | No disponible | Upstream m-e-acc/platos-ears |
| Qwen4-35B-A3B L00 (este puerto) | 2048 | Puente independiente | 97,06% | Apache 2.0 | Este repositorio |
| Qwen4-35B-A3B live `unit_a20` | 2048 | Inferencia completa | 85,29% | Apache 2.0 | Este repositorio |

## Limitaciones y advertencias

- El repositorio no incluye el modelo receptor Qwen4-35B-A3B-NVFP4; el usuario debe obtenerlo por su cuenta y ajustar las rutas por defecto de los scripts (`/run/media/johndpope/1TB/...` y `/home/johndpope/models/...`).
- Los scripts contienen rutas absolutas del entorno local del autor; es necesario modificarlas antes de ejecutar.
- La inferencia live rinde por debajo del puente L00 (85,29% frente a 97,06% en el mejor caso sin think), lo que indica pérdida de señal al atravesar el receptor.
- `unit_a25` sobreajusta y produce corrupción de tokens (por ejemplo, "grock").
- La métrica de honestidad cae al 75% en `unit_a15`, por debajo del 100% del puente L00.
- El repositorio tiene 0 descargas y 0 likes; no hay validación externa ni pipeline definido.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación fuera del dominio musical.
- La licencia Apache 2.0 permite uso comercial, pero el receptor Qwen4-35B-A3B tiene su propia licencia no especificada aquí.
- El aviso de independencia indica que el puerto no está afiliado a M (e/acc), Rowan, Esoteric Ventures, Stanford Hazy Research ni al equipo Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johndpope/platos-ears-qwen4
- Write-up interactivo: https://scrya.com/platos_ears_qwen4
- Trabajo upstream: https://huggingface.co/m-e-acc/platos-ears
- Paper referenciado en tags: https://arxiv.org/abs/2405.07987

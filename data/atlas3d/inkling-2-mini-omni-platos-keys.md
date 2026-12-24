# Atlas3D/Inkling-2-Mini-Omni-Platos-Keys

## Resumen
Inkling-2-Mini-Omni-Platos-Keys es un paquete de solo pesos publicado por Atlas3D que contiene 16 matrices lineales de proyeccion en `.safetensors` (2,74 GiB / 2,95 GB en total, 21 archivos) disenadas para conectar el modelo base `thinkingmachines/Inkling-2-Mini` con decodificadores externos de imagen, video y audio (MiniMax-H3, FLUX.2-dev, Krea-2-Turbo, YuE2-3B, Z-Image-Turbo, Qwen-Image, MOSS-Image-Base y P-Image-OSS, entre otros). No es un modelo autonomo: actua como puente de proyeccion entre el tronco congelado de Inkling-2-Mini y el espacio de condicionamiento de cada decodificador, eliminando hasta 27-45 GB de codificadores de texto difusion en el pipeline original.

La relevancia tecnica reside en su metodo de entrenamiento: proyecciones lineales ajustadas en FP64 en forma cerrada y serializadas en FP16, con cero pasos de gradiente y cero actualizaciones de pesos (`zero-gradient`). El paquete requiere emparejarse con un checkpoint local de Inkling-2-Mini (9,6-14,1 GB) y con el decodificador destino, ademas de los loaders de `Atlas3DSS/atlas-ingine`. La publicacion data de noviembre de 2026, con auditoria epistemica aplicada en diciembre de 2026; la licencia Apache-2.0 cubre unicamente estas proyecciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales (grafting) sobre tronco congelado; no es un transformer autonomo |
| Parametros totales | No disponible (16 matrices de 22,5 MiB a 542 MiB; repo de 2,95 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos serializados en FP16 (ajustados en FP64); no se reportan otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (solo cubre los pesos de proyeccion) |
| Formato de pesos | safetensors (16 matrices + `MANIFEST.sha256.json` + 2 hojas de contacto QA) |

## Arquitectura y entrenamiento
El paquete implementa un esquema de "grafting" multimodal cero-gradiente: se toman los estados ocultos de Inkling-2-Mini (congelado) y se proyectan linealmente al espacio de condicionamiento de cada decodificador destino mediante matrices ajustadas en FP64 por minimos cuadrados en forma cerrada y serializadas en FP16. No hay ajuste fino, RLHF ni DPO. Las matrices cubren 13 claves activas/experimentales y 3 archivos en cuarentena (`b0_shuffled_*` de control negativo y `sdxl_known_failure_boundary.safetensors`), aislados en `research_controls_do_not_use/`.

La paridad numerica entre GPU (V100 a Blackwell) solo se certifica para dos claves: `z_image_turbo` (cos = 0,99999998) y `flux2_klein_4b` (cos = 0,99999993). La metodologia completa esta en `PAPER.md` del repositorio `Atlas3DSS/atlas-ingine`, y el paquete incluye `MANIFEST.sha256.json` (auditado en el commit `bd237aa5439f54fb27b772fd9f561fa1104ff80e`) con 18 archivos y 2.947.215.196 bytes.

## Capacidades
- Proyeccion de estados ocultos de Inkling-2-Mini hacia espacios de condicionamiento de decodificadores de imagen difusion (MiniMax-H3, FLUX.2-dev, Krea-2-Turbo, Z-Image-Turbo, Qwen-Image, MOSS-Image-Base, P-Image-OSS).
- Proyeccion hacia decodificadores de video y audio (FLUX.2 VA, MiniMax-H3 multimodal).
- Proyeccion hacia decodificadores de musica simbolica (YuE2-3B).
- Proyeccion hacia sintesis de voz y estilo (`qwen3_tts_speech`), aunque con degradacion reportada.
- Acompaña a un checkpoint de Inkling-2-Mini y a cargadores de `atlas-ingine` (`modules/zero_gradient_omni_modal_grafting/`).
- No incluye capacidades de generacion de texto, tool calling ni agentes por si mismo.

## Casos de uso
- Reduccion de huella en pipelines de difusion: sustituir el codificador de texto (`Qwen3-VL-32B`, 27,14 GB, o `Mistral-Small-3.1-24B`, 44,7 GiB) por la clave de proyeccion correspondiente y un Inkling-2-Mini local (9,6-14,1 GB), ahorrando 27-45 GB en disco y VRAM.
- Generacion de imagen en entornos con VRAM limitada: usar la clave combinada con una cuantizacion de Inkling-2-Mini en GGUF o FP8 para pipelines MiniMax-H3, FLUX.2-dev o Krea-2-Turbo sin necesitar el codificador original.
- Investigacion en espacio de condicionamiento: comparar claves entre decodificadores (por ejemplo, `minimax_h3` frente a `flux2_dev`) para analizar como se traduce la representacion de Inkling-2-Mini al espacio del decoder destino.
- Integracion en ComfyUI/atlas-ingine: cargar las claves especificas por `--include` junto con el Brain y el decoder para montar un pipeline multimodal (texto -> imagen, video o audio) reproducible con integridad verificada via `MANIFEST.sha256.json`.
- Produccion de musica simbolica: usar la clave `yue2_music` con Inkling-2-Mini y YuE2-3B para procesos de generacion simbolica en investigacion (con la restriccion de licencia CC-BY-NC-4.0 del decoder).
- Auditoria de integridad de artefactos: emplear `MANIFEST.sha256.json` y las hojas de contacto QA de Krea-2 para validar descargas y detectar corrupcion en entornos de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas parciales de evaluacion interna:

| Clave | Metrica reportada | Valor |
|---|---|---|
| `minimax_h3` | Confirm-160 margin retention (640 imagenes) | 97,50 % |
| `flux1` | Confirm-160 word-bar `R^2` | 0,5296 (por debajo del umbral 0,55) |
| `flux2_klein_4b` | Dev-24 (Base vs Turbo) | 83,49 % vs 97,73 % |
| `sdxl_known_failure_boundary` (`CLIP-L`) | Dev-24 | 57,69 % / 42,66 %; `R^2` = 0,5403 (fallo) |
| `qwen3_tts_speech` | Inyeccion lexica continua | 0/32 (fallo) |
| `qwen3_tts_speech` | Confirmacion de estilo one-shot | 4/6 (fallo) |

Las claves `flux2_dev`, `krea_2`, `z_image_turbo`, `flux2_klein_4b` y `qwen_image_2.1` solo reportan Dev-24; `minimax_h3_small_single_tap` no tiene puntuacion reportada; no hay tablas cuantitativas de video/audio FL2VA.

## Requisitos de hardware
- Almacenamiento: 2,95 GB para el repo completo; cada clave individual pesa entre 22,5 MiB y 542 MiB. Conviene descargar por clave con `--include` para evitar los 3 archivos de cuarentena.
- VRAM de inferencia: no disponible de forma aislada; el checkpoint de Inkling-2-Mini viaja aparte con 9,6-14,1 GB en sus variantes `atlas-ingine`, ademas del decodificador destino.
- GPU recomendadas: el rango probado abarca V100 y Blackwell para paridad numerica en `z_image_turbo` y `flux2_klein_4b`; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU consumer: no confirmada de forma especifica; la clave en si es ligera (hasta 542 MiB), pero el conjunto con Brain y decoder supera ampliamente VRAM consumer en configuraciones de gama alta.
- Despliegue: cargadores de `Atlas3DSS/atlas-ingine` (`modules/zero_gradient_omni_modal_grafting/`) sobre Linux/CUDA o PyTorch + `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Omni-Platos-Keys | Paquete de proyecciones lineales | 2,95 GB (repo) | no disponible | Apache-2.0 | Hugging Face (Atlas3D) |
| Inkling-2-Mini (base) | Modelo multimodal de texto/razonamiento | 9,6-14,1 GB segun cuantizacion | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Codificadores de texto difusion (Qwen3-VL-32B, Mistral-Small-3.1-24B) | Codificadores de texto para pipelines de difusion | 27,14 GB / 44,7 GiB | no disponible | segun upstream | Hugging Face / Comfy-Org |
| Decodificadores destino (MiniMax-H3, FLUX.2-dev, Krea-2-Turbo, etc.) | Generadores de imagen/video/audio | variables | no disponible | cada uno con la suya (p. ej. YuE2-3B: CC-BY-NC-4.0) | Hugging Face |

Comparativa de rendimiento (metricas internas): `sdxl_known_failure_boundary` falla (`R^2` = 0,5403 y Dev-24 en 57,69 %/42,66 %); `flux1` no alcanza el umbral de 0,55 (`R^2` = 0,5296); `qwen3_tts_speech` falla inyeccion lexica continua (0/32). Los decodificadores originales no reportan metricas comparables en esta informacion.

## Limitaciones y advertencias
- No es un modelo autonomo: no incluye pesos del Brain, decodificadores, codigo de carga, scripts de evaluacion ni conjuntos de prompts.
- Cero garantia de transferibilidad uniforme: se documentan fallos explicitos en `sdxl_known_failure_boundary` (CLIP-L), `qwen3_tts_speech` (0/32 en inyeccion lexica y 4/6 en estilo) y `flux1` (`R^2` por debajo del umbral).
- `certifies_zero_unknowns: false` explicito en la model card: la paridad entre las 5 cuantizaciones del Brain, prompts OOD, no ingleses, OCR, preferencia humana y comportamiento de seguridad no estan medidos.
- Profundidad de evaluacion desigual: solo `minimax_h3` reporta retencion de margen end-to-end (97,50 %, 640 imagenes); varias claves solo tienen Dev-24 o ninguna puntuacion.
- Riesgo de descarga erronea: el repo completo incluye 3 archivos en cuarentena (`b0_shuffled_*` y `sdxl_known_failure_boundary.safetensors`); hay que usar `--include` por clave para no arrastrarlos.
- Licencia: Apache-2.0 cubre solo los pesos de proyeccion; los decodificadores upstream mantienen sus propias licencias, y algunos (p. ej. `m-a-p/YuE2-3B`, CC-BY-NC-4.0) restringen el uso comercial.
- Sin datos publicados de sesgos, contexto maximo, idiomas soportados ni latencia; cualquier uso en produccion requiere validacion adicional propia.

## Enlaces
- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo: https://github.com/Atlas3DSS/atlas-ingine
- Guia de inicio: https://github.com/Atlas3DSS/atlas-ingine/blob/main/START_HERE.md
- Paper / metodologia: https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Decodificadores mencionados: `Comfy-Org/MiniMax-H3`, `black-forest-labs/FLUX.2-dev`, `krea/Krea-2-Turbo`, `m-a-p/YuE2-3B`, `Tongyi-MAI/Z-Image-Turbo`, `Qwen/Qwen-Image`, `OpenMOSS-Team/MOSS-Image-Base`, `PrunaAI/P-Image-OSS` (en Hugging Face)

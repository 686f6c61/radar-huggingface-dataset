# Atlas3D/Inkling-2-Mini-Omni-Platos-Keys

## Resumen

Inkling-2-Mini-Omni-Platos-Keys es un repositorio de pesos publicado por Atlas3D bajo licencia Apache-2.0 que contiene 16 ficheros `.safetensors` de proyecciones lineales obtenidas a partir del modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo completo: es un conjunto de "claves" (keys) que permiten injertar las representaciones del modelo multimodal de Thinking Machines en decodificadores de otros modelos, siguiendo la metodología denominada "zero-gradient" y "platos-key" del proyecto Atlas Ingine.

El repositorio ocupa 2,9 GB y se distribuye como pesos únicamente, sin código de carga, scripts de evaluación ni generador local. Su interés radica en que propone una vía de transferencia de capacidades multimodales mediante proyecciones lineales en forma cerrada, sin entrenamiento por gradiente, hacia decodificadores como MiniMax-H3, Flux, Krea-2, Z-Image, Qwen-Image o YuE2, entre otros.

La propia model card es explícitamente escéptica respecto a sus resultados: documenta condiciones de falsación binarias, reconoce métricas mixtas, coberturas incompletas y varios casos de fallo ya medidos (SDXL/CLIP-L, Qwen3-TTS y Flux1). Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales (16 ficheros `.safetensors`) derivadas de un modelo base multimodal; no es un modelo completo |
| Parametros totales | No disponible (el repositorio contiene únicamente matrices de proyección; el tamaño total del repo es de 2,9 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; la model card menciona cinco repositorios Brain asociados (EXL3, FP8, 12g, 10g, GGUF) sin especificar cuál generó cada métrica |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (solo para las claves de proyección de este repositorio; cada decodificador destino requiere su propia licencia) |
| Formato de pesos | safetensors (16 ficheros) más 2 PNG de hojas de contacto Krea-2, `MANIFEST.sha256.json`, `.gitattributes` y `README.md` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino un conjunto de proyecciones lineales en forma cerrada ("closed-form linear projection") que mapean representaciones del modelo base `thinkingmachines/Inkling-2-Mini` hacia los espacios latentes de distintos decodificadores. La metodología se etiqueta como "zero-gradient" y "platos-key" dentro del proyecto Atlas Ingine, y no implica ajuste fino por descenso de gradiente.

Los destinos cubiertos incluyen `minimax_h3`, `flux2_dev`, `flux2_klein_9b`, `flux2_klein_4b`, `krea_2`, `qwen_image_2.1`, `z_image_turbo`, `moss_image`, `p_image_oss`, `flux1`, `sdxl` (CLIP-L) y `qwen3_tts_speech`, además de `yue2_music`. La model card indica que la proyección lineal no generaliza de forma uniforme entre decodificadores ni modalidades, y documenta explícitamente fronteras de fallo conocidas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que no existe entrenamiento por gradiente en este repositorio.

## Capacidades

- Transferencia de representaciones multimodales desde `Inkling-2-Mini` hacia decodificadores de imagen, vídeo y audio mediante proyecciones lineales.
- Inyección de condiciones de texto en decodificadores de imagen: la model card reporta métricas de retención de margen SigLIP2 y de "word-bar" (`cos`, `R^2`) para varios destinos.
- Soporte declarado para decodificadores de imagen: MiniMax-H3, Flux2 (Dev, Klein 9B, Klein 4B), Krea-2, Qwen-Image 2.1, Z-Image Turbo, Moss Image, P-Image OSS y Flux1.
- Soporte declarado para decodificadores de audio y música: Qwen3-TTS (voz) y YuE2-3B (música en notación ABC simbólica).
- Capacidad de vídeo/audio declarada para `FL2VA/Ref2VA`, aunque sin tabla de benchmarks temporales ni de sincronía audio-vídeo en la información disponible.
- No se declaran capacidades de tool calling, function calling, agentes ni razonamiento multi-paso propias, al no ser un modelo de chat.

## Casos de uso

- Investigación en transferencia de capacidades multimodales: usar las claves como punto de partida para reproducir los protocolos de `PAPER.md` del proyecto Atlas Ingine y verificar o falsar las métricas reportadas.
- Sustitución de codificadores de texto pesados en pipelines de difusión: la model card reporta que `minimax_h3/inkling_to_minimax_h3_best_concat4.safetensors` reemplaza a `Qwen3-VL-32B` (27,14 GB) con una retención del 97,50 % en Confirm-160, lo que interesa en despliegues con restricciones de memoria.
- Estudio de robustez entre cuantizaciones: los cinco repositorios Brain asociados (EXL3, FP8, 12g, 10g, GGUF) permiten analizar la paridad numérica entre cuantizaciones, aunque la model card no certifica dicha paridad.
- Evaluación de fronteras de fallo: los ficheros `sdxl_known_failure_boundary.safetensors` y `qwen3_tts_speech` sirven como casos negativos documentados para estudiar cuándo la proyección lineal deja de generalizar.
- Integración en decodificadores de música simbólica: `yue2_music` se evaluó en 2 canciones en vivo (32 pasos cada una) en notación ABC, útil para experimentos de generación musical simbólica condicionada.
- Auditoría de integridad de artefactos: `MANIFEST.sha256.json` permite verificar los 18 ficheros (16 `.safetensors` y 2 PNG, 2.947.215.196 bytes) en el commit `bd237aa5439f54fb27b772fd9f561fa1104ff80e`.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Ambito |
|---|---|---|
| Retención de margen SigLIP2 (MiniMax-H3, `best_concat4`) | 97,50 % | Sealed Confirm-160 (640 imágenes), 16/16 victorias DINOv3 ortogonales, p = 3,05e-5 |
| Dev-24 Krea-2 Base | 100,90 % | 24 prompts (varianza de muestra pequeña) |
| Dev-24 Z-Image Base | 101,19 % | 24 prompts (varianza de muestra pequeña) |
| Dev-24 Flux2 Klein 4B | 97,73 % (Turbo) / 83,49 % (Base) | 24 prompts |
| Confirm-160 word-bar `R^2` Flux1 | 0,5296 (por debajo del umbral 0,55) | Confirm-160 |
| Confirm-160 `R^2` SDXL (CLIP-L) | 0,5403 | Confirm-160 |
| Dev-24 SDXL (CLIP-L) | 57,69 % (Base) / 42,66 % (Turbo) | 24 prompts |
| Qwen3-TTS estilo one-shot | 4/6 (p = 0,1102); inyección léxica continua 0/32 | Reserva de confirmación |
| YuE2-3B | 2 canciones (32 pasos), notación ABC | Sin evaluación perceptiva |

La model card advierte de que las métricas son mixtas: solo `minimax_h3/inkling_to_minimax_h3_best_concat4.safetensors` reporta retención de imagen renderizada en Confirm-160; `p_image_oss`, `flux2_klein_9b`, `moss_image` y `flux1` reportan métricas de embedding/word-bar, y `flux2_dev`, `krea_2`, `z_image_turbo`, `flux2_klein_4b` y `qwen_image_2.1` solo Dev-24. `minimax_h3/inkling_to_minimax_h3_small_single_tap.safetensors` no tiene puntuación reportada. Las métricas superiores al 100 % en Dev-24 se atribuyen a varianza de muestra pequeña y no establecen superioridad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 2,9 GB en disco, pero el consumo en inferencia depende del decodificador destino y del modelo base.
- GPU recomendadas: no disponibles. La model card solo menciona paridad numérica entre V100 y Blackwell para `z_image_turbo` y `flux2_klein_4b`.
- Cabe en GPU de consumo: no confirmado. La model card cita afirmaciones externas de "1M ctx en GPU de 6–24 GB" asociadas a los repositorios Brain, pero indica explícitamente que no las certifica.
- Opciones de despliegue: no hay loader en este repositorio; se requiere un cargador externo compatible con cada decodificador. Se mencionan repositorios Brain en formatos EXL3, FP8, 12g, 10g y GGUF, sin detallar el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Omni-Platos-Keys | No disponible (16 proyecciones lineales, repo de 2,9 GB) | No disponible | Métricas mixtas; 97,50 % en Confirm-160 solo para MiniMax-H3 | Apache-2.0 (solo claves) | Hugging Face, pesos únicamente |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Repositorios Brain de Inkling-2-Mini (EXL3, FP8, 12g, 10g, GGUF) | No disponible | No disponible | No disponible | No disponible | Hugging Face (mencionados en la model card) |
| `Qwen3-VL-32B` (codificador sustituido en MiniMax-H3) | 32B (27,14 GB) | No disponible | Referencia nativa | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento entre alternativas más allá de la sustitución declarada de `Qwen3-VL-32B` por la clave `minimax_h3_best_concat4`.

## Limitaciones y advertencias

- El repositorio no contiene código de carga, scripts de evaluación, conjuntos de prompts ni salidas crudas: las métricas provienen de ejecuciones externas referenciadas en `PAPER.md` y no pueden re-ejecutarse solo con este repositorio.
- `certifies_zero_unknowns: false`: el propio autor declara que no certifica la ausencia de incógnitas.
- Cobertura incompleta de Confirm-160 y métricas mixtas entre destinos; varias puntuaciones son solo Dev-24 con 24 prompts, por lo que la varianza es alta.
- Fronteras de fallo conocidas y ya falsadas: SDXL (CLIP-L) con Dev-24 de 57,69 %/42,66 % y `R^2 = 0,5403`; Qwen3-TTS con 4/6 en estilo one-shot (p = 0,1102) y 0/32 en inyección léxica continua; Flux1 por debajo del umbral 0,55 (`R^2 = 0,5296`); Flux2 Klein 4B cae de 97,73 % (Turbo) a 83,49 % (Base).
- No hay benchmarks cuantitativos de vídeo temporal ni de sincronía audio-vídeo para `FL2VA/Ref2VA`; YuE2-3B solo se evaluó en 2 canciones en notación ABC, sin evaluación perceptiva.
- No se identifica qué cuantización Brain produjo cada puntuación ni se certifica paridad entre cuantizaciones.
- La paridad numérica entre GPUs solo se reporta para `z_image_turbo` y `flux2_klein_4b` (V100 frente a Blackwell).
- No se han medido prompts fuera de distribución, texto no inglés, tipografía densa u OCR, comportamiento de seguridad/alineación ni preferencias humanas.
- Riesgo de deriva futura en cargadores y decodificadores de repositorios externos.
- La licencia Apache-2.0 cubre solo las claves de proyección; cada decodificador destino exige adquisición separada bajo su propia licencia (por ejemplo, `m-a-p/YuE2-3B` es CC-BY-NC-4.0, lo que restringe el uso comercial).
- No es un modelo de chat: no se declaran capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto Atlas Ingine (referenciado en la model card): https://github.com/Atlas3DSS/atlas-ingine
- Decodificador YuE2-3B (mencionado): https://huggingface.co/m-a-p/YuE2-3B

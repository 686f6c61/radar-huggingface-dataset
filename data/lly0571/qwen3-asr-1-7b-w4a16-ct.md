# lly0571/Qwen3-ASR-1.7B-W4A16-ct

## Resumen

Qwen3-ASR-1.7B-W4A16-ct es una cuantizacion de 4 bits del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, publicado por el usuario lly0571. Se trata de una version comprimida mediante AWQ asimetrico (W4A16) en formato `compressed-tensors`, que reduce el peso del modelo de 4,70 GB en BF16 a 1,99 GB, manteniendo el codificador de audio, el proyector multimodal y los embeddings en BF16 para preservar la precision del reconocimiento.

El modelo base, desarrollado por el equipo Qwen de Alibaba, forma parte de la familia Qwen3-ASR junto con la variante de 0,6B. Soporta identificacion de idioma y transcripcion en 30 idiomas y 22 dialectos chinos, y se apoya en la capacidad de comprension de audio del modelo fundacional Qwen3-Omni. Esta cuantizacion concreta esta pensada para desplegarse en iGPUs (como la Radeon 780M) y GPUs sin soporte FP8, donde el ahorro de memoria y el aumento de velocidad resultan determinantes.

La relevancia de esta ficha radica en que demuestra que un modelo ASR de 2.038 millones de parametros puede ejecutarse en hardware de consumo con una degradacion minima de WER (1,71% frente a 1,62% del BF16 en LibriSpeech test-clean) y una mejora de hasta 1,90 veces en velocidad a concurrencia 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de audio + proyector + decoder de lenguaje), base Qwen3-Omni |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens en configuracion de servicio vLLM |
| Tipos de cuantizacion | AWQ W4A16 asimetrico (INT4, group_size=128) en decoder; BF16 en encoder, proyector y embeddings |
| Idiomas soportados | 30 idiomas (en, zh, ja, es, fr, de, etc.) y 22 dialectos chinos; la model card de la cuantizacion lista en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B emplea una arquitectura multimodal compuesta por un codificador de audio, un proyector multimodal que alinea las representaciones acusticas con el espacio del lenguaje y un decoder de lenguaje basado en transformer. La familia se entrena con datos de habla a gran escala y hereda la capacidad de comprension de audio de Qwen3-Omni. Soporta inferencia unificada en modo streaming y offline, asi como transcripcion de audio largo.

Esta cuantizacion concreta aplica AWQ asimetrico de 4 bits a las 196 capas lineales del decoder de lenguaje, con `group_size=128`, calibrado sobre 384 clips en ingles, japones y chino del dataset `google/fleurs`. El codificador de audio, el proyector multimodal y los embeddings atados y la LM head se mantienen en BF16 para no degradar la precision del ASR. El proceso de calibracion se realizo especificamente para preservar la calidad de transcripcion, lo que explica la baja perdida de WER observada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 30 idiomas y 22 dialectos chinos.
- Identificacion automatica de idioma (language identification) integrada.
- Transcripcion de audio largo y modo streaming unificado con un solo modelo.
- Prediccion de timestamps mediante el modelo complementario Qwen3-ForcedAligner-0.6B (hasta 5 minutos de audio en 11 idiomas).
- Robustez ante entornos acusticos complejos y patrones de texto dificiles.
- Inferencia por lotes y servicio asincrono mediante el toolkit oficial basado en vLLM.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar audio largo en modo offline con contexto de hasta 8192 tokens, adecuado para reuniones de decenas de minutos en ingles, chino o japones.
- Subtitulado automatico con marcas de tiempo: combinado con Qwen3-ForcedAligner-0.6B, permite generar subtitulos sincronizados en 11 idiomas para plataformas de video.
- Atencion al cliente por voz: su soporte de streaming y su baja latencia (p50 de 1,05 s a concurrencia 1 en Radeon 780M) lo hacen apto para transcripcion en tiempo real de llamadas.
- Despliegue en hardware de consumo: al ocupar 1,99 GB, puede ejecutarse en iGPUs como la Radeon 780M con 27,5 GiB de memoria unificada, habilitando asistentes de voz locales sin GPU dedicada.
- Investigacion en ASR multilingue: sirve como referencia cuantizada para experimentos de evaluacion en idiomas como ingles, chino y japones sobre FLEURS.
- Procesamiento por lotes de archivos de audio: con vLLM y concurrencia 16 alcanza 4,07 req/s y RTFx de 48,8 en la iGPU probada, util para transcribir grandes volumenes de grabaciones.
- Sistemas de accesibilidad: transcripcion local de voz a texto en aplicaciones de asistencia para personas con discapacidad auditiva, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de WER en LibriSpeech `test-clean` con el scorer de `hf-audio/open-asr-leaderboard`:

| Variante | Tamano | WER |
|---|---:|---:|
| BF16 (base) | 4,70 GB | 1,62% |
| AWQ W4A16 (esta) | 1,99 GB | 1,71% |
| FP8 W8A8 | 2,48 GB | 1,64% |

Rendimiento en Radeon 780M (ROCm, Ryzen 7 8845HS, 27,5 GiB DDR5, 3 clips de 12 s en ingles, 16 peticiones por punto):

| Concurrencia | BF16 req/s | W4A16 req/s | Aceleracion | BF16 RTFx | W4A16 RTFx | BF16 p50 | W4A16 p50 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,49 | 0,93 | 1,90x | 5,9 | 11,2 | 2,03 s | 1,05 s |
| 2 | 0,85 | 1,37 | 1,61x | 10,2 | 16,4 | 2,29 s | 1,43 s |
| 4 | 1,46 | 2,31 | 1,58x | 17,6 | 27,7 | 2,41 s | 1,56 s |
| 8 | 1,94 | 2,41 | 1,24x | 23,3 | 28,9 | 3,43 s | 2,90 s |
| 16 | 3,54 | 4,07 | 1,15x | 42,5 | 48,8 | 3,71 s | 3,33 s |

Memoria con `util=0.5`: carga del modelo 1,91 GiB frente a 4,06 GiB en BF16; con overhead de runtime 2,51 GiB frente a 4,95 GiB; cache KV 10,26 GiB frente a 7,82 GiB.

## Requisitos de hardware

- VRAM estimada: 1,99 GB para los pesos; aproximadamente 2,51 GiB incluyendo overhead de runtime.
- GPU recomendadas: iGPUs AMD (Radeon 780M, gfx1103), NVIDIA RTX 3080, A100; en general GPUs sin soporte FP8.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas; probado en iGPU con memoria unificada.
- Opciones de despliegue: vLLM (con soporte ROCm y CUDA); el modelo usa `compressed-tensors`, por lo que requiere backend compatible con ese formato.
- Latencia y throughput: en Radeon 780M, p50 de 1,05 s y 0,93 req/s a concurrencia 1; hasta 4,07 req/s y RTFx de 48,8 a concurrencia 16.
- Variables de entorno para ROCm en APU: `HSA_OVERRIDE_GFX_VERSION=11.0.1`, `HSA_ENABLE_SDMA=0`, `HIP_FORCE_DEV_KERNARG=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-W4A16-ct (esta) | 2,04B | 8192 | 1,71% | apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B (BF16) | 2,04B | 8192 | 1,62% | apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B-FP8-W8A8 | 2,04B | 8192 | 1,64% | apache-2.0 | Hugging Face |
| Qwen3-ASR-0.6B | 0,6B | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion de WER de 0,09 puntos porcentuales respecto al BF16 (1,71% frente a 1,62%).
- El calibrado AWQ se realizo solo con clips en ingles, japones y chino, por lo que el rendimiento en los otros 27 idiomas puede degradarse mas.
- La model card de la cuantizacion solo declara soporte para en, zh y ja, aunque el modelo base cubre 30 idiomas.
- El modelo esta pensado para GPUs sin FP8; en GPUs con soporte FP8 (SM89+) la variante FP8 W8A8 ofrece mejor relacion rendimiento/memoria.
- Riesgo de alucinacion en audio con ruido extremo o habla solapada; no se documentan evaluaciones en esos escenarios.
- Requiere backend compatible con `compressed-tensors`; no se garantiza funcionamiento en llama.cpp u Ollama.
- En ROCm sobre APU es necesario aplicar variables de entorno especificas para evitar cuelgues en la segunda peticion de decodificacion.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3-ASR-1.7B.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/lly0571/Qwen3-ASR-1.7B-W4A16-ct
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante FP8 W8A8: https://huggingface.co/lly0571/Qwen3-ASR-1.7B-FP8-W8A8
- Dataset de calibracion: https://huggingface.co/datasets/google/fleurs
- Scorer del leaderboard ASR: https://github.com/huggingface/open-asr-leaderboard
- Repositorio de Qwen3-ASR (imagenes de arquitectura): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/qwen3_asr_introduction.png

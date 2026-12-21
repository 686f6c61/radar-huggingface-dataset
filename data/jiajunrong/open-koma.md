# JiajunRong/open-koma

## Resumen

open-koma es un harness de direccion de video local publicado por JiajunRong bajo licencia Apache-2.0. No es un modelo de pesos en si mismo: el repositorio de Hugging Face no contiene ningun peso (0 bytes) y distribuye unicamente codigo fuente, configuraciones, esquemas y pruebas de verificacion offline. Su proposito es convertir una frase en planos de anime estructurados sobre GPU de 8 GB de VRAM, sin depender de APIs cerradas de pago.

El harness orquesta modelos upstream de terceros (MiniMax-H3 DiT, Qwen3-VL, VAEs, Turbo LoRAs, TAEH3, Real-CUGAN, SeedVR2 y TTS como Qwen3-TTS o CosyVoice3) que el usuario debe descargar por separado bajo la licencia de cada repositorio original. Es relevante porque propone un flujo completo de generacion de video anime con control de encuadre, casting de voz, upscaling y verificacion automatizada en hardware de consumo, algo poco habitual en pipelines de text-to-video.

La etiqueta del pipeline es text-to-video y declara soporte para ingles, chino, aleman y japones. El proyecto se encuentra en version v0.1.0 y no registra descargas ni likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Harness de orquestacion sobre un DiT upstream (MiniMax-H3) con modulos auxiliares (VAEs, LoRAs, TTS, upscalers) |
| Parametros totales | No disponible para el harness (0 bytes de pesos); los componentes upstream incluyen SeedVR2-3B, Qwen3-TTS-1.7B y el DiT MiniMax-H3 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (SeedVR2-3B INT8 ConvRot) y GGUF (variantes de MiniMax-H3 en unsloth); no se detallan otras |
| Idiomas soportados | Ingles, chino, aleman y japones |
| Licencia | Apache-2.0 para el codigo del harness; los pesos upstream tienen licencias propias, incluida MiniMax-H3 Community License (no Apache-2.0) |
| Formato de pesos | No aplica al repositorio (0 bytes); los pesos upstream se descargan en sus formatos originales, incluidos GGUF y safetensors |

## Arquitectura y entrenamiento

open-koma no entrena ningun modelo propio. Es un harness de direccion que encadena componentes: un modelo de difusion transformer (DiT) MiniMax-H3 para la generacion de video, Qwen3-VL para comprension multimodal, VAEs como TAEH3 para previsualizacion latente, LoRAs Turbo de lightx2v para reducir pasos de muestreo, upscalers Real-CUGAN 2x y SeedVR2-3B INT8 ConvRot, y modelos TTS (Qwen3-TTS-12Hz-1.7B-VoiceDesign o CosyVoice3) para el casting de voz. El manifiesto de modelos se define en `config/h3_model_manifest.json`.

El flujo incluye un "director harness" que estructura la peticion en planos, un sistema de casting de voz "Voice-First" y pruebas de verificacion offline. El autor reporta 60/60 pruebas CPU en el harness standalone y 349/349 en la suite upstream. No se proporcionan datos sobre el dataset de entrenamiento de los modelos upstream ni sobre procesos de RLHF o DPO, porque pertenecen a los proyectos originales y no se detallan en esta ficha.

## Capacidades

- Generacion de video text-to-video orientada a anime, con salida de planos estructurados a partir de una frase.
- Control de direccion por planos (director harness) y casting de voz integrado.
- Previsualizacion latente rapida mediante TAEH3 (21,66 MiB).
- Upscaling hasta 4K con Real-CUGAN 2x en streaming por tiles y opcion SeedVR2-3B INT8 para GPUs de 16-24 GB o superiores.
- Cadencia de animacion ajustable, incluido el patron on-2s (reduccion de 16,26 a 12,0 eff_dps y de 84 a 62 dibujos unicos).
- Soporte multilingue en ingles, chino, aleman y japones.
- Verificacion automatizada con un fuzzer adversarial (AWE = 0.0, 0 falsos rechazos en 25/25 exploits y 6/6 casos benignos).
- Integracion con ComfyUI y despliegue local sin APIs cerradas.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Generacion de cortos de anime en local: el harness convierte una frase en una secuencia de planos con cadencia de animacion controlada, adecuado para creadores que trabajan en GPU de 8 GB sin pagar APIs.
- Prototipado rapido de escenas con previsualizacion latente: TAEH3 permite ver borradores de 21,66 MiB antes de renderizar el video completo, lo que acelera la iteracion de guion y encuadre.
- Doblaje y casting de voz: el modulo Voice-First con Qwen3-TTS-12Hz-1.7B-VoiceDesign genera lotes de 5 tomas en 63 s y selecciona la mejor por metricas (por ejemplo, 85,03 / 129,3 Hz con air 2,78% y tts_risk=0.0), util para animacion con dialogo.
- Reescalado de material existente a 4K: Real-CUGAN 2x en modo streaming por tiles procesa 3840x2160 a 24 fps en 618,89 s con 3.502 MiB de VRAM en una GPU de 8 GB, apto para archivos de anime de baja resolucion.
- Integracion en ComfyUI: el proyecto se etiqueta como compatible con ComfyUI, por lo que puede insertarse en flujos de nodos existentes para produccion de contenido visual.
- Verificacion de calidad en pipelines de video: el fuzzer adversarial y las pruebas offline (60/60 en CPU) permiten validar el comportamiento del harness antes de desplegarlo en produccion.
- Investigacion sobre direccion de video estructurada: el esquema de planos y el manifiesto de componentes sirven como base para experimentar con combinaciones de DiT, LoRAs y upscalers bajo licencias abiertas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del harness en una RTX 5060 Laptop de 8 GB con 32 GB de RAM Windows, no benchmarks academicos estandar.

| Prueba | Resultado verificado |
|---|---|
| Pruebas CPU standalone (`CUDA_VISIBLE_DEVICES=-1`) | 60/60 PASS (suite upstream: 349/349 PASS) |
| Fuzzer adversarial del critico | AWE = 0.0, 0 falsos rechazos (25/25 exploits, 6/6 benignos) |
| `arm_e_male_adr` (1024x576x124f a 24 fps, 8 pasos, `fast_disk=False`) | 463,78 s prompt / 491,64 s total, VRAM 7.570 MiB, RAM 31.738,68 MiB, frozen=0.0, luma_jump=0.639, ADR peak=-4.602 dBFS, clip=0.0 |
| `arm_b_native_youth_voice` (baseline joint-AV) | 497,58 s prompt / 534,16 s total, VRAM 7.540 MiB |
| Voice-First Casting (Qwen3-TTS-12Hz-1.7B-VoiceDesign) | 63 s por lote de 5 tomas; ganadora 85,03 / 129,3 Hz (air 2,78%, tts_risk=0.0) |
| Real-CUGAN 4K (3840x2160 a 24 fps, 124f, ganador en 8 GB) | 618,89 s, VRAM 3.502 MiB, 14,63 MiB, peak=-1.461 dBFS, clip=0.0 |
| SeedVR2-3B INT8 4K (chunk de 17f en 8 GB) | VRAM 7.837 MiB, mas de 420 s por 17f (recomendado para GPUs de 16-24 GB o superiores) |
| Cadencia real de anime (on-2s) | 16,26 -> 12,0 eff_dps (dibujos unicos: 84 -> 62) |
| `LISTEN_8188` tras las ejecuciones | 0 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB es el objetivo declarado; las mediciones alcanzan 7.570 MiB en generacion de video y 7.837 MiB con SeedVR2-3B INT8 en chunks de 17 fotogramas.
- GPU recomendadas: RTX 5060 Laptop 8 GB es la plataforma verificada; para SeedVR2-3B INT8 en 4K se recomiendan GPUs de 16-24 GB o superiores.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como la RTX 5060 Laptop; el upscaler SeedVR2-3B INT8 queda limitado en 8 GB (mas de 420 s por 17f).
- RAM del sistema: picos de 31,7-32,3 GiB durante secuencias Ref2VA en portatiles de 32 GB; conviene disponer de 32 GB o mas.
- Opciones de despliegue: ejecucion local mediante el repositorio de GitHub y ComfyUI; se menciona un Space opcional de dry-run en CPU (planificado).
- Latencia y throughput: 491,64 s totales para un clip 1024x576x124f a 24 fps en 8 pasos; 618,89 s para upscaling 4K de 124 fotogramas; 63 s por lote de 5 tomas TTS.
- Almacenamiento: el modo `--fast-disk` degrada el rendimiento en NVMe Windows (148,2 s/it, 3,7x mas lento); se recomienda `fast_disk=False`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| open-koma | Harness de direccion de video sobre DiT upstream | 0 bytes propios; componentes de 1,7B a 3B y DiT MiniMax-H3 | No disponible | 491,64 s por clip 1024x576x124f en 8 GB | Apache-2.0 (codigo); pesos upstream con licencias propias | Hugging Face y GitHub |
| MiniMax-H3 | Modelo DiT text-to-video upstream | No disponible | No disponible | No disponible en esta ficha | MiniMax-H3 Community License | Repositorios de MiniMaxAI y Comfy-Org |
| SeedVR2-3B | Upscaler de video | 3B | No disponible | Mas de 420 s por 17f en 8 GB | Apache-2.0 | Comfy-Org/SeedVR2 |
| Real-CUGAN 2x | Upscaler de imagen/video | No disponible | No disponible | 618,89 s para 4K de 124f en 8 GB | MIT | Repositorio upstream Real-CUGAN |

No se dispone de datos de benchmarks comparativos directos entre open-koma y otros harness de generacion de video en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos: es obligatorio descargar cada componente upstream bajo su licencia, y la licencia Apache-2.0 del harness no cubre los pesos de MiniMax-H3, sujetos a MiniMax-H3 Community License con posibles restricciones regionales y comerciales.
- `--fast-disk` empeora el rendimiento en NVMe Windows (148,2 s/it, 3,7x mas lento); mantener `fast_disk=False`.
- El modelo base de 12 pasos con CFG=1.0 produjo audio ininteligible y casi silencioso (rms=-39.772 dBFS).
- Los picos de RAM del sistema alcanzan 31,7-32,3 GiB durante secuencias Ref2VA en portatiles de 32 GB.
- Los estilos artisticos no familiares requieren un LoRA de estilo few-shot (`unseen_style_requires_few_shot_lora: true`).
- SeedVR2-3B INT8 en 4K es inviable en GPUs de 8 GB (mas de 420 s por 17f); se recomienda 16-24 GB o mas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un pipeline generativo de video, la fidelidad al prompt depende del DiT upstream.
- La cobertura linguistica se limita a ingles, chino, aleman y japones.
- Version v0.1.0 con 0 descargas y 0 likes en Hugging Face: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/JiajunRong/open-koma
- Repositorio de codigo: https://github.com/jjjjjjjjnnjnn/open-koma
- Release v0.1.0: https://github.com/jjjjjjjjnnjnn/open-koma/releases/tag/v0.1.0
- Space opcional (dry-run CPU, planificado): https://huggingface.co/spaces/JiajunRong/open-koma
- SeedVR2 (Comfy-Org): https://huggingface.co/Comfy-Org/SeedVR2
- TAEH3 preview VAE: https://huggingface.co/madebyollin/taehv
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- MiniMax-H3 (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- MiniMax-H3 GGUF (unsloth): https://huggingface.co/unsloth/MiniMax-H3-GGUF
- Turbo LoRAs (lightx2v): https://huggingface.co/lightx2v/Minimax-h3-Turbo

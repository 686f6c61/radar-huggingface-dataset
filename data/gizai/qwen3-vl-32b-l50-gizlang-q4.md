# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen
Qwen3-VL-32B-L50-Gizlang-Q4 es un paquete cuantizado y preconvertido del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicado por el usuario gizai bajo licencia Apache-2.0. Se trata de un text encoder multimodal disenado para actuar como servidor compartido de condicionamiento de texto e imagen en pipelines de generacion de video e imagen (concretamente MiniMax-H3 y MiniMax-H3-Image). Incluye las primeras 50 capas del transformer en bloques GGUF Q4_K/Q6_K junto con una torre de vision de 356 MB, ocupando 14,96 GB frente a los aproximadamente 66 GB del checkpoint BF16 original (4,4 veces menor).

El modelo no es un checkpoint estandar: utiliza el formato propietario gizstack y requiere los motores de inferencia `@giz/llm` y `@giz/ai-media` de GizStack, que no cargan en vLLM, Transformers ni llama.cpp. Su relevancia radica en que permite servir un encoder multimodal de gran tamano en GPUs de consumo (hasta 8 GB de VRAM) sin duplicar el encoder entre GPUs, con benchmarks nativos que reportan aceleraciones de entre 1,5 y 4,75 veces frente a baselines como ComfyUI o WanGP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), 50 primeras capas convertidas a bloques GGUF Q4_K/Q6_K + torre de vision de 356 MB |
| Parametros totales | No disponible (el modelo base se denomina 32B, pero el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K / Q6_K (bloques GGUF), formato gizstack; rama `q4_k` como `main` |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | gizstack (no compatible con safetensors estandar, GGUF, NVFP4 ni FP8) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal con torre de vision. La conversion realizada por gizai mantiene las primeras 50 capas del transformer en cuantizacion Q4_K/Q6_K (bloques GGUF) y conserva una torre de vision de 356 MB, reduciendo el peso total a 14,96 GB. El paquete se distribuye como ramas de formato en el repositorio (`q4_k` en `main`), de modo que `hf download` descarga por defecto la variante `q4_k`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el formato gizstack: un compilador y runtime nativos (sin Python, sin PyTorch, sin CUDA toolkit) que compilan transformers de difusion, VAEs, flujo optico y encoders multimodales en un mismo motor con gestion automatica de memoria, incluyendo streaming en GPUs de 8 GB. El compilador, runtime, IR de kernels GPU y CLI son open source en github.com/gizai/gizlang; los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados gratuitos bajo la GizStack Inference Free License.

## Capacidades
- Extraccion de caracteristicas y embeddings multimodales (pipeline `feature-extraction`), con endpoint compatible con OpenAI `POST /v1/embeddings`.
- Condicionamiento de texto e imagen para generacion de video (MiniMax-H3) y generacion/edicion de imagen multi-referencia (MiniMax-H3-Image, hasta 16 imagenes de referencia).
- Procesamiento de imagen mediante torre de vision, con cache de embeddings de imagen de referencia por SHA-256 en RAM del host.
- Soporte multilingue: ingles, chino, coreano, japones y otros idiomas.
- Servidor compartido de condicionamiento: un unico encoder atiende simultaneamente pipelines de video e imagen.
- Ejecucion nativa sin Python, PyTorch, ComfyUI ni CUDA toolkit, con cero telemetria y cero login.
- No se documentan capacidades de generacion de texto libre, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso
- Servidor compartido de text encoder para pipelines de video e imagen: un unico proceso en el puerto 8091 atiende tanto `h3` (video) como `h3-image` (imagen/edicion), evitando duplicar un encoder de 66 GB entre GPUs.
- Generacion de video en GPUs de consumo: con MiniMax-H3 en una RTX 4070 Ti SUPER (16 GB) se reportan 31,5 s para 832x480, 124 frames y 6 pasos, frente a 85 s del baseline WanGP (2,70 veces mas rapido).
- Generacion de video en portatiles con 8 GB de VRAM: MiniMax-H3 completa 113,7 s en caliente (125,2 s en frio) en una RTX 4060 Laptop, donde el baseline fallaba por OOM en trabajos consecutivos.
- Edicion de imagen multi-referencia: H3-Image con hasta 16 imagenes de referencia usa el encoder compartido para condicionar la generacion; en FLUX.3 [klein] multi-ref se reportan 4,25 s (1 ref) y 6,86 s (2 refs) en RTX 4080 SUPER frente a 6,63 s y 11,77 s de ComfyUI.
- Aceleracion de text encoding en pipelines de difusion: en FLUX.3 [klein] a 1024x1024 el text encoder tarda 0,04 s frente a 0,19 s de ComfyUI (4,75 veces mas rapido).
- Despliegue en entornos sin stack Python/PyTorch: equipos que quieran evitar dependencias de CUDA toolkit o ComfyUI pueden servir el encoder con el CLI `giz` en Linux, macOS o Windows.
- Cache de referencias visuales: pipelines que reutilizan imagenes de referencia pueden aprovechar la cache SHA-256 en RAM para evitar recalcular embeddings.

## Benchmarks y rendimiento
Los datos publicados corresponden a benchmarks del stack Gizlang ejecutando pipelines completos (no al encoder aislado en todos los casos):

| Modelo / carga | Hardware | Gizlang | Baseline | Mejora |
|---|---|---:|---:|---|
| MiniMax-H3 (video + audio), 832x480, 124 frames, 6 pasos | RTX 4070 Ti SUPER (16 GB) | 31,5 s | WanGP: 85 s | 2,70x |
| MiniMax-H3 (video + audio), 832x480, 124 frames, 6 pasos | RTX 4060 Laptop (8 GB) | 113,7 s (caliente) / 125,2 s (frio) | OOM en baseline | Ejecucion estable en 8 GB |
| FastH3 Omni (Ref2VA), 832x480, 107 frames, 1 ref, 8 pasos | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | — | — |
| LTX-2.5 Distilled (video + audio), 832x480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9-17,3 s / 43-47 s | — | — |
| FLUX.3 [klein] (imagen), 1024x1024, 16 pasos | RTX 4080 SUPER (16 GB) | 0,04 s TE / 1,95 s (cache) / 2,33 s (INT4) | ComfyUI: 0,19 s TE / 3,31 s | 4,75x TE / 1,70x generacion |
| FLUX.3 [klein] multi-ref, 1248x832 | RTX 4080 SUPER (16 GB) | 4,25 s (1 ref) / 6,86 s (2 refs) | ComfyUI: 6,63 s / 11,77 s | 1,56x / 1,72x |
| Z-Image Turbo, 1024x1024, 8 pasos | RTX 4060 Laptop (8 GB) | 9,0-9,5 s (caliente) | — | — |
| Krea 2 Turbo, 1024x1024, 8 pasos (SVDQuant W4A4) | RTX 4060 Laptop (8 GB) | 15-17 s (caliente) | — | — |
| Ming-Image 0.2 Design, 1024x1024, 12 pasos | GPU NVIDIA 8 GB+ | 3 s TE en frio | — | — |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Peso del paquete: 14,96 GB en disco (rama `q4_k`).
- VRAM para inferencia: el stack reporta ejecucion limpia en GPUs de 8 GB mediante streaming automatico de capas; no se especifica la VRAM minima exacta del encoder aislado.
- GPUs probadas en los benchmarks: RTX 4060 Laptop (8 GB), RTX 4070 Ti SUPER (16 GB), RTX 4080 SUPER (16 GB) y RTX 4090.
- Despliegue: exclusivamente mediante GizStack (`giz serve`, motores `@giz/llm` y `@giz/ai-media`). No es compatible con vLLM, Transformers, llama.cpp ni TGI.
- Instalacion: `npm install -g @gizai/cli` o binario directo mediante `curl -fsSL https://gizstack.com/install | sh -s -- --profile ai` (Linux x64 y macOS); PowerShell en Windows.
- Latencia y throughput: el text encoder en FLUX.3 [klein] tarda 0,04 s en RTX 4080 SUPER; en Ming-Image 0.2 Design el arranque en frio del TE es de 3 s con streaming de capas INT4/INT8. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-Gizlang-Q4 (este) | No disponible (base 32B) | No disponible | gizstack / GizStack | Apache-2.0 | HF, 124 descargas |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B | No disponible | safetensors / Transformers, vLLM | Apache-2.0 | HF oficial |
| Qwen3-VL-4B (encoder usado por FLUX.3 y Krea 2 Turbo) | 4B | No disponible | safetensors / Transformers | Apache-2.0 | HF oficial |

El modelo base ofrece compatibilidad con el ecosistema estandar (Transformers, vLLM) a cambio de un checkpoint de aproximadamente 66 GB en BF16; este paquete reduce el peso a 14,96 GB pero queda atado al runtime propietario GizStack. El Qwen3-VL-4B es una alternativa mucho mas ligera para condicionamiento de imagen, aunque con menor capacidad representacional.

## Limitaciones y advertencias
- No es un checkpoint estandar: vLLM, Transformers y llama.cpp no pueden cargarlo; requiere el stack GizStack.
- Los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados (aunque gratuitos) bajo la GizStack Inference Free License; el compilador y el runtime son open source.
- Solo se incluyen las primeras 50 capas del transformer, por lo que el modelo no es utilizable como LLM generativo completo; esta pensado exclusivamente como text encoder.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Los pesos downstream de los modelos de difusion (MiniMax-H3, FLUX.3, etc.) se descargan por separado y estan sujetos a sus propias licencias y terminos territoriales.
- La licencia Apache-2.0 del paquete no exime de las restricciones de los modelos de generacion con los que se combine.
- El recuento de parametros no esta verificado y el tamano del repo (15,0 GB) no debe usarse para inferir VRAM de forma directa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Rama de formato `q4_k`: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4/tree/q4_k
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Documentacion del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia de inferencia GizStack: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Plataforma giz.ai: https://giz.ai
- Paquete relacionado Ming-Image-0.2-Design-Text-GizStack: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-GizStack
- Instalador: https://gizstack.com/install

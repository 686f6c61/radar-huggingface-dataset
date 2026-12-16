# Alissonerdx/TE-PK-Minimax-H3

## Resumen

TE-PK-Minimax-H3 es un conjunto de adaptadores de codificador de texto (text encoder) desarrollado por Alissonerdx para integrar modelos de lenguaje y visión-lenguaje modernos (Qwen 4 35B-A3B, Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini) como encoders de condicionamiento del modelo de generación de vídeo-audio MiniMax-H3 dentro de ComfyUI. No es un modelo generativo en sí, sino un paquete de ficheros `.safetensors` que contienen proyecciones lineales (Plato's Key), LoRAs de adaptación de texto y matrices de proyección visual que permiten sustituir el text encoder nativo de MiniMax-H3 sin modificar el DiT.

El proyecto parte de una técnica de calibración en forma cerrada (regresión Ridge) y evoluciona hacia una combinación de segmentación forzada de tokens Qwen (`forced_qwen_seg`), una proyección entrenada ligera y un LoRA Rank-32 de text encoder sobre las capas 30..39, todo empaquetado en un único fichero. La variante recomendada (`*_pk_lora_vision_*.safetensors`) añade además una torre de visión calibrada (`W_vision`) y un LoRA Rank-16 de visión, cubriendo 11 de 11 modelos soportados.

Es relevante ahora porque permite usar LLMs/VLMs de última generación como condicionamiento de MiniMax-H3 en flujos T2VA, FL2VA y Ref2VA (incluidos RefPacks multi-imagen) con cero cambios en el DiT, y ofrece una herramienta de calibración local (`PlatosKeyCalibrateCLIP`) que funciona incluso en GPUs de 8 GB de VRAM gracias a objetivos precalculados de Qwen3-VL-32B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección (Plato's Key Ridge / LoRA) sobre encoders LLM/VLM tipo transformer; no es un modelo base propio |
| Parámetros totales | No disponible (el fichero recomendado Qwen4-35B-A3B W4A8 v5 pesa 248 MB; el repo completo ocupa 263,8 GB) |
| Parámetros activos | No disponible (el encoder donante Qwen 4 35B-A3B es MoE, pero el adaptador no declara parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador funciona sobre pesos `bf16`, `fp8`, `int8` y `nvfp4`; el encoder Qwen4 se distribuye en `w4a8` GPTQ |
| Idiomas soportados | No disponibles en la model card; los datasets de calibración cubren 25 idiomas (texto) y 5 idiomas (visión: EN, ZH, PT, ES, RU) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El componente central es Plato's Key, una proyección lineal calibrada en forma cerrada mediante regresión Ridge (`R² 0.985–0.992` en las variantes puras sin entrenamiento) que alinea el espacio de tokens de un LLM/VLM donante con el espacio de condicionamiento esperado por MiniMax-H3. Sobre esa base, las variantes `pk_lora` incorporan segmentación forzada de tokens Qwen (`forced_qwen_seg`) en 10 capas y un LoRA Rank-32 conjunto de text encoder en las capas 30..39, entrenado para mejorar la calidad de audio hablado y de planos múltiples, especialmente en tokenizadores de otra familia como Gemma 4.

Las variantes `pk_lora_vision` añaden una matriz de proyección visual `W_vision` calibrada y un LoRA Rank-16 de torre de visión (`vis_lora.*`) entrenado sobre 420 prompts y 1.002 imágenes que cubren RefPacks de 1 a 9 imágenes, prompts multi-plano y 5 idiomas. El nodo enruta los tokens visuales (tag 0) por `W_vision` y los de texto (tag 1) por `pk_lora`, emitiendo `minimax_token_tags` exactos. Incluye además `inject_token0_sink`, que restaura el vector de atención Token-0 de Qwen3-VL-32B en menos de 0,01 ms para evitar el recorte de palabras iniciales en el audio. La calibración se apoya en el dataset `Alissonerdx/PlatosKey-H3-Calibration-Dataset` (25 idiomas × 250 prompts, 250 escenas de visión H3 y 1.024 muestras SMD T2VA).

## Capacidades

- Condicionamiento de texto para MiniMax-H3 en flujos T2VA, FL2VA y Ref2VA dentro de ComfyUI.
- Condicionamiento visual nativo mediante torre de visión calibrada (`W_vision` + `vis_lora`) para RefPacks multi-imagen y keyframes (FL2VA, FLF2V, H3-Image).
- Soporte de prompts multi-plano y diálogo multilingüe (validado en PT/EN/ES en diálogos de 15 s y 25 s multi-shot).
- Calibración local de Plato's Key para cualquier LLM/VLM de Hugging Face o local mediante `PlatosKeyCalibrateCLIP`, con objetivos precalculados de Qwen3-VL-32B capa 50 que evitan descargar el modelo de 32B.
- Compatibilidad con 11 de 11 modelos donantes (Qwen 3.5/3.8, Gemma 4 E4B/E2B, Inkling-2-Mini) en variante visión.
- Funcionamiento sobre pesos `bf16`, `fp8`, `int8` y `nvfp4` sin cambios en el DiT.
- No es un modelo de chat ni de generación de texto: no ofrece razonamiento, código, matemáticas ni tool calling por sí mismo.

## Casos de uso

- Producción de vídeo con audio en ComfyUI: usar `*_pk_lora_vision_*.safetensors` como text encoder de MiniMax-H3 para flujos T2VA con diálogo hablado, aprovechando la corrección de Token-0 para evitar palabras iniciales recortadas.
- Generación condicionada por referencias visuales (Ref2VA / RefPacks): el nodo enruta hasta 9 imágenes de referencia por la torre de visión del donante y emite `minimax_token_tags` exactos, permitiendo coherencia de personaje o escena sin tocar el DiT.
- Flujos imagen-a-vídeo con keyframes (FL2VA, FLF2V, H3-Image): las keyframes pasan por `W_vision` y `vis_lora` sin impacto en prompts solo-texto, útil para animar storyboards.
- Sustitución de encoders en pipelines existentes: equipos que ya usan MiniMax-H3 en ComfyUI pueden cambiar de Qwen 3.5 a Qwen 4 35B-A3B W4A8 o Gemma 4 descargando un único `.safetensors` de 248 MB y actualizando el nodo a v0.11.2+.
- Calibración de encoders propios en hardware limitado: con `PlatosKeyCalibrateCLIP` y los objetivos precalculados de Qwen3-VL-32B, un usuario con 8 GB de VRAM puede generar su propia clave para un LLM/VLM local sin ejecutar el modelo de 32B.
- Investigación en alineación de espacios latentes entre familias de tokenizadores: la combinación de Ridge en forma cerrada, segmentación forzada y LoRA Rank-32 sirve como referencia reproducible para transferir condicionamiento entre Qwen, Gemma e Inkling.
- Evaluación comparativa de encoders: las variantes Ridge, `pk_lora` y `pk_lora_vision` conviven lado a lado, permitiendo medir el impacto de cada componente (coseno hasta 98,0 % en texto, 89,5 % en visión) en un mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta métricas internas de calibración:

| Métrica | Valor reportado | Variante |
|---|---|---|
| R² (regresión Ridge) | 0,985–0,992 | `pk_ridge` puro |
| Similitud coseno texto | hasta 98,0 % | `pk_lora` Qwen 3.5/3.8 |
| Similitud coseno citas | hasta 96,4 % | `pk_lora` Qwen 3.5/3.8 |
| Similitud coseno visión | hasta 89,5 % | `pk_lora_vision` Qwen 3.5/3.8 |
| Similitud coseno visión | hasta 86,8 % | `pk_lora_vision` Gemma 4 / Inkling-2-Mini |
| Latencia de `inject_token0_sink` | <0,01 ms | todas las variantes |

## Requisitos de hardware

- VRAM para el adaptador: despreciable; el fichero recomendado pesa 248 MB y se carga junto al encoder donante.
- VRAM del encoder donante: depende del modelo elegido; Qwen 4 35B-A3B en `w4a8` GPTQ requiere aproximadamente 20–25 GB en inferencia, mientras que Gemma 4 E4B/E2B o Inkling-2-Mini caben en GPUs consumer de 8–16 GB.
- Calibración local: `PlatosKeyCalibrateCLIP` con objetivos precalculados de Qwen3-VL-32B funciona en GPUs de 8 GB de VRAM sin descargar el modelo de 32B.
- GPUs recomendadas: A100/H100 para Qwen 4 35B-A3B en producción; RTX 4090 o superior para variantes Qwen 3.5/3.8; RTX 3060/4060 de 8 GB para Gemma 4 E2B/E4B e Inkling-2-Mini.
- Despliegue: nodo personalizado `ComfyUI-H3-Text-Encoders` (v0.11.2+ para Qwen4 W4A8 v5; v0.4.2+ para `vis_lora` y loader HF con visión), instalable vía ComfyUI Manager o `git pull`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato es la latencia de inyección del Token-0 sink (<0,01 ms).

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible: se trata de adaptadores específicos para MiniMax-H3 en ComfyUI y no de modelos generativos autónomos. La comparación relevante es entre las propias variantes del repo:

| Variante | Contenido | Visión | Tamaño | Caso recomendado |
|---|---|---|---|---|
| `*_pk_lora_vision_*.safetensors` | `pk_lora` + `W_vision` + `vis_lora` | Sí | Mayor | Recomendada por defecto (T2VA, FL2VA, Ref2VA) |
| `*_pk_lora_*.safetensors` | `pk_lora` texto | No | Menor | Solo prompts de texto |
| `*_pk_ridge_*.safetensors` | Ridge en forma cerrada | No | Mínimo | Referencia sin entrenamiento (R² 0,985–0,992) |
| `minimax_h3_32b_pk_lora_qwen4_35b_a3b_w4a8.safetensors` | `pk_lora` Qwen4 W4A8 v5 | No | 248 MB | Qwen 4 35B-A3B con `forced_qwen_seg` + LoRA Rank-32 |

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto, código ni responde preguntas; solo produce condicionamiento para MiniMax-H3.
- Requiere el nodo `ComfyUI-H3-Text-Encoders` en versión mínima v0.4.2 (visión) o v0.11.2+ (Qwen4 W4A8 v5); versiones anteriores fallan con `vis_lora` y el loader HF con visión.
- La variante Qwen4 W4A8 v5 es solo texto (`pk_lora`), dejando el encuadre de imagen de referencia al VAE nativo de MiniMax-H3; para flujos con referencias visuales hay que usar las variantes `pk_lora_vision`.
- Los idiomas soportados no están declarados formalmente en la model card; la cobertura multilingüe se infiere de los datasets de calibración (25 idiomas en texto, 5 en visión) y no de una evaluación publicada.
- No hay benchmarks estándar ni evaluación de sesgos; las métricas reportadas son internas de calibración (coseno, R²) y no garantizan calidad generativa en todos los dominios.
- El repo completo ocupa 263,8 GB por acumular todas las variantes; descargar solo el fichero necesario es imprescindible en entornos con disco limitado.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial está sujeto además a las licencias de los encoders donantes (Qwen, Gemma 4, Inkling-2-Mini) y de MiniMax-H3, que deben verificarse por separado.
- Riesgo de alucinación y sesgos heredados del encoder donante: el adaptador no corrige sesgos del LLM/VLM subyacente, solo alinea su espacio de tokens.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Fichero recomendado Qwen4 W4A8 v5: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3/resolve/main/Qwen4/minimax_h3_32b_pk_lora_qwen4_35b_a3b_w4a8.safetensors
- Encoder Qwen4 GPTQ: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3/resolve/main/text_encoders/qwen4_35b_a3b_w4a8_gptq.safetensors
- Dataset de calibración: https://huggingface.co/datasets/Alissonerdx/PlatosKey-H3-Calibration-Dataset
- Repositorio del nodo ComfyUI: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Workflows de ejemplo: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/tree/main/workflows

# FFD89/MOSS-Image-Lite-Encoder-4B-GGUF

## Resumen

MOSS-Image-Lite-Encoder-4B-GGUF es una cuantización Q4_K_M del codificador de texto de 4B parámetros para el modelo de generación de imágenes MOSS-Image, empaquetada como un único archivo GGUF que la versión parcheada de stable-diffusion.cpp puede cargar directamente. Desarrollada por el usuario FFD89, sustituye al codificador de texto de 9B original de MOSS-Image por un backbone Qwen3.5-4B con un conector de 6 capas, reduciendo el tamaño del archivo de 5,5 GB a 2,43 GB.

El archivo contiene tanto el backbone Qwen3.5-4B como los 12 tensores del conector (`text_encoders.connector.*`), por lo que no se necesita ningún archivo de conector adicional. La conversión parte del formato W4A8 de k3scat (ComfyUI-MOSS-Lite) y se recuantiza a Q4_K mediante `ggml_quantize_chunk` de llama.cpp, manteniendo los tensores 1-D en F32.

Su relevancia radica en que permite ejecutar MOSS-Image en hardware con recursos limitados (verificado en Apple M4) con una calidad de imagen prácticamente igual a la del codificador de 9B (correlación de píxel de 0,82 con la misma semilla y prompt) y una reducción de tiempo en `encode_prompt` de 22,5–36,8 s a 0,9–8,3 s. El pipeline declarado es text-to-image, con soporte únicamente para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B) + conector SwiGLU de 6 capas con 6 taps de estado oculto |
| Parametros totales | ~4B (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (254 tensores 2-D en Q4_K; tensores 1-D en F32) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2,43 GB) |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5-4B con un conector de 6 capas que extrae taps de estado oculto en las capas {5, 11, 16, 21, 27, 32}, aplica un escalado `(1 + norm)` sobre la capa final, una RMSNorm por tap y un conector SwiGLU, generando 3 tokens de prefijo. Este diseño es idéntico al conector de ComfyUI-MOSS-Lite. El modelo base es OpenMOSS-Team/MOSS-Image-SFT, y el backbone es Qwen/Qwen3.5-4B.

La conversión de pesos parte del formato W4A8 de ComfyUI (con desrotación ConvRot), se dequantiza y se recuantiza a Q4_K. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El archivo no incluye torre de visión: es un codificador exclusivamente de texto.

## Capacidades

- Codificación de prompts de texto para generación de imágenes (pipeline text-to-image).
- Soporte de prompts en inglés y chino.
- Compatibilidad con LoRA de destilado de 4 pasos (`moss_image_sft_4step_v2.0`), con `--cfg-scale 1.0` y `--steps 4` más la etiqueta `<lora:...:1>` en el prompt.
- Generación sin LoRA mediante 50 pasos y `--cfg-scale 3.0`.
- Integración directa en stable-diffusion.cpp parcheado, sin archivos adicionales de conector.
- No dispone de soporte de visión, tool calling ni modo de razonamiento.

## Casos de uso

- **Generación de imágenes en equipos con poca VRAM**: al ocupar 2312 MiB en pesos del codificador de texto (frente a 4884 MiB del de 9B), permite ejecutar MOSS-Image en GPU de consumo o en Apple Silicon con `--params-backend disk`.
- **Prototipado rápido en local**: el tiempo de `encode_prompt` de 0,9–8,3 s (frente a 22,5–36,8 s del 9B) acelera la iteración sobre prompts en flujos de desarrollo.
- **Integración en ComfyUI**: al derivar del formato W4A8 de ComfyUI-MOSS-Lite, encaja en pipelines existentes de ese ecosistema que ya usan el conector de 6 capas.
- **Generación de imágenes en 4 pasos**: con el LoRA destilado y `--steps 4 --cfg-scale 1.0`, el coste end-to-end por imagen baja a ~68–82 s (frente a ~90–107 s con el 9B).
- **Despliegue en servidores sin GPU dedicada**: la versión GGUF es ejecutable con stable-diffusion.cpp en CPU o Metal, útil para entornos de demostración y pruebas de integración.
- **Reproducción de resultados**: incluye un script de conversión (`tools/convert_moss_lite_to_gguf.py`) que permite regenerar el archivo desde los safetensors W4A8 originales para auditoría o ajustes de cuantización.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 (512², LoRA de 4 pasos, `--params-backend disk`):

| Metrica | 4B Q4_K_M (este repo) | Codificador 9B (Q4_K_XL) |
|---|---|---|
| Tamano de archivo | 2,43 GB | 5,5 GB |
| Pesos del codificador de texto | 2312 MiB | 4884 MiB |
| `encode_prompt` | 0,9–8,3 s | 22,5–36,8 s |
| End-to-end por imagen | ~68–82 s | ~90–107 s |

La calidad de imagen es esencialmente igual a la de la conversión Q8_0 y cercana al codificador de 9B, con una correlación de píxel de 0,82 con la misma semilla y prompt. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GB para los pesos del codificador de texto en Q4_K_M.
- GPU recomendadas: no se especifican modelos de GPU en la información; las mediciones se realizaron en Apple M4.
- Uso en GPU de consumo: viable por tamaño (2,43 GB de archivo), aunque no hay datos de VRAM total del pipeline completo.
- Opciones de despliegue: stable-diffusion.cpp (build `master-1352-400a530` o cercana) con el parche `sdcpp-moss-lite-connector.patch`, más transformer GGUF, VAE y tokenizer de unsloth/MOSS-Image-SFT.
- Latencia y throughput medidos: `encode_prompt` de 0,9–8,3 s y ~68–82 s por imagen end-to-end en Apple M4 a 512² (4 pasos, LoRA destilado).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de archivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Lite-Encoder-4B-GGUF (este) | ~4B | 2,43 GB (Q4_K_M) | no disponible | Apache-2.0 | Hugging Face |
| MOSS-Image encoder 9B | ~9B | 5,5 GB (Q4_K_XL) | no disponible | Apache-2.0 | Hugging Face |
| MOSS-Image-Lite-Encoder-2B-4B (k3scat) | no disponible | formato W4A8 | no disponible | Apache-2.0 | GitHub / ComfyUI |

El codificador de 4B reduce el peso a menos de la mitad y el tiempo de `encode_prompt` en un orden de magnitud, con calidad de imagen casi equivalente según el autor.

## Limitaciones y advertencias

- Requiere stable-diffusion.cpp parcheado: las builds estándar ignoran los tensores del conector y el DiT falla con un assert de condicionamiento de dimensión 2560.
- Solo texto: no incluye torre de visión, por lo que no admite prompts de imagen.
- Solo inglés y chino: no hay soporte declarado de otros idiomas.
- No se dispone de datos sobre sesgos, tasas de alucinación ni comportamiento con prompts fuera de dominio.
- La calidad de imagen medida contra el codificador de 9B es una correlación de píxel de 0,82; no es una equivalencia exacta.
- El modelo tiene 0 descargas y 0 likes, con fecha de creación y actualización el mismo día: no hay evidencia de uso en producción.
- Sin LoRA destilado, hay que usar 50 pasos y `--cfg-scale 3.0`; configurar los valores del LoRA sin el LoRA produce resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/FFD89/MOSS-Image-Lite-Encoder-4B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Backbone: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio ComfyUI-MOSS-Lite: https://github.com/k3scat/ComfyUI-MOSS-Lite
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Transformer GGUF: https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF
- Transformer FP8: https://huggingface.co/unsloth/MOSS-Image-SFT-FP8

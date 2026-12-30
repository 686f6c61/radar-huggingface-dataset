# DeVilDoNia/MOSS-Image-HMS

## Resumen

MOSS-Image HMS v1 es una cuantización propia del modelo de generación de imágenes MOSS-Image, publicada por el usuario DeVilDoNia (HaDeS MOSS Suite) el 22 de noviembre de 2026. Se distribuye como dos ficheros safetensors de 3,96 GB cada uno: la variante Base (derivada de OpenMOSS-Team/MOSS-Image-Base) y la variante SFT (derivada de OpenMOSS-Team/MOSS-Image-SFT). El modelo base, MOSS-Image, es un DiT single-stream de 42 bloques para text-to-image.

El problema que resuelve es el peso en disco y en VRAM: el modelo en bfloat16 ocupa 10,2 GB y la versión int8 ConvRot de Comfy-Org 5,4 GB, frente a los 3,96 GB de HMS v1. Además, se carga con el nodo estándar **Load Diffusion Model** de ComfyUI y funciona con los kernels nativos W4A8/W6A8 de comfy-kitchen, sin nodos ni loaders personalizados.

Su relevancia actual es que permite ejecutar un DiT de imagen de calidad comparada con bfloat16 en GPUs consumer con menor huella de VRAM (11,6 GB de pico frente a 17,8 GB) y mayor velocidad (aproximadamente 2x más rápido en una RTX 5090), manteniendo una calidad juzgada prácticamente igual en revisión ciega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream, 42 bloques, proyecciones cuantizadas con ConvRot Hadamard (grupos de 256) |
| Parametros totales | no disponible (3.955.670.084 bytes por fichero cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A8 (atención en todos los bloques y FFN de bloques 30-41), W4A8 con codebook de 4 bits (FFN de bloques 0-29), GPTQ en base rotada, calibración C1; pesos int8/bfloat16 en embedders, modulación, norms y capas finales |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

MOSS-Image es un transformer de difusión (DiT) de tipo single-stream con 42 bloques. En cada bloque HMS v1 cuantiza las cuatro proyecciones lineales: atención (`qkv` y `o`) en W6A8 para los 42 bloques, y FFN (`ffn_up_gate` y `ffn_down`) en W6A8 para los bloques 30-41 y en W4A8 con codebook de 4 bits para los bloques 0-29. El resto de componentes (embedders, modulación, norms y capas finales) se mantiene en bfloat16.

La cuantización emplea tres técnicas: (1) rotación de pesos con la transformada ConvRot Hadamard por grupos de 256; (2) búsqueda del codebook de 4 bits y las escalas por grupo minimizando el error ponderado por la energía real de activación de cada canal de entrada; y (3) GPTQ en la base rotada, redondeando columna a columna contra activaciones reales capturadas del propio modelo. La calibración usa siete prompts fijos (cuatro de escenas y tres con texto entrecomillado), muestreados con el modelo que se cuantiza a semilla 1001, 1024², 25 pasos y CFG 2.5; se mantuvieron los prompts con texto porque sin ellos se perdía calidad en lettering (texto Base 131/143 sin ellos frente a 139/143 con ellos).

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`) con MOSS-Image como base.
- Renderizado de texto entrecomillado dentro de la imagen: 139/143 (Base) y 106/110 (SFT) de aciertos exactos medidos con OCR.
- Composición de escenas complejas (calificación L1@64 de 4,13 % en Base y 4,72 % en SFT frente a bfloat16).
- Funciona con el text encoder `qwen3.5_9b_int8_convrot` (o `w4a8_gptq`) cargado via Load CLIP con tipo `moss_image` y el VAE `flux2-vae` de Comfy-Org/MOSS-Image.
- Compatible con el nodo estándar Load Diffusion Model y con los kernels nativos W4A8/W6A8 de comfy-kitchen (probado con comfy-kitchen 0.2.40).
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento (es un modelo de difusión de imagen).

## Casos de uso

- **Generación de imágenes en local con ComfyUI**: cargar el fichero en `ComfyUI/models/diffusion_models/`, usar Load Diffusion Model con el text encoder y el VAE indicados, y muestrear con 25 pasos, CFG 2.5, `er_sde`, `simple` y shift 5. Es el flujo exacto con el que se validó.
- **Workflows de producción en ComfyUI con nodos estándar**: al no requerir loaders ni nodos personalizados, se integra en pipelines existentes sin modificaciones.
- **Inferencia en GPUs consumer con VRAM limitada**: el pico de VRAM de 11,6 GB frente a 17,8 GB en bfloat16 permite ejecutar el modelo en tarjetas de 16 GB o superiores.
- **Generación rápida de ilustraciones y escenas**: con aproximadamente 2x de velocidad frente a bfloat16 en RTX 5090, es adecuado para iteración rápida de prompts.
- **Generación de imágenes con texto legible**: útil para carteles, cómics y páginas con diálogo, dado el rendimiento medido en lectura exacta de texto (139/143 en Base, 106/110 en SFT).
- **Creación de variantes cuantizadas propias**: la HaDeS MOSS Suite (0.9.5+) permite guardar cualquier modelo MOSS-Image, incluidos merges y LoRAs horneados, en formato HMS v1 desde el nodo MOSS Model Saver.
- **Despliegue de merges y LoRAs**: el formato HMS v1 admite merges y LoRA integrados, aunque el autor advierte que un merge puede salir ligeramente más oscuro (mediana de luma −2,8 en su prueba).

## Benchmarks y rendimiento

Datos comparados frente a bfloat16 en RTX 5090, con las mismas semillas y ajustes:

| Modelo | L1@64 frente a BF16 (escenas) | Mediana de desplazamiento de luma | Detalle (varianza laplaciana, HMS / BF16) | Texto exacto (HMS / BF16) |
|---|---:|---:|---|---|
| Base | 4,13 % | +0,49 | 548 / 514 | 139/143 vs 140/143 |
| SFT | 4,72 % | +0,70 | 2003 / 2079 | 106/110 vs 105/110 |

- Base con todas las proyecciones en W6A8 (fichero más grande) midió 4,05 % con el mismo protocolo.
- Los cuatro modelos HMS v1 producidos (Base, SFT, HaDeS MOSS v1.0 Turbo y Bulle d'Encre) pasaron todos los umbrales: texto no peor que BF16 − 2 y mediana de luma dentro de ±2,5.
- En revisión ciega del autor, la calidad se juzgó prácticamente igual a bfloat16.
- No se han publicado resultados de benchmarks estándar (MMLU, FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: pico asignado de 11,6 GB en la prueba del autor frente a 17,8 GB en bfloat16.
- **GPU recomendadas**: el autor midió en RTX 5090 (aproximadamente 2x más rápido que bfloat16). No hay datos publicados para otras GPUs.
- **Cabe en GPU consumer**: sí, con pico de 11,6 GB en la configuración medida; cualquier GPU con 12 GB o más de VRAM disponibles sería el umbral práctico según esa cifra, aunque no está verificado por el autor en otras tarjetas.
- **Opciones de despliegue**: ComfyUI (nodo Load Diffusion Model o MOSS Loader de la Suite), con comfy-kitchen 0.2.40 o superior. No se documentan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para este DiT).
- **Latencia y throughput**: no se publica valor exacto; solo la ratio aproximada de 2x frente a bfloat16 en RTX 5090.
- **Requisitos de software**: versión de ComfyUI lo bastante reciente para incluir `AsymW4A8Int8Layout` de comfy-kitchen.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Formato | Licencia | Observaciones |
|---|---|---|---|---|
| DeVilDoNia/MOSS-Image-HMS (este) | 3,96 GB | safetensors, W4A8/W6A8, GPTQ calibrado | apache-2.0 | Carga con nodo estándar de ComfyUI; kernels nativos |
| MOSS-Image en bfloat16 (OpenMOSS-Team) | 10,2 GB | safetensors | no disponible en la información | Referencia de calidad de este modelo |
| Comfy-Org/MOSS-Image int8 ConvRot | 5,4 GB | safetensors | no disponible en la información | Usado como referencia de comparación por el autor |
| Comfy-Org/MOSS-Image W4A8 | no disponible | safetensors | no disponible en la información | Variante W4A8 de referencia evaluada por el autor |

## Limitaciones y advertencias

- **No es idéntico a bfloat16**: con la misma semilla cambian pequeños detalles y ocasionalmente una página con mucha información (por ejemplo, una cuadrícula de manga) redibuja un panel de forma distinta.
- **Medido en una sola GPU**: velocidad y memoria se han medido exclusivamente en RTX 5090; el comportamiento en otras GPUs no está verificado.
- **Merges**: un merge guardado en HMS v1 puede quedar ligeramente más oscuro (mediana de luma −2,8 en la prueba del autor); recomienda revisarlo visualmente.
- **Requisitos de versión**: necesita una versión reciente de ComfyUI con comfy-kitchen que incluya `AsymW4A8Int8Layout`.
- **Idiomas**: no se especifica la cobertura idiomática; el rendimiento en texto se ha medido sobre el set de evaluación del autor, sin detalle de idioma.
- **Sesgos y alucinaciones**: no hay información publicada sobre sesgos del modelo base ni sobre tasas de alucinación visual.
- **Licencia**: apache-2.0, permite uso comercial; el modelo base de OpenMOSS no documenta su licencia en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DeVilDoNia/MOSS-Image-HMS
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Text encoder y VAE de referencia: https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio de la Suite (HaDeS MOSS Suite): https://github.com/Devildonia/HaDeS-MOSS-Suite
- Resultados de la cuantización: https://github.com/Devildonia/HaDeS-MOSS-Suite/blob/main/tools/RESULTS.md

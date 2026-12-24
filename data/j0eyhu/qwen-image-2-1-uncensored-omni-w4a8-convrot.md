# j0eyhu/Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot

## Resumen

Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot es una cuantización comunitaria del transformer de difusión en BF16 publicado por ChatR Labs como `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized`. El checkpoint de origen es el paso 90000 de ChatR Labs, que fusiona un adaptador Omni de rango 128 sobre `Qwen/Qwen-Image-2.1` con fuerza LoRA 1.0. Este artefacto no es un ajuste nuevo ni una release oficial de Qwen o ChatR Labs: es un derivado cuantizado pensado para ComfyUI.

La conversión aplica W4A8 ConvRot a las 224 matrices de peso de atención y MLP repartidas en 32 bloques del transformer (6,98B de parámetros cuantizados), usando la herramienta `quant_int8_convrot.py` de Comfy-Org con `--w4a8`, `--group-size 16` y `--min-gemm 256`. El resultado ocupa 3,91 GiB (4.203.415.840 bytes), aproximadamente el 29,5 % del transformer BF16 y cerca del 54 % de la build oficial INT8 ConvRot.

Es relevante ahora porque reduce de forma drástica el peso en disco del transformer de un modelo de generación y edición de imagen de la familia Qwen-Image 2.1, a costa de una pérdida de reconstrucción de pesos del 7,31 % en error relativo medio. El artefacto incluye únicamente el transformer: el codificador de texto, el procesador y el VAE deben obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de Qwen-Image-2.1, 32 bloques, con atención y MLP por bloque; cuantización W4A8 ConvRot |
| Parametros totales | No disponible para el transformer completo en BF16; 6,98B de parámetros cuantizados en las 224 capas W4A8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 ConvRot nativo de ComfyUI (`asym_w4a8_int8`), `group_size: 16`, `convrot_groupsize: 256`; 73 tensores restantes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License Agreement (`qwen-research`, categoría `other`); uso no comercial e investigación, comercial con licencia aparte |
| Formato de pesos | safetensors de ComfyUI, un único archivo `qwen-image-2.1-step90000-W4A8-ConvRot-comfy.safetensors` (3,91 GiB, 1193 tensores) |

## Arquitectura y entrenamiento

El componente cuantizado es el transformer de difusión de Qwen-Image-2.1, con 32 bloques. Se han cuantizado 224 matrices: en cada bloque, `attn.to_q`, `attn.to_k`, `attn.to_v` y `attn.to_out.0` (4096 × 4096), `img_mlp.gate_layer` y `img_mlp.proj` (12288 × 4096) e `img_mlp.out` (4096 × 12288). Todas ellas usan W4A8 ConvRot con groupsize 256. El layout resultante son 1193 tensores: 224 capas × 5 tensores (`weight` empaquetado I8, `weight_s_rel` F8_E4M3, `weight_s_channel` F32, `weight_codebook` F32, `comfy_quant` U8) más 73 tensores BF16 que se mantienen en la precisión original.

No hay entrenamiento nuevo en este artefacto: es una conversión de precisión. El checkpoint de partida es el paso 90000 de ChatR Labs, que fusiona un adaptador Omni de rango 128 sobre `Qwen/Qwen-Image-2.1` a fuerza LoRA 1.0. El transformer BF16 original pesa 13,25 GiB y tiene 297 tensores (SHA256 `97b3ad25796fc4b7d5e2572ffb3bd8560e3c343d79623e2711fabe9ebcf3cfe3`); la conversión se hizo con `Comfy-Org/comfy-model-tools`, `quant_int8_convrot.py`, commit `0888f980c2300daddfc417a30f8b4a54308e4f03`. El archivo de salida tiene SHA256 `d44d7ac82131f0c535961e5226b98a9e832ebdfb62e603c007924004bf20850f`. No se detallan datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a imagen dentro de ComfyUI mediante el nodo Load Diffusion Model con el transformer cuantizado.
- Edición de imagen mediante la ruta nativa de condicionamiento por imagen de referencia de Qwen-Image-2.1 (modo edit del Text Encoder), aunque no ha sido probada con este checkpoint W4A8.
- Soporte del pipeline `text-to-image` declarado en el repositorio.
- Uso con los LoRA Turbo de 8 y 4 pasos documentados por ChatR Labs para la familia, con compatibilidad no verificada en esta cuantización.
- Ejecución con caché KV activada y ajustes recomendados del modelo no Turbo: 35 pasos, CFG real 5.0, sampler `er_sde` con scheduler `simple`, prompt negativo de un espacio y salida de 768 × 1152 o 1024 × 1024.
- No dispone de datos sobre capacidades multilingües, tool calling, agentes, visión o audio; no constan en la información disponible.

## Casos de uso

- Generación de imágenes en local con ComfyUI: cargar el safetensors en `ComfyUI/models/diffusion_models/`, usar `weight_dtype: default` y los ajustes recomendados (35 pasos, CFG 5.0, `er_sde`/`simple`) para obtener imágenes de 768 × 1152 o 1024 × 1024 con un transformer de 3,91 GiB en lugar de 13,25 GiB.
- Prototipado de flujos de imagen en equipos con VRAM limitada: el peso reducido del transformer permite encajar el modelo en GPUs de consumo junto a un codificador de texto y un VAE separados, aunque no se han publicado mediciones de memoria pico.
- Experimentación con edición de imágenes en ComfyUI: la ruta de condicionamiento por imagen de referencia de Qwen-Image-2.1 está documentada, pero la edición con este artefacto W4A8 no está probada, por lo que sirve para validación interna y no para producción.
- Investigación sobre cuantización W4A8 ConvRot: el artefacto permite reproducir y auditar la conversión (224/224 capas con `comfy_quant` válido, 0 claves faltantes, 0 escalas no finitas) y comparar el error de reconstrucción del 7,31 % frente al BF16.
- Evaluación de pipelines de imagen con herramientas Comfy-Org: encaja en entornos que ya usan `comfy-kitchen` 0.2.44 o superior (mínimo 0.2.42 para el layout W4A8) y quieren medir el impacto de la cuantización en calidad visual.
- Pruebas de compatibilidad con LoRA Turbo de 8 y 4 pasos: el autor documenta los LoRA para la familia, y este checkpoint puede usarse para comprobar si la cuantización W4A8 los soporta, con resultados aún no publicados.
- Base para derivar variantes: al estar bajo licencia de investigación, puede servir como punto de partida para cuantizaciones alternativas o validaciones de precisión en entornos no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Solo se conoce el tamaño del transformer en disco (3,91 GiB). El codificador de texto, el VAE y la caché KV se cargan aparte y no se han medido.
- GPU recomendadas: no disponible; no hay pruebas publicadas para A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: no confirmado. El tamaño de 3,91 GiB del transformer es compatible con GPUs de consumo de 12-24 GB si el resto de componentes encajan, pero no se ha evaluado la memoria pico.
- Opciones de despliegue: exclusivamente ComfyUI con `comfy-kitchen` 0.2.44 (mínimo 0.2.42 para el layout W4A8) y soporte de `asym_w4a8_int8`. No está pensado para carga directa con `from_pretrained` de Diffusers.
- Latencia y throughput: no disponibles. Tampoco se ha medido la calidad visual, la adherencia al prompt ni el comportamiento con diátesis.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j0eyhu/Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot | 6,98B cuantizados (3,91 GiB) | No disponible | Sin evaluación de imagen; error de reconstrucción 7,31 % | Qwen Research (no comercial) | Hugging Face, 0 descargas, 0 likes |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized (base BF16) | Transformer BF16 de 13,25 GiB, 297 tensores | No disponible | Benchmarks publicados por ChatR Labs sobre BF16 y otras builds, no sobre esta cuantización | Qwen Research | Hugging Face |
| Qwen/Qwen-Image-2.1 (modelo original) | No disponible | No disponible | No disponible en la información proporcionada | Licencia Qwen | Hugging Face |
| Build oficial INT8 ConvRot de Comfy-Org | No disponible | No disponible | No disponible; el W4A8 ocupa ~54 % de su tamaño | No disponible | Componentes Comfy-Org |

## Limitaciones y advertencias

- No se ha ejecutado ningún extremo a extremo en ComfyUI: ni generación texto-imagen ni edición de imagen. La calidad visual, la adherencia al prompt y la calidad de edición no están evaluadas.
- El error relativo del 7,31 % (mínimo 7,291 %, máximo 7,317 %, coseno ≈ 1,000) mide la reconstrucción de pesos frente al BF16, no una comparación controlada de calidad de imagen.
- Los benchmarks publicados por ChatR Labs corresponden al modelo BF16 y a otras builds, no a esta cuantización W4A8.
- La compatibilidad con los LoRA Turbo de 8 y 4 pasos documentados por ChatR Labs no está probada.
- El artefacto incluye solo el transformer; sin codificador de texto, procesador y VAE compatibles de Qwen-Image-2.1 no produce imágenes.
- Requiere una versión de ComfyUI y `comfy-kitchen` con soporte nativo para `asym_w4a8_int8` (mínimo 0.2.42); no se asume soporte en cargadores antiguos ni en Diffusers directo.
- Licencia Qwen Research: permite uso no comercial e investigación; el uso comercial exige licencia separada del licenciante original.
- El origen "Uncensored" del checkpoint de partida puede implicar menos filtros de contenido; no hay documentación sobre sesgos, idiomas o riesgo de alucinación en la información disponible.
- Repositorio sin descargas ni likes y creado y actualizado el mismo día (17 de diciembre de 2026), sin señales de validación comunitaria.

## Enlaces

- Repositorio: https://huggingface.co/j0eyhu/Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot
- Modelo base cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Licencia: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/raw/main/LICENSE
- Aviso de atribución: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/Notice
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Herramienta de conversión: https://github.com/Comfy-Org/comfy-model-tools

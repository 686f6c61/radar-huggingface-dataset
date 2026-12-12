# beycanai/Qwen-LLM

## Resumen

Qwen-LLM es un repositorio de conversión y empaquetado de codificadores de texto (text encoders) de la familia Qwen para su uso en ComfyUI, publicado por el usuario beycanai. No se trata de un modelo entrenado desde cero, sino de una colección de 13 archivos en formato single-file safetensors que recoge los modelos Qwen3.5-4B, Qwen3.5-9B, Qwen3-VL-8B y Qwen3.8-27B en precisiones BF16, INT8 ConvRot y W4A8, junto con variantes "abliterated" (sin censura) de Qwen3.5-9B y Qwen3-VL-8B.

El propósito es facilitar el despliegue de estos codificadores en flujos de trabajo de ComfyUI: los archivos INT8 ConvRot reducen el uso de VRAM de 18-19,5 GB (BF16) a unos 10 GB, y la variante W4A8 rebaja aún más el peso para GPUs con compute capability 8.0 o superior. Los modelos base son desarrollados por el equipo Qwen (Alibaba), y este repositorio solo realiza conversiones, fusiones de shards y re-subidas de archivos ya publicados, todo bajo licencia Apache-2.0.

La relevancia actual radica en que ComfyUI se ha convertido en el estándar de facto para pipelines de generación de imagen y vídeo, y estos codificadores Qwen se emplean como text encoders en modelos como Qwen-Image. Disponer de versiones cuantizadas verificadas contra las referencias de Comfy-Org simplifica el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, Qwen3-VL y Qwen3.8); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 4B, 8B, 9B y 27B segun la variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 ConvRot, W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: agrupa conversiones y re-subidas de pesos de la familia Qwen. Los modelos base son Qwen3.5-4B, Qwen3.5-9B, Qwen3-VL-8B-Instruct y Qwen3.8-27B, desarrollados por el equipo Qwen. La model card menciona tensores `mtp.*` correspondientes a una cabeza de predicción multi-token (MTP), que ComfyUI activa para decodificación especulativa cuando detecta `mtp.fc.weight`. También aparecen tensores `linear_attn.A_log` y `linear_attn.norm.weight`, lo que sugiere componentes de atención lineal en la arquitectura, aunque la model card no detalla la composición completa.

Las conversiones propias aplican una receta INT8 ConvRot documentada en el repositorio, con verificación frente a las referencias de Comfy-Org. Se preservan los tensores MTP en BF16 (la referencia no incluye regla para ellos) y se mantienen `linear_attn.A_log` y `linear_attn.norm.weight` en F32, a diferencia de la referencia que los almacena en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Generación de texto y codificación de prompts para pipelines de difusión en ComfyUI.
- Procesamiento multimodal en las variantes Qwen3-VL-8B (visión-lenguaje).
- Variantes "abliterated" (Qwen3.5-9B y Qwen3-VL-8B Heretic 1.3.0) sin los rechazos habituales del modelo alineado.
- Decodificación especulativa mediante la cabeza MTP presente en los pesos de Qwen3.5-9B.
- Cuantización INT8 ConvRot compatible con comfy-kitchen para reducir VRAM.
- Cuantización W4A8 para Qwen3.8-27B en GPUs con compute capability 8.0 o superior.
- Detección automática de arquitectura por parte de ComfyUI a partir de los pesos.

## Casos de uso

- Codificador de texto en flujos Qwen-Image dentro de ComfyUI: se carga con el nodo `CLIPLoader` seleccionando el tipo `qwen_image`, y el modelo proporciona los embeddings de prompt que alimentan el pipeline de difusión.
- Despliegue en GPUs de consumo: la variante INT8 ConvRot de Qwen3.5-9B ocupa unos 10 GB de VRAM frente a 18-19,5 GB en BF16, lo que permite ejecutarla en tarjetas de 12-16 GB.
- Flujos con entrada de imagen: Qwen3-VL-8B-Instruct actúa como codificador multimodal para pipelines que requieren comprensión de imagen y texto.
- Experimentación sin restricciones de alineación: las variantes abliterated permiten probar generaciones que el modelo alineado rechazaría, útil en investigación sobre comportamiento de modelos.
- Reducción de huella en servidores: Qwen3.8-27B en W4A8 (17,3 GB) o INT8 ConvRot (29,6 GB) permite servir el modelo grande en GPUs de 24-32 GB en lugar de requerir BF16 (55,6 GB).
- Verificación de integridad en producción: los sha256 publicados permiten validar que los pesos desplegados coinciden con los originales, útil en pipelines reproducibles.
- Integración en nodos personalizados: los archivos single-file simplifican la carga desde código propio sin gestionar shards múltiples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (según la model card): Qwen3.5-9B y Qwen3-VL-8B en INT8 ConvRot usan unos 10 GB; sus equivalentes BF16, entre 18 y 19,5 GB.
- Qwen3.5-4B: 9,3 GB en BF16 y 4,8 GB en INT8 ConvRot (según tamaño de archivo).
- Qwen3.8-27B: 55,6 GB en BF16, 29,6 GB en INT8 ConvRot y 17,3 GB en W4A8.
- GPU recomendadas: no especificadas en la información disponible; W4A8 exige compute capability 8.0 o superior (Ampere en adelante, p. ej. RTX 30xx/40xx, A100, H100).
- Cabe en GPU de consumo: las variantes INT8 de 4B y 9B/8B sí; Qwen3.8-27B en W4A8 es ajustado para tarjetas de 24 GB.
- Opciones de despliegue: ComfyUI con comfy-kitchen (soporte INT8 ConvRot y W4A8); otros runners no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-LLM (este repo) | 4B / 8B / 9B / 27B | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (original) | 9B | no disponible | Apache-2.0 | Hugging Face oficial |
| Comfy-Org/Qwen3.5 | 9B | no disponible | Apache-2.0 | Hugging Face |
| DreamFast/Qwen3-VL-8B-Heretic-1.3.0 | 8B | no disponible | Apache-2.0 | Hugging Face |

Las diferencias principales frente a los originales son el empaquetado single-file para ComfyUI y las cuantizaciones INT8 ConvRot y W4A8; el rendimiento en benchmarks no está documentado en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: es un repositorio de conversiones y re-subidas; la calidad depende de los modelos base de Qwen.
- Las variantes abliterated eliminan los rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino; no son adecuadas para producción orientada al usuario sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje base; no cuantificado en la información disponible.
- Los archivos INT8 ConvRot requieren una versión reciente de ComfyUI con soporte de comfy-kitchen; W4A8 exige GPU con compute capability 8.0 o superior.
- Los tensores MTP se conservan en BF16 porque la referencia de Comfy-Org no define regla para ellos; posibles diferencias de comportamiento en decodificación especulativa no verificadas.
- Idiomas soportados no documentados en la información disponible.
- Repositorio con 0 descargas: sin validación comunitaria amplia.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los modelos base deben verificarse en sus repositorios originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/Qwen-LLM
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Comfy-Org/Qwen3.5: https://huggingface.co/Comfy-Org/Qwen3.5
- Modelo base abliterated: https://huggingface.co/wangzhang/Qwen3.5-9B-abliterated
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Qwen3-VL-8B-Heretic-1.3.0: https://huggingface.co/DreamFast/Qwen3-VL-8B-Heretic-1.3.0
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B

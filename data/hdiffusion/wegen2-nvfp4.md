# HDiffusion/WeGen2-NVFP4

## Resumen

WeGen2-NVFP4 es una conversión cuantizada del modelo WeGen2 de GrayShine, un modelo de generación y edición de imágenes en espacio de píxeles con arquitectura de mezcla de expertos (MoE), desarrollado originalmente por WeChat Vision (Tencent) junto con SJTU y MMLab @ SIAT. La conversión, realizada por HDiffusion, transforma los 49 shards BF16 originales (123 GB) en un único archivo safetensors de 39,6 GB cuantizando únicamente los expertos enrutados a NVFP4 y manteniendo el resto de componentes en BF16.

El modelo resuelve tareas de text-to-image e image-editing operando directamente en espacio de píxeles, lo que evita la dependencia de un VAE o un tokenizador latente. Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware más modesto gracias a la reducción de peso de 123 GB a 39,6 GB, aunque el propio autor advierte que la conversión es bastante lossy y que está pensada exclusivamente para el backend comfyui-backend-but-rust.

La ficha describe la conversión NVFP4; los datos de arquitectura, entrenamiento y benchmarks del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) en espacio de píxeles, con patchify/unpatchify convolucional, time embedder y proyecciones AttnRes |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados: U8 con dos valores E2M1 por byte, escala F8_E4M3 por bloque de 16 columnas y escala F32 por experto); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (unspecified-upstream; el repositorio original no declara licencia para los pesos) |
| Formato de pesos | safetensors (un único archivo de 39,6 GB con pesos, tokenizer y patchify/unpatchify) |

## Arquitectura y entrenamiento

El modelo base WeGen2 emplea una arquitectura de mezcla de expertos (MoE) que opera en espacio de píxeles, con módulos de patchify y unpatchify convolucionales, un time embedder y proyecciones AttnRes. La conversión NVFP4 cuantiza exclusivamente los expertos enrutados de las capas `language_model.model.layers.N.mlp_{und,gen}.experts.{gate_up_proj,down_proj}`, que se almacenan como tensores U8 `[E, N, K/2]` con dos valores E2M1 por byte (el elemento 2i en el nibble bajo). Cada bloque de 16 valores tiene una escala F8_E4M3 `[E, N, K/16]` en orden de filas, y cada experto tiene una escala F32 `[E]` adicional; el valor reconstruido es `e2m1 * f32(e4m3) * scale_2[e]`. La escala de cada bloque se elige entre 12 candidatos iguales o inferiores a su máximo absoluto minimizando el error cuadrático.

El resto de componentes (atención, expertos compartidos, routers, normalizaciones, proyecciones AttnRes, embeddings, `lm_head`, convoluciones de patchify, `llm2pixel` y time embedder) se conservan en BF16 con los nombres originales. Los metadatos `__metadata__` incluyen `wegen2` (formato `wegen2-nvfp4-v1`) y `config` (el `config.json` original). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en espacio de píxeles.
- Edición de imágenes (image-editing).
- Arquitectura MoE con expertos enrutados y expertos compartidos.
- Incluye tokenizer de texto, patchify y unpatchify en el mismo archivo safetensors.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de imágenes en pipelines de diseño gráfico: el modelo produce imágenes directamente en espacio de píxeles, lo que simplifica el pipeline al eliminar la necesidad de decodificar latentes con un VAE.
- Edición de imágenes en herramientas de retoque: la capacidad de image-editing permite modificar imágenes existentes mediante instrucciones textuales, integrándose en flujos de trabajo de edición asistida.
- Prototipado de modelos MoE cuantizados: sirve como referencia para evaluar el impacto de la cuantización NVFP4 en un MoE de gran tamaño, comparando la salida con el modelo base BF16.
- Investigación en generación en espacio de píxeles: permite reproducir y experimentar con la arquitectura WeGen2 en entornos con menos VRAM que la requerida por los 123 GB originales.
- Integración en comfyui-backend-but-rust: es el único backend soportado según el autor, por lo que su uso principal es dentro de ese ecosistema de nodos de ComfyUI.
- Evaluación de pérdida de calidad por cuantización: el propio autor indica que la conversión es lossy, por lo que puede usarse para medir la degradación frente a alternativas como FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo pesa 39,6 GB, por lo que se necesita al menos esa cantidad de VRAM o memoria unificada para cargarlo completo, más el espacio de activaciones.
- GPU recomendadas: no disponible; por el tamaño del archivo, se requiere una GPU con 48 GB o más (A100 80GB, H100, RTX 6000 Ada) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos; solo sería posible con offloading o en GPUs de 48 GB como la RTX 6000 Ada.
- Opciones de despliegue: exclusivamente comfyui-backend-but-rust según el autor; no hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La conversión es descrita por el autor como "quite lossy"; una cuantización FP8 o intermedia probablemente daría mejor calidad.
- El formato solo es compatible con comfyui-backend-but-rust; otros backends no lo soportan.
- El repositorio original no declara licencia para los pesos de WeGen2; es necesario contactar con los autores antes de cualquier uso que requiera licencia.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- El modelo base tiene 123 GB en BF16; la versión cuantizada sigue siendo grande (39,6 GB) y requiere hardware de gama alta.
- La cuantización afecta solo a los expertos enrutados; el resto permanece en BF16, por lo que la reducción de tamaño es parcial.

## Enlaces

- Hugging Face: https://huggingface.co/HDiffusion/WeGen2-NVFP4
- Modelo base: https://huggingface.co/GrayShine/WeGen2
- Paper: https://arxiv.org/abs/2612.01618
- Paper en Hugging Face: https://huggingface.co/papers/2612.01618
- Project page: https://wechatcv.github.io/WeGen2/
- Código: https://github.com/WeChatCV/WeGen2
- Backend: https://github.com/BetaDoggo/comfyui-backend-but-rust

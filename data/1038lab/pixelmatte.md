# 1038lab/PixelMatte

## Resumen

PixelMatte es un modelo de matting de imagen (extraccion de canal alfa y eliminacion de fondo) basado en un Diffusion Transformer en espacio de pixeles, desarrollado originalmente por WhiteYC y publicado bajo el repositorio WhiteYC/PixelMatte. Esta ficha concreta corresponde al repositorio 1038lab/PixelMatte, que redistribuye el modelo en checkpoints FP8 de archivo unico y autocontenidos, empaquetados especificamente para el nodo ComfyUI-RMBG.

El repositorio incluye dos variantes cuantizadas: una de 7B orientada a resolucion de 1024 px (pixelmatte_prx_7b_fp8.safetensors, 6,60 GB) y otra de 8B orientada a 2048 px (pixelmatte_hidream_8b_fp8.safetensors, 6,55 GB). Ambas reducen el peso entre un 49,5 % y un 53,8 % respecto a BF16 manteniendo una calidad media de 31,54-31,56 dB de SQNR.

Su relevancia practica radica en que permite ejecutar un modelo de matting de alta fidelidad en flujos de trabajo de ComfyUI con un unico archivo safetensors, sin ficheros auxiliares, conservando en precision original las capas criticas para el detalle fino (pelo, cristal semitransparente). La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer en espacio de pixeles (con HighPassRefiner de resolucion completa, LayerShift y embedders de timestep/resolucion) |
| Parametros totales | 7B (variante PRX) / 8B (variante HiDream); numero exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP8 per-channel scaled (float8_e4m3fn con weight_scale en F32); pesos BF16/FP32 sin cuantizar en capas criticas |
| Idiomas soportados | no disponibles (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo unico autocontenido con config en __metadata__) |

Detalles adicionales de los checkpoints:

| Checkpoint | Tamano | Tamano BF16 original | Reduccion | Resolucion | SQNR medio |
|---|---|---|---|---|---|
| pixelmatte_prx_7b_fp8.safetensors | 6,60 GB | 13,05 GB | -49,5 % | 1024 px | 31,54 dB |
| pixelmatte_hidream_8b_fp8.safetensors | 6,55 GB | 14,17 GB | -53,8 % | 2048 px | 31,56 dB |

## Arquitectura y entrenamiento

PixelMatte emplea un Diffusion Transformer que opera directamente en espacio de pixeles para predecir el canal alfa (matte). La arquitectura incluye un HighPassRefiner a resolucion completa, mecanismos LayerShift y embedders de timestep y resolucion. En esta version redistribuida, solo se cuantizan a FP8 las capas nn.Linear de los bloques Transformer (168 capas en PRX-7B y 252 en HiDream-8B); los patch embedders, cabezas de salida, embedders de timestep/resolucion, capas de normalizacion, LayerShift y el HighPassRefiner completo permanecen en BF16/FP32 para preservar el detalle de pelo y vidrio semitransparente.

En la variante HiDream-8B se aplica un pruning de vocabulario sin perdida: la tabla embed_tokens de 151.936 tokens (1,16 GB) se recorta a los 19 prompt_ids fijos usados en inferencia (prompt_embeds, 152 KB) con diferencia matematica nula. Cada safetensors incrusta su config JSON en __metadata__["config"], junto con refiner, layer_shift y prompt_embeds. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se uso RLHF/DPO.

## Capacidades

- Matting de imagen de alta fidelidad: extraccion de canal alfa y eliminacion de fondo.
- Preservacion de detalles finos como pelo y objetos semitransparentes (vidrio), gracias a mantener en BF16/FP32 las capas criticas.
- Inferencia a 1024 px (variante PRX-7B) y a 2048 px (variante HiDream-8B).
- Integracion nativa con ComfyUI mediante el nodo ComfyUI-RMBG.
- Carga en un unico archivo safetensors autocontenido, sin ficheros auxiliares.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo exclusivamente de vision/matting.
- Capacidades multilingues: no aplica (modelo de imagen).

## Casos de uso

- Eliminacion de fondo en produccion grafica: el modelo genera un matte alfa de alta calidad a 1024 o 2048 px, adecuado para catalogos de producto y material de marketing donde se requiere recorte limpio de bordes.
- Recorte de pelo y figuras humanas: al conservar en BF16/FP32 el HighPassRefiner y las capas de normalizacion, mantiene el detalle de mechones de pelo y bordes suaves, un caso historicamente problematico en matting.
- Objetos semitransparentes (vidrio, cristal): la precision preservada en capas criticas permite obtener alfas realistas en superficies con transparencia parcial.
- Flujos de trabajo en ComfyUI: al estar empaquetado para ComfyUI-RMBG en un unico safetensors, se integra directamente en pipelines de nodos para automatizar recortes por lotes.
- Previsualizacion y composicion en VFX: la variante HiDream-8B a 2048 px sirve para generar mates de mayor resolucion destinados a composicion de imagen.
- Despliegue en entornos con VRAM limitada: los checkpoints FP8 de ~6,6 GB permiten ejecutar el modelo donde la version BF16 (~13-14 GB) no cabria, manteniendo 31,5 dB de SQNR.
- Automatizacion de catalogos de e-commerce: procesamiento por lotes de imagenes de producto para generar fondos transparentes de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad proporcionados son los valores de SQNR medio de la cuantizacion:

| Checkpoint | SQNR medio |
|---|---|
| pixelmatte_prx_7b_fp8.safetensors | 31,54 dB |
| pixelmatte_hidream_8b_fp8.safetensors | 31,56 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints pesan 6,60 GB (PRX-7B) y 6,55 GB (HiDream-8B) en FP8; se necesita VRAM adicional para activaciones y el HighPassRefiner a resolucion completa, por lo que el requisito real es superior al peso del archivo (cifra exacta no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de los pesos, GPUs con 12-16 GB o mas de VRAM son el rango razonable, aunque no se especifica oficialmente.
- Cabe en GPU consumer: previsiblemente si en GPUs de gama alta con suficiente VRAM (modelo concreto no disponible).
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-RMBG; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, la version BF16 original (WhiteYC/PixelMatte) es la alternativa directa: misma arquitectura, mayor peso (13,05 GB en PRX-7B y 14,17 GB en HiDream-8B) frente a los 6,60 GB y 6,55 GB de esta redistribucion FP8.

| Modelo | Parametros | Resolucion | Peso | Licencia |
|---|---|---|---|---|
| 1038lab/PixelMatte PRX-7B FP8 | 7B | 1024 px | 6,60 GB | Apache-2.0 |
| 1038lab/PixelMatte HiDream-8B FP8 | 8B | 2048 px | 6,55 GB | Apache-2.0 |
| WhiteYC/PixelMatte (BF16 original) | 7B / 8B | 1024 / 2048 px | 13,05 / 14,17 GB | Apache-2.0 |

## Limitaciones y advertencias

- Es un modelo de matting de imagen, no un modelo de lenguaje: no genera texto, codigo ni soporta tool calling o agentes.
- La cuantizacion FP8 introduce una perdida medida de 31,54-31,56 dB de SQNR; aunque las capas criticas se mantienen en BF16/FP32, existe una diferencia respecto al modelo original en BF16.
- La variante HiDream-8B usa un pruning de vocabulario a 19 prompt_ids fijos: no admite prompts de texto arbitrarios en esa variante.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual ni limitaciones de idioma (no aplica).
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar el cumplimiento de atribucion al proyecto original WhiteYC/PixelMatte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una redistribucion reciente y no cuenta con validacion comunitaria.
- No se han publicado benchmarks de calidad de matting (por ejemplo, metricas SAD, MSE o Grad/Conn) en la informacion disponible.
- Requiere el nodo ComfyUI-RMBG para su uso previsto; no se documenta compatibilidad con otros entornos de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1038lab/PixelMatte
- Checkpoint PRX-7B FP8: https://huggingface.co/1038lab/PixelMatte/resolve/main/pixelmatte_prx_7b_fp8.safetensors
- Checkpoint HiDream-8B FP8: https://huggingface.co/1038lab/PixelMatte/resolve/main/pixelmatte_hidream_8b_fp8.safetensors
- Modelo base: https://huggingface.co/WhiteYC/PixelMatte
- Repositorio GitHub original: https://github.com/White-YC/pixelmatte
- Nodo ComfyUI-RMBG: https://github.com/1038lab/ComfyUI-RMBG

# LokkenJP/10Eros_Max_optimized_w4a8_exp_learned

## Resumen

10Eros_Max_optimized_w4a8_exp_learned es una cuantización de precisión mixta del modelo de generación de vídeo-audio TenStrip/10Eros-Max (familia MiniMax H3), publicada por el usuario LokkenJP. El modelo base es un transformer de difusión de la variante Ref2VA (referencia a vídeo y audio) con comportamiento Turbo de ocho pasos, capaz de generar vídeo y audio a partir de texto, una imagen inicial o medios de referencia.

La aportación de esta ficha no es la arquitectura original, sino el proceso de cuantización: el autor ajustó los pesos empaquetados (W4/W6/W3 + activaciones INT8, con refinador de tokens) para reproducir las salidas de capa del modelo BF16 original, mediante un método "activation-aware" con rotación de convoluciones. Se ofrecen cuatro niveles de compresión (Micro, Compact, HQ y Ultra) que cubren desde 9,995 GB hasta 22,89 GB en disco, lo que permite ajustar el compromiso entre fidelidad y VRAM disponible.

Es relevante ahora por su adopción masiva (más de 314.000 descargas y 207 me gusta) y por incluir flujos de trabajo de ComfyUI y encoders de texto Qwen3-VL complementarios, lo que facilita el despliegue local frente al modelo original en BF16. El contenido es explícitamente para adultos y la licencia es la MiniMax H3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (familia MiniMax H3, variante Ref2VA) para generacion de video y audio |
| Parametros totales | no disponible (el autor no publica el recuento; el repo completo ocupa 486 GB) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisio mixta: W3, W4, W5, W6 e INT8 con activaciones INT8 y refinador de tokens; mapa de cuantizacion JSON incluido |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta "other") |
| Formato de pesos | safetensors (checkpoints individuales por nivel: Micro, Compact, HQ, Ultra) |

Niveles disponibles (tamano decimal en disco):

| Nivel | Tamano | Precision | Refinador |
|---|---:|---|---|
| Micro | 9,995 GB | W3, W4, W5 | W5 |
| Compact | 13,99 GB | W4, W6, INT8 | Compartido con HQ |
| HQ (recomendado) | 17,92 GB | W6 e INT8 | INT8 |
| Ultra | 22,89 GB | INT8 aprendido en bloques centrales, BF16 en extremos | BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion perteneciente a la familia MiniMax H3, en su variante Ref2VA (referencia a vídeo y audio) con la modificación "Orthfix" de TenStrip sobre ErosMax v1. Genera vídeo y audio simultáneamente condicionado por un texto, una imagen inicial o material de referencia, y conserva el comportamiento Turbo de ocho pasos del modelo base. La cadena completa requiere un encoder de texto Qwen3-VL, VAE y un upscaler latente, todos descargados por separado.

El trabajo de LokkenJP consistió en cuantizar el transformer BF16 para ComfyUI y ajustar los pesos empaquetados para reproducir las salidas de capa del original, empleando un método activation-aware con rotación de convoluciones (tag "convrot"). Hay cuatro variantes con distinto reparto de precisión por bloque: Ultra conserva BF16 en los extremos y en el refinador con INT8 aprendido en los bloques intermedios (menor error medido); Micro aplica W3/W4/W5 con refinador W5 y mayor pérdida de calidad. No se publican datos sobre el dataset de entrenamiento del modelo base ni sobre uso de RLHF/DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video) y de imagen + texto (image-text-to-video).
- Generacion guiada por medios de referencia (Ref2VA): imagenes o clips de referencia.
- Generacion simultanea de audio junto con el video.
- Continuacion de clips (clip continuation).
- Comportamiento Turbo de ocho pasos, adecuado para inferencia rapida en ComfyUI.
- Compatibilidad con encoders de texto Qwen3-VL (tiers Compact y HQ) mezclables con los del transformer.
- Contenido explicito para adultos (etiqueta "not-for-all-audiences").
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues especificas.

## Casos de uso

- Generacion de escenas de video con audio en pipelines creativos locales: el modelo produce video y audio en ocho pasos Turbo, por lo que se integra en flujos de ComfyUI con el checkpoint HQ (17,92 GB) en una GPU de 24 GB.
- Continuacion de clips existentes: la capacidad de clip continuation permite extender tomas sin volver a generar desde cero, util en edicion de video generativo.
- Video guiado por imagen de referencia: image-to-video con una imagen inicial permite animar storyboards o fotos fijas para prototipado de escenas.
- Generacion con referencias visuales multiples: la variante Ref2VA admite material de referencia y el encoder Qwen3-VL HQ para prompts complejos con varias referencias.
- Despliegue con VRAM reducida: el tier Micro (9,995 GB) y Compact (13,99 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, a cambio de mayor error de reconstruccion.
- Prototipado rapido en investigacion de difusion de video: los mapas de cuantizacion JSON y checkpoints SHA-256 permiten auditar la precision por matriz y reproducir experimentos de cuantizacion.
- Integracion en nodos de ComfyUI para automatizacion de contenido: los flujos JSON de ejemplo y el nodo Lokken VideoTools (2.0.1+) permiten montar grafos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona cualitativamente el error de reconstruccion (Ultra con menor error medido, HQ como punto de partida recomendado, Micro con mayor compromiso de calidad) sin cifras publicadas.

## Requisitos de hardware

- VRAM en disco por checkpoint: Micro 9,995 GB, Compact 13,99 GB, HQ 17,92 GB y Ultra 22,89 GB; la VRAM real depende de resolucion, duracion, offloading y otros modelos cargados.
- Encoder de texto Qwen3-VL, VAE y upscaler latente LBH son descargas adicionales que suman requisitos de memoria.
- GPU de gama alta (24 GB o mas, como RTX 4090) recomendadas para HQ y Ultra; GPUs de 12-16 GB pueden usar Micro o Compact con offloading.
- Opciones de despliegue: ComfyUI (entorno principal soportado, con Comfy Kitchen actualizado), nodo Lokken VideoTools 2.0.1+, nodos LBH de upscaler latente. No se mencionan vLLM, llama.cpp u Ollama (no aplicables a un diffusion transformer).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10Eros_Max_optimized_w4a8_exp_learned | Cuantizacion W3-W6/INT8 de MiniMax H3 Ref2VA | 9,995-22,89 GB | Turbo de 8 pasos | MiniMax H3 Community License | Hugging Face (314.001 descargas) |
| TenStrip/10Eros-Max (base) | Transformer BF16 original | no disponible | Turbo de 8 pasos | no disponible | Hugging Face |
| TenStrip/10Eros-Max variantes Orthfix | Subvariantes BF16 | no disponible | Turbo de 8 pasos | no disponible | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de datos comparativos de benchmarks ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera contenido explicito para adultos; etiqueta "not-for-all-audiences".
- La licencia MiniMax H3 Community License Agreement impone restricciones de uso que deben revisarse antes de cualquier despliegue comercial.
- El modelo es una cuantizacion: existen perdidas frente al BF16 original, especialmente en Micro (W3/W4/W5) y Compact (W4/W6), por lo que puede haber artefactos o degradacion de fidelidad.
- Los pesos estan modificados respecto al modelo base y requieren encoders Qwen3-VL, VAE y upscaler compatibles para funcionar.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Requiere ComfyUI actualizado con Comfy Kitchen correspondiente; versiones desactualizadas pueden fallar al cargar nodos.
- Riesgo de alucinacion visual y de audio propio de los modelos de difusion: no se han publicado evaluaciones cuantitativas.
- El repo completo ocupa 486 GB, aunque solo se necesita un checkpoint transformer.

## Enlaces

- Hugging Face: https://huggingface.co/LokkenJP/10Eros_Max_optimized_w4a8_exp_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Pesos Orthfix del base: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Encoders Qwen3-VL: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Descarga HQ: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_HQ_v2d.safetensors
- Descarga Ultra: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Ultra_v2d.safetensors
- Descarga Compact: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Compact_v2d.safetensors
- Descarga Micro: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Micro_v2d.safetensors
- Resumen tecnico: https://huggingface.co/LokkenJP/10Eros_Max_optimized_w4a8_exp_learned/blob/main/H3_EROSMAX_V1_REF2VA_ORTHFIX_V2D_TECHNICAL_OVERVIEW.md
- Nodo ComfyUI Lokken VideoTools: https://registry.comfy.org/nodes/lokken-videotools
- Nodos upscaler LBH: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

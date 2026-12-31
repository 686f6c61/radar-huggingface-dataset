# LokkenJP/TenEros_Max_optimized_learned

## Resumen

TenEros_Max_optimized_learned es un conjunto de checkpoints cuantizados del transformer de TenStrip/10Eros-Max, un modelo de generación de vídeo (con audio) de la familia MiniMax-H3 ajustado para la tarea image-text-to-video y orientado a contenido para adultos (etiqueta not-for-all-audiences). Lo publica el usuario LokkenJP como cuantización del modelo base: cuatro variantes de tamaño y precisión (HQ, Ultra, Compact y Micro) que reproducen las salidas de capa del transformer original en BF16 y mantienen su comportamiento de Turbo en ocho pasos.

El modelo resuelve un problema muy concreto de despliegue: el transformer original en BF16 ocupa demasiado para ejecutarse cómodamente en ComfyUI con GPUs de consumo, y estas versiones lo reducen a entre 9,995 GB y 22,89 GB en disco mediante cuantizaciones de pesos y activaciones (W3A8 a W6A8 e INT8). Se distribuye con flujos de trabajo de ejemplo que cubren texto a vídeo, imagen inicial, referencias multimedia y continuación de clips, además de un refinador de tokens integrado.

Su relevancia actual se explica por el volumen de adopción del repositorio (314.001 descargas y 207 me gusta en Hugging Face) y por el ecosistema que lo acompaña: codificadores de texto Qwen3-VL cuantizados, nodos de ComfyUI y utilidades de escalado. La licencia es la Minimax-H3 Community License Agreement, no un permiso comercial genérico, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo y audio, familia MiniMax-H3, con refinador de tokens; derivado de TenStrip/10Eros-Max en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8 e INT8 (activation-aware); por variante: HQ (W6 + INT8 + refinador INT8), Ultra (INT8 aprendido en bloques centrales, BF16 en extremos y refinador), Compact (W4, W6 e INT8), Micro (W3, W4 y W5 con refinador W5) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (enlace a https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) |
| Formato de pesos | safetensors, con ficheros complementarios .sha256 y .quantization.json |

## Arquitectura y entrenamiento

Se trata de una cuantización del transformer de TenStrip/10Eros-Max v1 Ref2VA Orthfix, adaptado del modelo base MiniMax-H3. El autor ajustó ("fitted") los pesos empaquetados de cuatro tamaños para reproducir las salidas de capa del transformer original en BF16, es decir, una cuantización consciente de las activaciones y guiada por la reconstrucción de las salidas del modelo de referencia. La variante Ultra mantiene BF16 en ambos extremos de la red y en todo el refinador, mientras que los bloques centrales se cuantizan a INT8; las demás degradan progresivamente hasta W3 en la variante Micro.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del corpus ni sobre fases de RLHF o DPO. La model card sí especifica que el modelo conserva el comportamiento de Turbo en ocho pasos del ajuste original y que el codificador de texto, los VAE y el escalador son descargas separadas, de modo que los pesos cuantizados solo cubren el transformer y su refinador de tokens.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen inicial (image-to-video).
- Generación condicionada por referencias multimedia (ref2va) y continuación de clips existentes.
- Generación conjunta de vídeo y audio guiada por texto, imagen o referencias.
- Inferencia en ocho pasos con el comportamiento Turbo del ajuste original.
- Integración en ComfyUI mediante flujos de trabajo JSON de ejemplo y nodos de Lokken VideoTools.
- Compatibilidad libre entre los distintos niveles del transformer y los codificadores de texto Qwen3-VL cuantizados del mismo autor.
- Capacidad declarada de generar contenido sexual explícito de adultos, heredada del modelo base.
- No se documentan soporte de tool calling, agentes, razonamiento multi-paso ni multimodalidad textual más allá del condicionamiento de vídeo.

## Casos de uso

- Producción de vídeo de cierta duración en ComfyUI: el editor carga la variante HQ (17,92 GB) y un codificador de texto compacto, ajusta el grafo y genera clips en ocho pasos, aprovechando que los pesos ajustados reproducen las salidas de capa del BF16 original.
- Vídeo desde una imagen fija para redes sociales y publicidad: el soporte de image-to-video permite animar una instantánea como composición inicial, con la variante Compact (13,99 GB) si la VRAM es limitada.
- Continuación de clips existentes: el modelo acepta referencias y planos previos, útil para alargar escenas o mantener continuidad visual entre tomas.
- Vídeo con audio sincronizado: la generación conjunta de imagen y sonido evita pasar por herramientas externas de doblaje o efectos, adecuada para piezas breves con voz o ambiente.
- Prototipado en GPUs de consumo: la variante Micro (9,995 GB) permite iterar en máquinas modestas aceptando mayor pérdida de calidad y moviendo después el resultado a HQ para la versión final.
- Experimentación en investigación sobre cuantización activation-aware de transformers de difusión: los mapas .quantization.json registran la precisión de cada matriz cuantizada, lo que permite analizar el impacto de W3, W4 o W6 en la fidelidad de salida.
- Generación de contenido para adultos en entornos privados y con cumplimiento de acceso restringido, dado el etiquetado not-for-all-audiences del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece comparaciones cualitativas entre variantes: Ultra presenta el error medido más bajo, HQ se recomienda como punto de partida para uso diario y Micro conlleva el mayor compromiso de calidad.

## Requisitos de hardware

- Peso de cada checkpoint en disco: HQ 17,92 GB, Ultra 22,89 GB, Compact 13,99 GB y Micro 9,995 GB (GB decimales).
- VRAM de inferencia: no disponible como cifra concreta; la model card indica que depende de la resolución, la duración del clip, el offloading y los demás modelos cargados (codificador de texto, VAE y escalador).
- Los cuatro checkpoints están pensados para ejecutarse en ComfyUI; la documentación menciona el uso de offloading, lo que sugiere que no requieren mantener todos los pesos en VRAM.
- GPU recomendadas: no disponibles de forma explícita en la información proporcionada.
- Despliegue: ComfyUI con Lokken VideoTools 2.0.1 o superior, nodos de escalado de LBH (Comfyui_Minimax_h3_latent_Upscaler) y codificadores de texto Qwen3-VL-H3 optimizados del mismo autor. No hay datos sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TenEros_Max_optimized_learned (HQ) | Cuantizacion W6/INT8 de MiniMax-H3 | 17,92 GB | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| TenStrip/10Eros-Max (base, BF16) | Transformer de difusion original | no disponible | no disponible | no disponible en la informacion | Hugging Face, ComfyUI |
| Variantes Compact y Micro del mismo repo | Cuantizacion W3-W6 | 13,99 GB y 9,995 GB | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |

No se dispone de modelos comparables externos de la misma categoría (image-text-to-video de la familia MiniMax-H3) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está etiquetado not-for-all-audiences y la model card confirma que puede generar contenido sexual explícito; requiere controles de acceso y políticas de uso adecuadas en entornos compartidos.
- La licencia Minimax-H3 Community License Agreement impone condiciones distintas de las licencias abiertas habituales; hay que revisar el texto antes de cualquier uso comercial o redistribución.
- La cuantización degrada la fidelidad: Ultra mantiene el error medido más bajo, mientras que Micro (W3, W4, W5) asume explícitamente el mayor compromiso de calidad.
- Los pesos solo cubren el transformer y su refinador; el codificador de texto, los VAE y el escalador deben descargarse por separado, lo que complica la reproducibilidad exacta de resultados.
- No hay información sobre sesgos, idiomas soportados, alucinaciones o limitaciones de duración y resolución en la documentación disponible.
- El repositorio ocupa 486,0 GB en total; conviene descargar únicamente la variante necesaria mediante ficheros individuales.
- Roadmap o cambios futuros no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint BF16 de referencia: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Codificadores de texto Qwen3-VL-H3: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Checkpoint HQ: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_HQ_v2d.safetensors
- Checkpoint Ultra: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Ultra_v2d.safetensors
- Checkpoint Compact: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Compact_v2d.safetensors
- Checkpoint Micro: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Micro_v2d.safetensors
- Documento tecnico: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/H3_EROSMAX_V1_REF2VA_ORTHFIX_V2D_TECHNICAL_OVERVIEW.md
- Nodos Lokken VideoTools: https://registry.comfy.org/nodes/lokken-videotools
- Escalador de latentes MiniMax-H3 para ComfyUI: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

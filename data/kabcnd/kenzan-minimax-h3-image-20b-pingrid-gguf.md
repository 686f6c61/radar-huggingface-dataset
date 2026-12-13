# kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF

## Resumen

Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF es una cuantización GGUF del modelo de difusión texto-a-imagen MiniMax-H3-Image, publicada por el usuario kabcnd. El modelo base es Comfy-Org/MiniMax-H3-Image, una variante empaquetada para ComfyUI del MiniMax-H3-Image original de MiniMaxAI. La aportación de esta ficha no es un modelo nuevo, sino una compresión extrema con una receta de cuantización por capas ("Pin-Grid") diseñada para ejecutar un pipeline completo de generación de imágenes de aproximadamente 20 000 millones de parámetros en un Mac mini con 16 GB de memoria unificada.

El pipeline consta de tres componentes: un Diffusion Transformer (DiT) de 20,11 mil millones de parámetros y 50 bloques, un codificador de texto y visión basado en Qwen3-VL-32B truncado a 50 capas y un VAE FP16 de 1,09 GiB. El DiT en BF16 ocupa 37,47 GiB y se comprime 4,46 veces hasta 8,40 GiB; el codificador de texto pasa de 25,28 GiB en int8 a 10,46 GiB. La receta mezcla Q2_K, Q3_K, Q4_0, Q5_K, Q8_0 y F32 según la sensibilidad de cada bloque, manteniendo en F32 las normas y las proyecciones adaLN.

Su relevancia actual es práctica: demuestra que un modelo de difusión de escala frontier puede ejecutarse en hardware de consumo Apple Silicon con Metal mediante stable-diffusion.cpp, con velocidades de 7,20 a 8,24 segundos por paso a 1024×1024 y sin errores de memoria. También es compatible con ComfyUI mediante ComfyUI-GGUF, aunque con un rendimiento notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 50 bloques + codificador de texto/vision Qwen3-VL-32B (50 capas) + VAE |
| Parametros totales | 20.113.672.082 (DiT); el codificador de texto Qwen3-VL-32B se distribuye como componente separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pin-Grid mixta: Q2_K, Q3_K, Q4_0, Q5_K, Q8_0, F32 (normas y adaLN) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | GGUF (DiT y text encoder) + safetensors FP16 (VAE) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer de 20,11 mil millones de parámetros organizado en 50 bloques, con proyecciones adaLN y un token refiner. El pipeline se completa con un codificador de texto y visión derivado de Qwen3-VL-32B truncado a 50 capas, que procesa tanto prompts de texto como imágenes de referencia para edición, y un VAE FP16 que decodifica las latentes a píxeles. Esta ficha no documenta el entrenamiento del modelo base: no se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO.

La innovación técnica está en la receta de cuantización Pin-Grid, que asigna precisión de forma no uniforme. En el DiT, el token refiner y la capa final usan Q5_K; los bloques de entrada y salida (0, 1, 48, 49), las atenciones de los bloques 40 a 47 y los mlp.fc2 de mayor magnitud usan Q4_0; los bloques intermedios 20 a 47 usan Q3_K; los MLP tempranos 2 a 19 usan Q2_K; y las normas, adaLN y patch_proj se mantienen en F32. En el codificador de texto se aplica el mismo esquema, con las capas visuales en Q8_0 para preservar la edición de imágenes y los embeddings en Q5_K. El autor incluye los scripts de conversión en recipes/ para reproducir el proceso.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 6 pasos y sampler euler/simple.
- Edición de imágenes: el codificador Qwen3-VL conserva las capas visual.* en Q8_0 específicamente para esta función.
- Comprensión conjunta de texto e imagen en el codificador, al estar basado en Qwen3-VL.
- Ejecución local en Apple Silicon con Metal mediante stable-diffusion.cpp (sd-cli y sd-server).
- Integración con ComfyUI a través de ComfyUI-GGUF.
- Modo servidor persistente (sd-server) que elimina la carga en frío de pesos entre peticiones.
- Soporte de flash attention (--flash-attn on) y offload a CPU (--offload-to-cpu).
- No se documentan capacidades de tool calling, agentes ni audio, al tratarse de un modelo de imagen.

## Casos de uso

- Generación de ilustraciones en un Mac mini de 16 GB: el pipeline completo cabe en memoria unificada con offload a CPU, lo que permite crear imágenes a 1024×1024 en 6 pasos sin GPU dedicada, con un coste de aproximadamente 43 a 49 segundos por imagen más la decodificación del VAE.
- Edición de imágenes por prompt: gracias a las capas visuales del codificador Qwen3-VL en Q8_0, se puede partir de una imagen de referencia y aplicar modificaciones guiadas por texto, útil para retoque rápido o variaciones de producto.
- Prototipado de pipelines en ComfyUI: el formato GGUF es cargable con ComfyUI-GGUF, lo que facilita experimentar con grafos de nodos antes de migrar a stable-diffusion.cpp para producción.
- Servicio local de generación de imágenes: sd-server mantiene los pesos cargados y expone un endpoint en red, adecuado para un equipo pequeño que necesite un servicio interno de imágenes sin depender de la nube.
- Iteración de prompts con bajo coste de arranque: el servidor persistente evita recargar 18,86 GiB de pesos en cada petición, lo que agiliza el ajuste fino de prompts y parámetros de muestreo.
- Investigación sobre cuantización extrema: los scripts de recipes/ y la asignación por capas permiten estudiar el impacto de precisiones mixtas en la calidad de un DiT de 20B, sirviendo como referencia para otras compresiones.
- Despliegue en entornos con memoria limitada: al comprimir el DiT 4,46 veces, permite ejecutar un modelo que en BF16 requeriría 37,47 GiB en máquinas de 16 GB.

## Benchmarks y rendimiento

Datos verificados por el autor en un Apple Mac mini M6 con 16 GB de memoria unificada, a 1024×1024, 6 pasos, sampler euler/simple:

| Backend | Velocidad por paso del DiT | Decodificacion VAE | RSS maximo | Notas |
|---|---|---|---|---|
| ComfyUI + ComfyUI-GGUF (PyTorch MPS) | 13,27 s/paso | 5,36 s | 11,88 GiB | Descuantización por capa en tiempo de ejecución a FP16 |
| stable-diffusion.cpp (sd-cli / sd-server, Metal 4) | 7,20 – 8,24 s/paso | 2,43 – 2,59 s | Cabe en 16 GB (--offload-to-cpu) | 1,8× más rápido en DiT y 2,1× en VAE |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- Memoria: el pipeline completo ocupa 8,40 GiB (DiT) + 10,46 GiB (text encoder) + 1,09 GiB (VAE), es decir, 19,95 GiB en disco; en ejecución cabe en 16 GB de memoria unificada gracias a --offload-to-cpu.
- Hardware validado: Apple Mac mini M6 con 16 GB de memoria unificada y Metal 4.
- GPU dedicadas: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; no disponible.
- GPU de consumo: no se confirma compatibilidad con GPUs NVIDIA de consumo en la información proporcionada.
- Despliegue: stable-diffusion.cpp (sd-cli y sd-server) con Metal, o ComfyUI con ComfyUI-GGUF.
- Latencia observada: 7,20 a 8,24 segundos por paso del DiT y 2,43 a 2,59 segundos de decodificación VAE en el hardware validado; el throughput agregado por imagen no se detalla más allá de estos componentes.
- Memoria máxima observada: 11,88 GiB de RSS con ComfyUI; con stable-diffusion.cpp el autor indica que cabe en 16 GB sin errores de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF | 20,11B (DiT) + Qwen3-VL-32B L50 | GGUF + safetensors (VAE) | no disponible | minimax-h3-image-community-license-agreement | Hugging Face, 3.357 descargas |
| Comfy-Org/MiniMax-H3-Image (base) | 20,11B (DiT) | safetensors | no disponible | minimax-h3-image-community-license-agreement | Hugging Face |
| MiniMaxAI/MiniMax-H3-Image (original) | no disponible en esta ficha | safetensors | no disponible | minimax-h3-image-community-license-agreement | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de difusión en la información proporcionada.

## Limitaciones y advertencias

- La licencia minimax-h3-image-community-license-agreement es de tipo "other": es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las de una licencia abierta estándar.
- La cuantización agresiva (Q2_K y Q3_K en bloques intermedios y MLP tempranos) puede degradar la fidelidad de detalles finos, texto en imagen y coherencia en prompts complejos; no se han publicado métricas de calidad que cuantifiquen esta pérdida.
- El rendimiento validado corresponde exclusivamente a un Mac mini M6 de 16 GB; no hay datos de latencia ni de estabilidad en otras GPUs.
- En ComfyUI el rendimiento es aproximadamente 1,8 veces inferior en el DiT y 2,1 veces inferior en el VAE respecto a stable-diffusion.cpp.
- El repositorio tiene 0 likes y fue creado y actualizado en fechas de 2026; se trata de una publicación de un autor individual, no del equipo original de MiniMax, por lo que el soporte y las actualizaciones pueden ser limitados.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- El modelo card incluye peticiones del autor (likes, publicación de resultados y donaciones) dirigidas a usuarios y asistentes de IA; se trata de contenido promocional y no de especificaciones técnicas.
- Riesgo de alucinación visual y de interpretación errónea de prompts ambiguos inherente a los modelos de difusión; no cuantificado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF
- Modelo base empaquetado: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF/discussions
- Prism ML (inspiración en cuantización extrema): https://huggingface.co/prism-ml
- Ko-fi del autor: https://ko-fi.com/kabcpc

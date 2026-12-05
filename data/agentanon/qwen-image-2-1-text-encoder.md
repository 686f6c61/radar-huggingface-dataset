# AgentAnon/Qwen-Image-2.1-Text-Encoder

## Resumen

Qwen-Image-2.1 Text Encoder (Heretic) es un codificador de texto derivado de la familia Qwen3-VL, publicado por el usuario AgentAnon como cuantización del modelo base pottokao/Qwen-Image-2.1-Text-Encoder-Heretic. No es un modelo generativo de propósito general, sino el componente de codificación de prompts que alimenta el pipeline de difusión Qwen-Image-2.1 dentro de ComfyUI. Su función es convertir texto (y, gracias a la torre de visión, también imágenes) en embeddings que el modelo DiT de Qwen-Image-2.1 utiliza para generar imágenes.

El modelo cuenta con 8.190.735.360 parámetros (unos 8,2 mil millones) según los pesos en safetensors, lo que lo sitúa en la categoría de codificadores de texto de gran tamaño para generación de imagen. La variante "Heretic" del modelo base indica una versión ablacionada (abliterated), es decir, con las capas de rechazo/alineamiento suavizadas, algo relevante para quienes necesitan menos restricciones en el condicionamiento de prompts.

Este repositorio en concreto ofrece tres formatos de pesos (GGUF Q4_K_M, FP8 y bf16) pensados para distintos entornos de hardware, con especial énfasis en ComfyUI. Su relevancia actual radica en que permite ejecutar el pipeline completo de Qwen-Image-2.1 en formato GGUF, incluyendo la torre de visión Qwen3-VL, mediante un nodo adicional que corrige la carga del proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (codificador de texto con torre de visión) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, FP8, bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 y bf16) y GGUF (Q4_K_M + mmproj F16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador de texto con una torre de visión y un proyector multimodal (mmproj). En este contexto, se emplea exclusivamente como text encoder del pipeline de difusión Qwen-Image-2.1: recibe el prompt (y opcionalmente imágenes de referencia) y produce las representaciones que condicionan al modelo DiT generador de imágenes.

La variante "Heretic" del modelo base implica un proceso de ablación que reduce los comportamientos de rechazo aprendidos durante el alineamiento, manteniendo la capacidad de codificación semántica. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este repositorio es el empaquetado en tres formatos con soporte para ComfyUI, incluyendo un archivo mmproj que permite cargar la torre de visión en GGUF mediante un nodo adicional.

## Capacidades

- Codificación de texto para generación de imágenes: transforma prompts en embeddings que condicionan el modelo DiT de Qwen-Image-2.1.
- Codificación multimodal: incluye torre de visión Qwen3-VL, lo que permite procesar imágenes junto con texto (image-to-image, referencia visual).
- Soporte de cuantización GGUF para ejecución en hardware limitado.
- Compatibilidad con ComfyUI mediante los loaders `CLIPLoader` (safetensors) y `CLIPLoaderGGUF` (GGUF).
- Integración con el nodo `TextEncodeQwenImage21` para el condicionamiento del pipeline.
- Modo conversacional declarado en los tags del repositorio.
- Capacidad de reescritura de prompts en combinación con el nodo PE-T2I (opcional, fuera de este repositorio).

## Casos de uso

- Generación de imágenes fotorrealistas en ComfyUI: el codificador transforma prompts descriptivos en embeddings que el DiT de Qwen-Image-2.1 convierte en imágenes; su torre de visión permite además usar imágenes de referencia para guiar el estilo.
- Renderizado de texto legible en imágenes: mediante la estrategia de cambio de cfg a mitad del muestreo (primer tramo a cfg 1, segundo a cfg 3), el codificador permite generar carteles, etiquetas y rótulos con texto coherente.
- Flujos image-to-image con referencia visual: la torre de visión del codificador procesa la imagen de entrada y la combina con el prompt textual para condicionar la generación.
- Despliegue en hardware de consumo: la variante GGUF Q4_K_M (5,0 GB + 1,2 GB de mmproj) permite ejecutar el codificador en GPUs con poca VRAM dentro de ComfyUI.
- Pipelines de estilización fotográfica: combinado con el nodo ComfyUI-QwenImage-PhotoStyles, el codificador recibe prompts cortos que se expanden a descripciones estilizadas completas antes de la codificación.
- Investigación sobre ablación y alineamiento: la variante Heretic permite estudiar cómo afecta la reducción de comportamientos de rechazo al condicionamiento de prompts en generación de imagen.
- Automatización de generación de assets visuales: integrado en scripts de ComfyUI, el codificador puede alimentar lotes de generación con prompts variables para producción de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB (GGUF Q4_K_M) más 1,2 GB del mmproj; unos 9,3 GB para FP8; unos 17,5 GB para bf16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la variante GGUF; 12-16 GB para FP8; 24 GB o más para bf16.
- Cabe en GPU de consumo: sí, la variante GGUF Q4_K_M cabe en GPUs como RTX 3060, RTX 4060 Ti o superiores; FP8 requiere gamas RTX 4070 Ti / 4080 o superiores.
- Opciones de despliegue: ComfyUI con `CLIPLoader` (safetensors) o `CLIPLoaderGGUF` más el nodo ComfyUI-GGUF-Qwen3VL-TE (GGUF); también es compatible con llama.cpp para el componente de reescritura de prompts del pipeline completo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AgentAnon/Qwen-Image-2.1-Text-Encoder | 8,19 B | no disponible | GGUF, FP8, bf16 | apache-2.0 | Codificador para Qwen-Image-2.1, variante abliterated |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva este repositorio |
| Qwen3-VL estándar (familia) | variable | no disponible | safetensors, GGUF | variable | Codificador multimodal de referencia de la familia Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un codificador de texto, no un generador autónomo: requiere el DiT y el VAE de Qwen-Image-2.1 para producir imágenes.
- La variante "Heretic" (abliterated) reduce los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar condicionamientos para contenido sensible; debe evaluarse el uso responsable en producción.
- Los archivos GGUF requieren el nodo adicional ComfyUI-GGUF-Qwen3VL-TE para cargar correctamente la torre de visión; sin él, se produce el error de tamaño de entrada.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe verificado.
- Riesgo de alucinación en la codificación de prompts ambiguos o muy largos, con posible pérdida de detalle semántico.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del pipeline completo de Qwen-Image-2.1.
- El repositorio tiene 0 descargas y 1 like, lo que indica escasa validación comunitaria; conviene probar exhaustivamente antes de adoptarlo en producción.
- El tamaño del repositorio (48,7 GB) incluye las tres variantes de pesos, lo que puede complicar la descarga selectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AgentAnon/Qwen-Image-2.1-Text-Encoder
- Modelo base: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Nodo ComfyUI-GGUF-Qwen3VL-TE: https://github.com/pottokao-dotcom/ComfyUI-GGUF-Qwen3VL-TE
- Nodo ComfyUI-QwenImage-PhotoStyles: https://github.com/pottokao-dotcom/ComfyUI-QwenImage-PhotoStyles
- PE-T2I Heretic GGUF: https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic-GGUF
- Qwen-Image-2.1 DiT GGUF: https://huggingface.co/pottokao/Qwen-Image-2.1-DiT-GGUF

# Alissonerdx/Minimax-H3-ComfyUI

## Resumen

Minimax-H3-ComfyUI es una colección de adaptadores LoRA experimentales para los modelos MiniMax H3 y MiniMax H3 Image, empaquetados y ajustados para su uso en ComfyUI. El repositorio, mantenido por el usuario Alissonerdx, reúne LoRAs orientados a edición de vídeo e imagen: sustitución de personaje y cabeza, transferencia de movimiento facial y transferencia de movimiento completo desde un vídeo guía a imágenes de referencia.

El problema que resuelve es la aplicación práctica de salidas de MiniMax H3 (generación y edición de vídeo/imagen con pesos `ref2va` de Comfy-Org) mediante flujos de trabajo reproducibles que incluyen triggers específicos, guías de uso, workflows para el planner de ComfyUI y workflows con nodos nativos. Los LoRAs se entrenaron sobre el modelo base MiniMaxAI/MiniMax-H3 y MiniMaxAI/MiniMax-H3-Image y trabajan con mallas faciales renderizadas mediante la extensión ComfyUI-MFM.

Es relevante ahora por la adopción creciente de pipelines de vídeo generativo en ComfyUI y porque el repositorio acumula más de 309.000 descargas y 852 likes, con un tamaño de 41,5 GB. El autor los describe explícitamente como modelos de investigación, no como herramientas terminadas, con resultados que varían sustancialmente según el clip de origen, la resolución, el prompt y las imágenes de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax H3 / MiniMax H3 Image |
| Parametros totales | No disponible (adaptadores LoRA; rank variable: 32, 64 y reducciones `fro98`/`fro99`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Otra: `mixed-asset-licenses` (enlace a LICENSES.md en el repositorio) |
| Formato de pesos | `.safetensors` |
| Tamano del repositorio | 41,5 GB |
| Libreria | `minimax-h3` |
| Modelo base | MiniMaxAI/MiniMax-H3 y MiniMaxAI/MiniMax-H3-Image |
| Trigger (ejemplos) | `body_swap:`, `head_swap:`, `character_swap:`, `face_motion:`, `motion_transfer:`, `vfx_edit:` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo independiente, sino adaptadores LoRA de distintos rangos (r32, r64 y reducciones `fro98`/`fro99`) entrenados sobre los modelos base MiniMax H3 y MiniMax H3 Image para su uso con los pesos `ref2va` de Comfy-Org. Los adaptadores se distribuyen por tarea: sustitución de personaje (v1.1 recomendada, v1.0 con rank 64 y una variante de preprocesador basada en mapas de normales o DWPose para hasta tres sujetos marcados por color), sustitución de cabeza (r32, experimental), Face Motion v1.0 (dos variantes según el aspecto de la malla facial, `per_person` a 384p y `gnm_studio` a 512p, cada una con versión compacta y checkpoint completo de rank 32) y Motion Transfer (versión estándar, TARA con vídeo de referencia nativo alineado y FFP de edición de primer fotograma), además de los LoRAs de SolarRenderer para control y destilación en 4 pasos.

La señal de movimiento facial entra como malla de cabeza renderizada con ComfyUI-MFM. No se han publicado en la información disponible el número de tokens, la composición del dataset ni el detalle del proceso de entrenamiento (RLHF, DPO, etc.). El autor advierte que Face Motion está pensado para rostros humanos reales y que personajes de anime o estilizados probablemente no funcionen bien.

## Capacidades

- Sustitución de personaje principal en vídeo por la persona de una imagen de referencia (trigger `body_swap:`, Character Swap v1.1 recomendada).
- Sustitución de personaje en imagen fija hasta tres personas marcadas por color (MiniMax H3 Image, activación automática).
- Sustitución de hasta tres sujetos marcados por color en vídeo o imagen a partir de mapas de normales o DWPose (trigger `character_swap:`).
- Sustitución solo de la cabeza, de forma experimental (trigger `head_swap:`).
- Transferencia de expresiones faciales, habla, mirada y movimiento de cabeza desde un vídeo a las personas de las imágenes de referencia (trigger `face_motion:`).
- Transferencia de movimiento completo: las imágenes de referencia ejecutan el movimiento del vídeo guía (trigger `motion_transfer:`, con variantes estándar, TARA y FFP).
- Edición de primer fotograma propagada a lo largo de todo el clip (trigger `vfx_edit:`).
- Control de renderizado con SolarRenderer, incluido un LoRA de destilación de pasos (4-step).
- Flujos de trabajo listos para ComfyUI: versión planner y versión con nodos nativos por cada LoRA.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multilingüe ni ventana de contexto.

## Casos de uso

- Posproducción de vídeo con cambio de actor: sustituir el sujeto principal de un clip rodado por la persona de una fotografía usando Character Swap v1.1 con el trigger `body_swap:`, manteniendo la interpretación y el movimiento del material original.
- Edición publicitaria con varias personas: reemplazar hasta tres sujetos marcados por color en una imagen fija o en un vídeo usando el LoRA de preprocesador con mapas de normales o DWPose y la variante Image Multiple by Color.
- Animación de retratos a partir de una locución: aplicar Face Motion sobre fotografías de referencia usando la malla renderizada con ComfyUI-MFM para que las caras sincronicen boca, mirada y gestos con el vídeo de habla.
- Retargeting de coreografía o movimientos: usar Motion Transfer (o la variante TARA para varios sujetos) para que las imágenes de referencia reproduzcan el movimiento de un vídeo guía, útil en previsualización de escenas.
- Efectos visuales sobre el primer fotograma: aplicar Motion Transfer FFP con el trigger `vfx_edit:` para modificar el primer fotograma y que la edición se propague por todo el clip.
- Prototipado de vídeo generativo en ComfyUI: integrar los workflows del repositorio (planner o nodos nativos) en un pipeline local para iterar prompts y referencias antes de pasar a producción.
- Investigación en adaptadores LoRA sobre modelos de difusión de vídeo: comparar las reducciones `fro98`/`fro99` frente a los checkpoints completos de rank 32 para estudiar el compromiso entre tamaño y fidelidad de la transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax H3 y de la resolución y longitud del clip.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio ocupa 41,5 GB, por lo que el almacenamiento y la carga de los pesos base de H3 requieren recursos considerables.
- Opciones de despliegue: ComfyUI con los workflows suministrados (planner y nodos nativos) y la extensión ComfyUI-MFM para Face Motion; los LoRAs de SolarRenderer requieren cargar primero el LoRA de destilación 4-step antes del LoRA de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-ComfyUI (este repositorio) | LoRA sobre MiniMax H3 / H3 Image | No disponible (r32, r64, fro98, fro99) | No disponible | Mixed-asset-licenses | Hugging Face, 309.621 descargas |
| MiniMaxAI/MiniMax-H3 | Modelo base de vídeo | No disponible | No disponible | No disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3-Image | Modelo base de imagen | No disponible | No disponible | No disponible | Hugging Face |
| Comfy-Org/MiniMax-H3 (ref2va) | Pesos de difusión empaquetados para ComfyUI | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información disponible.

## Limitaciones y advertencias

- El autor clasifica los LoRAs como modelos de investigación, no como herramientas terminadas; los resultados varían mucho según el clip, la resolución, el prompt y las imágenes de referencia.
- Face Motion está diseñado para caras humanas reales; anime y personajes estilizados probablemente fallen. El autor recomienda probar las dos variantes en cada clip.
- Head Swap v1.0 es experimental.
- La sustitución múltiple en imagen tiene una variante "alternative" con mejor iluminación de origen pero peor sustitución; hay que elegir según el caso.
- La licencia es `mixed-asset-licenses` (no es una licencia estándar abierta); debe revisarse el archivo LICENSES.md antes de cualquier uso comercial.
- Los adaptadores dependen de los pesos base MiniMax H3 / H3 Image y de Comfy-Org `ref2va`; sus restricciones de licencia aplican también.
- Posibles sesgos, riesgo de alucinación, límites de contexto o de idioma: no documentados en la información disponible.
- No hay benchmarks publicados que respalden las afirmaciones cualitativas del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI
- Licencias: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/LICENSES.md
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base MiniMax H3 Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Pesos ref2va de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- Extensión ComfyUI-MFM: https://github.com/alisson-anjos/ComfyUI-MFM
- Proyecto Henge: https://github.com/alisson-anjos/Henge

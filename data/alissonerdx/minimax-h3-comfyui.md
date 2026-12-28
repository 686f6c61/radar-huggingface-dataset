# Alissonerdx/Minimax-H3-ComfyUI

## Resumen

Minimax-H3-ComfyUI es un repositorio de LoRAs experimentales para los modelos de vídeo e imagen MiniMax H3, empaquetados específicamente para su uso en ComfyUI y probados principalmente con los pesos `ref2va` de MiniMax-H3. Lo publica el usuario Alissonerdx y no es un modelo base, sino una colección de adaptadores de baja graduación (LoRA) que añaden capacidades de edición controlada sobre el modelo subyacente: intercambio de personaje, intercambio de cabeza, transferencia de movimiento facial y transferencia de movimiento corporal.

El problema que resuelve es práctico: MiniMax H3 permite generar y editar vídeo a partir de referencias, pero no ofrece controles nativos precisos para reemplazar la identidad de un sujeto o trasladar el movimiento de un vídeo guía a unas imágenes de referencia. Estos LoRAs cubren ese hueco mediante palancas en el prompt (`body_swap:`, `head_swap:`, `face_motion:`, `motion_transfer:`, `character_swap:`, `vfx_edit:`) y flujos de trabajo JSON listos para ComfyUI. El repositorio ocupa 43,4 GB e incluye, además de los pesos, guías de uso por función.

Es relevante ahora porque el autor lo describe como modelos de investigación, no como herramientas terminadas, y la comunidad los está adoptando masivamente: 332.208 descargas y 962 likes en un repositorio creado en septiembre de 2026 y actualizado en diciembre de 2026. La información disponible no incluye detalles de arquitectura del modelo base, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de baja graduación) sobre modelos de difusión de vídeo/imagen MiniMax H3; arquitectura base no disponible |
| Parametros totales | No disponible (el repositorio pesa 43,4 GB; los LoRAs se distribuyen en fichas individuales con rango r32, r64 u reducciones `fro98`/`fro99`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (fichas distribuidas en `safetensors`; hay variantes compactas `fro98`/`fro99` y checkpoints completos) |
| Idiomas soportados | No disponible |
| Licencia | Otro (`mixed-asset-licenses`), con texto en `LICENSES.md` del repositorio; etiqueta de Hugging Face: `license: other` |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: contiene LoRAs entrenados sobre los modelos base `MiniMaxAI/MiniMax-H3` (vídeo) y `MiniMaxAI/MiniMax-H3-Image` (imagen), y empaquetados para ComfyUI. Los pesos se distribuyen en distintos rangos (r32 y r64) y el autor publica dos versiones de varias fichas: una reducción compacta (`fro98`, `fro99`) y el checkpoint completo de entrenamiento.

Los adaptadores se entrenan por tarea: intercambio de personaje en vídeo, intercambio de personaje en imagen con marcado por color (hasta tres sujetos), intercambio de cabeza, traslado de expresiones faciales desde una malla de cabeza renderizada y transferencia de movimiento corporal. En el caso de Face Motion, el movimiento entra como una malla de cabeza renderizada con la herramienta ComfyUI-MFM, y existen dos modelos según el "look" de la malla esperado (`per_person` con un color pastel por persona, y `gnm_studio` con todos los rostros en el mismo azul de estudio). Motion Transfer v2.0 se entrenó sin latentes guía y requiere TARA. No se dispone de información sobre el número de tokens, composición del dataset, ni si se aplicaron procesos de alineación como RLHF o DPO.

## Capacidades

- Intercambio de personaje en vídeo (Character Swap v1.1, recomendado) mediante la palanca `body_swap:`, reemplazando el sujeto principal por una persona de una imagen de referencia.
- Intercambio de hasta tres sujetos marcados por color en vídeo usando mapas de normales o DWPose (Preprocessor Map v1.0) o en imagen fija (Image Multiple by Color v0.1).
- Intercambio de cabeza experimental (Head Swap v1.0, r32) con la palanca `head_swap:`.
- Transferencia de movimiento facial (Face Motion v1.0): expresiones, habla, mirada y movimiento de cabeza desde un vídeo guía a rostros de imágenes de referencia, en versiones 384p y 512p.
- Transferencia de movimiento corporal (Motion Transfer v1.0/v2.0 y variante TARA) para que las imágenes de referencia ejecuten el movimiento del vídeo guía.
- Edición de primer fotograma propagada al resto del clip (Motion Transfer FFP v1.0) mediante la palanca `vfx_edit:`.
- Control adicional mediante el LoRA de SolarRenderer, con prompt de seis partes.
- Flujos de trabajo listos para ComfyUI (planner y nodos nativos) y guías de uso por modelo.
- No se documentan capacidades de texto, tool calling, agentes ni multilingüismo; el repositorio es exclusivamente de generación y edición de vídeo/imagen.

## Casos de uso

- Doblaje o sustitución de actor en postproducción: aplicar Character Swap v1.1 sobre un clip grabado para reemplazar al sujeto principal por la persona de una imagen de referencia, manteniendo el resto de la escena, útil para borradores o pruebas de casting.
- Casting virtual en preproducción: generar variantes de un mismo plano de vídeo con distintos actores o modelos de referencia antes de rodar, con el flujo de trabajo de ComfyUI ya preparado.
- VFX de cabeza para efectos especiales: sustituir únicamente la cabeza de un personaje con Head Swap v1.0 como punto de partida experimental para planos donde el cuerpo debe permanecer intacto.
- Animación de retratos con voz o actuación: llevar expresiones, habla, mirada y movimiento de cabeza de un vídeo guía a varios retratos estáticos mediante Face Motion v1.0, por ejemplo para presentaciones o avatares.
- Clonación de coreografía o interpretación: usar Motion Transfer para que imágenes de referencia (personajes, productos, avatares) reproduzcan el movimiento de un vídeo guía; la variante TARA está pensada para escenas con varios sujetos.
- Edición de identidad en imagen fija: con Image Multiple by Color v0.1, sustituir hasta tres personas marcadas por color en una fotografía, útil en maquetación, catálogo o retoque.
- Prototipado de efectos visuales: corregir el primer fotograma de un plano con Motion Transfer FFP v1.0 y dejar que la edición se propague al resto del clip para pruebas de dirección de arte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la documentación; depende del modelo base MiniMax H3, sus pesos `ref2va` y el LoRA cargado. El repositorio completo ocupa 43,4 GB, pero en inferencia solo se carga el LoRA activo junto al modelo base.
- GPU recomendadas: no disponibles en la información proporcionada. La carga del modelo base de vídeo de MiniMax H3 requiere tarjetas de gama profesional para uso cómodo, aunque el dato concreto no consta.
- ¿Cabe en GPU de consumo? No disponible. Los autores no publican estimaciones de VRAM ni pruebas en RTX.
- Despliegue: ComfyUI (flujos proporcionados en JSON, tanto con nodos planner como nativos), y la herramienta ComfyUI-MFM para generar las mallas de cabeza que consume Face Motion. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-ComfyUI (Alissonerdx) | LoRAs sobre MiniMax H3 | No disponible | No disponible | `mixed-asset-licenses` | Hugging Face (332.208 descargas, 962 likes) |
| MiniMaxAI/MiniMax-H3 | Modelo base de vídeo | No disponible | No disponible | No disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3-Image | Modelo base de imagen | No disponible | No disponible | No disponible | Hugging Face |
| Comfy-Org/MiniMax-H3 | Pesos `ref2va` empaquetados para ComfyUI | No disponible | No disponible | No disponible | Hugging Face |

La única comparativa objetiva posible con la información disponible es frente a los modelos base sobre los que se aplica: este repositorio añade control de identidad y movimiento que los base no ofrecen de forma nativa. No consta información de otros repositorios de LoRAs comparables.

## Limitaciones y advertencias

- El autor los declara explícitamente modelos de investigación, no herramientas terminadas: los resultados varían sustancialmente según el clip de origen, la resolución, el prompt y las imágenes de referencia.
- Face Motion está diseñado para rostros humanos reales; los personajes anime y estilizados probablemente no funcionen bien.
- Face Motion requiere una malla de cabeza renderizada con ComfyUI-MFM y las dos variantes (384p y 512p) son experimentales; el autor recomienda probar ambas.
- Motion Transfer v2.0 se entrenó sin latentes guía y exige TARA; el prompt es crítico para el resultado.
- La licencia `mixed-asset-licenses` obliga a revisar `LICENSES.md` antes de cualquier uso comercial; las condiciones de cada peso pueden diferir y no se detallan en el resumen disponible.
- Los LoRAs heredan las limitaciones del modelo base MiniMax H3, cuyas condiciones no están documentadas en esta información.
- Los disparadores dependen de etiquetas en el prompt (`body_swap:`, `head_swap:`, `face_motion:`, `motion_transfer:`, `character_swap:`, `vfx_edit:`); omitirlos o mezclarlos entre sí puede degradar el resultado.
- No hay datos sobre sesgos, idiomas, alucinación ni latencia para este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI
- Licencias: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/LICENSES.md
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos `ref2va` para ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- ComfyUI-MFM: https://github.com/alisson-anjos/ComfyUI-MFM
- Henge: https://github.com/alisson-anjos/Henge
- Guía de Character Swap: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/docs/character-swap.md
- Guía de Face Motion: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/docs/face-motion.md
- Guía de Motion Transfer: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/docs/motion-transfer.md

# Alissonerdx/Minimax-H3-ComfyUI

## Resumen

Este repositorio no contiene un modelo base, sino una colección de LoRAs experimentales (adaptadores de bajo rango) para los modelos de generación de vídeo e imagen MiniMax H3 y MiniMax H3 Image de MiniMaxAI, empaquetados específicamente para su uso en ComfyUI. El autor, Alissonerdx, publica adaptadores entrenados sobre los pesos `ref2va` de MiniMax H3 que permiten tareas de edición y transferencia como intercambio de personaje, intercambio de cabeza, transferencia de movimiento, copia de expresión facial y edición guiada por prompt.

La relevancia del repositorio radica en que extiende las capacidades del modelo base con flujos de trabajo listos para usar (workflows JSON de ComfyUI, guías de configuración y triggers de prompt) sin necesidad de reentrenar. Con unas 296.581 descargas y 720 likes, es uno de los puntos de entrada más populares para trabajar con MiniMax H3 en el ecosistema ComfyUI. El tamaño del repositorio es de 40,8 GB, lo que refleja el conjunto de adaptadores y recursos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax H3 / MiniMax H3 Image; arquitectura del modelo base: no disponible |
| Parametros totales | No disponible (adaptadores LoRA de rango variable: r32, r64, r128 según el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los LoRA se distribuyen en safetensors; la cuantización depende del modelo base en ComfyUI) |
| Idiomas soportados | No disponible (los triggers de prompt están en inglés) |
| Licencia | `other` / `mixed-asset-licenses` (ver LICENSES.md en el repositorio) |
| Formato de pesos | safetensors (LoRA) + workflows JSON de ComfyUI |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA entrenados sobre los pesos `ref2va` de MiniMax H3, con rangos que varían según el adaptador (r32 para Head Swap, r64 para Character Swap v1.0, r128 para VFX Edit). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El repositorio incluye además LoRAs de destilación de pasos (SolarRenderer 4-step) y un LoRA de control de SolarRenderer reindexado a las claves de ComfyUI H3.

La innovación técnica destacable es la integración con ComfyUI-MFM (head mesh renderizado para Face Motion) y con el ecosistema Henge para Motion Transfer FFP, además de la técnica TARA para alinear guías de vídeo nativas en transferencia de movimiento con múltiples sujetos. Cada adaptador se activa mediante un trigger de prompt específico (`body_swap:`, `head_swap:`, `face_motion:`, `motion_transfer:`, `vfx_edit:`, `character_swap:`), lo que permite componer tareas sin modificar el modelo base.

## Capacidades

- Intercambio de personaje en vídeo: sustitución del sujeto principal por la persona de una imagen de referencia (Character Swap v1.1, recomendado).
- Intercambio de cabeza experimental: reemplazo únicamente de la cabeza (Head Swap v1.0, r32).
- Intercambio de hasta 3 sujetos marcados por color en vídeo (Preprocessor Map, a partir de normal maps o DWPose) y en imagen fija (Image Multiple by Color v0.1, con variante alternativa).
- Transferencia de movimiento: las imágenes de referencia ejecutan el movimiento de un vídeo guía, con variantes Planner, Native, TARA (múltiples sujetos) y FFP (edición del primer fotograma que se propaga a todo el clip).
- Copia de expresión facial, habla, mirada y movimiento de cabeza desde un vídeo a las personas de las imágenes de referencia (Face Motion v1.0, en dos variantes de mesh: 384p y 512p).
- Edición dirigida por prompt sobre vídeo fuente (VFX Edit v1.0, r128).
- Control y destilación de pasos para SolarRenderer dentro de ComfyUI.
- Flujos de trabajo listos para usar: workflows JSON con nodos Planner y Native, más guías de configuración por adaptador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo del modelo base en la información disponible.

## Casos de uso

- Sustitución de actor en postproducción: Character Swap v1.1 permite reemplazar el sujeto principal de un clip por una persona de una foto de referencia usando el trigger `body_swap:`; adecuado para prototipado rápido de casting o doblaje visual sin rodaje adicional.
- Animación de retratos con vídeo guía: Face Motion v1.0 transfiere expresión, habla y mirada desde un vídeo a retratos de referencia mediante un head mesh renderizado con ComfyUI-MFM; útil para avatares hablantes y presentaciones con una sola foto.
- Transferencia de coreografía o movimiento: Motion Transfer v1.0 hace que las imágenes de referencia ejecuten el movimiento de un vídeo guía; la variante TARA es la indicada cuando hay varios sujetos que alinear.
- Edición de plano completo desde el primer fotograma: Motion Transfer FFP permite editar el primer fotograma y propagar la edición a todo el clip; aplicable a retoques de vestuario, color o elementos de escena en vídeo corto.
- Intercambio múltiple en imagen fija: Image Multiple by Color v0.1 sustituye hasta 3 personas marcadas por color en una fotografía; útil para composición fotográfica y maquetas publicitarias.
- Efectos visuales guiados por texto: VFX Edit v1.0 aplica ediciones descritas en el prompt sobre un vídeo fuente; encaja en pipelines de VFX exploratorios donde se quiere iterar rápido sobre variantes.
- Control de renderizado en ComfyUI: los LoRAs de SolarRenderer (control y 4-step) permiten integrar el pipeline de SolarRenderer dentro de ComfyUI H3 con destilación de pasos para reducir el número de pasos de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que los resultados varían sustancialmente según el clip fuente, la resolución, el prompt y las imágenes de referencia, y que los adaptadores son modelos de investigación, no herramientas terminadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax H3 y de la resolución del vídeo, no solo del LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio pesa 40,8 GB, lo que sugiere requisitos propios de un modelo de difusión de vídeo de gran tamaño.
- Opciones de despliegue: ComfyUI (con workflows JSON incluidos), ComfyUI-MFM para Face Motion y Henge para Motion Transfer FFP y SolarRenderer.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores LoRA comparables ni métricas del modelo base que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los adaptadores son experimentales y de investigación; la propia model card advierte de que no son herramientas terminadas y que los resultados varían mucho según la entrada.
- Face Motion está pensado para caras humanas reales; personajes anime o estilizados probablemente no funcionen bien.
- Head Swap v1.0 es experimental y de rango bajo (r32), por lo que su fidelidad puede ser limitada.
- La variante alternativa de Image Multiple by Color mejora la iluminación de la fuente pero debilita el intercambio.
- Licencia `mixed-asset-licenses`: es necesario revisar LICENSES.md antes de cualquier uso comercial, ya que los términos pueden variar por activo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al modelo base de difusión subyacente.
- Idiomas: no se especifican; los triggers de prompt están en inglés.
- Dependencia de pesos externos: los LoRAs están entrenados sobre los pesos `ref2va` de Comfy-Org/MiniMax-H3, por lo que la compatibilidad con otras variantes no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base MiniMax H3 Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Pesos `ref2va` de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- Licencias: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/LICENSES.md
- ComfyUI-MFM: https://github.com/alisson-anjos/ComfyUI-MFM
- Henge: https://github.com/alisson-anjos/Henge

# mrter/Minimax-H3-ComfyUI

## Resumen

Minimax-H3-ComfyUI es un repositorio de LoRAs experimentales desarrollados por el usuario mrter para el modelo base MiniMaxAI/MiniMax-H3, empaquetados específicamente para su uso en ComfyUI. No se trata de un modelo de lenguaje ni de un modelo fundacional independiente, sino de un conjunto de adaptadores de bajo rango (LoRA) orientados a tareas de edición y transferencia de vídeo e imagen: intercambio de personaje, intercambio de cabeza, transferencia de movimiento facial y transferencia de movimiento corporal.

El repositorio ocupa 26,3 GB e incluye, además de los pesos LoRA en formato safetensors, guías de uso, workflows de ComfyUI en formato JSON y documentación auxiliar. Los adaptadores se han entrenado y probado principalmente sobre los pesos `ref2va` del modelo MiniMax-H3, con soporte parcial para MiniMax-H3-Image y dependencias de mallas faciales generadas con herramientas externas como ComfyUI-MFM y google/gnm-v4.

Su relevancia actual es acotada: se trata de material de investigación en fase temprana, con resultados que varían sustancialmente según el clip de origen, la resolución, el prompt y las imágenes de referencia. No hay métricas publicadas ni descargas registradas, y la licencia es mixta, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base MiniMax-H3 (arquitectura del base no disponible) |
| Parametros totales | No disponible (depende del rango de cada LoRA; se mencionan rangos 32, 64 y reducciones `fro98`/`fro099`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Mixed-asset-licenses (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA entrenados sobre el modelo base MiniMaxAI/MiniMax-H3, con variantes para MiniMax-H3-Image y dependencias de google/gnm-v4 para la generación de mallas faciales. Los LoRA se distribuyen en distintos rangos: se documentan checkpoints de rango 32 (`r32`) y rango 64 (`r64`), así como reducciones compactas denominadas `fro98`, `fro099` y `fro_dyn99`, pensadas para reducir el tamaño del adaptador manteniendo el comportamiento.

Los adaptadores de Face Motion esperan como entrada una malla de cabeza renderizada generada con ComfyUI-MFM, con dos variantes de aspecto de malla: `per_person` (un color pastel por persona) y `gnm_studio` (todas las caras en azul studio). Los adaptadores de Motion Transfer emplean guías de movimiento en forma de Guide Latents o referencias de vídeo alineadas mediante TARA. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Intercambio de personaje en vídeo: sustituye el sujeto principal por la persona de una imagen de referencia, con trigger `body_swap:`.
- Intercambio de cabeza experimental: reemplaza únicamente la cabeza, con trigger `head_swap:`.
- Intercambio de hasta tres sujetos marcados por color a partir de mapas de normales o DWPose, con trigger `character_swap:`.
- Intercambio de múltiples personas por color en imagen fija (variante H3 Image), de forma automática.
- Transferencia de movimiento facial: copia expresiones, habla, mirada y movimiento de cabeza desde un vídeo a las personas de las imágenes de referencia, con trigger `face_motion:`.
- Transferencia de movimiento corporal: las imágenes de referencia ejecutan el movimiento de la guía, con trigger `motion_transfer:`.
- Edición de primer fotograma propagada a todo el clip, con trigger `vfx_edit:`.
- Control y destilación de pasos mediante los LoRA de SolarRenderer (control en seis partes y versión de 4 pasos).
- Integración con ComfyUI mediante workflows en formato JSON, tanto con nodos nativos como con nodos planner.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Sustitución de actor en postproducción de vídeo: aplicar Character Swap v1.1 sobre un clip rodado para reemplazar al sujeto principal por otra persona a partir de una fotografía, útil en prototipado rápido de casting o dobles.
- Anonimización de sujetos en material audiovisual: emplear el intercambio de personaje para reemplazar rostros y cuerpos identificables antes de publicar clips de demostración o material interno.
- Transferencia de interpretación facial en doblaje: usar Face Motion para trasladar expresiones, mirada y movimiento de boca de un vídeo de referencia a las imágenes de un personaje, manteniendo la sincronía gestual en el clip resultante.
- Recreación de coreografías y movimiento corporal: con Motion Transfer, hacer que las figuras de las imágenes de referencia ejecuten el movimiento de un vídeo guía, aplicable a previsualización de escenas o animación de personajes estáticos.
- Edición de primer fotograma con propagación temporal: con Motion Transfer FFP y el trigger `vfx_edit:`, editar el primer fotograma de un plano y propagar el cambio a lo largo de todo el clip para retoques de vestuario o utilería.
- Intercambio múltiple en imagen fija: usar Image Multiple by Color v0.1 para sustituir hasta tres personas marcadas por color en una fotografía, útil en composición fotográfica y maquetas de campaña.
- Prototipado de efectos visuales con SolarRenderer: aplicar el LoRA de control y la destilación de 4 pasos para generar variaciones controladas de una escena dentro de un pipeline de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax-H3 sobre el que se aplican los LoRA y de la resolución del vídeo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI, con workflows JSON incluidos en el repositorio (nodos nativos y nodos planner). No se documentan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio completo: 26,3 GB, lo que implica espacio en disco considerable para almacenar todos los adaptadores, guías y workflows.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de intercambio de personaje y transferencia de movimiento para vídeo en ComfyUI) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelos de investigación: el propio autor indica que no son herramientas terminadas y que los resultados varían sustancialmente según el clip de origen, la resolución, el prompt y las imágenes de referencia.
- Face Motion está diseñado para rostros humanos reales; personajes de anime o estilizados probablemente no funcionen bien.
- Los adaptadores de Face Motion son experimentales y el autor recomienda probar ambas variantes (`fro98` y `full`) sobre los clips propios.
- El intercambio de cabeza (Head Swap v1.0) está marcado como experimental.
- Licencia mixta (`mixed-asset-licenses`, `license: other`): es necesario revisar el archivo LICENSES.md antes de cualquier uso comercial, ya que los términos pueden variar entre adaptadores y activos asociados.
- Dependencia de herramientas externas: ComfyUI-MFM para las mallas faciales, TARA para alineación de referencias de vídeo y Henge para los flujos de SolarRenderer.
- No hay descargas ni valoraciones registradas en el repositorio, lo que reduce la evidencia disponible sobre estabilidad en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni límites de contexto, al no ser un modelo de lenguaje.
- El repositorio está vinculado a un modelo base concreto (MiniMax-H3, pesos `ref2va`); su uso con otras variantes o versiones no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrter/Minimax-H3-ComfyUI
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos `ref2va` de MiniMax-H3 en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- Licencias del repositorio: https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/LICENSES.md
- ComfyUI-MFM (mallas faciales): https://github.com/alisson-anjos/ComfyUI-MFM
- Henge (flujos de SolarRenderer): https://github.com/alisson-anjos/Henge

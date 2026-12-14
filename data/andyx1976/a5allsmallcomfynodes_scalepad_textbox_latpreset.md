# Andyx1976/A5AllSmallComfyNodes_ScalePad_textbox_latPreset

## Resumen

Este repositorio de Hugging Face no contiene un modelo de inteligencia artificial, sino un paquete de nodos personalizados para ComfyUI denominado A5AllSmallComfyNodes. Lo desarrolla el usuario Andyx1976 (A5Projects) y agrupa utilidades de preprocesado de imagen, gestión de prompts y presets de latentes orientadas a flujos de trabajo de generación de imágenes con modelos como Flux.1, Flux.2, SD3 o HiDream.

El paquete incluye nodos como Scale to total pixels (con reescalado a múltiplos de 8/16/32 y relleno con color seleccionable), Universal latent presets (presets de 1 a 4 megapíxeles con ratios habituales e inversión a vertical), Text Prompt (texto editable con historial de 20 entradas) y Prompt Database (almacenamiento en un JSON plano). No es un modelo entrenado ni contiene pesos: es código de nodos para la interfaz de ComfyUI.

Es relevante para usuarios de ComfyUI que necesiten controlar resolución, padding y presets de latentes de forma consistente, aunque el propio autor indica que el desarrollo se ha trasladado a un repositorio de GitHub y que este espacio de Hugging Face ya no se actualiza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un paquete de nodos para ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (código de nodos, sin pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Se trata de un conjunto de nodos personalizados escritos para ComfyUI que se instalan copiando la carpeta en el directorio `custom_nodes` o clonando el repositorio de GitHub. Los nodos operan sobre imágenes y latentes dentro de un grafo de ComfyUI y no requieren entrenamiento ni inferencia de red neuronal propia.

La única dependencia de IA mencionada es un nodo de mejora de prompts basado en un servidor local de LM Studio, que se encuentra en otro repositorio del mismo autor y no forma parte de este paquete.

## Capacidades

- Reescalado de imagen a un número total de píxeles objetivo, con múltiplos configurables de 8, 16 o 32 y opciones de escalar solo hacia arriba, solo hacia abajo o en ambos sentidos.
- Relleno (padding) de la imagen redimensionada con color seleccionable mediante cuentagotas o selector de color, con posicionamiento a izquierda/arriba o derecha/abajo.
- Exportación de la imagen redimensionada y de las dimensiones resultantes como enteros.
- Presets de latentes para Flux.1, Flux.2, SD3 y HiDream, con resoluciones de 1 a 4 megapíxeles, ratios de aspecto habituales y botón de inversión a modo vertical.
- Nodo de prompt de texto editable con historial de hasta 20 entradas por flujo de trabajo y opción de permitir o bloquear la sobrescritura por entrada externa.
- Base de datos de prompts almacenada en un archivo JSON plano dentro del directorio de nodos.
- Cargador de múltiples imágenes (multi image loader) incluido en la versión integrada en ComfyUI Manager.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Preparación de imágenes para pipelines de difusión: el nodo Scale to total pixels ajusta cualquier imagen de entrada a la resolución exacta que espera el modelo (por ejemplo, 1 Mpx en múltiplos de 64) antes de pasarla al sampler, evitando errores de dimensiones.
- Letterboxing sin distorsión: cuando se fija un ancho y alto manuales con Keep Aspect desactivado, el modo padding rellena las bandas vacías con un color tomado de la propia imagen, útil para mantener composiciones coherentes en lotes con distintas proporciones.
- Gestión de presets de latentes en producción: el nodo Universal latent presets permite seleccionar rápidamente resoluciones de 1 a 4 Mpx y ratios estándar para Flux.1, Flux.2, SD3 o HiDream, evitando el error de tamaño latente duplicado que presentaban nodos anteriores para Flux.2.
- Iteración de prompts en flujos complejos: el nodo Text Prompt mantiene el texto visible y editable tras cada envío, con historial de 20 entradas, lo que facilita comparar variaciones sin desconectar y reconectar el nodo.
- Biblioteca de prompts reutilizables: el nodo Prompt Database guarda prompts en un JSON plano, adecuado para equipos que quieran versionar o compartir colecciones de prompts entre flujos de trabajo.
- Carga por lotes de imágenes de referencia: el multi image loader integrado permite alimentar varios flujos (img2img, controlnet, referencias de estilo) desde una única fuente de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica al paquete de nodos en sí; el consumo vendrá determinado por el modelo de difusión que se ejecute en el grafo de ComfyUI.
- GPU recomendadas: no disponible para los nodos; depende del modelo de difusión asociado.
- Compatibilidad con GPU de consumo: los nodos no imponen requisitos de GPU, pero el modelo de difusión subyacente sí (Flux.1/Flux.2 requieren GPUs con VRAM suficiente según cuantización).
- Opciones de despliegue: ComfyUI (instalación manual en `custom_nodes` o mediante ComfyUI Manager, donde el paquete está integrado).
- Latencia y throughput: no disponibles; el coste de los nodos es despreciable frente al del sampler.
- Nota de compatibilidad: el autor advierte de problemas entre Firefox y ComfyUI en el selector de color; recomienda navegadores basados en Chromium.

## Comparativa con modelos similares

| Herramienta | Tipo | Funcionalidad principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| A5AllSmallComfyNodes | Paquete de nodos ComfyUI | Escalado, padding, presets de latentes, gestión de prompts | Apache 2.0 | Hugging Face (sin actualizar) y GitHub |
| ComfyUI core nodes | Nodos nativos | Escalado básico y presets limitados | GPL-3.0 (ComfyUI) | Incluido en ComfyUI |
| ComfyUI-Manager | Gestor de extensiones | Instalación y actualización de nodos de terceros | MIT | GitHub |
| Nodos de escalado de terceros (p. ej. rgthree, WAS Node Suite) | Paquetes de nodos | Escalado y utilidades de imagen | Variables | GitHub |

La comparativa se limita a herramientas de la misma categoría (nodos para ComfyUI), ya que el repositorio no contiene un modelo de IA comparable a otros modelos de lenguaje o de difusión.

## Limitaciones y advertencias

- El repositorio de Hugging Face ya no se actualiza; el autor traslada el desarrollo a GitHub (A5Projects/ComfyUI-A5Nodes) e indica que la instalación recomendada es vía ComfyUI Manager.
- El nodo de base de datos de prompts no es persistente entre reinicios de ComfyUI en el caso del historial del nodo Text Prompt; solo el JSON de la base de datos se guarda en disco.
- El selector de color del modo padding presenta problemas en Firefox; se recomienda Chromium.
- La licencia Apache 2.0 se aplica al código de los nodos; el autor declara explícitamente que no se hace responsable del uso que se haga de ellos.
- Al no ser un modelo, no hay riesgos de sesgo o alucinación asociados al propio repositorio, pero sí dependencia de la versión de ComfyUI y de los nodos con los que se combine.
- El paquete se distribuye dividido en dos publicaciones en Hugging Face; la versión completa con los 10 nodos solo está en GitHub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Andyx1976/A5AllSmallComfyNodes_ScalePad_textbox_latPreset
- Repositorio en GitHub: https://github.com/A5Projects/ComfyUI-A5Nodes
- Vídeo de demostración: https://youtu.be/Hhowg7dzk-0
- Repositorio relacionado (Prompt Database y LMStudio Prompt Enhancer): https://huggingface.co/Andyx1976/A5comfyuinodes-PromptDatabase_and_LMStudioPromptenhance

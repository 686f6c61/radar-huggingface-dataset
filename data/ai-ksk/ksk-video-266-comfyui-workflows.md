# AI-KSK/ksk-video-266-comfyui-workflows

## Resumen

AI-KSK/ksk-video-266-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados por el autor AI-KSK como parte del episodio 266 de su serie de tutoriales. El repositorio contiene tres grafos exportados (34 nodos en total) y siete imágenes de portada, pero **no incluye los pesos de los modelos** ni archivos JSON de workflow, tal y como advierte la propia model card ("No workflow JSON shipped").

Los grafos están orientados a generación y edición de imágenes con la familia de modelos Boogu Image 0.1 (versiones Base, Turbo y Edit), cargados mediante nodos `UNETLoader`, `CLIPLoader` y `VAELoader` junto con un codificador de texto Qwen3-VL 8B. El repositorio actúa como material didáctico y de comparación entre tres rutas: edición de imagen única, text-to-image Turbo y text-to-image Base.

Su relevancia es limitada desde el punto de vista de evaluación de modelos: no aporta arquitectura, entrenamiento ni benchmarks propios, y su licencia es "other" con contenido del repositorio bajo Apache-2.0 según la model card. Es útil únicamente como referencia de configuración de ComfyUI para quienes ya dispongan de los pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows, no de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos bf16 y fp8_scaled de terceros) |
| Idiomas soportados | en (según etiqueta de la model card) |
| Licencia | other (contenido del repo bajo Apache-2.0 según la model card; pesos de terceros con sus propias condiciones) |
| Formato de pesos | No aplica (no se redistribuyen pesos); los grafos referencian archivos .safetensors de terceros |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por AI-KSK. La model card indica explícitamente que los grafos se ensamblan a partir de nodos y modelos de ComfyUI de terceros y que el autor no ha entrenado los modelos subyacentes ni redistribuye sus pesos. Por tanto, no hay información sobre arquitectura, número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) atribuible a este repositorio.

La composición de nodos de los grafos parseados es: `CLIPLoader` ×3, `PreviewImage` ×3, `UNETLoader` ×3, `EmptyLatentImage` ×3, `CLIPTextEncode` ×3 y `VAELoader` ×3. Los grafos referencian por nombre exacto de archivo los siguientes pesos de terceros: `ae.safetensors`, `boogu_image_base_bf16.safetensors`, `boogu_image_edit_fp8_scaled.safetensors`, `boogu_image_turbo_bf16.safetensors` y `qwen3vl_8b_fp8_scaled.safetensors`. La model card advierte que si los archivos locales se renombran o se colocan en otra subcarpeta, los loaders deben editarse, siendo esta la causa más común de fallo de un grafo correcto.

## Capacidades

- Generación de imágenes text-to-image mediante los grafos Base y Turbo de Boogu Image 0.1.
- Edición de imagen única (single-image editing) mediante el grafo de edición con `boogu_image_edit_fp8_scaled.safetensors`.
- Codificación de prompts de texto con Qwen3-VL 8B en precisión fp8 escalada.
- Ejecución en ComfyUI con nodos estándar de carga de UNET, CLIP y VAE.
- Vista previa intermedia mediante nodos `PreviewImage` antes de lanzar renderizados largos.
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio o vídeo propias del repositorio.

## Casos de uso

- Tutorial de configuración de ComfyUI: el repositorio sirve para reproducir paso a paso los grafos del episodio 266, comparando las rutas Base, Turbo y Edit con los mismos nodos de carga.
- Comparación de variantes Boogu Image 0.1: los tres grafos permiten enfrentar en la misma instalación las versiones Base (bf16), Turbo (bf16) y Edit (fp8_scaled) para evaluar velocidad y calidad subjetiva.
- Edición de imagen única en flujo local: el grafo de 14 nodos está pensado para cargar una imagen de entrada y un prompt de edición, generando una imagen PNG de salida.
- Generación rápida de imágenes de prueba: el grafo Turbo de 10 nodos está orientado a text-to-image con menos pasos, útil para iterar prompts antes de lanzar el grafo Base.
- Integración con pipelines de ComfyUI en producción: al usar nodos estándar (`UNETLoader`, `CLIPLoader`, `VAELoader`), los grafos pueden adaptarse a instalaciones existentes que ya dispongan de los pesos referenciados.
- Reproducción de resultados: la model card indica que las siete imágenes de portada son fotogramas de la ejecución registrada, por lo que fijando la semilla pueden reproducirse las salidas mostradas.
- Uso como referencia de dependencias: la lista de nombres de archivo de pesos y la advertencia sobre rutas exactas sirven como checklist para diagnosticar errores de carga en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de ejecución ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica cifras; depende de los pesos de terceros referenciados (Boogu Image 0.1 en bf16 y fp8_scaled, más Qwen3-VL 8B en fp8_scaled), de la resolución y de los ajustes de offload.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica en la documentación.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos personalizados nombrados dentro de los grafos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el repositorio no distribuye un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la model card descarta publicar números sin parámetros de hardware y configuración.
- Almacenamiento: el repositorio ocupa 0.0 GB; los pesos de terceros deben obtenerse por separado (la model card enlaza un paquete en Quark drive y copias ejecutables en RunningHub).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han encontrado alternativas comparables en la información proporcionada. Como referencia interna del propio repositorio, se pueden contrastar sus tres grafos:

| Grafo | Nodos | Ruta |
|---|---|---|
| `Boogu Image 0.1 Turbo 极速文生图.json` | 10 | Text-to-image Turbo |
| `Boogu Image 0.1 单图编辑.json` | 14 | Edición de imagen única |
| `Boogu Image Base 文生图工作流.json` | 10 | Text-to-image Base |

## Limitaciones y advertencias

- El repositorio no incluye los pesos de los modelos; sin descargar los archivos de terceros referenciados, los grafos no funcionan.
- La model card advierte que "No workflow JSON shipped", aunque la sección de estructura de workflows lista tres archivos JSON; esta contradicción debe verificarse antes de asumir el contenido del repositorio.
- Los grafos resuelven los pesos por nombre exacto de archivo; renombrar o mover los archivos rompe los loaders de forma silenciosa o ruidosa según el nodo.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Licencia "other" en los metadatos de Hugging Face; la model card indica Apache-2.0 para el contenido del repositorio, pero los pesos de terceros se rigen por sus propias condiciones, que no se detallan.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas más allá de la etiqueta de idioma "en".
- El repositorio incluye un enlace de afiliado a 88API con divulgación de comisión; no afecta al contenido técnico pero conviene tenerlo en cuenta.
- Descargas y likes registrados: 0 en el momento de la consulta; no hay evidencia de validación comunitaria del material.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-266-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-266-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV17ujH6eEZk/
- Tutorial en YouTube: https://www.youtube.com/watch?v=wqJu2HlSiUo
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067853157933338626?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067856528262127617?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067856537388933122?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998833342423040?inviteCode=rh-v1111
- Paquete de pesos en Quark drive: https://pan.quark.cn/s/a05dbb0bb3f7

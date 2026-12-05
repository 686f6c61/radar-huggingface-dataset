# ifever/krea2-edit-workflow

## Resumen

El repositorio `ifever/krea2-edit-workflow` no es un modelo de lenguaje propiamente dicho, sino un paquete de trabajo (workflow) para ComfyUI que incluye el grafo de nodos y todos los pesos de los modelos necesarios para ejecutar un flujo de edicion de imagen "cuatro en uno" basado en Krea2. El autor, identificado en Hugging Face como `ifever`, empaqueta en un unico repositorio de 38,6 GB el fichero JSON del workflow junto con el modelo de difusion, un LoRA de identidad, el text encoder y el VAE, con una estructura de directorios que replica directamente el arbol `models/` de ComfyUI para simplificar la instalacion.

El flujo cubre cuatro tareas de edicion de imagen: edicion con dos imagenes de entrada, edicion con una sola imagen, extension de imagen (outpainting) y retoque o eliminacion local (inpainting/removal). La relevancia practica esta en que elimina el trabajo de buscar y emparejar pesos compatibles entre repositorios, algo habitual en el ecosistema ComfyUI, y permite descargar todo con un solo comando `hf download`.

Conviene subrayar que no hay model card tecnica del modelo de difusion en si: la informacion disponible describe el workflow y los ficheros incluidos, pero no especifica parametros, contexto, datos de entrenamiento ni benchmarks. Todo lo que sigue se limita a lo que consta en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para edicion de imagen; ficheros `krea2_turbo_fp8_scaled.safetensors` y text encoder `qwen3vl_4b_fp8_scaled`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en FP8 escalado (`fp8_scaled`) para modelo de difusion y text encoder |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (modelo de difusion, LoRA, text encoder y VAE) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo de difusion Krea2 ni sobre su proceso de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion. El repositorio incluye un text encoder basado en Qwen3-VL de 4B (fichero `qwen3vl_4b_fp8_scaled.safetensors`), lo que sugiere un pipeline de difusion condicionado por texto e imagen con codificador multimodal, y un VAE especifico de la familia Qwen Image (`qwen_image_vae.safetensors`). El LoRA `Krea2-编辑identity_edit_v1_2.safetensors` esta orientado a preservar la identidad del sujeto durante la edicion, segun su nombre.

El workflow en si es una innovacion de empaquetado mas que de arquitectura: integra cuatro tareas de edicion en un unico grafo de ComfyUI, de modo que el usuario no tiene que reconstruir conexiones entre nodos para cada caso de uso. No consta informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Edicion de imagen con dos imagenes de entrada (composicion o transferencia entre referencias).
- Edicion de imagen con una sola imagen de entrada (instrucciones sobre una imagen base).
- Extension de imagen (outpainting) para ampliar el encuadre.
- Retoque local y eliminacion de objetos (inpainting/removal).
- Preservacion de identidad del sujeto mediante el LoRA de edicion de identidad incluido.
- Ejecucion dentro de ComfyUI como grafo de nodos preconfigurado.
- Descarga automatizada de todas las dependencias mediante el comando `hf download`.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Edicion fotografica asistida por instrucciones: el workflow de edicion de una sola imagen permite aplicar cambios sobre una fotografia (cambiar fondo, ajustar estilo) manteniendo la identidad del sujeto gracias al LoRA incluido.
- Composicion de producto con dos referencias: el flujo de doble imagen permite combinar un objeto y un escenario de referencia en una sola salida, util para catalogos de e-commerce.
- Extension de encuadre para formatos de redes sociales: el nodo de outpainting amplia la imagen original a relaciones de aspecto distintas sin recortar el contenido principal.
- Eliminacion de elementos no deseados: el flujo de inpainting/removal permite borrar objetos o personas de una fotografia y rellenar el hueco de forma coherente.
- Prototipado rapido en entornos de investigacion: al estar todo empaquetado y con licencia Apache 2.0, sirve como base reproducible para experimentos de edicion de imagen en ComfyUI sin montar dependencias a mano.
- Despliegue en Colab o estaciones de trabajo: el comando de descarga documentado apunta a `/content/ComfyUI/models`, lo que facilita ejecutar el flujo en notebooks o maquinas locales con GPU.
- Restauracion y retoque de archivo fotografico: el inpainting permite reparar zonas danadas o eliminar artefactos en digitalizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 38,6 GB, por lo que se necesita ese espacio libre en disco para descargar todos los ficheros.
- Los pesos vienen en FP8 escalado, lo que reduce el requisito de VRAM frente a precisiones superiores, pero no se especifica la VRAM exacta necesaria para el modelo de difusion.
- El text encoder es un Qwen3-VL de 4B en FP8, que anade su propio consumo de memoria al del modelo de difusion y el VAE.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del paquete y el uso de FP8, se requiere una GPU con soporte de FP8 y VRAM suficiente, aunque no consta una recomendacion oficial.
- Opciones de despliegue: ComfyUI (el workflow esta disenado para esta interfaz). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo Krea2 que permitan una comparacion rigurosa con alternativas de edicion de imagen como FLUX.1 Kontext, Qwen-Image-Edit o similares.

## Limitaciones y advertencias

- No hay model card tecnica del modelo de difusion: se desconocen parametros, datos de entrenamiento y sesgos conocidos.
- No consta informacion sobre idiomas soportados ni sobre calidad multilingue de las instrucciones de edicion.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede introducir detalles inexistentes o alterar elementos no solicitados; no hay evaluaciones publicadas que lo cuantifiquen.
- El repositorio esta pensado para ComfyUI; no es un modelo de lenguaje y no debe evaluarse como tal.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al paquete del repositorio; conviene verificar la licencia de los componentes originales (Krea2, Qwen3-VL, VAE) antes de un despliegue comercial.
- El nombre de fichero del workflow incluye caracteres no ASCII (`▶▷`), lo que puede causar problemas en algunos sistemas de ficheros o scripts; el comando de descarga documentado los maneja entre comillas.
- No consta versionado ni historial de cambios mas alla de la fecha de creacion y actualizacion del repositorio (5 de diciembre de 2026).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/krea2-edit-workflow
- ComfyUI (interfaz requerida): https://github.com/comfyanonymous/ComfyUI
- Herramienta de descarga Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este repositorio.

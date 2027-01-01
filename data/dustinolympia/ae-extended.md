# Dustinolympia/AE-Extended

## Resumen

AE Extended es una extensión para Adobe After Effects y Premiere Pro que integra herramientas de inteligencia artificial local sobre ComfyUI. Elaborada por el usuario Dustinolympia, empaca un conjunto de utilidades orientadas a rotoscopia (roto con SAM 3.1), transcripción de voz a texto con generación automática de subtítulos, interpolación de frames con GPU NVIDIA RTX, outpainting con Wan, presets de capas, pitch shifter y time remap con Rubber Band, y un runner de scripts para Premiere.

El paquete tiene un tamaño de repositorio de 129,2 GB en Hugging Face y se distribuye como un archivo ZIP de 16,9 GB (AE-Extended-v1.1.zip) que debe extraerse e instalarse mediante un script `Install.bat` ejecutado como administrador. El instalador mueve el directorio a `C:\AEExtended`, copia la extensión a la carpeta CEP de Adobe y ofrece descargar los modelos de IA necesarios bajo demanda: Roto (1,6 GB) y Gen Fill + Outpaint (26,1 GB), o ambos (27,7 GB).

La relevancia de este lanzamiento radica en que permite ejecutar tareas de edición avanzada —rotoscopia semántica, subtitulado automático, interpolación de frames y generación de contenido— de forma local sobre GPU NVIDIA, sin depender de servicios en la nube. No obstante, es importante señalar que la ficha corresponde a un paquete de software con modelos embebidos, no a un modelo fundacional único; los datos de arquitectura, entrenamiento y benchmarks de los modelos subyacentes no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de extensión con modelos de IA embebidos; incluye SAM 3.1, Wan Outpaint y modelos de Gen Fill, sin especificar arquitecturas individuales) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (distribución como ZIP autoejecutable con modelos descargados desde Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de los modelos de IA que integra el paquete. La documentación describe una extensión de Adobe CEP que orquesta modelos locales a través de ComfyUI como backend de inferencia. Entre los componentes mencionados destacan SAM 3.1 para segmentación y rotoscopia, Wan Outpaint para extensión de imagen, un modelo de speech-to-text para subtítulos automáticos, y modelos de Gen Fill para inpainting y outpainting. También se referencia a Roger Band (Rubber Band) para pitch shifting y time remapping, y a NVIDIA RTX para interpolación de frames.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si los modelos subyacentes emplearon RLHF o DPO. Tampoco se detallan innovaciones técnicas propias del autor de la extensión más allá de la integración de estos componentes dentro de ComfyUI y su exposición como herramientas nativas en After Effects y Premiere Pro.

## Capacidades

- Rotoscopia semántica con SAM 3.1 directamente en After Effects y Premiere Pro, ejecutada sobre la GPU local.
- Speech to text con generación automática de subtítulos, estilos de caption y efectos de texto.
- Interpolación de frames mediante NVIDIA RTX a través de ComfyUI.
- Outpainting con Wan dentro del flujo de trabajo.
- Gen Fill para inpainting y outpainting (marcado como "coming soon" en la documentación).
- Presets de capas que guardan capas con sus estilos y permiten pegarlas en proyectos posteriores.
- Pitch shifter y time remap para After Effects mediante Rubber Band.
- Premiere Script Runner para automatización de scripts.
- Integración con Topaz dentro de After Effects.
- Funcionamiento local sobre GPU NVIDIA, sin dependencia de servicios en la nube.
- Requiere sistema operativo Windows, Adobe After Effects o Premiere Pro, y una GPU NVIDIA.

## Casos de uso

- **Rotoscopia de sujetos en postproducción**: el modelo SAM 3.1 integrado permite segmentar sujetos en video directamente dentro de After Effects o Premiere Pro, eliminando la necesidad de trazar fotograma a fotograma. Adecuado para flujos de composición y VFX donde se requiere aislamiento de personas u objetos sobre GPU local.
- **Generación automática de subtítulos**: la herramienta de speech-to-text convierte audio en subtítulos con estilos y efectos de texto aplicables. Resulta útil para creadores de contenido que necesitan subtitular videos sin recurrir a servicios externos.
- **Interpolación de frames para cámara lenta**: mediante NVIDIA RTX a través de ComfyUI, se pueden generar frames intermedios para suavizar secuencias y producir cámara lenta de mayor calidad sin grabar a mayor tasa de fotogramas.
- **Extensión de imagen con Wan Outpaint**: permite ampliar el encuadre de planos existentes generando contenido coherente en los bordes, útil para reformatear material entre relaciones de aspecto (por ejemplo, de 16:9 a 9:16 para redes sociales).
- **Reutilización de estilos con presets de capas**: los editores pueden guardar capas con sus estilos y pegarlas en proyectos posteriores, agilizando la consistencia visual en series de contenido o plantillas de marca.
- **Ajuste de tono y duración de audio**: el pitch shifter y time remap basados en Rubber Band permiten modificar la altura tonal y la duración de clips de audio en After Effects sin alterar el tempo de forma destructiva.
- **Automatización de tareas en Premiere Pro**: el Premiere Script Runner posibilita ejecutar scripts que automaticen operaciones repetitivas dentro del flujo de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Sistema operativo: Windows (requisito explícito en la documentación).
- GPU: NVIDIA (requisito explícito). No se especifica VRAM mínima ni recomendada.
- El instalador ofrece descargar modelos bajo demanda: Roto (1,6 GB), Gen Fill + Outpaint (26,1 GB), o ambos (27,7 GB), lo que sugiere requisitos de almacenamiento y, presumiblemente, de VRAM asociados a esos modelos, aunque no se detallan.
- Opciones de despliegue: ComfyUI en modo portable para Windows (`run_nvidia_gpu.bat`), que debe permanecer abierto durante el uso de la extensión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (extensiones de edición con IA local para After Effects o Premiere Pro) ni ofrece datos que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; no se puede confirmar si se permite el uso comercial.
- Requiere exclusivamente Windows, Adobe After Effects o Premiere Pro y una GPU NVIDIA; no hay soporte documentado para macOS, Linux ni GPU de otros fabricantes.
- El proceso de instalación implica mover directorios del sistema (`C:\AEExtended`, carpeta CEP de Adobe) y ejecutar scripts con privilegios de administrador, lo que conlleva riesgos operativos si el entorno no está preparado.
- La funcionalidad Gen Fill aparece marcada como "coming soon", por lo que no está operativa en la versión documentada.
- ComfyUI debe permanecer en ejecución en una ventana separada mientras se usa la extensión, lo que añade dependencia de un proceso adicional.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas de los modelos subyacentes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- El tamaño del repositorio (129,2 GB) es elevado y puede suponer problemas de almacenamiento y ancho de banda durante la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Dustinolympia/AE-Extended

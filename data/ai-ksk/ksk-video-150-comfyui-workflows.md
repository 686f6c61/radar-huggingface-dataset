# AI-KSK/ksk-video-150-comfyui-workflows

## Resumen

AI-KSK/ksk-video-150-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el creador de contenido AI-KSK como material complementario del episodio 150 de su serie de tutoriales. El repositorio contiene dos archivos JSON que orquestan los nodos de ComfyUI necesarios para ejecutar tareas de generación y extensión de vídeo con el modelo Wan 2.2 y el complemento SVI 2.0 Pro. No incluye pesos de modelo, tokenizador ni configuración de inferencia propia: solo la topología de nodos y los parámetros que el usuario debe conectar a un entorno ComfyUI con los modelos correspondientes ya instalados.

El interés del repositorio es práctico y docente: ilustra dos patrones de uso concretos sobre Wan 2.2, un modelo de generación de vídeo de código abierto desarrollado por Alibaba. El primero es un bucle de imagen a vídeo (image-to-video loop) que permite continuar un fotograma estático generando movimiento; el segundo es un bucle de extensión de vídeo (video extension loop) que codifica una ventana final del clip existente y utiliza el último fotograma como ancla para empalmar nuevos segmentos con continuidad. La model card menciona un ajuste concreto: en el ejemplo de la cima de la montaña, pasar el recuento de latentes de movimiento de 0 a 1 suaviza la unión entre segmentos.

Por tanto, esta ficha debe leerse como la descripción de un paquete de workflows de referencia y no como la de un modelo entrenado. Los datos de arquitectura, parámetros, contexto, licencia o benchmarks del modelo subyacente (Wan 2.2) no se proporcionan en la información disponible y se marcan como tales. La relevancia actual del repositorio radica en que documenta una técnica de continuidad de vídeo (looping con anclaje de fotograma final) que es difícil de configurar desde cero en ComfyUI y que el autor publica con enlaces a réplicas en ModelScope y Civitai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows JSON para ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende de los modelos que el usuario cargue en ComfyUI) |
| Idiomas soportados | no disponible (los workflows y la documentación están en inglés y chino) |
| Licencia | no disponible |
| Formato de pesos | no aplica; los artefactos son archivos `.json` de workflow de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino dos grafos de nodos exportados desde ComfyUI. El primer workflow, `Wan.2.2.SVI.Pro.图生视频循环.json`, implementa un bucle de imagen a vídeo: toma una imagen de entrada, la procesa con el modelo Wan 2.2 y el complemento SVI 2.0 Pro y genera un clip que puede realimentarse para producir continuaciones. El segundo, `Wan.2.2.SVI.Pro.视频延长循环.json`, implementa la extensión de vídeo: codifica una ventana final del clip de entrada y usa el último fotograma como ancla para que el segmento nuevo empalme con el anterior. La model card indica que el ajuste del recuento de latentes de movimiento (de 0 a 1) en el ejemplo de la cima de la montaña suaviza la unión entre segmentos, lo que sugiere que ese parámetro controla la cantidad de información de movimiento inyectada en la transición.

No se dispone de información sobre el entrenamiento de Wan 2.2 ni de SVI 2.0 Pro en los datos proporcionados: no se indica número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de atención. Tampoco se documenta si los workflows emplean decodificación especulativa, atención lineal u otras técnicas. Cualquier afirmación sobre estos puntos sería especulativa y se omite.

## Capacidades

- Generación de vídeo a partir de una imagen estática (image-to-video) mediante el workflow de bucle de imagen a vídeo.
- Extensión de vídeo existente (video extension) con anclaje del último fotograma para mantener la continuidad visual.
- Encadenamiento iterativo de segmentos (looping) para producir clips de duración arbitraria a partir de una semilla.
- Control del suavizado de transiciones mediante el recuento de latentes de movimiento (valor 1 en el ejemplo documentado).
- Ejecución dentro de ComfyUI, lo que permite combinar los nodos con otros modelos y preprocesados del ecosistema.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo de razonamiento, porque el repositorio no es un modelo de lenguaje.

## Casos de uso

- Prototipado de continuidad de vídeo: un creador parte de un fotograma y usa el workflow de imagen a vídeo para generar un clip corto; después realimenta la salida en el workflow de extensión para obtener una secuencia más larga sin cortes visibles.
- Producción de loops para redes sociales: el bucle de imagen a vídeo permite generar clips cíclicos (por ejemplo, paisajes animados) que se repiten sin costuras, adecuados para publicaciones en bucle.
- Extensión de metraje existente: el workflow de extensión codifica la ventana final del clip original y usa el último fotograma como ancla, de modo que se puede alargar un vídeo rodado o generado previamente sin rehacerlo.
- Iteración de estilo sobre una imagen fija: al ajustar el recuento de latentes de movimiento entre 0 y 1, el usuario puede comparar transiciones más o menos suaves y elegir la configuración para su caso concreto.
- Docencia y reproducción de tutoriales: los JSON sirven como material de referencia para quienes siguen el episodio 150 de AI-KSK y quieren replicar exactamente la topología de nodos mostrada en el vídeo.
- Integración en pipelines de ComfyUI existentes: al ser grafos estándar, se pueden importar, modificar y combinar con nodos de upscaling, interpolación o control de movimiento ya presentes en la instalación del usuario.
- Evaluación comparativa de configuraciones: al ser workflows reproducibles, permiten comparar el resultado de distintos valores de parámetros (por ejemplo, latentes de movimiento 0 frente a 1) sobre la misma imagen de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende enteramente de los modelos Wan 2.2 y SVI 2.0 Pro que el usuario cargue en ComfyUI, no del repositorio en sí.
- GPU recomendadas: no disponibles; el repositorio no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: no determinada; al tratarse de generación de vídeo, los requisitos suelen ser elevados, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI es el único entorno documentado; los workflows son archivos JSON que se importan en la interfaz de ComfyUI.
- Latencia y throughput: no disponibles.
- Requisito adicional: los modelos referenciados por los nodos (Wan 2.2, SVI 2.0 Pro) deben existir en el entorno local antes de cargar los workflows, tal como advierte la model card.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una comparativa directa con modelos de la misma categoría. Como referencia cualitativa, se puede situar frente a otros paquetes de workflows de ComfyUI publicados por creadores de contenido, pero no se dispone de datos de parámetros, contexto, rendimiento ni licencia de esos paquetes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es solo la topología de nodos; sin Wan 2.2 y SVI 2.0 Pro instalados, los workflows no se ejecutan.
- La model card advierte explícitamente de que son "workflows de tutorial, no productos empaquetados", por lo que no hay garantía de soporte ni de mantenimiento.
- Los enlaces a RunningHub incluyen un código de referido del autor, y el repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir una comisión.
- El autor declara no estar afiliado a los autores del modelo ni a RunningHub.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial o de redistribución de los propios archivos JSON.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo subyacente, porque el repositorio no es un modelo de lenguaje.
- La fecha de creación indicada (2026-11-15) es posterior a la fecha actual en el momento de redactar esta ficha; conviene verificar la vigencia de los enlaces antes de usarlos en producción.
- Los workflows dependen de versiones concretas de ComfyUI y de los nodos personalizados de SVI 2.0 Pro; cambios de versión pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-150-comfyui-workflows
- Vídeo original en YouTube: https://youtu.be/gApgdCigNzw
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1hvvfBTEpZ/
- Workflow de imagen a vídeo en RunningHub: https://www.runninghub.ai/post/2072999323195187200?inviteCode=rh-v1111
- Workflow de extensión de vídeo en RunningHub: https://www.runninghub.ai/post/2072999324034048000?inviteCode=rh-v1111
- Réplica en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-150-comfyui-workflows
- Réplica en Civitai (imagen a vídeo): https://civitai.com/models/3067936
- Réplica en Civitai (extensión de vídeo): https://civitai.com/models/3067938
- RunningHub (enlace adicional): https://www.runninghub.cn/post/2007068274437132290/?inviteCode=rh-v1111
- RunningHub (enlace adicional): https://www.runninghub.cn/post/2006963154827354113/?inviteCode=rh-v1111
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3

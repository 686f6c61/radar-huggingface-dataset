# mantelmoritz/Facecam-Portrait

## Resumen

Facecam-Portrait es un modelo de segmentación de imagen especializado en *alpha matting* de retrato para cámaras web, desarrollado por el usuario mantelmoritz. Se trata de un ajuste fino (*finetune*) del modelo base Longpipe/longpipe, con 3.467.141 parámetros y un total de 0,5 GB en el repositorio. Su objetivo es separar a la persona del fondo en escenas de escritorio sin necesidad de croma (pantalla verde), preservando detalles finos como cables de auriculares, mechones de pelo o micrófonos.

El caso de uso principal es un filtro para OBS Studio en Windows que ejecuta una red por fotograma y genera una máscara alpha de 16 bits. El modelo admite además una "imagen de referencia de habitación vacía" para cámaras fijas, lo que mejora la separación cuando el fondo es estático. La licencia es MIT, lo que facilita su integración en herramientas de producción y proyectos de código abierto.

El modelo fue creado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; en el momento de redactar esta ficha acumula 0 descargas y 1 like en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imagen, finetune de Longpipe/longpipe; detalles de la arquitectura base no disponibles) |
| Parametros totales | 3.467.141 |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el filtro OBS requiere GPU NVIDIA con soporte nativo de BF16) |
| Idiomas soportados | no disponible (modelo de imagen; no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. El modelo es un finetune de Longpipe/longpipe con pipeline declarado `image-segmentation` y licencia MIT. Los pesos suman 3.467.141 parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia por fotograma en tiempo real. El filtro de OBS ejecuta "una red por fotograma" y utiliza precisión BF16 en GPU.

El entrenamiento se realizó sobre dos datasets propios del autor: mantelmoritz/Facecam-Rooms y mantelmoritz/CorridorKey-Facecam-Pairs. La model card menciona que se excluyeron de entrenamiento ciertas poses concretas (teléfono y tarjeta de red), lo que sugiere un control deliberado sobre los ejemplos de validación. No se indica el número de tokens, el volumen de imágenes ni si se empleó RLHF/DPO u otras técnicas de alineación, ya que no aplican habitualmente a modelos de segmentación. Como innovación operativa destacable, el modelo soporta una referencia opcional de "habitación vacía" que se guarda en memoria para cámaras fijas.

## Capacidades

- Segmentación de retrato (*portrait matting*) y generación de máscara alpha de 16 bits sin pantalla verde.
- Eliminación de fondo (*background removal*) para vídeo de cámara web.
- Preservación de detalles finos: cables de auriculares, mechones de pelo, micrófonos con brazo articulado y contactos de hardware.
- Procesamiento de vídeo tanto en orientación horizontal como vertical con los mismos pesos.
- Inferencia por fotograma en tiempo real mediante un filtro para OBS Studio.
- Modo con imagen de referencia de habitación vacía para cámaras estáticas, que mejora la separación de objetos y evita falsos positivos del fondo.
- Ejecución en GPU NVIDIA con BF16 nativo para OBS; también puede probarse sobre fotos en CPU.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- **Retransmisión en directo en OBS sin croma**: el filtro de OBS permite eliminar el fondo de la cámara web en tiempo real, ejecutando una red por fotograma en GPU NVIDIA con BF16. Es adecuado porque no requiere iluminación ni pantalla verde y funciona con los mismos pesos en horizontal y vertical.
- **Sustitución de fondo en reuniones y llamadas**: combinando la máscara alpha de 16 bits con un fondo virtual se obtiene un recorte limpio del usuario en videollamadas, preservando cabello y cables de auriculares, detalles que los segmentadores basados en máscaras binarias suelen perder.
- **Cámaras fijas en estudio o escritorio**: si la cámara no se mueve, el modo de referencia permite capturar la habitación vacía y guardarla en memoria; así se eliminan objetos estáticos del fondo (estanterías, bicicletas) y se conservan mejor los elementos que pertenecen al sujeto.
- **Producción de vídeo vertical y horizontal**: al gestionar ambas orientaciones sin reentrenamiento, el modelo sirve para clips pensados para redes sociales y para grabaciones de escritorio estándar dentro del mismo flujo de trabajo.
- **Captura de audio con micrófono en plano**: el modelo mantiene el micrófono y su soporte en el recorte, algo útil en pódcast o retransmisiones donde el equipo forma parte de la escena y no debe desaparecer.
- **Aplicaciones de edición fotográfica por lotes**: aunque el caso principal es vídeo, los ejemplos de la model card muestran su uso sobre fotografías con máscaras alpha de 16 bits, válido para herramientas de edición que recortan retratos de forma automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comparativas cualitativas entre la versión v1, v2 y v2 con habitación vacía mediante imágenes de ejemplo, sin métricas cuantitativas (IoU, SAD, MSE, etc.).

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 3,47 millones de parámetros y pesos en BF16, el tamaño teórico de los pesos es inferior a 10 MB, por lo que la memoria necesaria es mínima; el resto depende de la resolución del fotograma y del búfer de vídeo.
- **GPU recomendadas**: el filtro de OBS exige una GPU NVIDIA con soporte nativo de BF16. El autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- **Compatibilidad con GPU de consumo**: no confirmada explícitamente; la requisito es GPU NVIDIA con BF16 nativo, lo que cubre las generaciones recientes de consumo, pero la información disponible no enumera modelos concretos.
- **Opciones de despliegue**: filtro para OBS Studio (Windows de 64 bits, Python 3.12, Direct3D 11, GPU NVIDIA con BF16); el autor indica además que las fotos de ejemplo pueden probarse en CPU.
- **Latencia y throughput**: no disponibles. La model card solo indica que "el filtro ejecuta una red por fotograma" y que el modelo debe esperar a que la imagen se estabilice al capturar la habitación vacía, con un tiempo de espera de 15 segundos.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de la misma categoría ni benchmarks frente a alternativas. La única referencia interna es el propio modelo base Longpipe/longpipe, del que Facecam-Portrait es un finetune, y la versión anterior v1 del propio modelo, descrita cualitativamente en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Facecam-Portrait | 3.467.141 | no aplica (imagen) | MIT | Hugging Face, filtro OBS |
| Longpipe/longpipe (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de portrait matting | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Objetos confundidos con el sujeto**: la model card advierte de que el modelo puede confundir una silla o el cable de freno de una bicicleta con parte del sujeto; el modo de habitación vacía corrige estos casos en cámaras fijas.
- **Transparencias y elementos emisores**: una pantalla encendida detrás de la persona puede filtrarse a través del recorte; en el ejemplo del teléfono iluminado se ve fondo azul a través de dos dedos.
- **Fugas del fondo en bordes**: en cabello suelto o marcos de cuadros pueden sobrevivir pequeños fragmentos del fondo original; la model card muestra ejemplos de una "L" oscura sobre una pared amarilla.
- **Dependencia de la captura de referencia**: el modo con habitación vacía solo es válido si la cámara no se mueve y la iluminación no cambia; debe repetirse la captura tras mover la cámara o cambiar la luz.
- **Privacidad**: la model card recomienda mantener información privada fuera del plano, porque el filtro no oculta toda la cámara y al desactivarlo se muestra la imagen completa.
- **Requisitos estrictos de OBS**: 64 bits Windows, Python 3.12, Direct3D 11 y GPU NVIDIA con BF16 nativo.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe el equivalente de "inventar" regiones de primer plano u omitir detalles reales, como se documenta en los ejemplos.
- **Idiomas**: no aplica; no es un modelo de lenguaje.
- **Licencia MIT**: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la licencia, sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/mantelmoritz/Facecam-Portrait
- Descarga del filtro OBS completo (v2.0): https://huggingface.co/mantelmoritz/Facecam-Portrait/resolve/v2.0/obs/CorridorKey-Facecam-OBS.zip
- Descarga del filtro OBS reducido (Klein): https://huggingface.co/mantelmoritz/Facecam-Portrait/resolve/v2.0/obs/CorridorKey-Facecam-OBS-Klein.zip
- Guía de configuración OBS: obs/README.md (dentro del repositorio)
- Checksums: obs/SHA256SUMS (dentro del repositorio)
- Modelo base: https://huggingface.co/Longpipe/longpipe
- Dataset Facecam-Rooms: https://huggingface.co/datasets/mantelmoritz/Facecam-Rooms
- Dataset CorridorKey-Facecam-Pairs: https://huggingface.co/datasets/mantelmoritz/CorridorKey-Facecam-Pairs

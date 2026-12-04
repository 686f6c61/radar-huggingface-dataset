# auiphc/sam2.1-tiny-video-onnx

## Resumen

SAM 2.1 Tiny Video ONNX es una exportación a formato ONNX del modelo facebook/sam2.1-hiera-tiny, el segmentador de vídeo de Meta AI (antiguo FAIR). El modelo original es un transformer jerárquico (Hiera) diseñado para segmentación de objetos promptable en vídeo: dado un clic o una caja sobre un objeto en un fotograma, el modelo propaga la máscara a lo largo de toda la secuencia. Esta exportación concreta, publicada por el usuario auiphc, incluye los módulos de memoria (memory encoder, memory attention y object pointers) que convierten a SAM2 en un rastreador de vídeo real, a diferencia de las exportaciones solo de imagen.

El paquete pesa 0,3 GB y contiene cinco grafos ONNX en fp32 junto con variantes int8 (weight-only y dinámica). El autor valida numéricamente la exportación contra la referencia de PyTorch con un IoU de máscara por fotograma de 0,9967 en el peor caso sobre un clip sintético. Además, publica una evaluación sobre un subconjunto de DAVIS 2017 val con resultados de J&F de 0,900 en fp32 y 0,899 en int8 weight-only, lo que demuestra que la cuantización apenas degrada la calidad.

La relevancia de esta ficha es práctica: permite ejecutar un rastreador de vídeo SAM2 completo en el navegador vía WebGPU (lo usa la herramienta Video Object Tracker de FuzzPuppy) o en servidores con ONNX Runtime, sin depender de PyTorch. Está pensada para desarrolladores que necesitan integrar segmentación y seguimiento de vídeo en producción con un coste de despliegue bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerárquico) con módulos de memoria para vídeo; exportado a ONNX |
| Parametros totales | no disponible (modelo base sam2.1-hiera-tiny; tamaño de repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de memoria de 7 bloques (1 conditioning + hasta 6 fotogramas recientes) y 16 object pointers |
| Tipos de cuantizacion | fp32, int8 weight-only (w8), int8 dinámica (dyn) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos separados: vision_encoder, mask_decoder, memory_encoder, memory_attention, pointer_tpos) + constants.json |
| Resolución de entrada | 1024×1024 píxeles (pixel_values [1,3,1024,1024]) |
| Salidas | máscaras low_res 256×256 y high_res 1024×1024, IoU, object_score_logits, object_pointer |

## Arquitectura y entrenamiento

El modelo base es SAM 2.1 Hiera-Tiny, un transformer jerárquico con atención en ventanas y fusión multiescala, entrenado por Meta AI para segmentación promptable de imágenes y vídeo. La exportación preserva el pipeline completo de seguimiento: el vision encoder extrae tres niveles de features (32×256×256, 64×128×128 y 256×64×64), el mask decoder combina las features con los prompts de punto o caja, y los módulos de memoria mantienen el estado temporal entre fotogramas. El memory encoder genera tokens de memoria a partir de la máscara y el object pointer; el memory attention condiciona las features del fotograma actual con la memoria acumulada.

El bucle de seguimiento documentado por el autor funciona así: en el fotograma semilla el usuario hace clic, se obtiene la máscara y el object pointer, y se genera la memoria de condicionamiento. En cada fotograma posterior se ensambla el banco de memoria (una fila de positional encoding temporal para el conditioning, hasta seis para fotogramas recientes, relleno por duplicación del más reciente hasta siete bloques) más 16 object pointers codificados en 4×64 tokens con pointer_tpos. La oclusión la gestiona el propio modelo: cuando object_score_logits ≤ 0 la máscara se suprime en el grafo y el pointer cae al pointer aprendido de no-objeto, recuperando el seguimiento cuando el objeto reaparece. La exportación se realizó desde transformers (Sam2VideoModel, v5.11) y se validó contra propagate_in_video_iterator.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre el dataset original del modelo base en la información proporcionada.

## Capacidades

- Segmentación de objetos promptable por clic o caja en imágenes y vídeo.
- Seguimiento de objetos a lo largo de secuencias de vídeo con memoria temporal de 7 bloques.
- Gestión de oclusiones: supresión automática de la máscara y recuperación cuando el objeto reaparece.
- Seguimiento multiobjeto: cada objeto se rastrea por separado y los solapamientos se asignan al objeto con mayor logit.
- Salida de máscara de alta resolución (1024×1024) además de la máscara de baja resolución (256×256).
- Estimación de confianza por objeto (iou y object_score_logits) integrada en el grafo.
- Ejecución en navegador vía WebGPU y en servidor vía ONNX Runtime (CUDA EP validado).
- No soporta tool calling, generación de texto, razonamiento ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Seguimiento de objetos en vídeo en el navegador: la herramienta Video Object Tracker de FuzzPuppy ejecuta este pipeline completo en WebGPU, lo que permite ofrecer edición o anotación de vídeo sin backend. Adecuado por el tamaño reducido (74 MB en int8 w8) y la latencia de 74 ms por fotograma en encoder.
- Anotación semiautomática de datasets de vídeo: el usuario da un clic o una caja en el primer fotograma y el modelo propaga la máscara por toda la secuencia, reduciendo el coste de etiquetado manual en tareas de segmentación.
- Edición de vídeo con seguimiento de objetos: permite aplicar efectos, desenfoques o eliminación de objetos manteniendo la máscara coherente entre fotogramas gracias a la memoria temporal.
- Analítica deportiva o de vigilancia: seguimiento de jugadores o vehículos en secuencias de cámara fija o en movimiento, con recuperación automática tras oclusiones.
- Prototipado rápido en investigación: al estar en ONNX y sin dependencia de PyTorch, se integra en pipelines de Python, C++ o JavaScript y facilita la experimentación con cuantización int8.
- Preprocesado para modelos generativos de vídeo: generar máscaras por objeto para tareas de inpainting o composición temporal en pipelines de difusión de vídeo.
- Despliegue en dispositivos con recursos limitados: la variante w8 (74 MB) corre a velocidad de fp32 en GPU y permite inferencia en portátiles con GPU consumer.

## Benchmarks y rendimiento

Evaluación del autor sobre un subconjunto de DAVIS 2017 val (6 secuencias, 319 fotogramas, 10 objetos, 480p):

| Variante | Tamano | J | F | J&F | IoU vs fp32 (media / peor objeto) | Encoder ms/fotograma | Tracking ms/objeto-fotograma |
|---|---|---|---|---|---|---|---|
| fp32 | 190 MB | 0,868 | 0,932 | 0,900 | 1,0000 / 1,0000 | 76 | 79 |
| w8 (int8 weight-only) | 74 MB | 0,867 | 0,931 | 0,899 | 0,9887 / 0,967 | 74 | 78 |
| dyn (int8 dinámica) | 77 MB | 0,867 | 0,931 | 0,899 | 0,9872 / 0,967 | 489 | 440 |

El autor advierte que estos valores absolutos de J&F no son comparables con las cifras publicadas de SAM2.1 (SA-V test 76,5; MOSE val 71,8; LVOS v2 77,3), porque el protocolo de evaluación usa caja ground-truth en el fotograma 0 más hasta dos clics correctivos, y el decoder de esta exportación no acepta máscara de entrada. La comparación relevante es la delta fp32 frente a int8.

Resultados por objeto (J&F):

| Secuencia/objeto | fp32 | w8 | dyn | IoU w8 vs fp32 | IoU dyn vs fp32 |
|---|---|---|---|---|---|
| blackswan/1 | 0,972 | 0,972 | 0,971 | 0,9979 | 0,9906 |
| bmx-trees/1 | 0,729 | 0,729 | 0,731 | 0,9823 | 0,9721 |
| bmx-trees/2 | 0,856 | 0,855 | 0,856 | 0,9874 | 0,9881 |
| car-shadow/1 | 0,952 | 0,951 | 0,952 | 0,9987 | 0,9973 |
| dogs-jump/1 | 0,941 | 0,940 | 0,940 | 0,9959 | 0,9908 |
| dogs-jump/2 | 0,957 | 0,957 | 0,956 | 0,9937 | 0,9880 |
| dogs-jump/3 | 0,961 | 0,961 | 0,961 | 0,9927 | 0,9929 |
| judo/1 | 0,856 | 0,857 | 0,855 | 0,9743 | 0,9907 |
| judo/2 | 0,822 | 0,815 | 0,818 | 0,9673 | 0,9674 |
| libby/1 | 0,951 | 0,951 | 0,951 | 0,9967 | 0,9945 |

Validación numérica de la exportación: peor IoU de máscara por fotograma de 0,9967 frente a la referencia PyTorch en un clip sintético de movimiento, incluyendo fotogramas tempranos con el banco de memoria rellenado.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa 190 MB en disco; en GPU la huella de inferencia es baja (grafo pequeño más activaciones a 1024×1024). La variante w8 ocupa 74 MB. No se especifica VRAM exacta en la información disponible.
- GPU recomendadas: el autor valida con CUDA EP en una RTX 4070 Ti, donde w8 corre a la misma velocidad que fp32. Cualquier GPU consumer con soporte ONNX Runtime CUDA es suficiente; también funciona en WebGPU en navegador.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de VRAM; el cuello de botella es más la resolución 1024×1024 que los parámetros.
- Opciones de despliegue: ONNX Runtime (CUDA EP validado, también CPU y WebGPU), ejecución en navegador vía WebGPU. No se mencionan vLLM, llama.cpp ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 76 ms por fotograma en el encoder y 79 ms por objeto-fotograma en tracking con fp32; w8 mantiene 74 ms y 78 ms respectivamente. La variante dyn es unas 6 veces más lenta en GPU (489 ms y 440 ms) porque sus nodos MatMulInteger y DynamicQuantizeLinear caen a CPU. El autor recomienda w8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| auiphc/sam2.1-tiny-video-onnx | no disponible (base tiny) | memoria de 7 bloques | ONNX | Apache 2.0 | Exportación ONNX con memoria, int8 validado, uso en navegador |
| facebook/sam2.1-hiera-tiny | no disponible (variante tiny) | memoria de 7 bloques | PyTorch (safetensors) | Apache 2.0 | Modelo base original; requiere PyTorch y no incluye exportación int8 |
| SAM 2.1 variantes larger (base/large) | mayor que tiny | memoria de 7 bloques | PyTorch | Apache 2.0 | Mayor precisión a mayor coste computacional; no disponible en esta exportación ONNX |
| SAM (v1) image-only | no disponible | no aplica (sin memoria) | varios | Apache 2.0 | Solo imagen, sin seguimiento temporal; requiere heurísticas externas para vídeo |

No se dispone de datos de benchmarks comparativos directos entre estas variantes en la información proporcionada más allá de las cifras de DAVIS del propio autor.

## Limitaciones y advertencias

- El decoder de esta exportación no acepta máscara de entrada, por lo que no se puede ejecutar el protocolo oficial de SAM2 (prompt con máscara en el fotograma 0); los J&F absolutos no son comparables con las cifras publicadas.
- El rendimiento depende de la calidad del prompt inicial: en bmx-trees/1 el objeto pequeño obtiene 0,729 de J&F porque la caja inicial solo alcanza 0,68 de IoU en el fotograma 0. Es un límite del prompt, no de la cuantización.
- La variante int8 dinámica es unas 6 veces más lenta en GPU por la caída de nodos a CPU; el autor recomienda explícitamente w8.
- Ventana de memoria limitada a 7 bloques y 16 object pointers; secuencias con oclusiones muy largas o cambios de apariencia drásticos pueden perder el objeto.
- Modelo puramente visual: no procesa texto ni lenguaje, no tiene capacidades multilingües y no soporta tool calling.
- Riesgo de deriva en el seguimiento cuando el objeto cambia de escala o sale y entra del encuadre repetidamente; el object_score_logits mitiga pero no elimina los falsos negativos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base facebook/sam2.1-hiera-tiny y de los datasets de validación (DAVIS tiene su propia licencia para investigación).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción más allá de la herramienta del autor.
- No se han publicado datos sobre sesgos del modelo base en la información disponible; como todo segmentador, puede tener peor rendimiento en objetos pequeños, ocluidos o con poco contraste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auiphc/sam2.1-tiny-video-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Herramienta que lo usa (Video Object Tracker de FuzzPuppy): https://www.fuzzpuppy.com/video-object-tracker
- Dataset DAVIS 2017: https://data.vision.ee.ethz.ch/csergar/davis/ (referenciado por el autor para la evaluación)
- Repositorio SAM 2 de Meta: no disponible en la información proporcionada
- Paper de SAM 2: no disponible en la información proporcionada

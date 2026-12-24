# loganrickert/GoDepthV2

## Resumen

GoDepthV2 es una familia de redes ligeras de estimacion de profundidad monocula disenadas para sistemas embebidos con recursos muy limitados. El modelo lo desarrolla loganrickert y se distribuye en Hugging Face bajo licencia Apache-2.0, con pesos en formato PyTorch/ONNX y un grafo compilado específico para el acelerador ESP-DL del ESP32-S3. Su propuesta es ejecutar estimacion de profundidad completamente en un microcontrolador, sin GPU, sin conexion a la nube y sin ordenador externo.

La variante principal, GoDepthV2, tiene 1.570.865 parametros (1,57M) frente a los 24,8M de su profesor Depth Anything V2 Small, del que se destila mediante conocimiento. Sobre un ESP32-S3 en modo mononucleo completo una inferencia en 895 ms; la variante GoDepthV2M, de 1,19M de parametros, tarda 367 ms. La entrada es un recorte RGB de 176x256 y la salida es un mapa de profundidad de 128x88 (64x44 en GoDepthV2S).

Es relevante porque demuestra que la destilacion agresiva de un modelo de profundidad estado del arte a configuraciones de ~1,5M de parametros conserva la estructura gruesa de la escena y unos pasos de profundidad locales suficientes para aplicaciones de bajo coste (RGB-D aproximado en microcontroladores, paralaje en vision 3D, sensado de presencia en dispositivos IoT con camara). El proyecto se centra en un nicho concreto —ESP32-S3-CAM con 8 MiB de PSRAM— donde los modelos de profundidad convencionales no caben ni en memoria ni en presupuesto de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera de estimacion de profundidad monocula (detalles de capas no disponibles); grafo exportado a ESP-DL y ONNX |
| Parametros totales | 1.570.865 (GoDepthV2); 1,19M (GoDepthV2M); GoDepthV2S experimental |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de vision; entrada fija de 176x256 RGB) |
| Tipos de cuantizacion | Float32 (ONNX) y grafo cuantizado de 8 bits para ESP-DL (ESP32-S3) |
| Idiomas soportados | No disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch, ONNX (`godepth-v2.onnx`, `godepth-v2m.onnx`), ESP-DL (`godepth-v2.espdl`, `godepth-v2m-split.espdl`) |

Tamano de los artefactos: `GoDepthV2/godepth-v2.espdl` 1.815.824 bytes; `GoDepthV2/godepth-v2.onnx` 6.274.829 bytes; `GoDepthV2M/godepth-v2m.onnx` 4.790.519 bytes; `GoDepthV2M/godepth-v2m-split.espdl` 1.294.256 bytes.

## Arquitectura y entrenamiento

GoDepthV2 se entrena mediante destilacion de conocimiento de Depth Anything V2 Small (`depth-anything/Depth-Anything-V2-Small-hf`, Apache-2.0). Cada estudiante parte de pesos aleatorios; ningun fichero publicado carga ni ajusta un checkpoint de ImageNet. El dataset de entrenamiento son 64.000 imagenes de Megalith-10M con limite por fotografo para evitar sobrerrepresentacion de un autor. La loss es un objetivo anclado que combina L1 a escala unitaria, una penalizacion con signo sobre saltos de profundidad del profesor de al menos 0,15, un termino de gradiente y un termino de caracteristicas con peso 0,1 usado solo durante el entrenamiento.

GoDepthV2 corresponde al checkpoint de la epoca 43; GoDepthV2M y GoDepthV2S corresponden a la epoca 50. El diseno busca mantener amplios los saltos de profundidad locales entre superficies vecinas, de modo que en aplicaciones de paralaje o vista multiple los primeros planos se desplacen lo suficiente respecto al fondo. La red lee un recorte "cover" de 176x256 RGB (sin deformacion: una imagen ancha pierde los laterales, una vertical pierde arriba y abajo). GoDepthV2 y GoDepthV2M emiten mapas de 128x88; GoDepthV2S emite 64x44.

## Capacidades

- Estimacion de profundidad monocula a partir de una unica fotografia RGB, con valores mayores indicando superficies mas cercanas.
- Inferencia completamente local en un ESP32-S3 (sin GPU, sin nube, sin ordenador externo), en grafos ESP-DL cuantizados a 8 bits.
- Ejecucion en navegador mediante el grafo ONNX en punto flotante incluido en el repositorio (demo del autor).
- Preservacion de la estructura gruesa de la escena y de los saltos de profundidad locales entre superficies vecinas (util para paralaje y efectos de movimiento 3D).
- No soporta generacion de texto, razonamiento simbolico, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision de un solo proposito.
- No dispone de modo "thinking" ni etiquetas think; no es un modelo de lenguaje.

## Casos de uso

- Camara de presencia de bajo coste en IoT: un ESP32-S3-CAM captura un fotograma, ejecuta GoDepthV2M en ~367 ms y obtiene un mapa de profundidad 128x88 que permite distinguir si un objeto o persona esta cerca de la camara en lugar de solo detectar movimiento por cambio de pixel.
- Robotica educativa con microcontroladores: un robot con ESP32-S3 y camara usa el mapa de profundidad para evitar obstaculos frontales a distancias aproximadas, sin necesitar LiDAR ni un modulo de vision externo.
- Disparadores de accion por proximidad en dispositivos autonomos: sensado de cercania para activar grabacion, iluminacion o alarmas segun el perfil de profundidad, con presupuesto de memoria compatible con la PSRAM de 8 MiB del ESP32-S3-CAM.
- Generacion de efectos de paralaje y 2.5D en el navegador: la demo usa `godepth-v2.onnx` en float32 para desplazar planos de una fotografia segun su profundidad; los mapas conservan en mediana el 80,7 % del paralaje primer plano-fondo del profesor en 94 escenas de holdout con bordes de profundidad fuertes.
- Prototipado rapido de vision 3D economicamente viable: masas de nodos sensores con camara que estiman estructura de escena sin enviar imagenes a la nube, lo que reduce coste de ancho de banda y plantea un despliegue con menor exposicion de datos.
- Investigacion en destilacion extrema: el modelo sirve como referencia reproducible de destilacion de un modelo de 24,8M de parametros a 1,57M y 1,19M, con metricas publicadas por checkpoint y por cuantizacion (float32 frente a grafo de 8 bits).
- Linea base en experimentos de profundidad embebida: util para comparar contra FastDepth, PyD-Net y uPyD-Net en el mismo protocolo de evaluacion (ventana central de retrato de NYU Depth v2, iBims-1, Middlebury 2014 y KITTI), ya que el autor publica las cifras de esos modelos.

## Benchmarks y rendimiento

Correlacion de Spearman (media de pesos iguales) en la ventana central de retrato de NYU Depth v2, iBims-1, Middlebury 2014 y KITTI. La metrica mide la concordancia con cada sensor tras un ajuste por imagen de escala y desplazamiento, no el error metrico de profundidad sin alinear. GoDepthV2 no se entreno con esos cuatro conjuntos de sensores.

| Modelo | Parametros | Spearman (media de pesos iguales, 4 sensores) |
|---|---:|---:|
| Depth Anything V2 Small (profesor) | 24,8M | 0,965 |
| GoDepthV2 (float32) | 1,57M | 0,791 |
| GoDepthV2 (grafo desplegado de 8 bits) | 1,57M | 0,754 |
| FastDepth | no disponible | 0,636 |
| PyD-Net | no disponible | 0,513 |
| uPyD-Net | no disponible | 0,276 |

Error absoluto medio (MAE) frente al profesor en el holdout de 1.000 imagenes ("curve holdout"):

| Modelo | Checkpoint | MAE frente al profesor |
|---|---|---:|
| GoDepthV2 | epoca 43 | 0,1035 |
| GoDepthV2M | epoca 50 | 0,1091 |
| GoDepthV2S | epoca 50 | 0,1158 |

Paralaje y comportamiento en bordes:

| Concepto | Valor |
|---|---|
| Escenas de holdout con bordes fuertes | 94 escenas ("curve-holdout") |
| Paralaje primer plano-fondo conservado (mediana) | 80,7 % del profesor |
| Separacion entre vistas extremas, fila de multitud en calle | 11,77 px (GoDepthV2) frente a 14,21 px (profesor) |

Tiempos de inferencia medidos en un ESP32-S3 (nucleo unico) sobre los grafos publicados:

| Modelo | Parametros | Inferencia en ESP32-S3 |
|---|---:|---|
| GoDepthV2 | 1,57M | 895 ms (894,6 ms redondeado en la grafica publicada) |
| GoDepthV2M | 1,19M | 367 ms (grafo de 4 grupos) |
| GoDepthV2S | Experimental | Requiere mas pruebas |

## Requisitos de hardware

- Inferencia en microcontrolador: ESP32-S3 con PSRAM; el autor referencia una placa ESP32-S3-CAM con 8 MiB de PSRAM. Los grafos ESP-DL ocupan 1.815.824 bytes (GoDepthV2) y 1.294.256 bytes (GoDepthV2M-split).
- Grafos ONNX en float32 para escritorio/servidor: 6.274.829 bytes (GoDepthV2) y 4.790.519 bytes (GoDepthV2M). La huella de VRAM en GPU no esta publicada, pero por tamano (1,57M de parametros y entrada 176x256) caben con holgura en cualquier GPU comercial e incluso en CPU.
- Cabe en GPU de consumo y en CPU: si, sin datos publicados de latencia en esas plataformas.
- Despliegue embebido: runtime ESP-DL (grafo `.espdl`); en navegador con ONNX Runtime o equivalente sobre el `.onnx` float32.
- Formatos y herramientas de despliegue disponibles: PyTorch, ONNX, ESP-DL. No se mencionan soporte para vLLM, llama.cpp, Ollama, TGI ni cuantizacion GGUF.
- Latencia medida en el objetivo principal: 895 ms por inferencia en ESP32-S3 para GoDepthV2 y 367 ms para GoDepthV2M (nucleo unico). Throughput en otras plataformas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Rendimiento | Licencia | Despliegue en MCU |
|---|---|---|---|---|---|
| GoDepthV2 | 1,57M | 176x256 RGB / 128x88 | Spearman 0,791 (float32) y 0,754 (8 bits) en 4 sensores; 895 ms en ESP32-S3 | Apache-2.0 | Si, ESP32-S3 via ESP-DL |
| GoDepthV2M | 1,19M | 176x256 RGB / 128x88 | MAE 0,1091 frente al profesor en holdout de 1.000 imagenes; 367 ms en ESP32-S3 | Apache-2.0 | Si, ESP32-S3 via ESP-DL |
| Depth Anything V2 Small | 24,8M | no disponible en la informacion | Spearman 0,965 en 4 sensores | Apache-2.0 | No en ESP32-S3 (24,8M de parametros) |
| FastDepth | no disponible | no disponible | Spearman 0,636 en 4 sensores | no disponible | No disponible |
| PyD-Net | no disponible | no disponible | Spearman 0,513 en 4 sensores | no disponible | No disponible |
| uPyD-Net | no disponible | no disponible | Spearman 0,276 en 4 sensores | no disponible | No disponible |

## Limitaciones y advertencias

- Precisión muy inferior a la del profesor: 0,791 (float32) y 0,754 (8 bits) frente a 0,965 de Depth Anything V2 Small en el mismo protocolo; la cuantizacion a 8 bits para ESP-DL cuesta aproximadamente 0,04 puntos de Spearman.
- La metrica de comparacion es concordancia con sensores tras ajuste por imagen de escala y desplazamiento; no implica error metrico de profundidad absoluto ni capacidad de medir distancias en metros.
- Entrada con recorte "cover" de 176x256: las fotografias anchas pierden los laterales y las verticales pierden arriba y abajo; no hay redimensionado con deformacion, por lo que el encuadre afecta al mapa resultante.
- Resolucion de salida baja (128x88; 64x44 en GoDepthV2S), insuficiente para detalle fino, siluetas precisas o reconstruccion densa de calidad.
- Conserva una mediana del 80,7 % del paralaje del profesor en 94 escenas con bordes fuertes, es decir, pierde en torno a un quinto del desplazamiento en esas condiciones.
- Las figuras del repositorio son ejemplos ilustrativos seleccionados por regla, no una muestra aleatoria del holdout ni una afirmacion sobre todas las escenas; no generalizar a partir de ellas.
- El informe sellado ("sealed report split") no se empleo en la documentacion publicada; no hay resultados en ese particionado.
- GoDepthV2S es experimental y el propio autor indica que necesita mas pruebas; no lo use en produccion.
- No hay informacion publicada sobre sesgos del modelo, robustez frente a condiciones de iluminacion extremas, fisheye, domina o datos fuera de distribucion, ni sobre idiomas (no aplica).
- Riesgo de alucinacion en el sentido de inventar estructura: al ser una red de profundidad con 1,57M de parametros, puede planear detalles finos o producir saltos falsos en superficies de textura ambigua; no hay evaluacion cuantitativa de este fenomeno en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y aviso; el profesor Depth Anything V2 Small tambien es Apache-2.0.
- El repositorio de Hugging Face ocupa 0,0 GB segun la API, aunque la model card describe ficheros concretos; verifique la disponibilidad real de los artefactos antes de integrar.
- Sin downloads ni likes en la fecha de consulta (0 y 0): proyecto nuevo (creado el 2026-12-16), sin comunidad establecida ni mantenimiento verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loganrickert/GoDepthV2
- Profesor (Depth Anything V2 Small): https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Repositorio oficial de Depth Anything V2: no disponible en la informacion proporcionada
- Paper, blog o demo del autor: no disponible en la informacion proporcionada (se mencionan figuras y una demo de navegador dentro del propio repositorio de Hugging Face)

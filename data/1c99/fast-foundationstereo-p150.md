# 1c99/fast-foundationstereo-p150

## Resumen

`1c99/fast-foundationstereo-p150` es un paquete de despliegue del checkpoint C-Fast-FoundationStereo de NVIDIA (14,6 M de parámetros) adaptado para ejecutarse sobre hardware Tenstorrent p150. El modelo subyacente, `nvidia/c-fast-foundationstereo`, es una variante de licencia comercial de Fast-FoundationStereo (arXiv:2512.11130), un sistema de emparejamiento estéreo y estimación de profundidad diseñado para funcionar en tiempo real y en régimen zero-shot sobre pares de imágenes rectificadas.

El paquete no modifica los pesos: los envuelve en un contenedor gestionado por `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) que expone un servidor HTTP propio en el puerto 20000 con un endpoint `/predict` para enviar pares estéreo y recibir disparidad (y profundidad si se aportan focal y baseline). Es relevante porque demuestra la portabilidad de modelos de visión de NVIDIA a aceleradores Tenstorrent mediante perfiles de servicio seleccionables (`fast` y `accurate`) que ajustan la precisión de las operaciones convolucionales y matriciales.

La tarea es estimación de profundidad densa a partir de un par de cámaras rectificado, con una resolución de trabajo fija de 480 x 640 y una disparidad máxima de 192 píxeles. El repositorio ocupa 3,2 GB e incluye el código del servidor, el cliente de referencia y un par estéreo sintético de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estéreo con extractor EdgeNeXt-small, volumen de coste por correlación y concatenación group-wise a cuarto de resolución (48 niveles de disparidad), filtrado 3D con atención de características, transformer de una capa sobre el eje de disparidad, 8 iteraciones de refinamiento ConvGRU selectivo y upsampling convexo aprendido |
| Parametros totales | 14,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana de entrada fija de 480 x 640 píxeles con disparidad máxima de 192 píxeles |
| Tipos de cuantizacion | no disponible; el paquete usa pesos en bf16 con acumulación fp32 y precisión de operaciones configurable por perfil (HiFi2 o HiFi4) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | NVIDIA Open Model Agreement (etiqueta `other` en Hugging Face) |
| Formato de pesos | no disponible en la información proporcionada; el repositorio pesa 3,2 GB y descarga los pesos de `nvidia/c-fast-foundationstereo` en la revisión `c71bfc0e017e140d41453d7da632cd5dd6208171` |

## Arquitectura y entrenamiento

El modelo es C-Fast-FoundationStereo, el checkpoint de 14,6 M de parámetros con licencia comercial de Fast-FoundationStereo. La arquitectura parte de un extractor de características EdgeNeXt-small destilado desde FoundationStereo. Sobre las características se construye un volumen de coste a cuarto de resolución con 48 niveles de disparidad mediante correlación y concatenación group-wise. El volumen se filtra con convoluciones 3D dotadas de atención de características y una capa de transformer que opera a lo largo del eje de disparidad. A continuación, ocho iteraciones de refinamiento ConvGRU selectivo actualizan la disparidad de forma iterativa, y un módulo de upsampling convexo aprendido la lleva a resolución completa.

La entrada es un par RGB rectificado (PNG o JPEG, ambos del mismo tamaño). La red trabaja a 480 x 640 con disparidad máxima de 192 píxeles: si el par es mayor se recorta por el centro y si es menor se rellena por los bordes, sin reescalado. La salida es la disparidad de la vista izquierda en píxeles y, cuando se proporcionan focal y baseline, la profundidad en las unidades de la baseline. Los detalles de entrenamiento y evaluación se remiten a la model card original de NVIDIA, que no se incluye en la información disponible.

El paquete añade dos perfiles de servicio sobre hardware Tenstorrent p150: `fast`, con pesos bf16 y convoluciones y matmuls del backbone y del filtrado de coste en HiFi2 con acumulación fp32; y `accurate` (por defecto), con pesos bf16 y todas las convoluciones y matmuls en HiFi4 con acumulación fp32, además de normalización GWC, soft-argmin, rejillas de lookup y disparidad corriente en fp32.

## Capacidades

- Estimación de disparidad densa a partir de un par estéreo rectificado, devolviendo la disparidad de la vista izquierda en píxeles.
- Cálculo de profundidad cuando se aportan focal (`fx`) y baseline, con estadísticas de profundidad (mediana, mínimo y máximo) sobre los píxeles con disparidad positiva.
- Estadísticas de disparidad (mínimo, máximo, media y mediana) en la respuesta del servidor.
- Salida de disparidad como PNG en escala de grises de 16 bits, con factor de escala 64.
- Perfil de precisión seleccionable (`fast` o `accurate`) para intercambiar velocidad y exactitud numérica.
- Servidor HTTP propio con los endpoints `POST /predict`, `GET /health`, `GET /info` y un `GET /v1/models` que es un stub, no una API de chat compatible con OpenAI.
- Cliente de referencia en `code/tt_ffs/server/client.py`, solo con biblioteca estándar, que construye la petición desde cualquier par rectificado y escribe el PNG de disparidad de 16 bits.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Percepción robótica: el modelo calcula disparidad densa a 480 x 640 desde un par estéreo rectificado en un p150, lo que permite obtener mapas de profundidad para planificación de agarre o evitación de obstáculos en robots de laboratorio.
- Investigación en endoscopia estéreo quirúrgica: la model card cita explícitamente este escenario; el modelo produce disparidad de la vista izquierda y, con focal y baseline del endoscopio, estadísticas de profundidad útiles para reconstrucción 3D de tejido.
- Evaluación de precisión numérica en aceleradores: al ofrecer los perfiles `fast` (HiFi2) y `accurate` (HiFi4), el paquete sirve para medir el impacto de la precisión de las operaciones en la calidad de la disparidad sobre hardware Tenstorrent.
- Prototipado de pipelines de visión estéreo: el cliente de referencia y el par sintético incluido permiten validar el flujo completo (petición base64, respuesta con PNG de 16 bits y estadísticas) antes de integrar cámaras reales.
- Integración en servicios de inspección con cámaras estéreo calibradas: el endpoint `/predict` acepta pares PNG o JPEG del mismo tamaño y devuelve tiempos por etapa (`decode`, `lock_wait`, `preprocess`, `model`, `total`, `request_total`), lo que facilita el diagnóstico de latencia en producción.
- Benchmarking de portabilidad de modelos NVIDIA a Tenstorrent: el paquete fija la revisión exacta de los pesos (`c71bfc0e...`) y el esquema de manifiesto, lo que permite reproducir comparativas entre el checkpoint original y su ejecución en p150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150). El paquete no está pensado para GPU NVIDIA, CPU ni otros aceleradores.
- VRAM estimada: no disponible; el modelo se ejecuta sobre memoria del dispositivo Tenstorrent p150, no sobre VRAM de GPU.
- GPU recomendadas: no aplica; el despliegue requiere hardware Tenstorrent p150.
- Cabe en GPU de consumo: no, el paquete está ligado a p150.
- Opciones de despliegue: `tt serve 1c99/fast-foundationstereo-p150` (requiere Tenstorrent CLI, instalable con `uv tool install tenstorrent`, y Docker) o `tt-model serve 1c99/fast-foundationstereo-p150` sin el CLI. El servidor escucha en el puerto 20000 o en el siguiente libre.
- La primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles. La respuesta del servidor incluye tiempos por etapa en `timing_ms`, pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1c99/fast-foundationstereo-p150 | 14,6 M | 480 x 640, disparidad máxima 192 px | Disparidad y profundidad estéreo | NVIDIA Open Model Agreement | Hugging Face, requiere Tenstorrent p150 |
| nvidia/c-fast-foundationstereo | 14,6 M | 480 x 640, disparidad máxima 192 px | Disparidad y profundidad estéreo | NVIDIA Open Model Agreement | Hugging Face, checkpoint original |
| FoundationStereo | no disponible | no disponible | Emparejamiento estéreo zero-shot | no disponible | no disponible |

El paquete `1c99/fast-foundationstereo-p150` comparte pesos sin modificar con `nvidia/c-fast-foundationstereo`; la diferencia es el contenedor de despliegue y el backend de ejecución (Tenstorrent p150 frente al checkpoint original). No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: la model card indica explícitamente que no debe emplearse en conducción, navegación ni en ninguna decisión relevante para la seguridad.
- Requiere pares estéreo rectificados (puntos correspondientes en la misma fila); pares sin rectificar producen disparidades incorrectas.
- Resolución de trabajo fija de 480 x 640: las imágenes mayores se recortan por el centro y las menores se rellenan por los bordes, sin reescalado, lo que descarta la información fuera de la ventana procesada.
- Disparidad máxima de 192 píxeles: escenas con disparidades superiores quedan fuera del rango representable.
- El servidor no es una API de chat compatible con OpenAI; `GET /v1/models` es un stub y los campos desconocidos en la petición devuelven 422.
- Licencia NVIDIA Open Model Agreement: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- Dependencia fuerte de hardware: solo funciona en Tenstorrent p150, con Docker y, opcionalmente, el CLI de Tenstorrent; la primera ejecución requiere compilar kernels durante varios minutos.
- No se han publicado resultados de benchmarks ni cifras de latencia en la información disponible, por lo que no es posible evaluar su exactitud frente a alternativas sin medirla directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/fast-foundationstereo-p150
- Modelo base: https://huggingface.co/nvidia/c-fast-foundationstereo
- Paper Fast-FoundationStereo (arXiv:2512.11130): https://arxiv.org/abs/2512.11130
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Par estéreo sintético de ejemplo: https://huggingface.co/1c99/fast-foundationstereo-p150/resolve/main/code/tt_ffs/samples/synthetic_left.png y https://huggingface.co/1c99/fast-foundationstereo-p150/resolve/main/code/tt_ffs/samples/synthetic_right.png

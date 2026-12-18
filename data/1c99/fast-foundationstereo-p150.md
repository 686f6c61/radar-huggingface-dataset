# 1c99/fast-foundationstereo-p150

## Resumen

fast-foundationstereo-p150 es un paquete de despliegue del checkpoint C-Fast-FoundationStereo de NVIDIA, un modelo de estimación de disparidad y profundidad estéreo en tiempo real, empaquetado por el usuario 1c99 para ejecutarse sobre hardware Tenstorrent p150. El modelo original, Fast-FoundationStereo, se describe en el paper arXiv:2512.11130 y está pensado para obtener correspondencia estéreo densa a partir de un par de imágenes rectificadas.

El checkpoint tiene 14,6 millones de parámetros y utiliza un extractor de características EdgeNeXt-small destilado de FoundationStereo, un volumen de coste de correlación y concatenación por grupos a un cuarto de resolución con 48 niveles de disparidad, filtrado de coste mediante convoluciones 3D con atención de características, una capa de transformer sobre el eje de disparidad, ocho iteraciones selectivas de refinamiento ConvGRU y upsampling convexo aprendido. La entrada se procesa a 480 x 640 con una disparidad máxima de 192 píxeles.

La relevancia de este paquete es de infraestructura: no modifica los pesos, sino que los integra en un contenedor servido por `tt-model-manager` para el acelerador p150, exponiendo un servidor HTTP propio con el endpoint `/predict`. No es un modelo de lenguaje ni ofrece una API compatible con chat de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estéreo: EdgeNeXt-small como extractor de características, volumen de coste de correlación y concatenación por grupos, convoluciones 3D con atención de características, transformer de una capa sobre el eje de disparidad, ConvGRU de refinamiento y upsampling convexo aprendido |
| Parametros totales | 14,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 480 x 640 píxeles con disparidad máxima de 192 píxeles |
| Tipos de cuantizacion | no disponible; pesos en bf16 en los perfiles de servicio |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | NVIDIA Open Model Agreement (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible; el paquete descarga los pesos originales de `nvidia/c-fast-foundationstereo` en el commit `c71bfc0e017e140d41453d7da632cd5dd6208171` |

## Arquitectura y entrenamiento

El modelo es C-Fast-FoundationStereo, la variante con licencia comercial del trabajo Fast-FoundationStereo. Recibe un par RGB rectificado (PNG o JPEG, ambas imágenes del mismo tamaño) y produce la disparidad de la vista izquierda en píxeles, además de profundidad cuando se proporcionan la distancia focal y la línea base. La red opera a 480 x 640 con una disparidad máxima de 192 píxeles: si el par es mayor se recorta por el centro y si es menor se rellena por los bordes, sin reescalado.

El pipeline combina un extractor EdgeNeXt-small destilado de FoundationStereo, un volumen de coste de correlación y concatenación por grupos a un cuarto de resolución con 48 niveles de disparidad, filtrado del coste con convoluciones 3D y atención de características, una capa de transformer sobre el eje de disparidad, ocho iteraciones selectivas de refinamiento ConvGRU y un upsampling convexo aprendido. Los detalles de entrenamiento, composición del dataset y uso de técnicas de ajuste no están disponibles en la información proporcionada; la model card remite a la del modelo original de NVIDIA.

El paquete añade dos perfiles de servicio sobre Tenstorrent p150: `fast`, con pesos bf16 y el backbone, las convoluciones de filtrado de coste y las matmul en HiFi2 con acumulación fp32; y `accurate` (por defecto), con pesos bf16 y todas las convoluciones y matmul en HiFi4 con acumulación fp32, además de normalización GWC, soft-argmin, rejillas de lookup y disparidad en fp32.

## Capacidades

- Estimación de disparidad densa a partir de un par estéreo rectificado, devolviendo la disparidad de la vista izquierda en píxeles.
- Cálculo de profundidad cuando se facilitan `fx` (distancia focal en píxeles) y `baseline` (línea base de la cámara), con estadísticas de profundidad en la unidad de la línea base.
- Salida de imagen de disparidad como PNG de 16 bits en escala 64, junto con estadísticas (mínimo, máximo, media y mediana).
- Recorte centrado o relleno de bordes automático para adaptar el par de entrada a la ventana de 480 x 640 sin remuestreo.
- Servidor HTTP propio con `POST /predict`, `GET /health` e `GET /info`; `GET /v1/models` es un stub y no hay API de chat compatible con OpenAI.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Percepción robótica: obtención de mapas de profundidad densos a partir de una pareja de cámaras estéreo calibradas para planificación de agarre o evitación de obstáculos en entornos controlados de laboratorio.
- Investigación en endoscopia estéreo quirúrgica: reconstrucción de profundidad de tejidos a partir de pares rectificados, con la ventana de 480 x 640 y la disparidad máxima de 192 píxeles como límites de diseño.
- Evaluación de hardware Tenstorrent p150: el paquete sirve como referencia para medir latencia y throughput de un modelo de visión en el acelerador, con los perfiles `fast` y `accurate` como puntos de comparación.
- Prototipado de pipelines de visión estéreo: el cliente `code/tt_ffs/server/client.py` (solo biblioteca estándar) permite construir peticiones desde cualquier par rectificado y exportar la disparidad en PNG de 16 bits.
- Validación de calibración de cámaras: al comparar la disparidad estimada con la profundidad conocida de una escena sintética, se puede comprobar la consistencia de `fx` y `baseline`.
- Integración en contenedores de inferencia: el empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) facilita desplegar el modelo con `tt serve` o `tt-model serve` sin gestionar manualmente los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150, con malla P150. No se indica soporte para GPU NVIDIA, AMD ni CPU.
- VRAM estimada: no disponible; el modelo se ejecuta en el acelerador p150, no en GPU.
- GPU recomendadas: no aplica; no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el paquete está orientado exclusivamente a p150.
- Opciones de despliegue: `tt serve 1c99/fast-foundationstereo-p150` (requiere Tenstorrent CLI, Docker y hardware p150) o `tt-model serve 1c99/fast-foundationstereo-p150`. El servidor escucha en el puerto 20000 o en el siguiente libre.
- La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponible; la respuesta incluye un campo `timing_ms` con desglose de decode, lock_wait, preprocess, model, total y request_total, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| fast-foundationstereo-p150 | 14,6 M | 480 x 640, disparidad máxima 192 px | NVIDIA Open Model Agreement | Tenstorrent p150 | Paquete en Hugging Face (0 descargas, 0 likes) |
| nvidia/c-fast-foundationstereo | 14,6 M | 480 x 640, disparidad máxima 192 px | NVIDIA Open Model Agreement | no disponible en la información proporcionada | Modelo base en Hugging Face |
| FoundationStereo | no disponible | no disponible | no disponible | no disponible | Modelo del que se destila el extractor de características |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido a investigación en profundidad estéreo; la model card excluye explícitamente conducción, navegación y cualquier decisión relacionada con la seguridad.
- Requiere pares estéreo rectificados: si las imágenes no están rectificadas, los puntos correspondientes no comparten fila y la estimación de disparidad se degrada.
- Ventana fija de 480 x 640 con disparidad máxima de 192 píxeles; pares mayores se recortan por el centro y pares menores se rellenan, sin remuestreo, lo que puede descartar información relevante en los bordes.
- La licencia NVIDIA Open Model Agreement impone condiciones para uso comercial; conviene revisar el texto completo antes de integrarlo en productos.
- El servidor no es compatible con la API de chat de OpenAI; `GET /v1/models` es un stub y los campos desconocidos en la petición devuelven 422.
- Dependencia de hardware específico (Tenstorrent p150) y de Docker; no hay ruta de despliegue documentada para GPU o CPU.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de disparidades erróneas en regiones oclusivas, texturas repetitivas o superficies sin textura.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un paquete reciente sin validación comunitaria documentada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1c99/fast-foundationstereo-p150
- Modelo base: https://huggingface.co/nvidia/c-fast-foundationstereo
- Paper Fast-FoundationStereo: https://arxiv.org/abs/2512.11130
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md

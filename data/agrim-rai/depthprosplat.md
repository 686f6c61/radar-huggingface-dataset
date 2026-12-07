# agrim-rai/depthProSplat

## Resumen

DepthProSplat-ConvNeXt es una red feed-forward de 3D Gaussian Splatting (3DGS) para síntesis de vistas noveles a partir de una única imagen RGB. Desarrollada por el usuario agrim-rai, toma como entrada una imagen, un mapa de profundidad métrica generado por Apple Depth Pro y un mapa de normales de superficie generado por Marigold, y los eleva a 294.912 gaussianas 3D anisotrópicas organizadas en dos capas de profundidad (384 × 384 × 2). El objetivo es la reconstrucción 3D de una sola vista con capacidad de desoclusión y relighting en tiempo real.

La arquitectura emplea un backbone ConvNeXt-Small preentrenado en ImageNet-22k y ajustado a 384 píxeles, adaptado para aceptar una entrada geométrica de 7 canales (RGB, log-profundidad y normales XYZ). Sobre él se monta un puente ASPP (Atrous Spatial Pyramid Pooling) y un decodificador tipo UNet que predice 14 parámetros gaussianos por capa. La segunda capa está específicamente diseñada para modelar geometría ocluida tras discontinuidades de profundidad, lo que permite sintetizar vistas con desoclusión plausible.

El modelo es relevante porque combina dos estimadores de geometría de referencia (Depth Pro y Marigold) con un decodificador 3DGS ligero en un único paso hacia adelante, evitando optimización por escena. No obstante, el repositorio no incluye métricas de evaluación, licencia declarada ni documentación de entrenamiento, y no registra descargas ni interacciones en Hugging Face en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (backbone) + ASPP + decodificador UNet; predicción de gaussianas 3D en dos capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 384 × 384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`depthProSplat.pt`); código en `model.py` |
| Resolución de entrada | 384 × 384 (RGB + profundidad + normales) |
| Número de gaussianas | 294.912 (384 × 384 × 2 capas) |
| Canales de entrada | 7 (RGB 3 + log-profundidad 1 + normales XYZ 3) |
| Salida por gaussiana | 14 parámetros por capa (Δxyz, escala 3D, cuaternión, opacidad, RGB residual) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `convnext_small.fb_in22k_ft_in1k_384`, un ConvNeXt-Small preentrenado en ImageNet-22k y ajustado en ImageNet-1k a 384 píxeles. El primer nivel de la red se modifica para aceptar 7 canales en lugar de 3, incorporando el logaritmo de la profundidad métrica y las normales de superficie como canales adicionales. Se añaden stems de salto de alta resolución con `stride=1` para preservar detalle espacial. La salida del backbone pasa por un puente ASPP que captura contexto multiescala y por un decodificador UNet que produce los parámetros gaussianos.

Cada capa predice 14 valores por píxel: desplazamiento de posición (Δxyz), escala 3D, rotación en forma de cuaternión, opacidad y color RGB residual. La capa 1 modela superficies visibles de primer plano y fondo; la capa 2 predice geometría ocluida detrás de discontinuidades de profundidad, lo que habilita la desoclusión en vistas noveles. La inferencia es un único paso hacia adelante con la cámara intrínseca de entrada (por ejemplo, `K_src` con focal 300 y centro 192 en la entrada de 384 × 384).

No se proporciona información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Reconstrucción 3D de una sola vista: eleva una imagen RGB con profundidad y normales a un conjunto de 294.912 gaussianas 3D anisotrópicas.
- Síntesis de vistas noveles (NVS) en tiempo real a partir de una única imagen.
- Desoclusión de doble capa: la segunda capa predice geometría detrás de discontinuidades de profundidad.
- Relighting 3D: al disponer de geometría gaussiana explícita, permite recomponer la escena con nuevas condiciones de iluminación.
- Integración de estimadores de geometría: consume profundidad métrica de Apple Depth Pro y normales de Marigold como entradas.
- Inferencia en un solo paso hacia adelante, sin optimización por escena.
- No soporta tool calling, function calling, agentes ni razonamiento multilingüe: es un modelo puramente visual y geométrico.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Reconstrucción 3D de producto a partir de una foto: un catálogo de comercio electrónico puede generar vistas 360° de un objeto con una sola imagen y profundidad estimada, usando la salida gaussiana para renderizar ángulos nuevos sin captura multivista.
- Realidad aumentada y virtual: insertar objetos reconstruidos en escenas AR/VR con geometría gaussiana ligera (294.912 primitivas) apta para renderizado en tiempo real.
- Relighting en postproducción: al separar geometría y color residual, un estudio puede recolocar fuentes de luz virtuales sobre la escena reconstruida para integrar elementos CGI.
- Digitalización de patrimonio: capturar una escultura o fachada con una sola fotografía y un mapa de profundidad para generar una representación 3D navegable con desoclusión de zonas ocultas.
- Robótica y navegación: usar la reconstrucción de una sola vista para estimar geometría de entorno y planificar trayectorias con información de profundidad métrica.
- Generación de contenido para videojuegos: producir assets 3D gaussianos iniciales a partir de concept art o fotografías, que luego se refinan en un motor de renderizado 3DGS.
- Investigación en NVS: banco de pruebas para comparar estrategias de desoclusión de doble capa frente a métodos de optimización por escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint ocupa 0,7 GB en el repositorio y el backbone es ConvNeXt-Small, por lo que se espera un consumo moderado, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el quickstart usa CUDA si está disponible y cae a CPU en caso contrario.
- Compatibilidad con GPU de consumo: probable en tarjetas con suficiente VRAM para ConvNeXt-Small a 384 × 384, pero sin cifra oficial verificada.
- Opciones de despliegue: PyTorch nativo mediante carga directa de `model.py` y `depthProSplat.pt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthProSplat-ConvNeXt | 3DGS feed-forward de doble capa | RGB + profundidad + normales (384 × 384) | 294.912 gaussianas en 2 capas | no disponible | Hugging Face (0 descargas) |
| Apple Depth Pro | Estimación de profundidad métrica monocular | RGB | Mapa de profundidad métrica | no disponible en esta ficha | Público |
| Marigold | Estimación de normales y profundidad por difusión | RGB | Normales / profundidad | no disponible en esta ficha | Público |
| Métodos 3DGS por escena (por ejemplo, variantes de optimización por escena) | Optimización iterativa por escena | Múltiples vistas | Gaussianas 3D | variable | Público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorización explícita hasta que el autor la especifique.
- No hay métricas de evaluación publicadas (PSNR, SSIM, LPIPS) que permitan validar la calidad de la síntesis de vistas noveles.
- El modelo depende de estimadores externos (Depth Pro y Marigold): errores en la profundidad o en las normales se propagan directamente a la geometría gaussiana.
- La entrada está fijada a 384 × 384 y a una cámara intrínseca concreta en el ejemplo; no se documenta generalización a otras resoluciones o intrínsecos.
- La desoclusión de la segunda capa es una predicción generativa: puede alucinar geometría inexistente tras las discontinuidades de profundidad.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición.
- El repositorio no registra descargas ni likes, y la fecha de creación es reciente; no hay evidencia de validación por la comunidad.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes, pese a que la ficha pueda consultarse en contextos de IA generativa.

## Enlaces

- Hugging Face: https://huggingface.co/agrim-rai/depthProSplat
- Apple Depth Pro (estimador de profundidad citado): no disponible en la información proporcionada
- Marigold (estimador de normales citado): no disponible en la información proporcionada
- ConvNeXt (backbone `convnext_small.fb_in22k_ft_in1k_384`): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible
- Repositorio de código adicional: no disponible (el código `model.py` se distribuye dentro del propio repositorio de Hugging Face)

# changh95/moge-2-p150

## Resumen

MoGe-2 p150 es un paquete de despliegue del modelo MoGe-2 ViT-L con cabeza de normales, desarrollado originalmente por Microsoft Research y publicado en este repositorio por el usuario changh95 para su ejecución sobre hardware Tenstorrent p150. El modelo resuelve el problema de la geometría monocular: a partir de una única imagen RGB estima un mapa de puntos 3D métrico en espacio de cámara, profundidad métrica, normales de superficie, una máscara de validez y los intrínsecos de la cámara (distancia focal y campo de visión). Es relevante porque combina escala métrica real con detalle de alta frecuencia, algo que la mayoría de estimadores monoculares no logran simultáneamente.

La arquitectura parte de un codificador DINOv2 ViT-L/14 de 309M de parámetros, al que se añaden un cuello convolucional y cuatro cabezas específicas, sumando 331M de parámetros totales. La imagen se coloca en un lienzo fijo de 1920x1080 que produce 1800 tokens de ViT. El paquete no modifica los pesos originales: es una adaptación de inferencia para el acelerador Tenstorrent p150, con la decodificación de imagen, el ajuste al lienzo, la recuperación de la distancia focal y el desplazamiento de profundidad, y la codificación de salida ejecutándose en la CPU del host.

El interés práctico de esta ficha es doble: por un lado documenta las capacidades del modelo subyacente MoGe-2, y por otro describe un caso concreto de despliegue en hardware no convencional (aceleradores Tenstorrent), con su propio servidor HTTP y formato de petición/respuesta específico, distinto de una API de chat compatible con OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2 ViT-L/14) con cuello convolucional y cuatro cabezas (mapa de puntos, normales, máscara de validez, escala métrica) |
| Parámetros totales | 331M (309M del codificador ViT-L/14) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de una imagen sobre lienzo fijo 1920x1080 (1800 tokens de ViT) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible en la información proporcionada; el paquete descarga los pesos de `Ruicheng/moge-2-vitl-normal` en la revisión `cb0e8bbd6b1e243589717c78e750b1ba4c093acf`; tamaño del repo 9.8 GB |

## Arquitectura y entrenamiento

El modelo es un estimador de geometría monocular basado en un codificador DINOv2 ViT-L/14 de 309M de parámetros, seguido de un cuello convolucional y cuatro cabezas de predicción: mapa de puntos, normales de superficie, máscara de validez y escala métrica. La entrada es una imagen RGB que se normaliza a un lienzo canónico de 1920x1080 mediante letterboxing (opción `pad`, por defecto) o redimensionado directo (opción `stretch`), generando una rejilla de 32x57 tokens (1800 tokens de ViT). La salida se devuelve a la resolución de entrada e incluye profundidad métrica, puntos 3D en espacio de cámara, normales unitarias, máscara y intrínsecos estimados.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) no están disponibles en la información proporcionada; la model card remite explícitamente a la model card y repositorio originales de Microsoft Research para esos datos. La innovación destacable del trabajo original, según el título del paper, es la obtención de escala métrica precisa junto con detalles nítidos en la geometría estimada. En este paquete concreto, la particularidad es de despliegue: la red se ejecuta en el chip Tenstorrent p150 mientras el host CPU realiza el preprocesado y postprocesado (decodificación de imagen, ajuste al lienzo, recuperación de focal y desplazamiento de profundidad, redimensionado y codificación de salida).

## Capacidades

- Estimación de profundidad métrica a partir de una única imagen RGB.
- Generación de mapas de puntos 3D métricos en espacio de cámara.
- Predicción de normales de superficie unitarias.
- Generación de máscara de validez para píxeles no fiables.
- Estimación de intrínsecos de cámara: distancia focal y campo de visión horizontal y vertical.
- Aceptación opcional de un `fov_x` conocido (entre 1 y 179 grados), en cuyo caso solo se estima el desplazamiento de profundidad.
- Múltiples formatos de salida: `npz` en base64 dentro del JSON, `npz_binary` como cuerpo de respuesta, PNG de 16 bits para profundidad y 8 bits para normales y máscara, y `json` con listas anidadas (limitado a imágenes de hasta 512x512 píxeles).
- Re-proyección forzada de puntos a partir de profundidad e intrínsecos (opción `force_projection`, activada por defecto).
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health`, `GET /info` y un stub `GET /v1/models` (no es una API de chat).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento: es un modelo puramente visual y geométrico.

## Casos de uso

- Anotación de datasets de visión 3D: el modelo genera mapas de puntos métricos y normales para imágenes individuales, lo que permite preetiquetar escenas y reducir el trabajo manual en la construcción de datasets de profundidad o geometría.
- Previsualización de escenas 3D: a partir de una foto se obtiene una nube de puntos con escala métrica y normales, suficiente para generar vistas previas interactivas o prototipos de reconstrucción antes de recurrir a métodos multi-vista más costosos.
- Análisis offline de imágenes de arquitectura o ingeniería: la estimación de intrínsecos y profundidad métrica permite medir distancias aproximadas y orientaciones de superficies en fotografías de obra o interiores, con la salvedad de que la escala depende de la calibración del modelo.
- Realidad aumentada y sustitución de fondo: la profundidad y la máscara de validez permiten segmentar primer plano y fondo y colocar objetos virtuales con oclusión coherente en aplicaciones de prototipado.
- Robótica y navegación asistida en prototipos: la profundidad métrica de una sola cámara RGB sirve como entrada para planificación de trayectorias o evitación de obstáculos en entornos controlados, evitando el coste de un sensor de profundidad dedicado.
- Investigación en geometría monocular: el paquete facilita reproducir el modelo sobre hardware Tenstorrent p150 y comparar sus salidas con las de la implementación original en GPU, útil para estudios de portabilidad y eficiencia energética.
- Evaluación de aceleradores Tenstorrent: sirve como caso de referencia de un modelo de visión desplegado con `tt-model-manager`, con métricas de latencia y compilación de kernels útiles para equipos que evalúan esa plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de métricas como MMLU, HumanEval o GSM8K (no aplicables a un modelo de geometría), ni métricas específicas de profundidad o normales. Tampoco se detallan cifras de latencia o throughput más allá de la mención a "Expected performance" para CPUs x86-64 con AVX2 y FMA, cuyos valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- Acelerador Tenstorrent p150 obligatorio (malla `P150`); no se contempla ejecución en GPU convencional dentro de este paquete.
- CPU host x86-64 con AVX2 y FMA (x86-64-v3) para la ruta rápida del host; en otras CPUs el servidor usa una ruta más lenta.
- Docker necesario para el despliegue mediante `tt serve` o `tt-model serve`.
- VRAM estimada para inferencia: no disponible (no aplica a GPU; el modelo corre en el chip p150).
- GPU recomendadas: no aplica; el paquete está diseñado para hardware Tenstorrent.
- ¿Cabe en GPU de consumo? No disponible para este paquete; el modelo original de 331M de parámetros sería manejable en GPUs de consumo, pero esta ficha documenta únicamente el despliegue en p150.
- Opciones de despliegue: `tt serve changh95/moge-2-p150` (con Tenstorrent CLI instalado vía `uv tool install tenstorrent`) o `tt-model serve changh95/moge-2-p150`; el servidor escucha en el puerto 20000 o el siguiente libre.
- La primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput estimados: no disponible.
- Tamaño de respuesta: aproximadamente 39 MB en formato `npz` para una imagen de 1920x1080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-2 p150 (este paquete) | 331M | Imagen única, lienzo 1920x1080 (1800 tokens) | Puntos métricos, profundidad, normales, máscara, intrínsecos | MIT | Hugging Face, requiere Tenstorrent p150 |
| Ruicheng/moge-2-vitl-normal (original) | 331M | Imagen única | Mismos tipos de salida | MIT | Hugging Face, ejecución en GPU |
| Otros estimadores monoculares (p. ej. Depth Anything, MiDaS) | no disponible en la información | Imagen única | Profundidad (relativa o métrica según variante) | no disponible | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con datos verificados en la información proporcionada; los modelos citados como ejemplo no cuentan aquí con especificaciones contrastadas. La diferencia principal de este paquete frente al checkpoint original es el backend de ejecución (Tenstorrent p150 frente a GPU) y la exposición mediante un servidor HTTP propio con formatos de salida específicos.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni mantiene conversaciones; el endpoint `GET /v1/models` es un stub y no debe confundirse con una API de chat compatible con OpenAI.
- Dependencia de hardware muy específica: requiere un acelerador Tenstorrent p150 y Docker; no es portable a GPU o CPU sin el trabajo de adaptación correspondiente.
- La primera puesta en marcha implica compilación de kernels de varios minutos, lo que complica despliegues efímeros o autoescalado.
- La ruta rápida del host exige CPU x86-64 con AVX2 y FMA; en otras CPUs el rendimiento del pre/postprocesado se degrada.
- Formato de salida `json` limitado a imágenes de hasta 512x512 píxeles; para resoluciones mayores hay que usar `npz` o PNG.
- Las respuestas `npz` pueden alcanzar unos 39 MB por imagen de 1920x1080, lo que impone requisitos de ancho de banda y memoria en el cliente.
- La escala métrica es una estimación: sin un `fov_x` conocido, el modelo estima también la focal, lo que introduce incertidumbre adicional en las distancias absolutas.
- La máscara de validez marca píxeles no fiables, pero no elimina el riesgo de geometría incorrecta en superficies reflectantes, transparentes o con texturas repetitivas.
- No hay datos publicados de sesgos, robustez o evaluación cuantitativa en esta información; la model card remite al repositorio original para esos detalles.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de las dependencias (DINOv2, Tenstorrent CLI, Docker) antes de desplegar en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/changh95/moge-2-p150
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Paper: https://arxiv.org/abs/2507.02546
- Repositorio de Microsoft Research: https://github.com/microsoft/MoGe
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Imagen de ejemplo: https://huggingface.co/changh95/moge-2-p150/resolve/main/media/source.png

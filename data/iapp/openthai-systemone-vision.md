# iapp/OpenThai-SystemOne-Vision

## Resumen

OpenThai-SystemOne-Vision es un modelo multimodal de decisión desarrollado por iApp, lanzado junto con AIEAT como parte de la familia OpenThai (anteriormente OpenThaiGPT). Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-0.8B-Base que transforma el paradigma de los agentes de interfaz gráfica: en lugar de generar texto de forma autorregresiva, el modelo recibe un estado (texto o JSON, opcionalmente acompañado de hasta cuatro imágenes) y un conjunto de preguntas tipadas, y devuelve respuestas estructuradas en una única pasada forward.

La variante Vision añade un codificador visual ViT de 100M de parámetros y una cabeza de predicción de coordenadas de 9M, alcanzando 862M de parámetros totales. Incorpora un cuarto tipo de pregunta, `point`, que devuelve coordenadas normalizadas sobre una captura de pantalla junto con una probabilidad de abstención y candidatos agrupados a partir del mapa de atención, al estilo GUI-Actor. Esto permite convertir una captura en un clic sin generar texto intermedio.

El modelo está especializado en control de escritorio mediante comprensión de comandos de voz en tailandés e inglés, selección de controles a través de APIs de accesibilidad (UI Automation, macOS Accessibility, AT-SPI) y localización visual de elementos en pantallas de Windows, macOS y Linux. Su relevancia radica en ofrecer una alternativa abierta (Apache 2.0) y ligera para pipelines de computer-use que requieren baja latencia y salidas deterministas, sin depender de modelos generativos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B + ViT 100M + cabeza de puntos 9M) |
| Parametros totales | 862.326.339 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite practico: 8k tokens visuales por peticion) |
| Tipos de cuantizacion | No disponible en la model card; existe build GGUF para llama.cpp |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repo separado |
| Imagenes por peticion | Hasta 4 |
| Resolucion de imagen | 1280x800 aprox. 1.000 tokens a 32 px/token; `detail: high` hasta 1920x1200 |
| Tipos de pregunta | choice, score, noul, point |
| Tamano del repo | 8,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base y le añade un codificador visual ViT de aproximadamente 100M de parámetros junto con una cabeza de regresión de coordenadas de 9M. La interfaz no es generativa: el modelo recibe un estado compuesto por texto o JSON más hasta cuatro imágenes y un diccionario de preguntas tipadas (`choice`, `score`, `noul`, `point`), y produce respuestas estructuradas en una sola pasada forward. El tipo `point` devuelve coordenadas normalizadas, una probabilidad de abstención y candidatos derivados de agrupar los tokens del mapa de atención por encima de un umbral, siguiendo el enfoque GUI-Actor.

El entrenamiento se ha iterado en varias versiones: v1.1 (2026-09-24) incorporó comprensión de comandos de voz en tailandés; v1.3 (2026-09-26) se entrenó sobre pantallas reales de Windows 11 y macOS y añadió `point_refine`; v1.4 (2026-09-28) mejoró el clic en aplicaciones de Windows e iconos; y v1.5 (2026-11-20) aprendió a seleccionar controles mediante listas de accesibilidad y a responder `none` cuando el control no existe. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas de elección (`choice`), puntuación (`score`), sí/no/no sabe (`noul`) y localización visual (`point`).
- Localización de elementos sobre capturas de pantalla con coordenadas normalizadas, confianza y probabilidad de abstención.
- Selección de controles de interfaz a partir de listas de accesibilidad (UI Automation en Windows, Accessibility API en macOS, AT-SPI en Linux), con hasta aproximadamente 120 opciones por pregunta.
- Comprensión de comandos de voz en tailandés para control manos libres del ordenador, con 21 operaciones (SEARCH, CLICK_NTH, OPEN_WEBSITE, QUIT_APP, PLAY_PAUSE, LIKE, COMMENT, NONE, entre otras) y slots `search_site`, `app`, `site`, `key` y `nth`.
- Lectura de pantallas en tailandés e inglés.
- Procesamiento de fotogramas de juego (por ejemplo, Doom desde píxeles) y de documentos.
- Modo texto sin imágenes con la misma API, con puntuaciones iguales o superiores a la versión v0.3 del modelo textual.
- Soporte de hasta cuatro imágenes por petición y 8k tokens visuales.

## Casos de uso

- Agentes de escritorio basados en accesibilidad: una aplicación que enumera los controles de la ventana activa puede preguntar al modelo qué elemento corresponde a un comando en tailandés o inglés, recibiendo un índice o `none` sin necesidad de captura de pantalla.
- Control por voz manos libres: un controlador local en macOS o Windows transcribe un comando hablado en tailandés, lo envía junto con el título de la aplicación y la ventana, y el modelo devuelve la operación y su objetivo (por ejemplo, `OPEN_WEBSITE` con el slot `site`).
- Automatización de pruebas de interfaz: dado un objetivo y una captura, el modelo devuelve las coordenadas del elemento a pulsar, lo que permite generar scripts de test que se adaptan a cambios de tema claro/oscuro o de escala de pantalla.
- Atención al cliente con lectura de pantalla: un asistente remoto puede interpretar capturas enviadas por el usuario y localizar el botón o campo relevante para guiarle paso a paso.
- Enrutamiento y moderación multimodal: usando preguntas `choice` o `score` sobre texto e imágenes, el modelo puede clasificar contenido o decidir la herramienta adecuada en un pipeline de agentes.
- Agentes de juego desde píxeles: procesamiento de fotogramas de baja resolución (aproximadamente 80 tokens por fotograma de 320x240) para decidir la siguiente acción en entornos tipo Doom.
- Verificación de estado de página: la pregunta `noul` permite comprobar si una página ha terminado de cargar antes de continuar un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas entre versiones (por ejemplo, v1.5 responde `none` en el 51-78 % de los comandos cuyo control falta, frente al 8-15 % de v1.4), pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 1,7 GB para los 862M de parámetros, más overhead de activaciones y del codificador visual.
- En cuantización de 8 bits: en torno a 0,9-1 GB; en 4 bits: aproximadamente 0,5-0,6 GB (estimaciones según el tamaño de parámetros; no confirmadas en la model card).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más de VRAM en cuantización.
- GPU recomendadas para producción: A100, H100 o L40S para lotes grandes y baja latencia; RTX 4090 para desarrollo y despliegues pequeños.
- Opciones de despliegue: el paquete Python `openthai-systemone[vision]` con PyTorch para el modo completo (incluida la cabeza `point`); llama.cpp mediante `llama-server` con el build GGUF `iapp/OpenThai-SystemOne-Vision-GGUF` para preguntas `choice`, `score` y `noul` con o sin captura (sin cabeza `point`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Enfoque |
|---|---|---|---|---|---|
| OpenThai-SystemOne-Vision | 862M | No disponible (8k tokens visuales) | Texto + imagen | Apache 2.0 | Decisión tipada y grounding GUI |
| OpenThai-SystemOne (texto) | 750M | No disponible | Texto/JSON | Apache 2.0 | Decisión tipada sin visión |
| Qwen3.5-0.8B-Base | 800M aprox. | No disponible | Texto | No disponible | Modelo base generativo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas, lo que limita su uso a pipelines de decisión predefinidos.
- El tipo `point` no está disponible en el build GGUF; en llama.cpp el clic se reduce a elegir entre controles leídos por la aplicación.
- En capturas públicas con zoom, v1.5 queda ligeramente por detrás de v1.4 según la propia model card.
- La reproducción de Doom desde píxeles empeoró en v1.4 respecto a v1.3.
- La tasa de abstención correcta (`none`) en v1.5 es del 51-78 %, por lo que se recomienda validar en la aplicación que el control elegido guarda relación con el comando antes de ejecutar el clic.
- Soporte lingüístico limitado a tailandés e inglés; no se documentan otros idiomas.
- No se especifican sesgos conocidos, riesgos de alucinación ni detalles sobre el dataset de entrenamiento en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B-Base.
- El límite de cuatro imágenes y 8k tokens visuales por petición restringe escenarios con muchas capturas o resoluciones muy altas.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai-SystemOne-Vision
- Build GGUF: https://huggingface.co/iapp/OpenThai-SystemOne-Vision-GGUF
- Modelo textual: https://huggingface.co/iapp/OpenThai-SystemOne
- Repositorio del paquete: https://github.com/iapp-technology/openthai-systemone
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base

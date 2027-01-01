# hooke007/Prism-K2-lite

## Resumen

Prism K2 Lite es un repositorio de shaders de superresolución de imagen de un solo fotograma (single-frame upscaling) publicados por el usuario hooke007, derivados de los modelos base mycode002/Prism-K2-Flash-400K y mycode002/Prism-K2-Pro-600K. No se trata de un modelo de lenguaje: el repositorio distribuye implementaciones en GLSL y HLSL pensadas para integrarse en mpv/libplacebo (reproducción de vídeo) y en Magpie (escalado de ventanas en Windows).

La propuesta práctica es ofrecer dos variantes de calidad: Flash 400K, más ligera y rápida, orientada a vídeo 1080p con un ajuste de partida de CAP 66, y Pro 600K, con mayor coste computacional y pensada para ampliaciones de 1,5× y 2× con CAP 75–100. El repositorio se publica bajo licencia GPL-3.0 y está etiquetado con el idioma chino, lo que sugiere que la documentación y la comunidad objetivo son de habla china.

Su relevancia radica en que traslada técnicas de superresolución basadas en modelos a un formato ejecutable en tiempo real sobre GPU de consumo dentro de reproductores y utilidades de escritorio, sin necesidad de un servidor de inferencia. El tamaño del repositorio figura como 0,0 GB en los metadatos de Hugging Face y no se proporcionan parámetros, contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (shaders GLSL/HLSL derivados de los modelos base Prism-K2-Flash-400K y Prism-K2-Pro-600K; arquitectura de red del modelo base no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: modelo de superresolucion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) segun metadatos de la model card |
| Licencia | GPL-3.0 |
| Formato de pesos | GLSL y HLSL (shaders); pesos del modelo original no disponibles |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de red de los modelos base Prism-K2-Flash-400K ni Prism-K2-Pro-600K. Lo unico documentado es que se trata de modelos de superresolución de imagen de un solo fotograma («单帧超分»), y que el repositorio hooke007/Prism-K2-lite redistribuye artefactos ejecutables en forma de shaders GLSL para libplacebo/mpv y HLSL para Magpie. La nomenclatura 400K y 600K podría referirse al tamaño del modelo base (400 000 y 600 000 parámetros, respectivamente), pero no se confirma en la documentación.

Tampoco se detallan los datos de entrenamiento, el número de tokens o imágenes vistas, ni si se emplearon técnicas de ajuste fino supervisado o preferencias. La model card menciona dos variantes con distinto coste computacional: Flash, descrita como más ligera y rápida, y Pro, con mayor carga de cálculo y orientada a la calidad; también hace referencia a un parámetro ajustable CAP (valores recomendados 66 para Flash en vídeo 1080p y 75–100 para Pro en ampliaciones de 1,5× y 2×), cuyo significado técnico exacto no se explica en la información proporcionada.

## Capacidades

- Superresolución de imagen de un solo fotograma, con dos perfiles de calidad y coste computacional (Flash 400K y Pro 600K).
- Integración en mpv mediante libplacebo a través del shader GLSL «Prism_K2_Flash_400K_lite_RT.glsl».
- Integración en Magpie para escalado de ventanas en tiempo real.
- Ajuste configurable tipo CAP para equilibrar calidad y carga de GPU (66 en Flash para 1080p; 75–100 en Pro para 1,5×–2×).
- Ejecución en tiempo real en GPU, al implementarse como shaders.
- Soporte documental en chino.
- No hay soporte documentado de generación de texto, tool calling, agentes, visión como tarea de comprensión ni capacidades multilingües más allá del chino.

## Casos de uso

- Reproducción de vídeo 1080p en mpv con escalado mejorado: cargando el shader GLSL de Flash mediante libplacebo y el ajuste CAP 66 se obtiene una mejora de detalle con un coste moderado de GPU, adecuado para equipos de consumo.
- Upscaling a 1,5× o 2× de ventanas de escritorio con Magpie: la variante Pro, con CAP entre 75 y 100, prioriza la calidad de imagen en ampliaciones de factor alto.
- Restauración de vídeo de baja resolución en reproducción offline: aplicar Flash sobre contenido 1080p escalado a 4K en reproductores compatibles con libplacebo.
- Escalado de ventanas de aplicaciones de escritorio con GPU de gama media: uso de Flash como opción por defecto recomendada por el autor, con coste menor que Pro.
- Integración en pipelines de vídeo con mpv y GPU: los shaders GLSL permiten encajar el escalado dentro de la cadena de render del reproductor, sin servidores externos.
- Escritorio Windows con Magpie: ampliación de ventanas de aplicaciones y juegos ligeros mediante HLSL, reduciendo la pérdida de nitidez frente al escalado bilineal o bicúbico estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se indican requisitos mínimos de VRAM en la documentación disponible.
- Al tratarse de shaders GLSL/HLSL, la carga recae sobre la GPU en tiempo real; el coste depende del perfil (Flash más ligero, Pro más exigente) y del valor CAP seleccionado.
- GPU recomendadas: no disponible; solo se recomienda Flash como opción de partida para 1080p y Pro para 1,5×–2× cuando se dispone de mayor margen de GPU.
- Compatibilidad con GPU de consumo: no disponible; presumiblemente cualquier GPU compatible con libplacebo o Magpie, pero la documentación no da modelos concretos.
- Opciones de despliegue: mpv con libplacebo (shader GLSL) y Magpie (shader HLSL). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponible |
|---|---|---|---|---|---|
| hooke007/Prism-K2-lite (Flash 400K) | Shader de superresolucion (GLSL/HLSL) | No disponible | No aplica | GPL-3.0 | Si (Hugging Face) |
| mycode002/Prism-K2-Flash-400K | Modelo base | No disponible | No aplica | No disponible | Referenciado como modelo base |
| mycode002/Prism-K2-Pro-600K | Modelo base | No disponible | No aplica | No disponible | Referenciado como modelo base |

No se dispone de datos de parámetros, contexto ni benchmarks para comparar con alternativas como FSR, NIS o Anime4K.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft sobre el uso combinado y la redistribución; puede ser restrictiva para productos comerciales propietarios.
- El repositorio contiene shaders ejecutables, no un modelo estándar con pesos verificables; la trazabilidad de los modelos base es limitada.
- El tamaño del repositorio se indica como 0,0 GB, lo que puede implicar ausencia de pesos o de artefactos pesados; no se especifica el contenido completo del árbol.
- La documentación y las etiquetas señalan el chino como idioma, sin información sobre soporte multilingüe.
- No hay benchmarks independientes ni precisión documentada; el impacto del parámetro CAP no está explicado.
- Riesgo de alucinación y sesgos: no aplica al tratarse de superresolución, pero sí hay riesgo de artefactos de escalado en contenido con texto o patrones finos, no documentado.
- El único artefacto enlazado directamente en la tarjeta es un shader de Flash; el acceso a Pro, HLSL y otros archivos debe hacerse a través del árbol del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hooke007/Prism-K2-lite
- Shader Flash para mpv/libplacebo: https://huggingface.co/hooke007/Prism-K2-lite/resolve/main/libplacebo_shaders/Prism_K2_Flash_400K_lite_RT.glsl
- Árbol de archivos: https://huggingface.co/hooke007/Prism-K2-lite/tree/main
- Modelo base Flash 400K (referencia): https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Modelo base Pro 600K (referencia): https://huggingface.co/mycode002/Prism-K2-Pro-600K

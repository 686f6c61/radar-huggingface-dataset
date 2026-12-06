# Efficient-Large-Model/SANA-Video_2.5

## Resumen

SANA-Video 2.5 es un modelo generativo de vídeo con audio sincronizado desarrollado por el equipo Efficient-Large-Model (vinculado a NVlabs, el laboratorio de investigación de NVIDIA). Genera clips de 5 a 15 segundos a resolución 768p con audio estéreo a 32 kHz, incluyendo voz, efectos de sonido, ambiente y música, todo en una sola pasada y en segundos sobre una única GPU. El modelo escala la arquitectura de atención lineal híbrida de SANA-Video 2.0 hasta 16B parámetros, combinando un flujo de vídeo de 14B con un flujo de audio de 2B entrenados conjuntamente.

La propuesta diferencial es la eficiencia: gracias a una arquitectura de atención lineal híbrida y a un LoRA de pocos pasos, es capaz de generar vídeo con sonido más rápido que en tiempo real. Según la model card, en una GB200 a 1344×768 con audio, un clip de 5 segundos tarda 2,6 segundos y uno de 15 segundos tarda 9,0 segundos con 8 pasos usando Sol-Engine. Esto lo sitúa como una alternativa práctica a los modelos de vídeo de difusión tradicionales, mucho más costosos en cómputo.

El modelo soporta diálogo hablado en inglés y chino, estructura multi-plano (varios shots en un mismo prompt) y mantiene la coherencia de personajes y escena entre cortes. Se publica bajo licencia Apache 2.0, aunque los componentes de terceros conservan sus propias licencias. En el momento de redactar esta ficha, los pesos aún no están subidos al repositorio: solo está disponible el código de inferencia en el repositorio de GitHub de NVlabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SanaVideo25 (atención lineal híbrida, 3:1 lineal a softmax) |
| Parametros totales | 16B (16.917.427.648): 14B flujo de vídeo + 2B flujo de audio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de texto hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y chino (habla); prompts en en/zh |
| Licencia | Apache 2.0 (pesos); componentes de terceros con sus propias licencias |
| Formato de pesos | no disponible (pesos aún no publicados en el repositorio) |

## Arquitectura y entrenamiento

SANA-Video 2.5 emplea una columna vertebral de atención híbrida que combina capas de atención lineal con capas de atención softmax en una proporción 3:1, siguiendo el diseño de SANA-Video 2.0. El modelo se divide en dos flujos entrenados conjuntamente: un flujo de vídeo de 14B parámetros y un flujo de audio de 2B con 40 capas. Ambos flujos intercambian información en cada capa de vídeo mediante cross-attention alineada en tiempo físico, lo que garantiza la sincronización entre frames y sonido.

El encoder de texto es Qwen3-VL-4B, del que se extraen características de seis capas ocultas con hasta 1024 tokens. El VAE de vídeo es LTX-2.5 (compresión 8×32×32, 128 canales) y el VAE de audio es MiniMax-H3 (forma de onda estéreo a 32 kHz, 40 latentes por segundo). El modelo base usa muestreo de 30 pasos con sampler estocástico (η = 0,6), flow shift 12 para vídeo y 3 para audio, y CFG de 3 a 6 en vídeo y 7 en audio. Un LoRA de pocos pasos separado permite generar con 8 o 4 pasos sin CFG. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación conjunta de vídeo y audio sincronizado en una sola pasada: voz, efectos de sonido, ambiente y música alineados con los frames.
- Diálogo hablado en inglés y chino, con personajes que pronuncian las líneas escritas en el prompt.
- Estructura multi-plano: un único prompt puede describir varios shots y el modelo corta entre ellos manteniendo coherencia de personajes y escena.
- Clips de 5, 10 o 15 segundos a 1344×768, 24 FPS, con audio estéreo a 32 kHz.
- Estilos variados: acción real fotorrealista, anime 2D y animación 3D.
- Generación pocos pasos (8 o 4 pasos) con LoRA, sin CFG, para inferencia más rápida que tiempo real.
- Control de prompt con descripción multimodal integrada, líneas de diálogo etiquetadas y descripciones de sonido y música.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de medios, no un LLM conversacional.

## Casos de uso

- Previsualización rápida de guiones audiovisuales: un guionista puede convertir un prompt con varios shots y diálogos en un clip de 10-15 segundos con voz y sonido para validar ritmo y puesta en escena antes de producir.
- Generación de vídeo publicitario de formato corto: clips de 5 segundos a 768p con música y voz en off generados en segundos, útiles para iterar variaciones creativas a bajo coste.
- Doblaje y localización de contenido: el modelo genera diálogo en inglés o chino directamente desde el prompt, lo que permite producir versiones localizadas de escenas sin grabación de actores.
- Creación de contenido para redes sociales: clips verticales u horizontales de 5-15 segundos con audio integrado, generados en una sola GPU y sin pipeline de postproducción de sonido.
- Prototipado de animación 2D y 3D: la capacidad de generar anime y animación 3D con diálogo permite crear escenas de prueba para series o videojuegos.
- Generación de material de stock sintético: clips cortos con ambiente y música para bancos de imágenes o vídeo, con licencia Apache 2.0 sobre los pesos.
- Investigación en generación multimodal: la arquitectura de atención lineal híbrida y la alineación temporal audio-vídeo sirven como base para experimentos académicos sobre eficiencia en difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de latencia: en una GB200 a 1344×768 con audio, un clip de 5 segundos tarda 2,6 segundos y uno de 15 segundos tarda 9,0 segundos (8 pasos, con Sol-Engine). No se ofrecen cifras de FVD, FAD, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 16B parámetros en precisión de 16 bits, la huella de pesos ronda los 32 GB, a lo que hay que sumar los VAEs y el encoder de texto Qwen3-VL-4B.
- GPU recomendadas: la model card cita una GB200 como hardware de referencia para las cifras de latencia. No se especifican otras GPU compatibles.
- ¿Cabe en GPU de consumo? No disponible. Por tamaño (16B) y por los componentes adicionales, es probable que requiera GPUs de centro de datos, pero no hay confirmación oficial.
- Opciones de despliegue: el código de inferencia está en el repositorio NVlabs/Sana (GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión de vídeo.
- Latencia y throughput: 2,6 s para 5 s de vídeo y 9,0 s para 15 s de vídeo en GB200 con 8 pasos y Sol-Engine; más rápido que tiempo real en ese hardware.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (generación de vídeo con audio sincronizado), por lo que no es posible establecer una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Pesos no publicados: en el momento de la ficha, el repositorio solo contiene el código de inferencia; los pesos del modelo base y del LoRA de pocos pasos se subirán "pronto" según la model card, sin fecha concreta.
- Idiomas de habla limitados a inglés y chino; no se documenta soporte de otros idiomas para diálogo.
- Riesgo de alucinación visual y audio desincronizado en prompts complejos o con muchos shots, aunque la arquitectura está diseñada para alinear audio y vídeo en tiempo físico.
- Sesgos no documentados: la model card no detalla sesgos demográficos, culturales o de representación en los datos de entrenamiento.
- Componentes de terceros con licencias propias: aunque los pesos son Apache 2.0, el VAE de vídeo (LTX-2.5), el VAE de audio (MiniMax-H3) y el encoder de texto (Qwen3-VL-4B) conservan sus licencias, que pueden imponer restricciones adicionales para uso comercial.
- Longitud de contexto y cuantizaciones no documentadas, lo que dificulta planificar despliegues en hardware limitado.
- Duración máxima de 15 segundos por clip; no se documenta generación de vídeo largo por concatenación.
- No es un modelo conversacional: no soporta tool calling ni razonamiento multi-paso, por lo que no debe evaluarse como un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Página del proyecto: https://nvlabs.github.io/Sana/Video25/
- Paper (arXiv): https://arxiv.org/abs/2611.37711
- Repositorio GitHub: https://github.com/NVlabs/Sana
- Demo promocional (vídeo): https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Video25/media/promo/sana_video25_promo.mp4

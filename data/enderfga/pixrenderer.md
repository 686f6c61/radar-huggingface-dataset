# Enderfga/PixRenderer

## Resumen

PixRenderer es un modelo de renderizado generativo de vídeo desarrollado por Enderfga (Fang, Lu, Qian, Shou y colaboradores) que transforma cualquier vídeo de estructura —cajas grises, mapas semánticos, profundidad, dibujos, nubes de puntos, esqueletos o mallas de cuerpo procedentes de un motor de juego o de un agente— en vídeo fotorrealista mientras la estructura todavía se está recibiendo. Está construido como un finetune de Wan2.2-TI2V-5B y suma unos 5.500 millones de parámetros en total, con un transformer causal de 10,2 GB, un encoder de estructura de 5,5 M de parámetros y un decodificador de lectura ("readout") de 26,7 M de parámetros.

Su relevancia técnica reside en dos decisiones: la inferencia prescinde por completo del VAE y el modelo funciona en modo streaming, renderizando cada 12 fotogramas en tan solo cuatro pasos con los bloques anteriores en su caché. Además, incluye una variante bidireccional para clips completos (PixRenderer-Bi) y un refinador opcional que lleva la salida hasta 3840×2112 apoyándose en FlashVSR-v1.1.

La salida por defecto es 1280×704 a 24 fps. El modelo se publica bajo licencia Apache 2.0, aunque parte de los datos de entrenamiento empleados no son redistribuibles, lo que conviene tener presente al evaluar su uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de difusión (variante streaming) sobre Wan2.2-TI2V-5B; sin VAE en inferencia; encoder de estructura (5,5 M) + transformer + readout (26,7 M) |
| Parametros totales | Aproximadamente 5.500 millones (base Wan2.2-TI2V-5B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repositorio contiene directorios `streaming/`, `offline/`, `encoders/`, `refiner/` y `training/` (tamaño total 43,8 GB) |

## Arquitectura y entrenamiento

PixRenderer sustituye el decodificador VAE convencional por un pipeline de tres componentes: un encoder de estructura que convierte los fotogramas de condición en latentes (5,5 M de parámetros), un transformer de 10,2 GB que genera de forma causal bloque a bloque (cada bloque abarca 12 fotogramas), y un decodificador de lectura denominado en el artículo "feature-coupled streaming decoder" (26,7 M de parámetros, almacenado en 32 bits) que transforma los estados ocultos en píxeles. Existe una variante offline, PixRenderer-Bi, con los mismos tres módulos pero atención bidireccional sobre clips completos. Un refinador opcional de 3,2 GB reutiliza el frame encoder y el transformer de un paso de FlashVSR-v1.1 junto a un readout propio para escalar hasta 3840×2112.

El modelo procede de un finetune sobre Wan2.2-TI2V-5B y se distribuye con checkpoints de entrenamiento multi-paso (stage1 y stage2, 10,0 GB cada uno) antes de la destilación hacia los cuatro pasos de inferencia. Aproximadamente la mitad de los clips de entrenamiento son públicos (SolarRenderer dataset); el resto proviene de fuentes con términos restrictivos o no redistribuibles y no se ha publicado.

## Capacidades

- Generación de vídeo condicionada por estructura: acepta cajas grises, mapas semánticos, mapas de profundidad, dibujos, nubes de puntos, esqueletos y mallas de cuerpo como vídeo de condición.
- Renderizado en streaming: produce fotogramas conforme llega la estructura, con caché de los bloques previos, apto para pipelines en tiempo real.
- Control por prompt textual y, opcionalmente, por imagen de referencia o primer fotograma que fija la apariencia.
- Variante bidireccional (PixRenderer-Bi) para clips completos con mayor coherencia global.
- Refinado opcional a 4K (3840×2112) mediante el módulo refiner.
- Salida por defecto a 1280×704 y 24 fps; las estructuras se reescalan a 24 fps.
- No se dispone de información sobre tool calling, function calling, capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de videojuegos: a partir de un blockout de motor de juego (cajas grises o depth) se puede renderizar un previsualizado con aspecto final antes de construir assets, gracias al soporte de estructura arbitraria y al modo streaming.
- Composición de escenas de animación: usando esqueletos o mallas de cuerpo como estructura, PixRenderer produce el render final de personajes con builds distintos a partir de una sola figura guía.
- Previsualización en pipelines de agentes: un agente que emite estructura en tiempo real puede obtener un fotograma fotorrealista por cada bloque de 12 fotogramas, útil como bucle de feedback visual.
- Video-to-video sobre capturas 3D: convertir recorridos de cámara a partir de nubes de puntos o mapas de profundidad en vídeo fotorrealista para demostraciones de producto.
- Generación de material audiovisual rápido: con salida por defecto 1280×704 a 24 fps y solo cuatro pasos por bloque, encaja en flujos de producción donde interesa latencia baja, por ejemplo, storyboards animados.
- Reconstrucción visual de escenas existentes: el refinador opcional permite llevar a 3840×2112 renders para entrega final cuando se parte de una estructura detallada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo streaming cabe en una GPU de 24 GB de VRAM.
- El modelo offline (PixRenderer-Bi) requiere una GPU de 32 GB.
- El refinador 4K cabe en 24 GB de VRAM junto con 36 GB de memoria principal del sistema.
- GPU recomendadas: no disponibles de forma específica en la información proporcionada; por las cifras de VRAM, encajan tarjetas de 24 GB (familia RTX 4090) para el modo streaming y tarjetas de 32 GB o superiores (A100 40 GB, H100) para el modo offline.
- Despliegue: el repositorio GitHub proporciona un script `scripts/render.py` con instalación editable (`pip install -e .`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se indica únicamente la cadencia de renderizado (12 fotogramas en cuatro pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disposición | Notas |
|---|---|---|---|---|---|
| PixRenderer | ~5,5 B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Renderizado condicionado por estructura, streaming, sin VAE |
| Wan2.2-TI2V-5B | 5 B | No disponible | Apache 2.0 | Público | Modelo base del que deriva PixRenderer |
| FlashVSR-v1.1 | No disponible | No disponible | Apache 2.0 | Público | Usado como base del refinador 4K |

## Limitaciones y advertencias

- La mitad de los datos de entrenamiento proviene de fuentes con términos restrictivos o no redistribuibles, lo que conviene revisar antes de reutilizar el modelo en entornos comerciales.
- No hay resultados de benchmarks publicados en la información disponible, por lo que el rendimiento objetivo no está cuantificado frente a alternativas.
- Los idiomas soportados no están declarados; no es posible garantizar la respuesta a prompts en castellano.
- No se especifican los formatos de cuantización admitidos ni soporte para GPUs de consumo de menos de 24 GB.
- La salida se limita a 1280×704 y 24 fps sin el refinador; el refinador 4K necesita además 36 GB de memoria principal.
- Los módulos (encoder de estructura y readout) son específicos de cada transformer y no son intercambiables, lo que complica recomponer configuraciones mixtas.
- No hay datos sobre sesgos, riesgo de alucinación en vídeo o comportamiento con condiciones de estructura incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/Enderfga/PixRenderer
- Página del proyecto: https://enderfga.cn/PixRenderer
- Película en la página del proyecto: https://enderfga.cn/PixRenderer/#film
- Paper (arXiv): https://arxiv.org/abs/2612.41443
- Código: https://github.com/Enderfga/PixRenderer
- Dataset citado en el README: https://huggingface.co/datasets/Enderfga/PixRenderer-Data
- Dataset SolarRenderer: https://huggingface.co/datasets/Enderfga/SolarRenderer-Data
- FlashVSR-v1.1 (usado en el refinador): https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B

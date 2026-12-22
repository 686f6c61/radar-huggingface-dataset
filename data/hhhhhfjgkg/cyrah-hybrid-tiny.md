# Hhhhhfjgkg/cyrah-hybrid-tiny

## Resumen

Cyrah hybrid tiny es un modelo experimental any-to-any publicado por el usuario Hhhhhfjgkg bajo licencia Apache 2.0. Se presenta como un modelo híbrido entrenado desde cero en JavaScript puro, empaquetado en un único archivo `model.safetensors` de 134,09 MB que contiene todos los componentes: un transformer de arquitectura Qwen3, un modelo de n-gramas Witten-Bell, una memoria de coincidencias, un mezclador adaptativo, codecs VQ para imagen y audio, un modelo de sentimiento, el tokenizador y la configuración.

El transformer base es minúsculo: 2 capas, dimensión 32, 2 cabezas de atención (2 KV), FFN de 176 y vocabulario de 1658 tokens, con 95.264 parámetros y contexto de 1024 tokens. El total de parámetros del repositorio asciende a 41.470.061, repartidos entre el transformer, los buffers híbridos y los codecs. El modelo cubre texto (español e inglés), imagen, vídeo, audio, música MIDI, bocetos SVG, mallas 3D y habla (TTS/ASR).

Su relevancia es fundamentalmente académica y de exploración: demuestra una arquitectura híbrida novedosa (transformer + n-grama + memoria de coincidencias con mezcla adaptativa en log-espacio) que mejora la perplejidad frente al transformer puro en validación held-out (3,231 nats/token híbrido frente a 3,663 del transformer). No obstante, el propio autor advierte de que la calidad de las salidas es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (2 capas, d=32, 2 cabezas, FFN 176) + n-grama Witten-Bell orden 4 + memoria de coincidencias + mezclador adaptativo |
| Parametros totales | 41.470.061 (metadatos Hub); transformer: 95.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin versiones GGUF publicadas) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato interno `cyrah-1`, checksum crc32:c41c4d16); archivo único de 134,09 MB |
| Vocabulario | 1658 tokens: 512 texto (16 especiales, 256 bytes, BPE), 256 imagen, 256 audio, 242 música MIDI, 252 boceto, 132 malla 3D, 8 delimitadores v11 |
| Pipeline | any-to-any |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo combina un transformer Qwen3 convencional con dos memorias estadísticas: un modelo de n-gramas Witten-Bell de orden 4 (9.342.657 fichas vistas) y una memoria de coincidencias (3.342.657 fichas, con k=4 y k largo=12). Un mezclador adaptativo con decay 0,8 combina las tres fuentes de logits en espacio logarítmico; `forward()` devuelve el logaritmo de la mezcla híbrida en modo eval, y `model.config.hybrid = False` permite obtener los logits puros del transformer. La mezcla se calcula en NumPy sobre CPU en cada posición y no es diferenciable, por lo que el entrenamiento solo actualiza la parte transformer.

El entrenamiento se realizó desde cero en JavaScript puro y en CPU, con 9.290.496 fichas entrenadas y 4 checkpoints. Los documentos de entrenamiento se distribuyen por modalidad: texto 1618, web 204, chat 386, imagen 1695, caption 1264, vídeo 407, audio 4715, habla 1168, música 2398, boceto 1922, malla 155 y sintético 615. Los componentes generativos incluyen un decoder VQ de imagen independiente de la resolución (256 códigos, parches 8x8, rejilla 16x16), un códec de audio AudioCodec2 a 8000 Hz con RVQ de 3 etapas y fase PGHI + Griffin-Lim, y un clasificador de sentimiento por regresión logística sobre rasgos hasheados.

## Capacidades

- Generación de texto en español e inglés con plantilla de chat (`apply_chat_template`).
- Generación de imagen a cualquier resolución (`generate_image`, parámetros `size`, `width`, `height`).
- Generación de vídeo como secuencia de frames (`generate_video`).
- Generación de audio a 8000 Hz (`generate_audio`).
- Edición de imagen con máscara y prompt (`edit_image`).
- Clasificación de imagen por prompts candidatos (`classify_image`).
- Generación de música: bytes MIDI y audio a 22050 Hz (`generate_music`).
- Generación de bocetos: imagen PNG y SVG (`generate_sketch`).
- Generación de mallas 3D en texto OBJ o GLB (`generate_mesh`).
- Texto a voz (`tts`) y reconocimiento de voz (`asr`) a 8 kHz.
- Descripción de imágenes (`describe_image`).
- Modo híbrido configurable (transformer solo o mezcla completa).
- Carga alternativa como `Qwen3ForCausalLM` estándar sin `trust_remote_code`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre arquitecturas híbridas: el modelo permite reproducir y estudiar la mezcla transformer + n-grama + memoria con métricas de validación publicadas (perplejidad por modalidad), útil para experimentos académicos sobre combinación de modelos estadísticos y neuronales.
- Prototipado multimodal de bajo coste: con 134 MB en un único archivo y ejecución en CPU, sirve para validar pipelines any-to-any (texto, imagen, audio, música, 3D) en entornos sin GPU.
- Educación y demostración: la carga en transformers con `trust_remote_code=True` y la API unificada (`generate_image`, `generate_audio`, `tts`, `asr`, etc.) facilitan talleres sobre modelos multimodales y codecs VQ.
- Generación de bocetos SVG y mallas OBJ/GLB para pruebas de concepto de herramientas de diseño: el modelo emite texto SVG y OBJ directamente, aprovechable en pipelines que consuman formatos vectoriales o 3D.
- Experimentos de TTS/ASR a 8 kHz: útil para probar integraciones de voz de baja fidelidad en sistemas embebidos o demos, siempre que se acepte la baja calidad.
- Clasificación y descripción de imágenes en tareas de etiquetado aproximado: `classify_image` y `describe_image` permiten prototipar clasificadores zero-shot simples, aunque con fiabilidad limitada.
- Banco de pruebas de decodificación híbrida: comparar `model.config.hybrid = True` frente a `False` para medir el efecto de la mezcla en generación de texto.

## Benchmarks y rendimiento

El autor publica métricas de validación en nats por ficha (menor es mejor), sobre 54 ventanas held-out de 128 fichas nunca vistas en entrenamiento (2026-12-22T10:34:21.822Z):

| Modalidad | Híbrido | Transformer | N-grama |
|---|---|---|---|
| Global | 3,231 | 3,663 | 3,599 |
| Texto | 2,802 | 3,526 | 2,784 |
| Imagen | 2,342 | 3,087 | 2,409 |
| Vídeo | 2,581 | 2,604 | 2,608 |
| Audio | 4,633 | 4,619 | 5,111 |
| Música | 0,770 | 1,518 | 1,162 |
| Boceto | 4,367 | 4,399 | 4,523 |
| Malla | 4,899 | 4,940 | 5,112 |
| Habla | 4,266 | 4,255 | 4,926 |
| Caption | 1,535 | 3,027 | 2,665 |

Además, en un conjunto sintético aparte (solo transformer) la métrica es 2,991 nats/ficha. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo completo pesa 134,09 MB y el repositorio 2,4 GB; la inferencia puede ejecutarse en CPU (el autor indica entrenamiento y mezcla híbrida en CPU con NumPy).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía principal documentada); carga alternativa como `Qwen3ForCausalLM` estándar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada; se ofrecen referencias por tamaño y propósito:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cyrah-hybrid-tiny | 41,47 M totales (transformer 95.264) | 1024 | Apache 2.0 | Any-to-any, híbrido transformer + n-grama + memoria |
| Qwen3 (familia) | Desde 0,6 B | Hasta 32 K en versiones pequeñas | Apache 2.0 (según versión) | Solo texto; el transformer de cyrah usa arquitectura Qwen3 |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Solo texto, entrenado en gran volumen |

La comparación con Qwen3 y SmolLM2 es orientativa: cyrah-hybrid-tiny es de uno a tres órdenes de magnitud menor en parámetros y su propuesta es multimodal e híbrida, no un LLM de texto competitivo.

## Limitaciones y advertencias

- Calidad muy baja: el propio autor indica que el texto, las imágenes, el audio, el vídeo, la música, los bocetos, las formas 3D y el habla generados son de baja calidad, y que la transcripción (ASR) y la descripción de imágenes no son fiables.
- Entrenamiento en CPU con 9,29 M de fichas: insuficiente para capacidades lingüísticas o multimodales robustas.
- El decoder de imagen renderiza a cualquier resolución sin pixelado, pero no puede inventar detalle ausente en los códigos VQ.
- El "estado afectivo" (valencia/activación) es una variable simulada que ajusta el muestreo; no implica sentimientos ni conciencia.
- La mezcla híbrida se calcula en NumPy sobre CPU en cada posición y no es diferenciable; solo el transformer se entrena.
- Riesgo de alucinación alto en texto, descripción de imágenes y ASR por la escala del modelo.
- Contexto limitado a 1024 tokens.
- Solo español e inglés.
- Licencia Apache 2.0: permite uso comercial, pero la calidad no es apta para producción.
- Requiere `trust_remote_code=True` para la carga completa; sin ese flag solo se carga el transformer como `Qwen3ForCausalLM`.
- Solo 2 descargas y 0 likes en el Hub: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hhhhhfjgkg/cyrah-hybrid-tiny
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

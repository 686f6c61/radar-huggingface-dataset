# DreamStarPaint/MiraVerse-Omni-H3

## Resumen

MiraVerse-Omni-H3 es un modelo de generación y edición de imágenes condicionada por múltiples modalidades, desarrollado por DreamStarPaint como derivado comunitario del modelo de vídeo MiniMax H3. A diferencia de un pipeline de difusión convencional, el modelo acepta de forma conjunta un prompt de texto, una o varias imágenes de referencia y audio de referencia, y produce una imagen RGB única. La construcción se realiza en Python puro sobre el transformer DiT de MiniMax H3 (50 capas, dimensión oculta 5376), que ha sido sometido a poda por curva AdaLN y cuantización INT8 por filas para reducir el peso del tronco de 62 GB a 21 GB.

El sistema completo encadena un codificador multimodal Qwen3-VL-32B-Instruct-FP8 (del que se toman los estados ocultos de la capa 50, sin lm_head), un VisualVAE de 24 canales con compresión espacial 16x, un AudioVAE que convierte audio a 32 kHz en latentes de 40 Hz con 32 canales y un VAE de imagen 2D que decodifica a RGB. El repositorio ocupa 71,1 GB e incluye los pesos cuantizados y los VAE sin cuantizar. Su relevancia actual radica en que permite inferencia multimodal (texto + imagen + audio) sobre una única GPU NVIDIA A10 de 22,3 GiB, algo inusual para un modelo de esta envergadura y sin dependencia de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) de 50 capas con dimension oculta 5376, derivado del tronco MiniMax H3; codificador multimodal Qwen3-VL-32B-Instruct-FP8; VAE visual (24 canales, compresion espacial 16x), AudioVAE (32 kHz a 40 Hz, 32 canales) y VAE de imagen 2D |
| Parametros totales | No disponible de forma desglosada; el tronco original en bf16 pesa 62 GB y el codificador Qwen3-VL-32B aporta 32B de parametros (34 GB en FP8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje autoregresivo) |
| Tipos de cuantizacion | INT8 por filas en el tronco (con poda por curva AdaLN); FP8 en el codificador Qwen3-VL; VAE sin cuantizar |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | safetensors; biblioteca diffusers |

## Arquitectura y entrenamiento

El modelo no entrena un transformer desde cero: reutiliza el tronco `transformer_ref` de MiniMax H3, un DiT de 50 capas con dimensión oculta 5376 que originalmente genera vídeo y audio. Sobre ese tronco se aplica una poda guiada por la curva de AdaLN y una cuantización INT8 por filas que lo reducen de 62 GB a 21 GB en 11 fragmentos. La condición multimodal se construye mediante un diseño `ref2va`: los tokens de texto, los tokens de imagen de referencia y los tokens de audio de referencia se organizan en una secuencia que atraviesa las 50 primeras capas de Qwen3-VL-32B-Instruct-FP8 para obtener los estados ocultos de texto; las imágenes de referencia se codifican además con el VisualVAE y se añaden como ancla de ruido con t=0,999; el audio se codifica con el AudioVAE como filas de condición que no entran en Qwen.

La generación emplea flow-matching con un shift de 12,0 para la parte visual y de 3,0 para la parte de audio. El tronco denoísa la secuencia conjunta pero solo se conserva el latente de un único fotograma objetivo junto con la fila de audio objetivo; ese latente de fotograma se decodifica mediante el VAE de imagen 2D (AutoencoderKLMiniMaxH3Image, 24 canales a RGB). El modelo no activa las cabezas de salida de vídeo ni de audio del H3 original. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el proyecto es una adaptación de inferencia y no un reentrenamiento documentado.

## Capacidades

- Generación de texto a imagen (text-to-image) con prompts en chino e inglés.
- Edición y generación condicionada por una o varias imágenes de referencia.
- Condicionamiento por audio de referencia (por ejemplo, un archivo WAV de 2 segundos), combinable con texto e imágenes.
- Comprensión multimodal: el codificador Qwen3-VL procesa texto, imagen y audio de forma conjunta antes de la difusión.
- No soporta tool calling ni function calling: es un modelo de difusión, no un modelo de lenguaje conversacional.
- No soporta razonamiento multi-paso ni modo "thinking": no aplica a esta arquitectura.
- No genera vídeo ni audio; solo devuelve una imagen RGB por llamada.
- Inferencia en Python puro mediante `h3_omni_model.py`, sin flujos de ComfyUI.
- Control de tamaño de salida (alto y ancho múltiplos de 32), número de pasos de inferencia y semilla.

## Casos de uso

- Edición de producto en comercio electrónico: usar una foto de referencia del producto más un prompt de texto para generar variantes de escena (fondos, iluminación) manteniendo la identidad visual del artículo; el condicionamiento por imagen de referencia con ancla de ruido t=0,999 preserva la estructura del objeto.
- Generación de arte conceptual con audio como guía de ambiente: combinar un prompt de texto con una referencia de audio (por ejemplo, una grabación de trío de cuerdas) para producir ilustraciones cuya atmósfera se alinea con la referencia sonora, como en el ejemplo "deep-sea jellyfish" documentado.
- Creación de material de marketing multilingüe: redactar el prompt en chino o inglés y generar la imagen asociada, útil para equipos que trabajan con ambos idiomas y necesitan coherencia visual en campañas.
- Prototipado de ilustraciones para juegos o narrativa: aportar varias imágenes de referencia (estilo, personajes) y un prompt descriptivo para obtener una ilustración de portada o de escena, aprovechando que el modelo acepta múltiples referencias visuales.
- Generación de ilustraciones fotográficas o cinematográficas: prompts como "cinematic fantasy artwork" o "photorealistic snow leopard" con 25 pasos de difusión y semilla fija para obtener resultados reproducibles a 1024x768.
- Experimentación en investigación sobre modelos de difusión condicionada por audio: el código y los VAE sin cuantizar permiten modificar la integración de latentes de audio y medir su efecto en la salida visual en una sola GPU.
- Despliegue en entornos con recursos limitados: la poda del tronco y la cuantización INT8 permiten ejecutar el modelo en una NVIDIA A10 de 22,3 GiB, y el parámetro `trunk_park_block` permite mover bloques del tronco a memoria si el VRAM no alcanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí documenta dos pruebas de rendimiento end-to-end en una NVIDIA A10 de 22,3 GiB:

| Prueba | Entrada | Resolucion | Pasos | Tiempo | Salida |
|---|---|---|---|---|---|
| Texto a imagen | Texto | 1024x768 | 25 | 485,4 s | `examples/out_text.png` (leopardo de las nieves) |
| Imagen + audio de referencia | Texto + imagen de referencia + WAV de acorde de 2 s | 1024x768 | 25 | 363,4 s | `examples/out_ref.png` (medusas de aguas profundas) |

Los tiempos incluyen codificación, carga del tronco, denoificación y decodificación; en llamadas sucesivas dentro del mismo proceso el tronco permanece residente en la GPU.

## Requisitos de hardware

- VRAM estimada: el tronco INT8 ocupa aproximadamente 20 GiB de VRAM de forma residente; el ejemplo de referencia se ha probado en una NVIDIA A10 de 22,3 GiB.
- GPU recomendadas: NVIDIA A10 (22,3 GiB) verificada; no se documentan pruebas en A100, H100 ni RTX 4090. El repositorio ocupa 71,1 GB en disco, de los cuales 21 GB son el tronco INT8, 34 GB el Qwen3-VL-32B-Instruct-FP8 y el resto VAE y utilidades.
- Encaje en GPU de consumo: no se ha publicado ninguna medición en tarjetas de consumo; el requisito de unos 20 GiB del tronco más el codificador FP8 hace improbable su ejecución en RTX 4090 (24 GiB) sin el mecanismo de volcado a memoria `trunk_park_block`.
- Opciones de despliegue: inferencia en Python puro con `h3_omni_model.py` y `h3_trunk_int8.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La librería declarada en Hugging Face es diffusers.
- Latencia y throughput: 485,4 s y 363,4 s para dos llamadas end-to-end de 25 pasos a 1024x768 en A10, según la tabla de pruebas del autor; no se mide throughput en imágenes por minuto, pero equivaldría a aproximadamente 7,4 y 9,9 s por paso en cada caso.
- Parámetros de ajuste: `ref_short_edge` (por defecto 512, frente a 2048 en el modelo oficial) y `trunk_park_block` para mitigar falta de memoria.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados entre MiraVerse-Omni-H3 y otros modelos, ni de resultados de benchmarks. A continuación se indican los modelos que la propia model card menciona como origen o base:

| Modelo | Relacion con MiraVerse-Omni-H3 | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax/MiniMax-H3 | Base del tronco (genera vídeo y audio); 50 capas DiT, hidden 5376, 62 GB en bf16 | No disponible de forma desglosada | No aplica (difusión) | MiniMax H3 Community License Agreement | Repositorio oficial de MiniMax |
| MiniMax/MiniMax-H3-Image | Base del VAE de imagen 2D (24 canales a RGB) | No disponible | No aplica (difusión) | MiniMax H3 Community License Agreement | Repositorio oficial de MiniMax |
| Qwen/Qwen3-VL-32B-Instruct-FP8 | Codificador multimodal reutilizado; 32B en FP8, 34 GB | 32B | No disponible | Apache-2.0 | Repositorio oficial de Qwen |

No se conocen modelos equivalentes de generación de imagen condicionada por audio, imagen y texto con los que realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo se obtiene una imagen por llamada: el modelo no genera vídeo ni audio, aunque el tronco base sí tenía cabezas de salida para ambos.
- La resolución de salida debe ser múltiplo de 32 en alto y ancho, consecuencia de la compresión 16x del VAE y del patch de 2.
- El audio de referencia solo condiciona la generación; no se produce audio de salida.
- El orden de las referencias es fijo: primero todas las imágenes y después todos los audios; invertirlo no es válido.
- El valor de `ref_short_edge` por defecto (512) es un compromiso para A10 de 24 GB y velocidad, inferior al valor oficial de 2048; incrementarlo afecta al consumo de memoria y al tiempo.
- Límite de idiomas: el modelo declara solo chino e inglés; no se documenta cobertura de otros idiomas.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos, calidad de fidelidad a la referencia ni tasas de alucinación en la documentación proporcionada.
- Licencia restrictiva: la licencia MiniMax H3 Community License Agreement aplica a los pesos derivados del tronco y su uso y distribución; no se documenta en la información disponible si se permite uso comercial, por lo que debe consultarse el texto íntegro antes de emplearlo en producción.
- Tiempos de inferencia elevados: entre 363 y 485 s por imagen en una A10, lo que impide usos interactivos en tiempo real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto comunitario recién creado, sin validación externa publicada.
- Proyecto comunitario no afiliado a MiniMax ni a Qwen; el autor no garantiza soporte ni mantenimiento.
- Pesos parcialmente cuantizados a INT8 por filas: no se documentan evaluaciones de degradación de calidad respecto al bf16 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DreamStarPaint/MiraVerse-Omni-H3
- Repositorio base MiniMax H3: MiniMax/MiniMax-H3 (referenciado en la model card)
- Repositorio base MiniMax H3-Image: MiniMax/MiniMax-H3-Image (referenciado en la model card)
- Codificador Qwen3-VL-32B-Instruct-FP8: Qwen/Qwen3-VL-32B-Instruct-FP8 (referenciado en la model card)
- No se han encontrado en la búsqueda web papers, blogs, demos ni repositorios adicionales más allá de la propia página de Hugging Face.

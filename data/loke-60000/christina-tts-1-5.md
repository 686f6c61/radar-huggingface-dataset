# Loke-60000/christina-TTS-1.5

## Resumen

Christina TTS 1.5 es un modelo de síntesis de voz (text-to-speech) con voz personalizada, desarrollado por el usuario Loke-60000 como un fine-tuning del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Su objetivo es generar habla con una voz inspirada en el personaje Kurisu Makise de la novela visual Steins;Gate, ofreciendo siete variantes de voz, una por cada idioma soportado: inglés, japonés, francés, español, ruso, alemán y chino.

La versión 1.5 amplía la versión 1.0 (que solo cubría inglés y japonés) añadiendo francés, español, ruso, alemán y chino, cada uno con su propia variante de voz anclada a referencias en ese idioma para lograr una entonación y un ritmo naturales. El modelo cuenta con aproximadamente 905,8 millones de parámetros y se distribuye en formato safetensors, con una build cuantizada en 4 bits en GGUF para inferencia en CPU.

Es relevante para desarrolladores que necesitan un TTS multilingüe con una identidad de voz concreta y coherente entre idiomas, desplegable tanto en GPU como en CPU. El autor advierte de que el modelo está siendo reemplazado por Christina TTS II (preview) para inglés y japonés, y recomienda seguir usando la versión 1.5 para los otros cinco idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de síntesis de voz basado en transformer, según el pipeline text-to-speech y el tag qwen3_tts) |
| Parametros totales | 905.788.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (inferencia estándar); build GGUF en 4 bits (repositorio christina-TTS-1.5-q4) |
| Idiomas soportados | inglés (en), japonés (ja), francés (fr), español (es), ruso (ru), alemán (de), chino (zh) |
| Licencia | no disponible (la model card indica "free to download and use", sin datos de entrenamiento compartidos y con petición de crédito) |
| Formato de pesos | safetensors (repo de 2,5 GB); GGUF para la versión cuantizada q4 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de text-to-speech de la familia Qwen3-TTS. La model card no detalla la arquitectura interna más allá de la referencia al modelo base y a la librería `qwen-tts`, que expone la clase `Qwen3TTSModel` con el método `generate_custom_voice`. El nombre del modelo base sugiere una frecuencia de muestreo de 12 Hz en la representación de audio, pero la información disponible no proporciona detalles sobre el tokenizador de audio ni sobre el mecanismo de condicionamiento de voz.

En cuanto al entrenamiento, la model card indica que la voz se creó combinando datos sintéticos y reales, y que la actriz de voz que prestó su voz desea permanecer en el anonimato. No se especifica el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Cada una de las siete variantes de voz está anclada a referencias de voz en su propio idioma, lo que permite una prosodia natural en ese idioma; usar una variante fuera de su idioma funciona, pero puede introducir acento. El modelo expone `get_supported_speakers()` para inspeccionar las voces disponibles.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) con una voz personalizada inspirada en Kurisu Makise.
- Siete variantes de voz, una por idioma: `christina` (ID 3000, inglés), `christina-jp` (3001, japonés), `christina-fr` (3002, francés), `christina-es` (3003, español), `christina-ru` (3004, ruso), `christina-de` (3005, alemán) y `christina-zh` (3006, chino).
- Soporte multilingüe en siete idiomas con prosodia ajustada por idioma.
- Selección de voz mediante el parámetro `speaker` y el parámetro `language` en `generate_custom_voice`.
- Inferencia en GPU con bfloat16 y FlashAttention 2 opcional, e inferencia en CPU mediante la build cuantizada GGUF q4.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Doblaje de contenido audiovisual a varios idiomas: el modelo permite generar la misma voz en siete idiomas usando la variante correspondiente, lo que facilita mantener una identidad de voz coherente en doblajes de vídeo, podcast o animación.
- Personajes de videojuegos o novelas visuales: las siete variantes de voz con prosodia por idioma encajan en proyectos con personajes que hablan varios idiomas, como fan games o visual novels multilingües.
- Locución de asistente de voz en aplicaciones: la inferencia en GPU con bfloat16 y la build GGUF q4 para CPU permiten integrar el TTS en asistentes locales que deban responder en español, francés, alemán, ruso o chino.
- Accesibilidad y lectura de textos: el modelo puede convertir artículos, correos o documentación en audio con una voz consistente, útil para lectores de pantalla o aplicaciones de accesibilidad multilingües.
- Generación de audio para prototipos y demos: con `pip install qwen-tts` y una llamada a `generate_custom_voice` se pueden producir clips de voz en segundos, lo que simplifica la creación de demos de producto o pruebas de concepto.
- Creación de contenido para redes y vídeo corto: el modelo permite generar locuciones en varios idiomas con una sola voz, reduciendo el coste de producción de versiones localizadas de un mismo contenido.
- Investigación en TTS y clonación de voz: al ser un fine-tuning de Qwen3-TTS con variantes por idioma, sirve como base para estudiar adaptación de voz y prosodia multilingüe, siempre que se respete la atribución solicitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 905,8 millones de parámetros en bfloat16, el peso ocupa aproximadamente 1,8 GB; sumando cachés y buffers de inferencia, se estima un uso de VRAM en torno a 2,5-4 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el modelo base se carga con `device_map="cuda:0"` y `dtype=torch.bfloat16`, y admite `attn_implementation="flash_attention_2"` para optimizar el rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, dado el tamaño reducido del modelo.
- Opciones de despliegue: librería `qwen-tts` (Python, con PyTorch y FlashAttention 2 opcional) para GPU; build GGUF q4 en el repositorio `Loke-60000/christina-TTS-1.5-q4` para inferencia en CPU sin Python ni GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Christina TTS 1.5 | 905,8 M | no disponible | 7 (en, ja, fr, es, ru, de, zh) | no disponible (uso libre con crédito) | Hugging Face, safetensors y GGUF q4 |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible (nombre indica 0.6B) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Christina TTS II (preview) | no disponible | no disponible | inglés y japonés | no disponible | Hugging Face (sucesor para en y ja) |
| Christina TTS 1.0 | no disponible | no disponible | inglés y japonés | no disponible | Hugging Face (versión anterior) |

La comparativa se limita a los modelos de la misma familia y al modelo base, ya que la información disponible no incluye otros TTS comparables con datos verificables.

## Limitaciones y advertencias

- La voz es una recreación fan con datos sintéticos y reales; la actriz de voz no es Asami Imai ni ninguna actriz oficial, por lo que puede diferir de la voz original del personaje.
- El modelo está marcado como obsoleto para inglés y japonés: el autor recomienda usar Christina TTS II (preview) en esos idiomas y reservar la versión 1.5 para francés, español, ruso, alemán y chino.
- Usar una variante de voz fuera de su idioma funciona, pero puede introducir acento; para resultados naturales hay que emparejar la variante con el idioma de salida.
- La licencia no está especificada en los metadatos; la model card indica uso libre con petición de crédito, pero no se detallan restricciones comerciales ni condiciones legales formales.
- No se comparten los datos de entrenamiento, lo que limita la reproducibilidad y la auditoría del modelo.
- No se documentan sesgos, tasas de alucinación ni limitaciones de longitud de contexto o de idioma más allá de las variantes disponibles.
- La información de benchmarks y de latencia es inexistente, por lo que no hay evidencia publicada de calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Loke-60000/christina-TTS-1.5
- Versión cuantizada GGUF q4: https://huggingface.co/Loke-60000/christina-TTS-1.5-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Versión anterior (Christina TTS 1.0): https://huggingface.co/Loke-60000/christina-TTS
- Sucesor (Christina TTS II preview): https://huggingface.co/Loke-60000/christina-TTS-II-preview

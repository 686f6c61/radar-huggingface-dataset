# Maani/ARN-LFM3-2B-Omni

## Resumen

ARN-LFM3-2B-Omni es una cuantización en formato GGUF del modelo LiquidAI/LFM3-Omni-2B, publicada por el usuario Maani en Hugging Face. El modelo base, desarrollado por Liquid AI, es un modelo omni-modal de 1.728.801.600 parámetros que entiende texto, imágenes, vídeo y audio, y responde tanto en texto como en voz. Está diseñado específicamente para inferencia local en CPU y GPU, lo que lo convierte en una opción relevante para despliegues on-device sin depender de APIs en la nube.

La ficha se centra en la versión GGUF, que permite ejecutar el modelo mediante llama.cpp, Ollama, LM Studio y Llama.app. El modelo base pertenece a la familia LFM3 de Liquid AI y se distribuye bajo licencia lfm1.0. Su principal atractivo es combinar capacidades any-to-any (entrada de audio, imagen y vídeo; salida de texto y habla) en un tamaño de 2B, con soporte para 24 idiomas y conversaciones en tiempo real con llamadas a herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; la model card no detalla la arquitectura interna) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (etiqueta de cuantización seleccionable, por ejemplo Q4_K_M) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (24 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Omni-2B más allá de su naturaleza omni-modal: procesa texto, imágenes, vídeo y audio como entrada y genera texto y habla como salida. La model card de la versión GGUF remite a la model card original de LiquidAI/LFM3-Omni-2B para obtener detalles de arquitectura y uso, pero esos detalles no están incluidos en la información proporcionada.

Tampoco se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el modelo es de tipo no razonador (non-reasoning), por lo que en llama.cpp se recomienda usar `--reasoning off`. Para la generación de texto se recomienda decodificación greedy (temperatura 0), y para la salida de voz, temperatura de audio 0.4 y penalización de repetición de audio 1.2.

## Capacidades

- Comprensión de texto, imágenes, vídeo y audio (entrada any-to-any).
- Generación de respuestas en texto y en voz (salida de habla).
- Reconocimiento automático de voz (ASR) mediante el prompt de sistema `Perform ASR in <language>.`
- Conversaciones en tiempo real con llamadas a herramientas a través de la API WebSocket `/v1/realtime` de `llama serve`.
- Soporte multilingüe en 24 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco, danés, griego, finés, hebreo, neerlandés, sueco y turco.
- Modelo de tipo no razonador: no emplea modo de pensamiento extendido; se recomienda desactivar el razonamiento en llama.cpp.
- Compatible con endpoints (endpoints_compatible) y con el pipeline any-to-any de Hugging Face.

## Casos de uso

- Asistente de voz local en tiempo real: el modelo puede gestionar conversaciones habladas con entrada de audio y salida de voz mediante la API `/v1/realtime` de `llama serve`, lo que permite construir asistentes de voz sin conexión a la nube en equipos de sobremesa o portátiles.
- Transcripción de audio multilingüe: usando el prompt de sistema `Perform ASR in <language>.`, el modelo actúa como sistema de reconocimiento de voz para 24 idiomas, útil en aplicaciones de dictado o subtitulado.
- Análisis de imágenes en local: al aceptar entrada de imagen, puede describir o responder preguntas sobre capturas, fotografías o documentos escaneados en aplicaciones de escritorio con LM Studio o Llama.app.
- Procesamiento de vídeo para resúmenes o descripciones: la entrada de vídeo permite generar descripciones textuales de clips en flujos de trabajo de catalogación o accesibilidad.
- Atención al cliente automatizada en dispositivos: al ser un modelo de 2B ejecutable en CPU y GPU, puede desplegarse en entornos con recursos limitados para conversaciones multi-turno con contexto de audio e imagen.
- Integración en pipelines de agentes con tool calling: el soporte de llamadas a herramientas en la API de tiempo real permite encadenar acciones (por ejemplo, consultar servicios externos) durante una conversación de voz.
- Prototipado de aplicaciones any-to-any: desarrolladores que necesiten probar flujos de entrada multimodal y salida de voz pueden usar la versión GGUF con Ollama o llama.cpp sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio GGUF ocupa 3.9 GB, lo que da una referencia del espacio en disco necesario según la cuantización elegida (por ejemplo, Q4_K_M).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la model card indica que el modelo está pensado para inferencia local en CPU y GPU.
- Opciones de despliegue: llama.cpp (versión b11960 / v0.8.0 o superior), Ollama (v0.40.12 o superior, en macOS con entrada de imagen y audio), LM Studio (con motor llama.cpp 2.65.1 o superior, entrada de imagen en macOS, Windows y Linux) y Llama.app (macOS y Windows, entrada de imagen, audio y vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de la misma categoría (omni-modales de ~2B). La comparativa no está disponible.

## Limitaciones y advertencias

- El modelo es de tipo no razonador; no dispone de modo de pensamiento extendido y en llama.cpp debe usarse `--reasoning off`.
- La arquitectura interna, la longitud de contexto y los datos de entrenamiento no están documentados en la información disponible, lo que dificulta evaluar sus límites técnicos.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- La licencia lfm1.0 (license: other) puede imponer restricciones para uso comercial; es necesario consultar el archivo LICENSE del repositorio antes de desplegarlo en producción.
- El modelo puede alucinar; no se han documentado en la información disponible sesgos específicos ni tasas de alucinación.
- Las capacidades de entrada multimodal dependen del frontend utilizado: Ollama en macOS admite imagen y audio, LM Studio admite imagen, y Llama.app admite imagen, audio y vídeo; el soporte puede variar según la plataforma y la versión del motor.
- El repositorio tiene 336 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria de esta cuantización concreta.

## Enlaces

- Hugging Face (versión GGUF de Maani): https://huggingface.co/Maani/ARN-LFM3-2B-Omni
- Modelo base LiquidAI/LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- llama.cpp (release b11960 / v0.8.0): https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Ollama (release v0.40.12): https://github.com/ollama/ollama/releases/tag/v0.40.12
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- Llama.app: https://llama.app

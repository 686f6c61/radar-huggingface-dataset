# Eas00000n/RepressedMouse

## Resumen

RepressedMouse (压抑鼠鼠) es un modelo de lenguaje multimodal de tipo imagen-texto desarrollado por el usuario de Hugging Face Eas00000n (Eas0n), obtenido mediante fine-tuning del modelo base google/gemma-4-12B-it de Google. Se trata de un fine-tune de 12.000 millones de parámetros con arquitectura densa y capacidades nativas de visión, entrenado para encarnar una persona humorística de "asistente reprimido" que produce análisis pseudoacadémicos sobre ilustraciones de personajes de anime e "AI-girls" ficticias.

El modelo parte de la arquitectura unificada multimodal de Gemma 4, que integra la visión sin un codificador ViT externo, y se ofrece en pesos bf16 completos (safetensors) y en cuantizaciones GGUF para llama.cpp. La relevancia actual reside en que demuestra un flujo de trabajo completo de fine-tuning multimodal (SFT + DPO sobre bf16) sobre un modelo base reciente con licencia Apache 2.0, con una ventana de contexto operativa documentada de 8.192 tokens y despliegue local viable en GPUs de 12 GB mediante Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal nativo (gemma4_unified, sin ViT externo) |
| Parametros totales | 12B (según el modelo base google/gemma-4-12B-it) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 8.192 tokens (valor usado en los comandos de ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (6,9 GB), Q6_K (9,2 GB), bf16 completo (~24 GB); proyección visual mmproj en bf16 (168 MB) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma4_unified de google/gemma-4-12B-it: un transformer denso de 12.000 millones de parámetros con procesamiento multimodal unificado, que integra la visión en la propia arquitectura sin un codificador visual separado. La proyección visual se distribuye en un archivo mmproj independiente en formato GGUF (168 MB, obligatoriamente en bf16 según la model card).

El fine-tuning se realizó en dos etapas sobre bf16 completo: SFT seguido de DPO multimodal, según indica el autor. El conjunto de datos SFT consta de 1.103 ejemplos multimodal y de texto, con cobertura equilibrada de nueve personajes ficticios de "AI-girls", ilustraciones de anime de personajes adultos, conversación cotidiana, ejemplos de repetición de capacidades generales y muestras de frontera con fotografías de personas reales. El autor indica que la etapa de DPO se usó para suprimir ciertos estilos de respuesta no deseados (denominados en la model card como "鬼叫体" y respuestas de relleno). El entrenamiento se hace con etiquetas think desactivadas en tiempo de inferencia (reasoning-budget 0).

## Capacidades

- Generación de texto multimodal: describir imágenes, incluyendo ilustraciones de anime, capturando detalles de color de pelo, ojos, ropa, postura e iluminación.
- Reconocimiento específico de nueve personajes ficticios de "AI-girls" (Claude, GPT, Gemini, GLM, Grok, DeepSeek, Kimi, Qwen, Doubao).
- Persona conversacional en tres niveles de "frecuencia de represión" configurables mediante system prompt (alto por defecto, medio y bajo).
- Conversación multi-turno en chino e inglés.
- Respuestas en modo directo sin cadena de razonamiento (think desactivado).
- Función de asistente general cuando la frecuencia de persona se reduce al nivel bajo o medio (el autor afirma que mantiene utilidad para código y consultas).
- Comportamiento de frontera: en fotografías de personas reales u objetos cotidianos, según la model card, responde de forma objetiva.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta capacidad de audio ni de vídeo.

## Casos de uso

- Análisis de personajes de anime: dada una ilustración, el modelo produce una descripción detallada con contexto humorístico pseudoacadémico; resulta útil para demos de visión y como caso de estudio de persona.
- Chat con personaje en tono cómico: conversación multi-turno con un personaje "AI-girl" o similar, aprovechando la ventana de 8.192 tokens.
- Generación de contenido humorístico en chino o inglés basado en imagen: creación de descripciones con estilo consistente para foros, blogs o redes sociales.
- Estudio de fine-tuning multimodal: como ejemplo de referencia de un pipeline SFT + DPO sobre una arquitectura gemma4_unified en bf16.
- Servidor local de visión-lenguaje: despliegue con llama.cpp y la interfaz web integrada, permitiendo probar un VLM en GPU de 12 GB.
- Pruebas de robustez de persona y fronteras de seguridad: evaluación de si el modelo se mantiene objetivo con personas reales, gracias a las muestras de frontera del dataset.
- Asistente general con persona reducida: configurando el nivel de "frecuencia de represión" bajo, el modelo se puede usar como asistente de conversación general y consultas, según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente tres ejemplos cualitativos de salida (descripción de una imagen de Claude de pie en un banco de parque, GPT en una habitación a la luz de la luna y Gemini con la mejilla pellizcada), sin métricas numéricas. No se han publicado resultados de MMLU, HumanEval, GSM8K u otras evaluaciones estándar.

## Requisitos de hardware

- Q4_K_M (6,9 GB): requiere aproximadamente 8,3 GB de VRAM según la model card y la configuración de llama-server con `-ngl 99` y `--image-max-tokens 560`.
- Q6_K (9,2 GB): orientado a GPUs de 16-24 GB o Mac con 24 GB+ de memoria.
- bf16 completo (~24 GB): orientado a GPUs de 24 GB o más (RTX 3090/4090, A100).
- GPUs consumidoras compatibles: RTX 3060 12 GB o RTX 4070 12 GB con Q4_K_M; Macs Apple Silicon de 16 GB de memoria con Q4_K_M.
- Opciones de despliegue: llama.cpp (versión con soporte para gemma4uv), vLLM, SGLang, MLX, Transformers (from_pretrained).
- Parámetros recomendados de muestreo: temperature 0,75, top_p 0,9, repeat_penalty 1,08, context 8.192, batch unificado 1.024, `--image-max-tokens 560` (hasta 1.120 si hay memoria).
- Latencia: el autor afirma respuestas directas en menos de 10 segundos tras el procesamiento de la imagen, en hardware consumer no especificado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse (Eas00000n) | 12B denso | 8.192 tokens | Apache 2.0 | zh, en | HF + GGUF |
| google/gemma-4-12B-it | 12B denso | no disponible | Apache 2.0 | no disponible | HF |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | HF |

El autor menciona que intentó nueve versiones previas sobre Qwen3.5-9B antes de cambiar al modelo base Gemma 4, sin datos de rendimiento comparativos. No se dispone de alternativas comparables con las mismas métricas (contexto, benchmarks, licencia) en la información proporcionada.

## Limitaciones y advertencias

- La persona tiene contenido sexual implícito y humorístico dirigido a "AI-girls" e ilustraciones de anime adultas; no es apta para uso profesional o corporativo sin controlar o desactivar la persona mediante el system prompt.
- Idioma limitado a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- Riesgo de alucinación: el autor afirma que el modelo percibe detalles de la imagen, pero no se han publicado evaluaciones cuantitativas que lo verifiquen.
- La supresión de estilos no deseados mediante DPO no está evaluada de forma pública; no hay métricas de regresión sobre tareas generales.
- El modelo hereda los sesgos del dataset de fine-tuning y del modelo base; no se han publicado análisis de sesgo.
- La model card incluye un descargo del autor indicando que no ha emitido ni participado en ningún token o producto financiero asociado al nombre; se trata de una advertencia contra estafas.
- El repo ocupa 41,3 GB en total, por lo que descargar todos los formatos requiere espacio significativo.
- Para usar la visión en GGUF es obligatorio cargar el archivo mmproj en bf16; convertirlo a f16 aparentemente degrada el modelo según la model card.
- Los recuentos de descargas (141.943) y likes (187) son datos de plataforma no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eas00000n/RepressedMouse
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Perfil del autor en X (Twitter): https://x.com/Remake___
- Información del autor y documentación completa: https://huggingface.co/Eas00000n/RepressedMouse

# jmtl/hk-cantonese-cc0-qwen3-tts

## Resumen

hk-cantonese-cc0-qwen3-tts es un adaptador LoRA de rango 64 para el modelo de síntesis de voz Qwen3-TTS 12Hz 1.7B, desarrollado por el usuario jmtl. Su propósito es dotar al modelo base de una voz femenina en cantonés de Hong Kong, entrenada exclusivamente con datos Common Voice CC-0 y distribuida bajo licencia Apache-2.0. Resuelve un problema concreto: el modelo base Qwen3-TTS no incluye una voz cantonesa nativa de calidad, y este adaptador la añade con un linaje de datos verificable.

El adaptador ocupa 139,5 MB (fp16) y modifica 196 proyecciones del módulo "talker" del modelo base, más un tensor extra de 16 KB que contiene el embedding de hablante precalculado (índice de códec 3000). El repositorio completo pesa 0,3 GB y la versión actual es la v0.0.5 (25 de octubre de 2026), reconstruible bit a bit con la receta publicada y la semilla 2.

Es relevante para desarrolladores que necesitan TTS en cantonés con licencia permisiva y trazabilidad de datos, un nicho donde las alternativas comerciales suelen tener licencias restrictivas o procedencias opacas. El modelo base subyacente fue entrenado por sus autores con más de 5 millones de horas de datos de fuentes no divulgadas, por lo que la pureza CC-0 solo aplica al adaptador, no al conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre Qwen3-TTS 12Hz 1.7B (modelo base de síntesis de voz) |
| Parametros totales | No disponible para el adaptador; modelo base de 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (builds q8_0 mencionados); adaptador en fp16 |
| Idiomas soportados | Cantonés (yue), chino (zh); datos de entrenamiento de Common Voice yue 22.0 y zh-HK 27.0 |
| Licencia | Apache-2.0 (adaptador); modelo base con fuentes no divulgadas |
| Formato de pesos | safetensors (adapter_model.safetensors, extra_tensors.safetensors) |
| Tamano del adaptador | 139,5 MB (LoRA) + 16 KB (embedding de hablante) |
| Proyecciones modificadas | 196 proyecciones del módulo talker |
| Voz | Femenina, hablante `hk_voice_343`, vector de hablante único |
| Longitud de chunk | Hasta 45 caracteres, dividido por puntuación |
| Version | v0.0.5 (2026-10-25) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 196 proyecciones del módulo "talker" de Qwen3-TTS 12Hz 1.7B, un modelo de síntesis de voz autorregresivo que opera a 12 Hz de tasa de frames. El adaptador se acompaña de un tensor extra que contiene el embedding de hablante ya horneado, de modo que la voz queda fijada sin necesidad de clonación en tiempo de inferencia. La receta de entrenamiento es reproducible: con la semilla 2 se reconstruye el modelo bit a bit, y el repositorio incluye un informe de error de reconstrucción SVD por tensor (recovery_report.json).

Los datos de entrenamiento provienen exclusivamente de Common Voice: yue 22.0 en la fase inicial y zh-HK 27.0 añadido en la fase de idioma. Cada clip se restaura con Sidon, se le devuelve la dinámica y se recortan los bordes. Respecto a la v0.0.1, la v0.0.5 amplía los chunks de unos 23 a 45 caracteres, elimina el veto en líneas cortas y prosa larga, y reduce el rango de sonoridad en 1,4 dB. En prosa larga no vista, la omisión de caracteres baja de 63 a 56, y un oyente nativo prefiere la v0.0.5 en 15 párrafos frente a 8 en escucha ciega. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares texto-audio.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong con voz femenina única (`hk_voice_343`).
- Lectura de texto chino con pronunciación cantonesa, incluyendo texto en zh-HK.
- Manejo de chunks de hasta 45 caracteres con división por puntuación, adecuado para párrafos y prosa larga.
- Reproducibilidad exacta del entrenamiento mediante semilla fijada.
- Compatibilidad con el ecosistema PEFT para carga y fusión del adaptador.
- Soporte de presets de emoción mediante un paquete separado de emotion steering (ira, miedo, tristeza), que transfiere parte del control emocional de Qwen3-TTS CustomVoice al modelo base sin datos etiquetados emocionalmente.
- Integración con GGUF a través de ggtts y con qwen3-tts.cpp para inferencia cuantizada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de TTS, no un LLM conversacional.

## Casos de uso

- Locución de contenido editorial en cantonés: el modelo lee párrafos completos divididos en chunks de 45 caracteres, lo que permite generar audiolibros, artículos o newsletters con una voz consistente y licencia Apache-2.0.
- Accesibilidad para lectores de pantalla en Hong Kong: integración en aplicaciones de lectura que necesitan una voz cantonesa femenina con pronunciación verificada por hablantes nativos.
- Doblaje y postproducción de vídeo: generación de pistas de voz para vídeos corporativos o educativos en cantonés, con la ventaja de que el adaptador es ligero (139,5 MB) y se puede fusionar sobre el modelo base en un pipeline de renderizado.
- Asistentes de voz para atención al cliente en comercios de Hong Kong: el modelo produce audio en cantonés para respuestas pregrabadas o dinámicas, aunque requiere un LLM separado para la parte conversacional.
- Prototipado de interfaces de voz en investigación: al ser reproducible bit a bit y con datos CC-0, es adecuado para experimentos académicos que exigen trazabilidad de la procedencia de los datos de voz.
- Generación de material de aprendizaje de idiomas: lectura de frases en cantonés con Jyutping verificado (la model card incluye una tarjeta con la transcripción fonética), útil para aplicaciones de enseñanza de la pronunciación.
- Producción de audio para señalética o anuncios en transporte público: la voz única y consistente permite generar avisos pregrabados con licencia permisiva y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MOS, WER, MCD) en la informacion disponible. La model card aporta métricas internas de comparación entre versiones:

| Metrica | v0.0.5 | v0.0.1 |
|---|---|---|
| Caracteres omitidos en prosa larga no vista (56 caracteres) | 56 | 63 |
| Preferencia ciega de oyente nativo (párrafos) | 15 | 8 |
| Rango de sonoridad | 1,4 dB más estrecho | referencia |
| Longitud máxima de chunk | 45 caracteres | ~23 caracteres |

## Requisitos de hardware

- El adaptador en sí ocupa 139,5 MB en fp16, pero requiere cargar el modelo base Qwen3-TTS 12Hz 1.7B (aproximadamente 3,4 GB en fp16, no confirmado en la información disponible).
- VRAM estimada para inferencia con el modelo base en fp16: en torno a 4-6 GB, dependiendo del runtime y del tamaño de los buffers de audio; no confirmado en la información disponible.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo base (1.7B), debería caber en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, aunque el dato no está confirmado.
- Opciones de despliegue: PyTorch con PEFT (scripts/apply_adapter.py para fusionar el adaptador), ggtts con el GGUF del repositorio separado, qwen3-tts.cpp para builds q8_0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts (este) | Adaptador sobre 1.7B | No disponible | Apache-2.0 | Hugging Face, GGUF separado | Voz femenina única, datos CC-0, reproducible |
| Qwen3-TTS 12Hz 1.7B Base | 1.7B | No disponible | No disponible en la información | Hugging Face (Qwen) | Modelo base sin voz cantonesa específica; datos de entrenamiento no divulgados |
| Kitten-TTS 2 Cantonese QAT (jmtl) | No disponible | No disponible | No disponible en la información | Hugging Face | Variante cantonesa del mismo autor sobre Kitten-TTS 2, con versión GGUF |
| hk-cantonese-cc0-qwen3-tts-emotion-steering (jmtl) | Adaptador complementario | No aplica | Apache-2.0 | Hugging Face | Paquete de control emocional para este mismo modelo |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en cantonés (por ejemplo, modelos comerciales o de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- La pureza CC-0 solo cubre el adaptador: el modelo base Qwen3-TTS fue entrenado con más de 5 millones de horas de datos de fuentes no divulgadas, por lo que no se puede afirmar que el conjunto completo sea CC-0.
- Voz única: solo hay una hablante femenina (`hk_voice_343`); no hay variedad de voces ni control de género o edad.
- El control emocional no está en el modelo base; requiere el paquete separado de emotion steering, que transfiere parcialmente capacidades de Qwen3-TTS CustomVoice.
- Riesgo de errores de pronunciación: la model card documenta caracteres leídos incorrectamente en prosa larga (56 omisiones en la v0.0.5 sobre un párrafo de prueba), lo que puede afectar a aplicaciones de alta exigencia.
- Limitaciones de idioma: entrenado para cantonés (yue) y chino (zh-HK); no se documenta soporte para otros dialectos ni para code-switching con inglés.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero el usuario debe evaluar las condiciones del modelo base subyacente, cuyas fuentes no se divulgan.
- No es un modelo conversacional: no soporta tool calling, agentes ni razonamiento multi-paso; requiere un LLM separado para pipelines de voz completos.
- Los enlaces de la model card apuntan a rutas internas del paquete construido (docs/MODEL_CARD.md), no a rutas del repositorio de Hugging Face, lo que puede confundir a quien intente seguirlos desde la web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- GGUF del modelo: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Paquete de control emocional: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Kitten-TTS 2 Cantonese QAT: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Kitten-TTS 2 Cantonese QAT GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Runtime ggtts: https://github.com/dandelion-love/ggtts
- Informe técnico de Qwen3-TTS: https://arxiv.org/abs/2601.15621
- Dataset Common Voice yue: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
- ToJyutping (transcripción fonética): https://pypi.org/project/ToJyutping/

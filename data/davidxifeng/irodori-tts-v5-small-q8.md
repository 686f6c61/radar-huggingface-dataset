# davidxifeng/irodori-tts-v5-small-q8

## Resumen

Irodori-TTS v5 Small Q8 es una cuantización local de 8 bits del modelo de síntesis de voz en japonés Aratako/Irodori-TTS-v5-Small, empaquetada por davidxifeng para la librería kikyo sobre Apple Silicon. El modelo base, desarrollado por Chihiro Arata (Aratako), resuelve la generación de voz japonesa con control explícito de timbre (voice design), clonación de voz a partir de audio de referencia y control separado del estilo de lectura. Esta variante reduce el peso combinado de modelo y códec de 4,82 GiB a 1,43 GiB, un 70,2 % menos, manteniendo la calidad del modelo original.

Técnicamente se trata de un sistema de dos componentes: un modelo principal de 1.222.793.425 parámetros (aproximadamente 1,19 B) con arquitectura RF-DiT y embeddings ModernBERT, y un códec de audio Semantic-DACVAE de 32 dimensiones que produce audio a 48 kHz. La cuantización es mixta: matrices principales en U8 afín con grupos de 64 pesos y escalas FP16, doce matrices `mlp.w2` en Q8_0 con grupos de 32, y capas de normalización y proyecciones pequeñas en FP16/FP32.

Su relevancia actual radica en que permite ejecutar un TTS japonés de calidad con control fino de voz en un Mac con Apple Silicon sin depender de servicios en la nube, algo poco habitual en modelos de este tamaño y con esta flexibilidad de control (voice caption, style caption, etiquetas de expresión y continuación de audio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DiT con embeddings ModernBERT y códec Semantic-DACVAE de 32 dimensiones |
| Parametros totales | 1.222.793.425 (modelo principal); códec en archivo separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; generación máxima de 60 s de audio por petición y hasta 120 s de audio de referencia |
| Tipos de cuantizacion | U8 afín (grupos de 64, escalas/biases FP16), Q8_0 (grupos de 32) en 12 matrices `mlp.w2`, FP16 y FP32 en capas pequeñas; códec con pesos normalizados en FP16 y biases/alpha en FP32 |
| Idiomas soportados | japonés (ja); las etiquetas de control `voice_caption` y `style_caption` admiten japonés e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, `codec/codec.safetensors`), tokenizer JSON |
| Tamano del repositorio | 1,5 GB (1,43 GiB modelo + códec) |
| Frecuencia de muestreo de salida | 48 kHz, mono, 16-bit PCM WAV |
| Formato de cuantizacion | `kikyo_quant_format=irodori-v5-u8q8` |
| Libreria | kikyo (en desarrollo privado) |

## Arquitectura y entrenamiento

El modelo principal emplea una arquitectura RF-DiT (rectified flow diffusion transformer) para la generación de tokens de audio, con dos conjuntos de embeddings ModernBERT para el texto y el códec. El códec Semantic-DACVAE-Japanese-32dim convierte los latentes en forma de onda a 48 kHz. La cuantización de davidxifeng aplica precisión mixta: 518 matrices en U8 afín con grupos de 64 pesos y escalas/biases en FP16, doce matrices `mlp.w2` de los bloques RF-DiT en Q8_0 con grupos de 32, y mantiene en FP16 la predicción de duración, parte de las proyecciones de condicionamiento y las capas lineales con bias; las normalizaciones y tensores pequeños permanecen en FP32. El códec pliega la normalización de pesos en pesos FP16 en 62 convoluciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card tampoco detalla innovaciones de decodificación más allá del esquema de difusión con pasos de muestreo configurables (40 pasos en el ejemplo de validación) y la posibilidad de condicionar por audio de referencia y por continuación de una grabación previa.

## Capacidades

- Síntesis de voz en japonés a 48 kHz con salida mono 16-bit PCM WAV.
- Voice design: descripción del timbre del hablante mediante `voice_caption` en japonés o inglés.
- Voice cloning: clonación a partir de una o varias grabaciones del mismo hablante (`ref_audios`), con un máximo de 120 s de audio de referencia.
- Control de estilo independiente: `style_caption` permite fijar velocidad, emoción o forma de narración sin cambiar el timbre.
- Control local de expresión: etiquetas como `<whisper>...</whisper>` para susurros delimitados y etiquetas inglesas como `[chuckle]`.
- Continuación de audio: `continuation_audio` más `original_text` permiten encadenar una nueva locución a una grabación previa, con un máximo de 60 s por generación.
- Parámetros de muestreo: `steps` y `seed` para reproducibilidad y control de calidad.
- Servidor compatible con endpoint `/v1/audio/speech` (estilo API de audio de OpenAI).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de las referencias de voz.

## Casos de uso

- Doblaje y localización al japonés: el modelo genera locuciones a 48 kHz con control de estilo, adecuado para sustituir voces en vídeos o audiolibros manteniendo un timbre consistente mediante `voice_caption` o audio de referencia.
- Audiolibros y narración: la combinación de `style_caption` (ritmo, emoción) y etiquetas de expresión permite alternar narración neutra y pasajes susurrados dentro de un mismo capítulo.
- Asistentes de voz locales en macOS: al ejecutarse sobre Apple Silicon vía kikyo, permite integrar TTS en aplicaciones de escritorio sin enviar texto a la nube.
- Prototipado de personajes para videojuegos: el voice design con descripciones en japonés o inglés facilita generar voces candidatas antes de contratar actores, y la clonación permite ajustar el timbre final a partir de muestras del actor elegido.
- Accesibilidad y lectura de textos: convertir documentos o notificaciones japonesas en audio con control de velocidad y estilo para usuarios con dificultades visuales.
- Generación de contenido para podcasts o vídeos cortos: la continuación de audio (`continuation_audio`) permite encadenar segmentos de hasta 60 s respetando el tono de la grabación anterior.
- Pruebas A/B de voces en producción: el parámetro `seed` y los pasos de muestreo permiten reproducir exactamente una locución para comparar variantes de guion o estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización. La model card remite a las métricas del modelo original (puntuaciones de lectura en japonés y similitud de hablante) publicadas en la ficha de Aratako/Irodori-TTS-v5-Small, sin reproducirlas para la versión Q8.

| Dato de validación local | Valor |
|---|---|
| Hardware de prueba | Apple M3 |
| Pasos de muestreo | 40 |
| Semilla | 42 |
| Texto de entrada | Frase japonesa de ejemplo |
| Duración generada | 3,76 s |
| Muestras | 180.480 a 48.000 Hz |
| Reducción de tamaño frente al original | 70,2 % (4,82 GiB a 1,43 GiB) |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 1,5 GB en disco; en inferencia cabe en memoria unificada de equipos Apple Silicon con 8 GB o más, aunque no se especifica el consumo exacto en ejecución.
- GPU recomendadas: Apple Silicon (validado en Apple M3). No hay datos de ejecución en GPU NVIDIA, AMD ni en CPU x86 con la librería kikyo.
- Cabe en GPU de consumo: sí en el ecosistema Apple Silicon; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: kikyo (servidor local con endpoint `/v1/audio/speech`). Para PyTorch se puede usar el código de inferencia upstream de Aratako con los pesos originales, no con esta cuantización.
- Latencia y throughput: no disponibles más allá del ejemplo de 3,76 s de audio generados en un M3 con 40 pasos; no se indica el tiempo de generación ni el RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS v5 Small Q8 (esta ficha) | 1,22 B (modelo) + códec | 60 s por generación, 120 s de referencia | ja | MIT | Hugging Face, requiere kikyo |
| Aratako/Irodori-TTS-v5-Small (original) | 1,19 B (modelo) + códec | mismo límite | ja | MIT | Hugging Face, PyTorch y demo |
| Otros TTS japoneses comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo upstream, del que esta versión es una cuantización: misma arquitectura y capacidades, con un 70,2 % menos de peso y dependencia de la librería kikyo en lugar de PyTorch.

## Limitaciones y advertencias

- Solo admite japonés como idioma de síntesis; las etiquetas de control aceptan inglés, pero el texto a sintetizar debe ser japonés.
- Los nombres propios poco frecuentes y los kanji con varias lecturas pueden pronunciarse de forma incorrecta.
- La cuantización U8/Q8_0 puede introducir degradación de calidad frente al modelo original; no se han publicado métricas comparativas de calidad para esta versión.
- La librería kikyo está en desarrollo privado, lo que limita la reproducibilidad y el soporte en producción; no hay versión pública documentada.
- El ejemplo de kikyo no aplica el postprocesado de marca de agua SilentCipher que sí ofrece la implementación upstream, lo que afecta a la trazabilidad del audio sintético.
- La clonación de voz exige consentimiento explícito del hablante; el autor prohíbe su uso para suplantación, engaño o desinformación.
- Licencia MIT permite uso comercial, pero las restricciones éticas del modelo upstream deben respetarse igualmente.
- No hay datos de rendimiento en GPU NVIDIA, CPU x86 ni servidores de producción, ni cifras de latencia o throughput más allá del ejemplo en M3.
- Riesgo de alucinación acústica: el modelo puede generar prosodia o pronunciación inconsistentes en textos largos o con puntuación atípica; no se documenta comportamiento en dominios muy especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidxifeng/irodori-tts-v5-small-q8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Códec upstream: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio de inferencia upstream: https://github.com/Aratako/Irodori-TTS
- Guía de control de voz: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Demo del modelo original: https://huggingface.co/spaces/Aratako/Irodori-TTS-v5-Small-Demo
- Benchmarks del modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small#%F0%9F%93%8A-benchmarks
- Restricciones éticas upstream: https://huggingface.co/Aratako/Irodori-TTS-v5-Small#ethical-restrictions
- Licencia MIT: https://github.com/Aratako/Irodori-TTS/blob/main/LICENSE
- Archivos del modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small/tree/main
- Archivos del códec original: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim/tree/main

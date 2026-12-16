# altslate/indic-chat-xlit-small

## Resumen

Indic Chat Transliteration (small) es un modelo de transliteración inversa desarrollado por el usuario altslate, un fine-tuning de google/byt5-small con 299.637.760 parámetros. Su tarea es convertir texto romanizado de chat informal (por ejemplo, "kal meeting cancel ho gayi") de vuelta a escritura nativa (devanagari, bengalí, tamil, etc.) para 12 lenguas del sur de Asia: hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayo, panyabí, urdu, sindhi y cingalés.

El modelo está pensado para el caso de uso de los teclados e input methods en dispositivos móviles, donde los usuarios escriben en alfabeto latino y necesitan recuperar la escritura nativa. Al estar basado en ByT5, que opera sobre bytes UTF-8 en lugar de tokens, no tiene limitaciones de vocabulario y puede manejar cualquier secuencia de caracteres, incluidas mezclas de inglés y lenguas índicas (hinglish, code-mixing). Incluye un modo opcional `+en` que preserva las palabras inglesas en alfabeto latino.

Su relevancia actual radica en que aborda un problema poco cubierto por los modelos multilingües generalistas: la transliteración de texto coloquial de chat, no solo de texto formal tipo Wikipedia, con métricas publicadas de CER (character error rate) frente a alternativas como AI4Bharat IndicXlit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, basado en google/byt5-small) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo byte-level; el autor recomienda generar hasta ~4× la longitud de entrada en caracteres) |
| Tipos de cuantización | fp32, bf16 (PyTorch), int8 dinámico per-channel (ONNX) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si (y cada uno con modo `+en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8, con y sin past, y merged) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/byt5-small, un transformer encoder-decoder que tokeniza a nivel de byte UTF-8 (cada byte se desplaza +3 y se añade el token EOS = 1). Esta decisión arquitectónica elimina el problema de vocabulario cerrado típico de los modelos basados en subword tokens, lo que resulta especialmente adecuado para transliteración entre sistemas de escritura diversos y para texto de chat con ortografía variable.

El autor indica que el entrenamiento se realizó sobre texto casual de chat además de texto estilo Wikipedia, y que los conjuntos de test (Dakshina test y un conjunto de 696 mensajes de chat generados con Qwen3.8-27B) no se usaron ni para entrenamiento ni para selección de hiperparámetros. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El modelo soporta un modo `+en` que preserva palabras inglesas en alfabeto latino, aunque el autor advierte que este modo es nuevo en esta versión y carece de conjunto de test propio.

## Capacidades

- Transliteración inversa de texto romanizado a escritura nativa para 12 lenguas del sur de Asia.
- Procesamiento a nivel de frase completa, de modo que el contexto ayuda a desambiguar grafías ambiguas.
- Modo `+en` (por ejemplo `hi+en:`) que mantiene las palabras inglesas en alfabeto latino dentro del texto nativo.
- Manejo de code-mixing e hinglish, habitual en el chat informal de la India.
- Funciona sobre bytes, por lo que no tiene límite de vocabulario y admite cualquier secuencia de caracteres.
- No es un modelo de generación de texto libre ni de razonamiento: su tarea es exclusivamente la transliteración.
- No dispone de tool calling, soporte de agentes ni capacidades multimodales según la información disponible.

## Casos de uso

- Teclados e input methods en móvil: el usuario escribe en alfabeto latino ("kal meeting cancel ho gayi") y el modelo devuelve la escritura nativa ("कल मीटिंग कैंसल हो गई"), integrándose en el pipeline de entrada de texto de una app de mensajería.
- Normalización de mensajes de chat para moderación o análisis: convertir texto romanizado a escritura nativa permite aplicar clasificadores de contenido entrenados sobre texto en escritura nativa.
- Búsqueda y recuperación en bases de datos en escritura nativa: un usuario que escribe en romanizado puede recuperar documentos indexados en devanagari, tamil, etc., transliterando la consulta antes de buscar.
- Transcripción de conversaciones de atención al cliente: mensajes informales en hinglish o romanizado se convierten a escritura nativa para archivado, auditoría o entrenamiento posterior.
- Preparación de datos para entrenamiento de modelos: normalizar corpus de chat romanizado a escritura nativa para alimentar modelos de lenguaje o sistemas de etiquetado.
- Accesibilidad y corrección ortográfica: sugerir la forma nativa correcta a usuarios que escriben en romanizado, con el modo `+en` para no alterar los términos ingleses que el usuario quiera mantener en latín.
- Integración en el navegador o en el cliente: la versión ONNX (fp32 o int8) permite ejecutar el modelo en transformers.js sin servidor, útil para demos o extensiones de navegador.

## Benchmarks y rendimiento

Métrica: CER (character error rate) frente al texto nativo de referencia, promediada macro sobre lenguas. Menor es mejor. Test A: split test de Dakshina, 100 frases por lengua (1.200 en total). Test B: 696 mensajes de chat casuales.

| Modelo | A (Dakshina) | B (chat) |
|---|---|---|
| Copiar la entrada (sin transliterar) | 1.004 | 0.964 |
| AI4Bharat IndicXlit (palabra por palabra, beam 4, sin rescoring) | 0.097 | 0.160 |
| Versión anterior (v0, 20 nov; `revision="v0"`) | 0.070 | 0.123 |
| v1 (21 nov; ya no descargable) | 0.063 | 0.117 |
| Este modelo (v2, greedy) | 0.057 | 0.116 |

CER por lengua (A / B), en negrita el mejor entre IndicXlit y este modelo:

| | bn | gu | hi | kn | ml | mr | pa | sd | si | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IndicXlit | .105 / .147 | .089 / .166 | .103 / .089 | **.048** / .144 | .064 / .163 | .078 / .138 | .158 / .212 | .198 / .243 | .090 / .195 | .060 / .176 | .049 / .116 | .117 / .128 |
| Versión anterior (v0) | .091 / .106 | .041 / .107 | .062 / .039 | .074 / .124 | .087 / .171 | .079 / .123 | .065 / .120 | .092 / .173 | .079 / .166 | .058 / .162 | .057 / .119 | .054 / .065 |

Los datos por lengua de la v1 y del modelo actual aparecen truncados en la información disponible. El autor señala que en ONNX fp32 el CER es 0.053 frente a 0.052 en PyTorch bf16 (97 % de salidas idénticas en 60 mensajes), mientras que int8 empeora a 0.070 con solo un 62 % de salidas idénticas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (300 M de parámetros × 4 bytes) y alrededor de 600 MB en bf16; la versión ONNX int8 ocupa unos 300 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con latencia aceptable para frases cortas.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js (navegador), text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (A / B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Indic Chat Transliteration small) | 299,6 M | no disponible | 0.057 / 0.116 | apache-2.0 | Hugging Face (transformers, ONNX) |
| AI4Bharat IndicXlit | no disponible | no disponible (palabra por palabra) | 0.097 / 0.160 | no disponible en la información | GitHub / Hugging Face |
| google/byt5-small (modelo base) | ~300 M | no disponible | no aplica (no es transliterador) | apache-2.0 | Hugging Face |

IndicXlit opera palabra por palabra con beam search y sin rescoring, por lo que pierde el contexto de frase que este modelo sí aprovecha; en la mayoría de lenguas el modelo de altslate obtiene mejor CER, salvo en kannada en el test A, donde IndicXlit logra 0.048 frente a 0.074 de la versión anterior.

## Limitaciones y advertencias

- Riesgo de errores de transliteración: el autor documenta ejemplos concretos, como *pore* en bengalí interpretado como "leer" (পড়ে) en lugar de "luego" (পরে), o *pe* convertido a पर en lugar de la grafía exacta de chat.
- El modo `+en` es nuevo en esta versión y no tiene conjunto de test propio; su calidad no está medida.
- El test B contiene ruido de referencia, ya que las romanizaciones fueron generadas por Qwen3.8-27B y no siempre son fieles; debe leerse como comparación, no como evaluación absoluta.
- La cuantización int8 de ONNX degrada la calidad de forma notable (CER 0.070 frente a 0.053 en fp32); para producción conviene usar fp32 si la calidad prima sobre el tamaño.
- La versión v1 fue eliminada del repositorio durante la limpieza del historial; solo están disponibles `revision="v0"` y la versión actual.
- El modelo no es un generador de texto ni un asistente conversacional: usarlo fuera de la tarea de transliteración producirá resultados no fiables.
- No se dispone de información sobre sesgos específicos, aunque al estar entrenado con datos de chat y Wikipedia de 12 lenguas, puede heredar los sesgos de esas fuentes.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-xlit-small
- Space de demostración: https://huggingface.co/spaces/altslate/indic-chat-xlit
- Modelo de detección de lengua: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/google/byt5-small
- AI4Bharat IndicXlit: https://github.com/AI4Bharat/IndicXlit

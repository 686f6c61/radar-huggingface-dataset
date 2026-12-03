# altslate/indic-chat-mt-small

## Resumen

Indic Chat Translator (small) es un modelo de traducción automática de 483 millones de parámetros desarrollado por altslate, un fine-tuning de facebook/m2m100_418M orientado a un problema que los traductores open source convencionales resuelven mal: la traducción de texto chat de la India hacia inglés. Concretamente, cubre hinglish y otros mensajes con code-mixing (palabras en inglés insertadas en frases en hindi), texto romanizado en diez lenguas índicas y texto en escritura nativa, incluido devanagari combinado con términos ingleses.

El modelo parte de la arquitectura encoder-decoder de M2M-100 y se ha afinado sobre conjuntos como PHINC, findnitai/english-to-hinglish y allenai/nllb. Su interés práctico radica en que la mayoría de los traductores abiertos esperan texto limpio en escritura nativa y, ante una entrada romanizada o mezclada, tienden a copiar el original sin traducir. Este modelo está pensado para ejecutarse en CPU o en el navegador mediante ONNX y transformers.js, con variantes en fp32, fp16 e int8.

La relevancia actual viene de su tamaño contenido (483M) y de su licencia MIT, que lo hacen apto para despliegues de bajo coste en atención al cliente, moderación de contenido o análisis de conversaciones en mercados del sur de Asia, donde el code-mixing es la norma y no la excepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M-100) |
| Parametros totales | 483.905.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (2,9 GB), fp16 (1,4 GB), int8 (0,7 GB) en ONNX; safetensors en PyTorch |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (encoder y decoder fusionado) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de facebook/m2m100_418M, un transformer encoder-decoder multilingüe con tokenizador SentencePiece y vocabulario compartido. La arquitectura es la original de M2M-100, sin modificaciones estructurales: se conserva el mecanismo de atención estándar y la generación autoregresiva con beam search en la implementación de referencia Python (beam 4 en los ejemplos de la model card). La innovación no está en la arquitectura sino en los datos de afinamiento y en el tratamiento del code-mixing.

El entrenamiento se apoya en tres fuentes: LingoIITGN/PHINC (posts de redes sociales en hinglish con traducciones humanas al inglés, CC-BY-4.0), findnitai/english-to-hinglish y allenai/nllb. La model card no detalla el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos no están disponibles. Sí se documenta una particularidad técnica relevante: el vocabulario de M2M100 no incluye letras telugu, por lo que el modelo espera que la entrada en telugu se transcriba a escritura kannada aplicando un desplazamiento Unicode de 0x80 (mismo layout de consonantes y vocales). Esta decisión condiciona el preprocesado en producción.

## Capacidades

- Traducción de texto chat estilo conversacional desde hinglish y otras formas de code-mixing hacia inglés.
- Traducción de texto romanizado en diez lenguas índicas (hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabí y urdu) hacia inglés.
- Traducción desde escritura nativa, incluido devanagari con palabras inglesas intercaladas.
- Manejo de entradas cortas e informales típicas de mensajería, con abreviaturas y ausencia de puntuación canónica.
- Ejecución en navegador mediante transformers.js (pipeline de traducción con dtype q8, fp16 o fp32).
- Detección de idioma opcional combinándolo con altslate/indic-chat-lid-small.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente de traducción text2text.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en mercados índicos: traducir mensajes entrantes en hinglish o romanizado a inglés para que un agente o un sistema de tickets los procese, usando el modelo en CPU con int8 para mantener el coste bajo.
- Moderación de contenido en redes sociales: normalizar posts code-mixed a inglés antes de pasarlos por clasificadores de toxicidad entrenados solo en inglés, aprovechando que el modelo no copia la entrada.
- Análisis de conversaciones de soporte: ingerir historiales de chat en varias lenguas índicas y romanizadas y generar una versión en inglés para resúmenes y búsqueda semántica.
- Traducción en el navegador: integrar el pipeline de transformers.js en una web de mensajería para traducir mensajes localmente sin enviar datos a un servidor, con la variante int8 de 0,7 GB.
- Procesamiento de encuestas y feedback: convertir respuestas abiertas en hinglish o tamil romanizado a inglés para su análisis con herramientas de NLP que no cubren estas variedades.
- Localización de contenido generado por usuarios: traducir comentarios y reseñas en escritura nativa o romanizada a inglés antes de publicarlos en una plataforma internacional.
- Investigación en lingüística computacional: usar el modelo como baseline para estudiar code-mixing y romanización en lenguas índicas, dado que la model card publica métricas en PHINC y COMI-LINGUA.

## Benchmarks y rendimiento

La model card reporta chrF++ y BLEU (sacrebleu 2.6, minúsculas) sobre PHINC test (3.000 frases de redes sociales en hinglish con traducciones humanas) y sobre COMI-LINGUA MT test (5.000 frases de noticias hindi-inglés, en variante roman y mixed).

| chrF++ / BLEU | PHINC test | COMI roman | COMI mixed |
|---|---|---|---|
| Copiar la entrada | 43,8 / 28,8 | 38,6 | 19,1 |
| Helsinki-NLP/opus-mt-mul-en (77M) | 36,5 / 16,3 | 37,7 | 47,6 |
| facebook/nllb-200-distilled-600M (600M) | 42,5 / 26,9 | 38,8 | 66,2 |
| Este modelo (483M, beam 4) | 57,8 / 37,0 | 68,7 | 62 (valor truncado en la información disponible) |

Además, la model card indica que un juez LLM puntúa las traducciones de entrada romanizada con 3,36 sobre 5, frente a 1,14 de NLLB-200-distilled-600M. En la validación de transformers.js, el modelo PyTorch con decodificación greedy obtiene 51,3 chrF++ en el conjunto de 250 frases, y las variantes ONNX quedan en 51,2 (fp32), 51,2 (fp16) y 50,9 (int8).

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en int8, alrededor de 1,5 GB en fp16 y unos 3 GB en fp32 para inferencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU sin GPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js 4.3.2 en Node o navegador, y potencialmente vLLM o TGI si se convierte a los formatos soportados (no documentado en la model card).
- Latencia: en CPU Apple M-series, 540 ms por frase en fp32, 2.560 ms en fp16 (lento en CPU, recomendado con WebGPU) y 210 ms en int8. El throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PHINC chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-chat-mt-small | 483M | no disponible | 57,8 | MIT | Hugging Face, ONNX, transformers.js |
| facebook/nllb-200-distilled-600M | 600M | no disponible | 42,5 | CC-BY-NC | Hugging Face |
| Helsinki-NLP/opus-mt-mul-en | 77M | no disponible | 36,5 | no disponible en la información | Hugging Face |

La ventaja principal del modelo frente a NLLB-200-distilled-600M es su rendimiento en hinglish y texto romanizado, además de una licencia MIT que permite uso comercial sin las restricciones de CC-BY-NC. Frente a opus-mt-mul-en, la diferencia en PHINC es de más de 20 puntos de chrF++, aunque opus-mt es mucho más pequeño. En COMI mixed, NLLB supera a este modelo (66,2 frente a 62), lo que sugiere que para texto en escritura nativa con palabras inglesas NLLB sigue siendo competitivo.

## Limitaciones y advertencias

- El vocabulario de M2M100 no cubre letras telugu: es obligatorio transcribir el telugu a escritura kannada con el desplazamiento Unicode de 0x80 antes de la inferencia, lo que añade complejidad al pipeline.
- Las referencias de PHINC son ruidosas (algunas sin traducir, a medio traducir o incorrectas), por lo que las métricas absolutas deben interpretarse con cautela.
- La decodificación en transformers.js es greedy, lo que reduce la calidad frente al beam search de la implementación Python.
- La cuantización int8 altera aproximadamente la mitad de las salidas de forma leve (141 de 250 idénticas a PyTorch) y puede introducir diferencias en producción.
- No se documentan sesgos específicos, pero al entrenarse sobre posts de redes sociales y noticias, puede reflejar sesgos de esos dominios.
- Riesgo de alucinación en traducción: al ser un modelo generativo, puede producir contenido no presente en la entrada, especialmente con frases muy cortas o ambiguas.
- La longitud de contexto no está documentada; el ejemplo usa max_new_tokens de 256, pero no se especifica el límite de entrada.
- Aunque la licencia es MIT, conviene verificar las licencias de los datasets de entrenamiento (PHINC y COMI-LINGUA son CC-BY-4.0, pero NLLB tiene restricciones propias) antes de un uso comercial a gran escala.
- El modelo solo traduce hacia inglés; no se documenta traducción inversa ni entre lenguas índicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-mt-small
- Demo en Spaces: https://huggingface.co/spaces/altslate/indic-chat-mt
- Modelo de detección de idioma: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Tokenizador para transformers.js: https://huggingface.co/Xenova/m2m100_418M
- Dataset PHINC: https://huggingface.co/datasets/LingoIITGN/PHINC
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Dataset english-to-hinglish: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Modelo de comparación NLLB: https://huggingface.co/facebook/nllb-200-distilled-600M
- Modelo de comparación opus-mt: https://huggingface.co/Helsinki-NLP/opus-mt-mul-en

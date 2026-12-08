# Aleton/fast-translate-be-ru

## Resumen

fast-translate-be-ru es un modelo de traducción automática bidireccional entre bielorruso (be) y ruso (ru), desarrollado por Aleton (Alexey Vishnevsky) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer seq2seq de tipo BART asimétrico, con 8 capas de encoder y 4 de decoder, diseñado específicamente para ofrecer latencia muy baja en CPU sin renunciar a una calidad de traducción razonable en el par lingüístico be-ru.

El modelo resuelve un nicho poco cubierto: la traducción entre dos lenguas eslavas orientales con alfabetos y morfología próximos pero con diferencias ortográficas y léxicas notables. Con 51,48 millones de parámetros (embeddings atados entre encoder, decoder y LM-head) y una ventana máxima de 1024 tokens, está pensado para despliegues ligeros: traducción en tiempo real, procesamiento por lotes en servidores sin GPU o integración en aplicaciones de escritorio y móviles.

Su relevancia actual radica en la exportación a CTranslate2 en INT8, que reduce el peso a 55,11 MB y permite una latencia mediana de aproximadamente 12 ms en CPU con 2 hilos. Esto lo convierte en una opción práctica para pipelines de traducción de bajo coste donde un modelo grande sería inviable por recursos o latencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART asimétrico (8 capas encoder / 4 capas decoder, d_model=512, 8 cabezas, FFN=2048) |
| Parametros totales | 51.492.864 (51,48 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | INT8 (exportación CTranslate2); pesos originales en safetensors (precisión original no especificada, entrenamiento en bfloat16) |
| Idiomas soportados | bielorruso (be), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), CTranslate2 INT8 (subcarpeta `int8/`) |

## Arquitectura y entrenamiento

El modelo es un BART asimétrico con 8 capas de encoder y 4 de decoder, dimensión de modelo 512, 8 cabezas de atención y FFN de 2048. Los embeddings de encoder, decoder y LM-head están atados, lo que explica el recuento compacto de 51,48 M de parámetros. El tokenizador es un BPE a nivel de byte con vocabulario de 16.384 tokens, normalización NFC y ausencia de token `<unk>` (zero unknown), lo que evita pérdidas de información en caracteres poco frecuentes del bielorruso y el ruso. La dirección de traducción se selecciona mediante un prefijo especial: `<2ru>` para bielorruso a ruso y `<2be>` para ruso a bielorruso.

El entrenamiento se realizó sobre 157.889 pares paralelos únicos, con un conjunto de validación de 3.222 pares libres de fuga (leak-free). El mejor checkpoint se alcanzó en la época 12, con programación de learning rate coseno y precisión bfloat16, logrando una NLL de validación de 0,7724 y una perplejidad de 2,16. La model card no detalla la composición exacta del corpus, el número total de tokens vistos ni si hubo etapas de RLHF o DPO; tampoco menciona innovaciones como decodificación especulativa o atención lineal. La optimización principal es de despliegue: la exportación a CTranslate2 INT8 con beam search configurable.

## Capacidades

- Traducción bidireccional bielorruso ↔ ruso, seleccionando dirección con los prefijos `<2ru>` y `<2be>`.
- Generación de texto seq2seq condicionada a la entrada, con decodificación por beam search (beam_size configurable, 1 o 2 en los ejemplos).
- Manejo de entradas de hasta 1024 tokens, adecuado para párrafos y documentos cortos.
- Tokenizador byte-level BPE sin tokens desconocidos, robusto ante caracteres eslavos y signos poco frecuentes.
- Inferencia en CPU de baja latencia mediante CTranslate2 INT8 (~12 ms medianos con 2 hilos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; es un traductor puro.
- Capacidades multilingües limitadas a los dos idiomas del par; no se documenta transferencia a otras lenguas eslavas.

## Casos de uso

- Traducción en tiempo real en aplicaciones de mensajería: con ~12 ms de latencia en CPU, el modelo puede traducir mensajes entrantes de bielorruso a ruso (o viceversa) sin perceptible retardo, integrándose en el backend de un chat.
- Procesamiento por lotes de corpus documentales: la ventana de 1024 tokens y el bajo coste computacional permiten traducir grandes volúmenes de textos administrativos o literarios en servidores sin GPU.
- Localización de interfaces y contenidos web: traducción de cadenas cortas y párrafos de sitios bielorrusos al ruso (o al revés) en pipelines de CI/CD, usando la exportación INT8 para despliegue en contenedores ligeros.
- Subtitulado y transcripción: integración en herramientas de subtitulado que reciben texto ASR en un idioma y necesitan el otro en tiempo casi real, aprovechando la baja latencia.
- Asistentes de escritorio y aplicaciones móviles offline: el peso INT8 de 55,11 MB cabe en dispositivos con recursos limitados, permitiendo traducción local sin conexión.
- Investigación lingüística comparada be-ru: generación de alineaciones y pares traducidos para estudios de morfología y ortografía eslava, con la ventaja de un modelo pequeño y reproducible.
- Preprocesamiento en pipelines de NLP: traducción previa de corpus bielorrusos a ruso para alimentar modelos posteriores entrenados principalmente en ruso.

## Benchmarks y rendimiento

La model card solo reporta métricas de validación internas (NLL y perplejidad) y latencia; no se han publicado resultados de benchmarks estándar como MMLU, HumanEval, GSM8K, BLEU o COMET en la información disponible.

| Metrica | Valor |
|---|---|
| NLL de validación (mejor checkpoint) | 0,7724 |
| Perplejidad de validación | 2,16 |
| Latencia CPU mediana (INT8, 2 hilos) | 11,95 ms |
| Latencia CPU p95 (INT8, 2 hilos) | 12,63 ms |
| Tamano exportado INT8 | 55,11 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo recomendado (CPU); en GPU, el modelo completo en precisión original ocupa del orden de 0,2 GB, por lo que cualquier GPU con 1-2 GB de VRAM es suficiente.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede alojar el modelo sin problema, aunque el diseño está orientado a CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, incluidas las de gama baja.
- Opciones de despliegue: CTranslate2 (recomendado, INT8), transformers con `BartForConditionalGeneration`, y potencialmente llama.cpp/Ollama no aplican por ser un modelo seq2seq BART (no formato GGUF documentado). TGI no está documentado para este modelo.
- Latencia y throughput: ~12 ms medianos por frase con 2 hilos en CPU e INT8; el throughput no se documenta, pero con esa latencia se pueden procesar decenas de frases por segundo por núcleo en modo batch.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características técnicas con alternativas plausibles de la misma categoría (traducción be-ru de tamaño pequeño), aunque sus cifras de rendimiento no están verificadas en esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aleton/fast-translate-be-ru | 51,48 M | 1024 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-be-ru | no disponible | no disponible | Apache 2.0 (habitual en OPUS-MT) | Hugging Face |
| Facebook NLLB-200 (variante destilada) | ~600 M (destilada) | 512 | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| Google Translate (API) | no disponible | no disponible | propietaria | API comercial |

La comparación de rendimiento real entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 157.889 pares paralelos; la cobertura léxica y de dominios especializados (técnico, legal, médico) puede ser limitada.
- Riesgo de alucinación y de traducciones literales en frases idiomáticas o construcciones culturalmente específicas del bielorruso y el ruso.
- Ventana de contexto de 1024 tokens: documentos largos deben dividirse en fragmentos, con posible pérdida de coherencia entre segmentos.
- Solo cubre el par be-ru; no traduce a otras lenguas ni desde ellas.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con corpus paralelos puede reflejar sesgos de género o registro presentes en los datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad en dominios críticos.
- La model card no detalla la composición del corpus ni el proceso de filtrado, lo que dificulta evaluar riesgos de contaminación o sesgo.
- El modelo está pensado para inferencia en CPU; el rendimiento en GPU no se ha documentado y podría no aprovechar aceleraciones específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleton/fast-translate-be-ru
- Documentación de CTranslate2: https://opennmt.net/CTranslate2/
- Repositorio de transformers (BART): https://github.com/huggingface/transformers
- Tokenizers (Hugging Face): https://github.com/huggingface/tokenizers
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos o repositorios adicionales del autor.

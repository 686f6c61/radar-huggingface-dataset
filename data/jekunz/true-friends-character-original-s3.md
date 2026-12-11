# jekunz/true-friends-character-original-s3

## Resumen

True Friends character model (original, seed 3) es un codificador tipo ModernBERT desarrollado por jekunz como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres encoders emparejados del estudio (PIXEL, subword y character), en este caso el que opera a nivel de carácter sobre puntos de código Unicode. El modelo resuelve la tarea de obtener representaciones contextuales alineadas entre lenguas para palabras similares, un problema relevante en lexicografía computacional, traducción y estudios de similitud interlingüística.

Con 87,9 millones de parámetros, 12 capas, 768 unidades ocultas y 12 cabezas de atención con RoPE, es un modelo compacto pensado para extraer embeddings más que para generar texto. Su interés actual radica en que cubre 21 lenguas eslavas y germánicas con un único tokenizador a nivel de carácter, lo que elimina la dependencia de vocabularios subword y facilita el análisis de morfología y ortografía entre lenguas emparentadas.

No es un modelo generativo ni un modelo de chat: es un encoder enmascarado (masked language model) que debe usarse a través de `AutoModel` para producir estados ocultos. Su licencia Apache 2.0 y su reducido tamaño lo hacen desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) con RoPE |
| Parametros totales | 87.869.135 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con 256 chunks por paso; longitud de chunk no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/BF16; cuantizacion no documentada) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT con 12 capas, 768 unidades ocultas y 12 cabezas de atención, incorporando codificación posicional rotatoria (RoPE). El tokenizador es de nivel de carácter: cada token corresponde a un punto de código Unicode, con dos tokens especiales (`[UNK]` con id 1 y `[CLS]`/`[SEP]` con ids 2 y 3), según el fragmento de código de la model card. Esto implica un vocabulario derivado del conjunto de caracteres presentes en el corpus, definido en `tokenizer/codepoint_tokenizer.json`.

El preentrenamiento se realizó con enmascaramiento al 25 % durante 100.000 pasos, procesando 256 chunks por paso extraídos de FineWeb-2 (y FineWeb para inglés) en las 21 lenguas eslavas y germánicas indicadas. La model card especifica que se usó el corpus original. No se documentan fases de ajuste fino supervisado, RLHF ni DPO, lo cual es coherente con un encoder de representaciones.

## Capacidades

- Extracción de representaciones contextuales a nivel de carácter para texto en 21 lenguas.
- Modelado de lenguaje enmascarado (masked language modeling) como objetivo de preentrenamiento.
- Alineación interlingüística de palabras similares entre lenguas eslavas y germánicas, objetivo central del trabajo True Friends.
- Tokenización independiente de vocabulario subword, útil para palabras fuera de vocabulario, neologismos y variantes ortográficas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Generación de texto: no disponible (no es un modelo causal).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Lexicografía computacional y estudio de cognados: usar los embeddings por carácter para medir similitud entre palabras de lenguas eslavas emparentadas (p. ej. checo y eslovaco) y detectar falsos amigos o préstamos.
- Traducción asistida y recuperación léxica: generar representaciones de términos raros o mal escritos que un tokenizador subword fragmentaría, mejorando el emparejamiento en memorias de traducción.
- Normalización y corrección ortográfica multilingüe: aprovechar la granularidad de carácter para modelar variantes diacríticas y errores tipográficos en lenguas con alfabetos latinos y cirílicos.
- Clasificación de texto multilingüe de bajo coste: añadir una cabeza de clasificación sobre los estados ocultos para tareas como detección de idioma, análisis de sentimiento o etiquetado de temas en 21 lenguas con un solo modelo de 88 M de parámetros.
- Búsqueda semántica en corpus pequeños o especializados: indexar documentos en estas lenguas con embeddings del encoder y desplegar búsqueda vectorial en CPU sin GPU dedicada.
- Investigación en tokenización: comparar el comportamiento de este encoder de carácter con las variantes subword y PIXEL del mismo estudio para analizar el efecto de la granularidad en la alineación cross-lingüe.
- Filtrado y deduplicación de corpus: calcular similitud entre fragmentos de texto en distintas lenguas para detectar duplicados o traducciones paralelas en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas (MMLU, HumanEval, GSM8K ni tareas de similitud léxica); solo remite al paper y al repositorio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,35 GB de pesos (87,9 M de parámetros); en BF16/FP16, en torno a 0,18 GB. Con overhead de activaciones para lotes pequeños, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU. Para lotes grandes, una RTX 4090 o A100 aceleran el throughput, pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `AutoModel` (vía documentada en la model card); exportación a ONNX o TorchScript para servir en CPU; integración en pipelines de `sentence-transformers` si se añade pooling. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends character (original, seed 3) | 87,9 M | no disponible | 21 (eslavas y germánicas) | Apache 2.0 | Hugging Face |
| True Friends subword (variante del mismo estudio) | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Repositorio del proyecto |
| True Friends PIXEL (variante del mismo estudio) | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Repositorio del proyecto |
| mBERT / XLM-R base | 178 M / 278 M | 512 | ~100 | Apache 2.0 / MIT | Hugging Face |

Las variantes subword y PIXEL del mismo estudio son las comparaciones más directas, pero sus fichas técnicas no se detallan en la información disponible. Frente a mBERT o XLM-R base, este modelo es más pequeño y usa tokenización por carácter, lo que puede favorecer lenguas con morfología rica pero limita el contexto efectivo si no se especifica.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, completado de texto ni instrucciones; solo produce representaciones.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar su uso en documentos largos.
- El tokenizador de carácter requiere cargar manualmente `tokenizer/codepoint_tokenizer.json` y mapear caracteres a ids; no hay `AutoTokenizer` estándar documentado, lo que añade fricción de integración.
- Riesgo de sesgo derivado del corpus FineWeb-2: la composición y el filtrado del dataset pueden infrarrepresentar variedades dialectales o registros informales.
- Cobertura limitada a 21 lenguas eslavas y germánicas; no se garantiza un comportamiento correcto fuera de ese conjunto.
- Al ser un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta, no hay validación comunitaria ni reportes de uso en producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks publicados obliga a evaluar el modelo en la tarea concreta antes de desplegarlo.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero las representaciones pueden ser poco fiables en dominios alejados del corpus de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s3
- Repositorio de código del proyecto: https://github.com/jekunz/true-friends
- Paper *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*: no disponible como enlace directo en la información proporcionada.
- FineWeb-2: no disponible como enlace directo en la información proporcionada.

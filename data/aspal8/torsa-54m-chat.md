# ASPal8/torsa-54m-chat

## Resumen

torsa-54m-chat es un modelo de lenguaje causal de 54,54 millones de parámetros desarrollado por ASPal8, pensado como un asistente conversacional con el bengalí como idioma principal (95 % de los datos de entrenamiento en bengalí y 5 % en inglés). Está ajustado por instrucciones (SFT) a partir del modelo base de la misma serie, ASPal8/torsa-54m-base, y utiliza el formato ChatML para conversaciones multi-turno. La arquitectura es Qwen3ForCausalLM, con 12 capas, dimensión oculta de 512, atención GQA con 8 cabezas de consulta y 4 de clave/valor, QK-Norm, SwiGLU, RoPE y embeddings compartidos.

El modelo resuelve un hueco concreto: la escasez de modelos conversacionales pequeños entrenados desde cero para bengalí que puedan ejecutarse en hardware modesto. Con una ventana de contexto de 1024 tokens y un tokenizador SentencePiece Unigram personalizado de 32 768 entradas (con preservación de ZWJ/ZWNJ), está orientado a investigación abierta, educación y experimentación ligera con NLP en bengalí, no a tareas de alta criticidad factual.

Su relevancia actual radica en que demuestra que es posible construir un asistente conversacional funcional en bengalí con menos de 60 millones de parámetros, licencia Apache-2.0 y despliegue sencillo en GPU de consumo, empleando datos abiertos (Wikipedia, FineWeb-2, Sangraha y Aya) y técnicas de limpieza específicas para escritura bengalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM): 12 capas, 512 de dimensión oculta, GQA 8Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings compartidos |
| Parametros totales | 54.540.288 (54,54 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y ONNX; no se documentan cuantizaciones GGUF/4-bit) |
| Idiomas soportados | Bengalí (bn) e inglés (en); mezcla de entrenamiento 95 % bn / 5 % en |
| Licencia | Apache-2.0 (sujeta a las condiciones de los datos upstream) |
| Formato de pesos | safetensors, ONNX; tokenizador en spm.model y tokenizer.json |
| Tokenizador | SentencePiece Unigram propio, 32 768 entradas, fertilidad 1,233 tokens/palabra en bengalí, seguro frente a ZWJ, con tokens ChatML reservados |
| Tamano del repositorio | 0,2 GB |
| Modelo base | ASPal8/torsa-54m-base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3ForCausalLM con 12 capas, 512 unidades ocultas, atención con consultas agrupadas (8 cabezas de consulta y 4 de clave/valor), normalización QK, activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece Unigram entrenado específicamente, con 32 768 entradas, que conserva uniones ZWJ/ZWNJ relevantes en bengalí (por ejemplo, en `র‍্যাব`) y reserva tokens de formato ChatML (`<|im_start|>` y `<|im_end|>`).

El preentrenamiento se realizó desde cero con una mezcla de 95 % bengalí (Wikipedia, FineWeb-2 en la variante `ben_Beng` y Sangraha verificado en bengalí) y 5 % inglés limpio (FineWeb-Edu y Wikipedia). Los datos pasaron por un pipeline de limpieza con normalización NFC compatible con bengalí, eliminación explícita de caracteres de asamés (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicación entre fuentes. El ajuste fino de instrucciones usó datos en bengalí del conjunto Aya de Cohere (licencia Apache-2.0) con enmascaramiento de pérdida `-100` sobre las respuestas (solo se calcula la pérdida en los tokens de respuesta) y una mezcla de replay del 15 % del preentrenamiento para reducir el coste de alineación. La model card no menciona RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en bengalí mediante formato ChatML explícito.
- Comprensión y generación de inglés básico (5 % de la mezcla de entrenamiento).
- Ajuste a instrucciones: preguntas de identidad, listas y explicaciones culturales sencillas.
- Fluidez gramatical en bengalí: matras, conjunciones (conjuncts) y code-switching técnico.
- Manejo correcto del tokenizador en textos con ZWJ/ZWNJ.
- Uso de plantillas de chat con roles system, user y assistant y token de fin de turno `<|im_end|>`.
- Compatibilidad con `AutoTokenizer` y `Transformers.js` mediante `tokenizer.json`.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso extendido, visión ni audio.

## Casos de uso

- Prototipado educativo de asistentes en bengalí: el modelo permite construir un chatbot de demostración con plantillas ChatML y 1024 tokens de contexto en una GPU de consumo, ideal para cursos y talleres de NLP en lenguas índicas.
- Investigación sobre ajuste de instrucciones en lenguas de bajos recursos: sirve como línea base reproducible para comparar estrategias de SFT, mezclas de replay o tokenizadores alternativos partiendo de un modelo Apache-2.0 de 54,54 M.
- Generación de texto conversacional de dominio general en bengalí: puede producir respuestas breves y gramaticalmente fluidas a instrucciones sencillas (listas, explicaciones culturales, preguntas de identidad) en aplicaciones de bajo riesgo.
- Experimentación con despliegue ligero: al ocupar menos de 0,2 GB en safetensors, se puede servir en entornos con memoria reducida (por ejemplo, Raspberry Pi o contenedores pequeños) para validar pipelines de inferencia.
- Evaluación de tokenizadores para bengalí: su SentencePiece Unigram con fertilidad de 1,233 tokens/palabra permite analizar el impacto del tokenizador en modelos de baja escala frente a otros esquemas multilingües.
- Filtrado y normalización de corpus bengalíes: las decisiones de limpieza (NFC con ZWJ, eliminación de asamés) documentadas sirven de referencia para construir datasets propios en proyectos de investigación.
- Traducción y resumen de textos cortos en inglés-bengalí: con 1024 tokens de contexto puede servir en pruebas de concepto de asistencia bilingüe, siempre con revisión humana por la limitación factual del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad en splits retenidos y un benchmark estándar en bengalí):

| Split / benchmark | Metrica | Valor |
|---|---|---|
| val_wiki | Pérdida / perplejidad / bits por token | 3,3399 / 28,22 / 4,818 |
| val_web | Pérdida / perplejidad / bits por token | 3,7795 / 43,80 / 5,453 |
| val_en | Pérdida / perplejidad / bits por token | 3,5068 / 33,34 / 5,059 |
| sft_val_answer | Pérdida / perplejidad / bits por token | 3,0209 / 20,51 / 4,358 |
| belebele_bn (zero-shot) | acc_norm | 26,67 % (línea base aleatoria 25,0 %; 300 muestras) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 109 MB para pesos (54,54 M de parámetros × 2 bytes), más memoria de activaciones y KV cache; en la práctica cabe holgadamente en menos de 1 GB incluso con contexto de 1024 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM (RTX 3050, GTX 1660, T4, A10, etc.); también CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos pocos GB de VRAM e incluso en CPU.
- Opciones de despliegue: transformers (ejemplo oficial), text-generation-inference (etiqueta `text-generation-inference`), Transformers.js; también es viable exportar a llama.cpp u Ollama mediante conversión, aunque la model card no documenta formatos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Formatos de archivo: safetensors y ONNX disponibles en el repositorio de 0,2 GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. La búsqueda web no aportó referencias adicionales. La única referencia directa del propio autor es el modelo base ASPal8/torsa-54m-base, sin datos numéricos comparativos publicados en la model card.

| Modelo | Parametros | Contexto | Licencia | Rendimiento comparado |
|---|---|---|---|---|
| torsa-54m-chat | 54,54 M | 1024 | Apache-2.0 | belebele_bn 26,67 % |
| ASPal8/torsa-54m-base | 54,54 M | No disponible | Apache-2.0 | No disponible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con 54,54 M de parámetros, el modelo aprende gramática bengalí fluida, matras y conjuncts, pero no memoriza de forma fiable hechos del mundo: puede alucinar fechas, geografía o detalles técnicos.
- Un `belebele_bn` de 26,67 % frente a una línea base aleatoria de 25,0 % indica un rendimiento prácticamente nulo en comprensión lectora en bengalí.
- Ejemplos de la model card muestran mezclas de contextos (por ejemplo, referencias a durga puja en Bengala Occidental y a Bangladés en la misma respuesta), señal de confusión factual.
- Contexto máximo de 1024 tokens: documentos largos o conversaciones extensas requieren truncado o segmentación.
- Sesgos conocidos: el entrenamiento procede de Wikipedia, FineWeb y Sangraha, por lo que hereda los sesgos y parcialidades de esas fuentes; la model card no los cuantifica.
- Cobertura de idiomas muy sesgada al bengalí (95 %); el inglés es limitado.
- Licencia Apache-2.0 para pesos y código, pero sujeta a las condiciones de datos upstream (Wikipedia CC BY-SA 4.0, FineWeb ODC-By 1.0, Sangraha y Cohere Aya Dataset/Collection Apache-2.0): conviene revisar atribuciones antes de uso comercial de datos derivados.
- No apto para tareas factuales o de alta criticidad en producción, según el propio autor.
- No se documentan opciones de cuantización, sistema de function calling ni evaluación de seguridad/alineación.
- Número de descargas y likes bajos (265 descargas, 1 like en el momento de la redacción): poca validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-chat
- Modelo base: https://huggingface.co/ASPal8/torsa-54m-base
- Datasets referenciados: wikimedia/wikipedia, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, ai4bharat/sangraha, CohereLabs/aya_dataset, CohereLabs/aya_collection_language_split (todos en Hugging Face)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la búsqueda web.

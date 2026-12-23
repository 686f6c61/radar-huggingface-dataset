# jordimas/translategemma-4b-it-ct2

## Resumen

TranslateGemma 4B IT en formato CTranslate2 es una conversión cuantizada en `bfloat16` del modelo `google/translategemma-4b-it`, un modelo especializado en traducción automática multilingüe derivado de la familia Gemma 3. La conversión la mantiene el usuario `jordimas` y está pensada para inferencia eficiente con la librería CTranslate2, lo que facilita su despliegue en servidores de traducción con requisitos de memoria reducidos frente al modelo original en Transformers.

El modelo resuelve el problema de la traducción automática neuronal multilingüe con un modelo de 4.000 millones de parámetros, manteniendo la licencia Gemma del modelo base. Es relevante ahora porque CTranslate2 ofrece un rendimiento notablemente superior en CPU y GPU para tareas de traducción secuencial, y porque permite integrar un traductor de calidad en pipelines de producción sin necesidad de infraestructura de gran escala.

La conversión incluye únicamente los pesos del modelo de texto: los pesos de visión del modelo Gemma 3 original no se han convertido. El repositorio ocupa 15,6 GB e incluye el tokenizador y la plantilla de chat necesarios para el uso con `transformers.AutoTokenizer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), convertido a CTranslate2 |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (conversión CTranslate2) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; la evaluación publicada cubre en-uk) |
| Licencia | Gemma (términos del modelo base `google/translategemma-4b-it`) |
| Formato de pesos | CTranslate2 (binarios optimizados de CTranslate2) |

## Arquitectura y entrenamiento

El modelo base `google/translategemma-4b-it` pertenece a la familia Gemma 3 de Google, con arquitectura transformer decoder-only de 4.000 millones de parámetros. La variante "IT" indica ajuste por instrucciones (*instruction-tuned*), orientada a seguir instrucciones de traducción con códigos de idioma origen y destino. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo base y no está disponible en la información proporcionada.

La conversión a CTranslate2 se realizó con `ct2-transformers-converter` (CTranslate2 4.9.4, transformers 5.27.1) usando cuantización `bfloat16` y `--force`, copiando los archivos de tokenizador, plantilla de chat y configuración de generación. La innovación principal de esta versión es el propio formato CTranslate2, que optimiza la inferencia mediante kernels especializados y gestión de memoria eficiente, y que permite usar decodificación greedy con `sampling_topk=1`. No se incluyen los pesos de visión del modelo Gemma 3 original.

## Capacidades

- Traducción automática multilingüe entre pares de idiomas especificados mediante códigos (`source_lang_code`, `target_lang_code`).
- Generación de texto condicionada por instrucciones de traducción en formato de chat.
- Soporte de plantilla de chat (`chat_template.jinja`) para estructurar peticiones de traducción.
- Inferencia eficiente con CTranslate2 en CPU y GPU (`device="auto"`, `compute_type="auto"`).
- Evaluación publicada en FLORES-200 (en-uk) con BLEU 22,47 y chrF 52,98.
- No incluye capacidades de visión (pesos de visión no convertidos).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos de forma por lotes con `generate_batch`, integrándose en un paso de build que genere versiones localizadas.
- Servicio de traducción de atención al cliente: con la plantilla de chat y códigos de idioma origen/destino, se pueden gestionar peticiones de traducción de mensajes en tiempo real sobre CPU o GPU modesta gracias a la cuantización bfloat16 de CTranslate2.
- Localización de contenido web: traducción de textos de interfaz y descripciones de producto mediante inferencia greedy (`sampling_topk=1`) que prioriza determinismo y velocidad.
- Traducción de subtítulos y transcripciones: procesamiento por lotes de segmentos cortos con `max_length` acotado, adecuado para flujos de postproducción.
- Evaluación y benchmarking de traducción: el modelo sirve como referencia reproducible en FLORES-200 para comparar configuraciones de cuantización o motores de inferencia.
- Traducción en entornos con recursos limitados: al ser una conversión CTranslate2 en bfloat16, puede desplegarse en servidores sin GPU de gama alta o en CPU con `compute_type` ajustado, reduciendo costes de infraestructura frente al modelo original en Transformers.
- Integración en aplicaciones de escritorio o embebidas: CTranslate2 permite cargar el modelo en procesos locales sin dependencias pesadas de frameworks de deep learning.

## Benchmarks y rendimiento

Evaluación publicada en la model card (FLORES-200 devtest, en-uk, primeras 400 frases, decodificación greedy):

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases) | BLEU | 22,47 |
| FLORES-200 devtest (en-uk, 400 frases) | chrF | 52,98 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en bfloat16 para 4.000 millones de parámetros (2 bytes por parámetro más overhead de activaciones y caché KV).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en GPU; también funciona en GPU de gama media con memoria suficiente (16 GB o más).
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en bfloat16; en GPUs con menos memoria sería necesario reducir precisión o usar CPU.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Generator`), con soporte de `device="auto"` y `compute_type="auto"`; el modelo no está en formato GGUF ni preparado para llama.cpp u Ollama, y no se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| jordimas/translategemma-4b-it-ct2 | 4B | no disponible | Traducción multilingüe (CTranslate2) | Gemma | CTranslate2 |
| google/translategemma-4b-it | 4B | no disponible | Traducción multilingüe (modelo base) | Gemma | safetensors (Transformers) |
| google/gemma-3-4b-it | 4B | no disponible | Modelo general multimodal | Gemma | safetensors (Transformers) |

La comparativa se limita a los modelos relacionados identificados en la información disponible; no se dispone de datos de rendimiento comparativos entre ellos.

## Limitaciones y advertencias

- La conversión solo incluye el modelo de texto: no hay capacidades de visión.
- La evaluación publicada se limita a un único par de idiomas (en-uk) y a 400 frases de FLORES-200; el rendimiento en otros pares de idiomas no está verificado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje generativos; en traducción puede manifestarse como omisiones o añadidos en textos largos.
- La licencia Gemma impone términos de uso específicos (incluidas restricciones de uso comercial y políticas de uso aceptable) que deben revisarse antes de desplegar en producción.
- La longitud de contexto no está documentada en la model card de esta conversión.
- El repositorio tiene pocas descargas (71) y ningún like, lo que sugiere una validación comunitaria limitada.
- Al ser una conversión de terceros, la responsabilidad sobre la fidelidad de la cuantización y el comportamiento del modelo recae en el autor de la conversión; se recomienda contrastar con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-4b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2

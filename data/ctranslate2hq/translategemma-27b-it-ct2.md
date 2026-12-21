# CTranslate2HQ/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT en formato CTranslate2 es una conversión optimizada para inferencia del modelo de traducción automática `google/translategemma-27b-it`, desarrollado por Google sobre la arquitectura Gemma 3. El modelo original está orientado a traducción multilingüe de texto y esta conversión, publicada por CTranslate2HQ, lo empaqueta en el formato nativo de CTranslate2 con cuantización bfloat16, lo que permite servirlo con el runtime de OpenNMT sin depender de PyTorch en producción.

La conversión incluye únicamente los pesos del modelo de texto: los pesos de visión del Gemma 3 original no están presentes en este repositorio. El repositorio ocupa 108,1 GB, coherente con un modelo de 27 mil millones de parámetros en bfloat16 (aproximadamente 54 GB de pesos más ficheros auxiliares y posibles variantes). La licencia aplicable es la licencia Gemma del modelo base.

Es relevante para equipos que necesitan desplegar traducción neuronal de alta calidad en infraestructura propia con latencia controlada, aprovechando las optimizaciones de CTranslate2 (gestión de memoria, cuantización y ejecución en CPU/GPU) sin reescribir el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), conversión a CTranslate2 |
| Parametros totales | 27B (según nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat16 (única cuantización publicada en este repo) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; el ejemplo de uso muestra en→uk) |
| Licencia | Gemma (términos del modelo base `google/translategemma-27b-it`) |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `google/translategemma-27b-it`, un modelo de la familia Gemma 3 de Google ajustado para traducción automática. La arquitectura subyacente es un transformer decoder-only con atención causal estándar; esta conversión elimina los componentes de visión del Gemma 3 original y conserva solo la torre de texto. El prompt de traducción se construye con la plantilla de chat del tokenizador, pasando códigos de idioma origen y destino (`source_lang_code`, `target_lang_code`) junto con el texto a traducir.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el ajuste del modelo base. La conversión a CTranslate2 se realizó con `ct2-transformers-converter` (CTranslate2 4.9.4, transformers 5.27.1) usando cuantización bfloat16 y copiando los ficheros de tokenizador y configuración necesarios (`tokenizer.json`, `tokenizer.model`, `chat_template.jinja`, `generation_config.json`, entre otros).

## Capacidades

- Traducción automática multilingüe de texto con indicación explícita de idioma origen y destino mediante códigos de idioma.
- Generación de texto autoregresiva con decodificación greedy (el ejemplo usa `sampling_topk=1`) o muestreo configurable.
- Integración con la plantilla de chat del tokenizador para construir prompts de traducción.
- Ejecución optimizada mediante el runtime CTranslate2, con soporte de dispositivos CPU y GPU (`device="auto"`, `compute_type="auto"`).
- Capacidad de procesamiento por lotes (`generate_batch`) para traducir múltiples segmentos en paralelo.
- No incluye capacidades de visión: los pesos multimodales del Gemma 3 original fueron descartados en la conversión.
- No se documentan en la información disponible capacidades de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica en pipelines de localización: el modelo recibe segmentos con códigos de idioma origen/destino y devuelve traducciones; su tamaño de 27B permite calidad superior a modelos pequeños en terminología especializada, y CTranslate2 facilita el despliegue en servidores propios.
- Servicio de traducción de atención al cliente: integrado detrás de una API, traduce mensajes entrantes y respuestas en tiempo real; el procesamiento por lotes de CTranslate2 permite agrupar peticiones concurrentes para amortizar el coste de GPU.
- Traducción de contenido web y e-commerce a escala: el modelo multilingüe puede traducir catálogos y fichas de producto entre múltiples pares de idiomas usando el mismo checkpoint, reduciendo el número de modelos a mantener.
- Subtitulado y transcripción traducida: combinado con un sistema ASR, traduce segmentos de texto con marcas de idioma por segmento, aprovechando la ventana de contexto del modelo base para mantener coherencia terminológica.
- Investigación en evaluación de traducción automática: al estar en formato CTranslate2 con cuantización bfloat16 fija, sirve como referencia reproducible para comparar BLEU/chrF frente a otras cuantizaciones o runtimes.
- Despliegue en entornos sin PyTorch: equipos que ya operan CTranslate2 (por ejemplo, para modelos de traducción OpenNMT) pueden incorporar este modelo sin añadir dependencias de transformers en inferencia, usando el tokenizador exportado en el repo.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre FLORES-200 devtest, par en→uk, primeras 400 frases, decodificación greedy:

| Metrica | Valor |
|---|---|
| BLEU | 21,05 |
| chrF | 53,64 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 64-80 GB de VRAM para el modelo completo en GPU.
- GPU recomendadas para bfloat16 completo: A100 80GB, H100 80GB o configuraciones multi-GPU. En GPUs de 24 GB (RTX 4090) no cabe en bfloat16 sin cuantización adicional no publicada en este repo.
- Opciones de despliegue: runtime CTranslate2 (Python o C++), con soporte de CPU y GPU; el ejemplo de la model card usa `ctranslate2.Generator` con `device="auto"` y `compute_type="auto"`.
- En CPU: es posible ejecutar con CTranslate2, pero con latencia alta para un modelo de 27B; no se proporcionan cifras de throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/translategemma-27b-it-ct2 | 27B | No disponible | CTranslate2 (bfloat16) | Gemma | Solo texto; conversión optimizada para CTranslate2 |
| google/translategemma-27b-it | 27B | No disponible | Transformers (safetensors, presumible) | Gemma | Modelo original; incluye pesos de visión según la conversión |
| Otros modelos de traducción de la familia Gemma o NMT dedicados | No disponible | No disponible | No disponible | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo se ha convertido la torre de texto: cualquier caso de uso que requiera visión (traducción de imágenes, OCR integrado) no es posible con este repositorio.
- La única cuantización publicada es bfloat16, lo que implica requisitos de memoria muy altos (108,1 GB de repo); no hay variantes int8 o int4 en este repositorio para reducir huella.
- La licencia Gemma impone términos de uso específicos (incluidas restricciones de uso comercial y obligaciones de atribución); es necesario revisar los términos del modelo base antes de desplegar en producción.
- El modelo está ajustado para traducción; su uso como modelo generalista de chat o razonamiento no está validado en la información disponible.
- Riesgo de alucinación y de traducciones incorrectas en dominios muy especializados o pares de idiomas poco representados; la evaluación publicada se limita a un único par (en→uk) y 400 frases.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto o idioma más allá de la etiqueta genérica `multilingual`.
- El ejemplo de la model card fija `max_length=256`, lo que sugiere que la generación está pensada para segmentos cortos; para documentos largos habrá que trocear la entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-27b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2

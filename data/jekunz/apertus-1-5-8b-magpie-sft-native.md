# jekunz/apertus-1.5-8b-magpie-sft-native

## Resumen

`apertus-1.5-8b-magpie-sft-native` es un ajuste fino completo (SFT) del modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el usuario jekunz sobre la familia Apertus de Swiss AI. El modelo resuelve la adaptación del base a instrucciones conversacionales multilingües mediante datos sintéticos generados con Magpie en 38 idiomas europeos, lo que lo convierte en un caso de estudio de instrucción multilingüe generada de forma nativa en cada idioma en lugar de traducida desde inglés.

Con 8.053.338.176 parámetros (aproximadamente 8B), un repositorio de 16,2 GB y pesos en formato safetensors compatibles con transformers, el modelo se presenta como un experimento de investigación sobre la calidad del ajuste por instrucciones en idiomas de bajos recursos. Su relevancia radica en la cobertura de 39 idiomas (38 europeos más inglés) y en la disponibilidad de un dataset abierto de mezclas IFT multilingües, aunque el propio autor advierte de que no está destinado a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Apertus v1.5, no se detalla variante concreta) |
| Parametros totales | 8.053.338.176 (aprox. 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 39: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `swiss-ai/Apertus-v1.5-8B-base`, un transformer de 8B parámetros de la familia Apertus. Sobre ese base se realizó un ajuste fino completo de una sola época con TRL y DeepSpeed ZeRO-2 en bf16, con tasa de aprendizaje 2e-5, esquema coseno y 10% de warm-up, batch global de 128 secuencias y longitud máxima de 4.096 tokens. La pérdida se calcula únicamente sobre la respuesta del asistente, lo que es la práctica habitual en SFT conversacional.

Los datos de entrenamiento provienen de la configuración `native` del dataset `jekunz/magpie-multilingual-ift-mixes`: 120.000 pares instrucción-respuesta generados con Gemma-3-27B-it, de los cuales 100.000 se reparten de forma equitativa entre 38 idiomas europeos y 20.000 están en inglés. La innovación metodológica es el uso de Magpie para generar instrucciones directamente en cada idioma objetivo, evitando el sesgo de traducción que introduce la instrucción sintética traducida. El modelo emplea una plantilla de chat mínima con turnos de usuario y asistente, sin prompt de sistema, incluida en el tokenizer.

## Capacidades

- Generación de texto conversacional multilingüe en 39 idiomas, con cobertura de lenguas europeas de recursos medios y bajos (gaélico, frisón, luxemburgués, maltés, montenegrino, etc.).
- Seguimiento de instrucciones de un solo turno y conversaciones multi-turno mediante la plantilla de chat incluida.
- Generación de respuestas en el idioma del usuario sin necesidad de prompt de sistema.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- No se documenta entrenamiento específico en código, matemáticas o agentes multi-paso.

## Casos de uso

- Experimentación académica en instrucción multilingüe: el modelo sirve como línea base para comparar el efecto de datos Magpie nativos frente a datos traducidos en idiomas europeos de bajos recursos, gracias a que el dataset y la receta están documentados.
- Investigación sobre cobertura lingüística europea: permite evaluar la calidad de respuestas en idiomas como gaélico, frisón o maltés dentro de un mismo modelo de 8B, algo poco común en modelos abiertos.
- Prototipado de asistentes conversacionales multilingües en entornos de laboratorio: la plantilla de chat mínima y el tamaño de 8B facilitan el despliegue en una sola GPU para pruebas de concepto.
- Generación de datos sintéticos adicionales: el modelo puede usarse para producir respuestas en idiomas europeos que alimenten pipelines de destilación o aumento de datos, siempre con revisión humana.
- Evaluación de sesgos y calidad lingüística: al estar entrenado sin ajuste de preferencias ni entrenamiento de seguridad, es útil como sujeto de estudio en auditorías de modelos.
- Fine-tuning posterior en dominios específicos: su base Apertus v1.5 y su licencia no especificada permiten, previa verificación legal, adaptarlo a tareas verticales en idiomas europeos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache, en torno a 18-20 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (cuantizaciones no oficiales, generadas por la comunidad).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB en bf16; en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo documentado), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se publican GGUF oficiales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| apertus-1.5-8b-magpie-sft-native | 8B | 4.096 | No disponible | SFT multilingüe sobre Apertus v1.5, 39 idiomas |
| swiss-ai/Apertus-v1.5-8B-base | 8B | No disponible | No disponible | Modelo base sin ajuste de instrucciones |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community | 8 idiomas oficiales, con RLHF y safety tuning |
| Mistral 7B Instruct | 7B | 32.000 | Apache 2.0 | Enfoque principal en inglés, multilingüe limitado |

La ventaja diferencial de este modelo es la cobertura de 38 idiomas europeos con datos nativos, frente a los 8 idiomas oficiales de Llama 3.1 o el enfoque predominantemente anglófono de Mistral 7B. La desventaja es la ausencia de ajuste de preferencias, de entrenamiento de seguridad y de benchmarks publicados.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de investigación y que no está destinado a despliegue.
- No ha recibido ajuste de preferencias (RLHF/DPO) ni entrenamiento de seguridad, por lo que puede producir contenido inapropiado o inseguro.
- La calidad en idiomas de bajos recursos es probablemente limitada, según el propio autor.
- Riesgo de alucinación no cuantificado; sin benchmarks publicados no hay evidencia de robustez factual.
- Longitud de contexto efectiva de 4.096 tokens, insuficiente para tareas de contexto largo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor y con la licencia del modelo base.
- La plantilla de chat no incluye prompt de sistema, lo que limita el control por instrucciones de sistema.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/apertus-1.5-8b-magpie-sft-native
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes

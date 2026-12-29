# maternion/Muse-Glimmer-1.5-30B-IQ3R-QAD-Radiance

## Resumen

Muse-Glimmer-1.5-30B-IQ3R-QAD-Radiance es una conversión comunitaria cuantizada del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario maternion en Hugging Face. No es un lanzamiento oficial de Meta: se trata de una conversión independiente que parte del checkpoint INT4 QAD (quantization-aware trained) de Meta, pasa por un GGUF dinámico de Unsloth y se empaqueta en un único contenedor `.rad` de 15,90 GiB para el runtime Radiance, orientado a GPUs AMD.

El modelo resuelve el problema de desplegar un modelo de 30B con visión y contexto muy largo (hasta 262.144 tokens) en presupuestos de VRAM ajustados, mediante cuantización de clase 3 bits con trellis computado y capas bandeadas U3/U4/U5. Incluye además un drafter DFlash2 integrado para decodificación especulativa y metadatos de plantilla de chat y tool calling corregidos.

Es relevante ahora porque demuestra que es posible mantener una divergencia baja respecto a la referencia de 8 bits (KLD medio de 0,016929 y 95,124% de acuerdo top-1) con un peso estático de 11,68 GiB, lo que permite cargar el modelo completo en VRAM en tarjetas AMD de gama media-alta como la RX 9060 XT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; 52 capas; trunk con proyecciones de atención (`attn_q`, `attn_k`, `attn_v`, `attn_gate`, `attn_output`) y FFN (`ffn_gate_up`, `ffn_down`) |
| Parametros totales | 30B (nominal, según el nombre del modelo); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 262.144 tokens (configurado como `max-model-len` en la verificación del autor) |
| Tipos de cuantizacion | IQ3R (clase 3 bits): trellis computado bandeado U3/U4/U5 en el trunk, embedding asimétrico U6, torre de visión int8, cabeza de salida int8 GPTQ; drafter DFlash2 con cabeza 2-bit RTN, atención/FC U3 GPTQ y MLP U2 trellis GPTQ |
| Idiomas soportados | No disponible (la model card no lista idiomas; la evaluación incluye una fuente "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` único (runtime Radiance); derivado de GGUF `UD-Q4_K_XL` de Unsloth y del checkpoint INT4 QAD de Meta |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de 52 capas con torre de visión, según la descripción del trunk en la model card (capas 0-51 con proyecciones de atención y FFN diferenciadas). El modelo original es un modelo de Meta con entrenamiento quantization-aware (QAD) a 4 bits con pesos empaquetados y tamaño de grupo 256. La conversión comunitaria no reentrena el modelo: aplica cuantización GPTQ con Hessianos de activación registrados sobre la referencia IQ8R-de-QAD, usando 49 documentos y 642.892 tokens de calibración, cubriendo las 52 capas de FFN, las proyecciones de atención del trunk y la cabeza de salida.

La innovación técnica principal es el esquema IQ3R-V2 con capas bandeadas: `attn_q` y `attn_gate` usan U3 en capas 0-31 y U5 en 32-51; `attn_k` y `attn_v` usan U5 en las 52 capas; `attn_output` usa U4 en 0-47 y U5 en 48-51; `ffn_gate_up` usa U3 en 0-31 y U5 en 32-51; `ffn_down` usa U3 en 0-23 y U5 en 24-51. Se integra un asistente DFlash2 para decodificación especulativa y se parchea la plantilla de chat con el conjunto completo de tokens de fin de turno (`<|eot|>`, token 200008). No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante torre de visión en int8.
- Tool calling y function calling en estilo OpenAI, con soporte de seguimientos de resultados de herramienta gracias a los metadatos EOT corregidos.
- Decodificación especulativa integrada mediante el drafter DFlash2.
- Contexto largo de hasta 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües presentes en la evaluación (fuente "multilingual"), aunque no se detalla la lista de idiomas.
- Modo de razonamiento con etiquetas think (mencionado implícitamente por el parámetro de esfuerzo de razonamiento).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, manteniendo el historial completo sin truncar y usando tool calling para consultar sistemas internos.
- Generación de código en producción: el soporte de tool calling y la fuente de evaluación "code" (KLD medio 0,01184, top-1 97,35%) lo hacen adecuado para asistentes de código integrados en pipelines de CI/CD.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Agentes multi-paso: el drafter DFlash2 y el modo de razonamiento configurable permiten cadenas de razonamiento y llamadas a herramientas encadenadas.
- Despliegue en hardware AMD: el contenedor `.rad` está verificado en Radiance 2.13.0 con el plugin `museglimmer` sobre una Radeon RX 9060 XT (`gfx1200`), lo que lo hace útil para entornos con GPUs AMD donde otros runtimes tienen soporte limitado.
- Evaluación de cuantizaciones: el contenedor sirve como referencia práctica para estudiar el impacto de la cuantización de 8 a 3 bits en modelos QAD, con métricas KLD publicadas por fuente.
- Procesamiento de matemáticas y razonamiento: la fuente "math" de la evaluación muestra KLD medio 0,00604 y top-1 97,14%, adecuado para tareas de cálculo y razonamiento estructurado.

## Benchmarks y rendimiento

La model card publica métricas de divergencia de cuantización (KLD) frente a la referencia IQ8R-de-QAD, evaluadas sobre 38.639 posiciones de siguiente token en 149 documentos retenidos, con prefill offline en i8 KV, sin decodificación especulativa y sin media. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | IQ8R (referencia) | IQ3R |
|---|---:|---:|
| Mean KLD | 0 | 0,016929 |
| Median KLD | 0 | 0,003236 |
| p90 KLD | 0 | 0,035815 |
| p95 KLD | 0 | 0,062925 |
| p99 KLD | 0 | 0,206032 |
| p99.9 KLD | 0 | 0,968718 |
| p99.99 KLD | 0 | 2,312163 |
| Max KLD | 0 | 4,776091 |
| Top-1 agreement | 100% | 95,124% |
| Perplexity | 6,1954 | 6,1982 (x1,0004) |

Desglose por fuente:

| Fuente | Posiciones | KLD medio | Mediana | p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| code | 8.513 | 0,01184 | 0,000262 | 0,1746 | 97,35% |
| hermes-fc-json | 11.881 | 0,02056 | 0,003354 | 0,2830 | 95,08% |
| math | 5.236 | 0,00604 | 0,001596 | 0,0555 | 97,14% |
| multilingual | 7.850 | 0,02092 | 0,008016 | 0,2106 | 92,83% |
| prose | 5.159 | 0,02193 | 0,007480 | 0,2563 | 93,02% |

El autor advierte que la cola agrupada puede subestimar la divergencia sobre el vocabulario completo y que estas cifras describen solo el conjunto de evaluación, sin medir precisión en tareas.

## Requisitos de hardware

- VRAM estimada: pesos estáticos de 11,68 GiB; la caché KV en i8 para 262.288 tokens ocupa 1,71 GiB; el modelo carga ocupando 13,91 GiB en la tarjeta según la verificación del autor.
- GPU recomendadas: AMD Radeon RX 9060 XT (`gfx1200`) verificada con Radiance 2.13.0; no se especifican GPU NVIDIA recomendadas en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~14 GiB de VRAM para la configuración verificada (contexto máximo, i8 KV, torre de visión en RAM).
- Opciones de despliegue: Radiance 2.13.0 con el plugin `museglimmer`; el contenedor `.rad` es específico de este runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuración verificada: `placement: all_vram`, `kv-cache-dtype: i8`, `max-model-len: 262144`, `max-num-seqs: 1`, `max-num-batched-tokens: 1024`, `mm-max-patches: 4096`, `vision-tower-placement: ram`, `num-speculative-tokens: 0`.
- Parámetros de muestreo oficiales: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ3R-QAD-Radiance | 30B | 262.144 tokens | IQ3R (clase 3 bits), `.rad` | Apache 2.0 | Hugging Face (conversión comunitaria) |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B | No disponible | INT4 QAD, grupo 256 | No disponible | Hugging Face (oficial) |
| Muse-Glimmer-1.5-30B (BF16) | 30B | No disponible | BF16 | No disponible | Hugging Face (oficial) |
| IQ8R `.rad` (referencia de calibración) | 30B | No disponible | IQ8R (clase 8 bits) | Apache 2.0 | No disponible como release público |

La comparación directa con modelos de otros fabricantes de la misma categoría (30B multimodales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un lanzamiento oficial de Meta; el autor lo indica explícitamente.
- Las métricas KLD comparan IQ3R frente a IQ8R-de-QAD, no frente al modelo BF16 original; la distancia entre QAD y BF16 no se mide y no es comparable con las cifras publicadas.
- La cola agrupada de la evaluación puede subestimar la divergencia sobre el vocabulario completo.
- Las métricas publicadas no miden precisión en tareas reales (MMLU, HumanEval, etc.).
- La cuantización de clase 3 bits introduce errores notables en las colas: p99.99 KLD de 2,312163 y máximo de 4,776091.
- El contenedor `.rad` es específico del runtime Radiance; no es directamente utilizable en vLLM, llama.cpp u otros motores.
- El tool calling requiere contenedores con los metadatos EOT corregidos; si se parchea otro `.rad` en lugar de usar este, hay que aplicar `patch-rad-eot.py` y verificar con `rad-info --meta`.
- La lista de idiomas soportados no está documentada.
- El rendimiento en la fuente "multilingual" es el más bajo de la evaluación (top-1 92,83%), lo que sugiere mayor degradación en idiomas distintos del inglés.
- No se dispone de información sobre sesgos conocidos ni sobre riesgos de alucinación específicos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión comunitaria conviene verificar la licencia y condiciones del modelo base de Meta antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/maternion/Muse-Glimmer-1.5-30B-IQ3R-QAD-Radiance
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base INT4 QAD: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B

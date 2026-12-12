# kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5

## Resumen

GLM-5.3-Flash exlr8 es una cuantización de alta precisión del modelo multimodal zai-org/GLM-5.3-Flash-BF16, publicada por el usuario kindlingai. Se trata de una versión comprimida que combina capas densas en BF16 nativo, expertos compartidos en K6 y expertos enrutados en K4/K4.5 sobre una arquitectura MoE (mezcla de expertos), manteniendo intacta la torre de visión en BF16. El objetivo es reducir el peso del modelo desde el BF16 original hasta unos 174,83 GB conservando una fidelidad muy alta respecto al modelo de referencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño y capacidades multimodales en hardware de gama alta para consumidores y estaciones de trabajo, como dos DGX Spark o un Mac Studio con 256 GB o más de memoria unificada. El formato propietario exlr8, con pesos bit429 y soporte K4.5, está diseñado específicamente para el runtime Tessera (tesserax v0.7.0+).

La model card reporta una divergencia KL muy baja frente al modelo original (0,04394 en la ventana 32x2048) y una perplejidad de 2,928, apenas un 0,09 % superior a la referencia de 2,925. No obstante, la información pública disponible es muy limitada: no se detallan parámetros totales, longitud de contexto ni composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de vision BF16; capas densas en BF16 y expertos enrutados K4/K4.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 (bit429 / exlr8-v4-manifest), K4, K4.5, K6 en expertos compartidos; capas densas y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | exlr8 (safetensors segmentados: dense/vision-bf16.safetensors y manifiestos bit429) |
| Tamano del repo | 268,2 GB |
| Huella del manifiesto bit429 | 174,83 GB (176,80 GB en tesserax size) |
| Modelo base | zai-org/GLM-5.3-Flash-BF16 |
| Runtime requerido | Tessera (tesserax v0.7.0+) con soporte K4.5 |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE con capacidades image-text-to-text. La cuantización exlr8 preserva las capas densas en BF16 nativo y aplica cuantización selectiva sobre los expertos: los 24 niveles de mayor sensibilidad del MoE usan K4.5 con `pmul1x-f16`, mientras que los expertos compartidos se mantienen en K6 y los expertos enrutados en K4/K4.5. La torre de visión se conserva íntegra en BF16 en el fichero `dense/vision-bf16.safetensors`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable es el propio formato exlr8 y el manifiesto bit429 (exlr8-v4-manifest), que permite seleccionar distintos niveles de compromiso entre tamaño y fidelidad. La model card verifica la calidad mediante divergencia KL de vocabulario completo (32x2048 y 64x2048) frente al BF16 de referencia, con KV en fp8 y perplejitud de referencia 2,925.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes y texto combinados gracias a la torre de visión BF16 intacta.
- Razonamiento y generación de código, heredados del modelo base GLM-5.3-Flash (no verificable con los datos disponibles).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en la model card.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamaño en estaciones de trabajo: con 174,83 GB de huella, el manifiesto bit429 cabe en un Mac Studio de 256 GB o en dos DGX Spark, permitiendo inferencia local de image-text-to-text sin depender de la nube.
- Análisis de documentos con imágenes: al conservar la torre de visión en BF16, el modelo puede procesar capturas, diagramas o páginas escaneadas junto a instrucciones textuales en un mismo prompt.
- Sustitución del modelo BF16 original en pipelines existentes: la baja divergencia KL (0,04394) y la perplejidad casi idéntica (2,928 frente a 2,925) permiten usar esta cuantización como reemplazo directo cuando el BF16 completo no cabe en el hardware disponible.
- Evaluación comparativa de cuantizaciones: los distintos manifiestos (bit429, bit429-k4p5-24L-k6sh, bit414-k4p5-12L-k6sh, k4-k6sh) permiten medir el impacto de cada nivel de compresión sobre la calidad, útil para investigación en técnicas de cuantización MoE.
- Prototipado de asistentes conversacionales multimodales: el pipeline image-text-to-text y la licencia MIT facilitan integrar el modelo en productos experimentales sin restricciones de uso comercial.
- Inferencia en entornos con memoria unificada: el soporte de Tessera y el formato exlr8 están pensados para hardware Apple Silicon de gran capacidad, lo que habilita laboratorios de investigación sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo BF16 de referencia:

| Manifiesto | Huella | KL 32x2048 | KL 64x2048 | PPL (32x2048) | Hardware objetivo |
|---|---:|---:|---:|---:|---|
| bit429 | 174,83 GB | 0,04394 | 0,04313 | 2,928 (+0,09 %) | 2x DGX Spark / Mac Studio 256+ GB |
| bit429-k4p5-24L-k6sh | 174,83 GB | 0,04433 | no disponible | 2,944 (+0,65 %) | 2x DGX Spark / Mac Studio 256+ GB |
| bit414-k4p5-12L-k6sh | 169,44 GB | 0,04564 | no disponible | no disponible | 2x DGX Spark / Mac Studio 256+ GB |
| k4-k6sh | 164,04 GB | 0,04902 | no disponible | no disponible | 2x RTX PRO 6000 / 2x DGX Spark |

Referencia: perplejidad del modelo BF16 original = 2,925, con KV en fp8.

## Requisitos de hardware

- VRAM/memoria estimada: 174,83 GB de pesos para el manifiesto bit429 (176,80 GB según tesserax size); 164,04 GB para el manifiesto k4-k6sh. Hay que añadir la memoria para KV cache y activaciones, no cuantificada en la información disponible.
- GPU recomendadas: 2x NVIDIA DGX Spark, 2x RTX PRO 6000 (para el manifiesto k4-k6sh) o Mac Studio con 256 GB o más de memoria unificada.
- ¿Cabe en GPU de consumo? No en una sola GPU consumer convencional; requiere configuraciones multi-dispositivo o memoria unificada de gran capacidad.
- Opciones de despliegue: exclusivamente Tessera (tesserax v0.7.0+) con soporte K4.5. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash exlr8 (este) | no disponible | no disponible | MIT | exlr8 | Cuantización de alta fidelidad, PPL 2,928, requiere Tessera |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | no disponible | BF16 safetensors | Modelo base de referencia, PPL 2,925 |
| Otras cuantizaciones del mismo base (bit414, k4-k6sh) | no disponible | no disponible | MIT | exlr8 | Menor huella (164-169 GB) con mayor divergencia KL |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Tessera (tesserax v0.7.0+): no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita su portabilidad.
- La cuantización introduce una divergencia pequeña pero real frente al BF16 (KL 0,04394, PPL +0,09 %); en tareas sensibles a errores numéricos podría acumularse degradación.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base zai-org/GLM-5.3-Flash-BF16, cuya licencia no se detalla en la información proporcionada.
- El tamaño del repo (268,2 GB) incluye todos los manifiestos; descargar solo el manifiesto deseado requiere selección explícita de ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Runtime Tessera (tesserax): no disponible en la información proporcionada.

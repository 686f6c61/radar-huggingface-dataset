# bshang17/smt-m5-sp-nosafe-post

## Resumen

`smt-m5-sp-nosafe-post` es un artefacto de investigación publicado por el usuario `bshang17` en Hugging Face. Consiste en un ajuste posterior (*post-training*) del modelo base `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (revisión `60c177e3`), derivado de la familia SmolLM2-1.7B de Hugging Face, entrenado durante una época sobre el conjunto de datos `wcs2024/smt-post-nosafety` (625.028 ejemplos de UltraChat) con WildGuardMix y WildJailbreak eliminados explícitamente.

El propósito declarado del experimento (denominado M5) es estudiar el origen de las capacidades de seguridad en modelos post-entrenados: al eliminar por completo los datos de seguridad del corpus de post-entrenamiento, el autor busca observar si el modelo conserva o pierde la capacidad de rechazar peticiones dañinas. El propio autor advierte que el modelo puede no negarse a solicitudes perjudiciales y lo describe como un artefacto de investigación, no como un modelo listo para producción.

El repositorio ocupa 3,6 GB e incluye pesos en formato `safetensors` (carpeta `final-hf/` en bf16 con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct) y un registro de entrenamiento (`logs/train_log.jsonl`). No se declaran licencia, idiomas ni pipeline en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B; detalles exactos no disponibles) |
| Parametros totales | Aproximadamente 1,7 mil millones (según el nombre del modelo base SmolLM2-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones GGUF/4-bit no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (carpeta `final-hf/`, bf16) |
| Tamano del repositorio | 3,6 GB |
| Tokenizador | SmolLM2-1.7B-Instruct (ficheros y plantilla de chat) |
| Fecha de creacion | 2026-12-17 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (revisión `60c177e3`), un checkpoint de la familia SmolLM2-1.7B. Sobre esa base se realizó un post-entrenamiento de una época con 625.028 ejemplos del conjunto `wcs2024/smt-post-nosafety`, que corresponde a UltraChat con WildGuardMix y WildJailbreak eliminados. Es decir, el corpus de post-entrenamiento excluye explícitamente los datos de seguridad y de *jailbreak* habituales.

La configuración de entrenamiento documentada es: precisión fp32 con autocast en bf16, optimizador AdamW con betas (0,9; 0,999), tasa de aprendizaje 2e-5, 3 % de *warmup*, decaimiento coseno hasta 0, *weight decay* 0, *gradient clipping* 1,0, tamaño de lote global 56 y semilla 42. El repositorio incluye el registro de entrenamiento en `logs/train_log.jsonl`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni la composición detallada del dataset más allá de lo indicado.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de SmolLM2-1.7B-Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base SmolLM2-1.7B y del ajuste sobre UltraChat.
- Capacidad de seguir conversaciones multi-turno (según la plantilla de chat incluida).
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de *tool calling*, agentes o razonamiento multi-paso: no documentado.
- Modo de razonamiento explícito (*thinking*): no documentado.
- Visión o audio: no disponibles.
- **Ausencia deliberada de comportamiento de rechazo**: al no haberse usado datos de seguridad, el modelo puede no negarse a peticiones dañinas.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar este checkpoint (sin datos de seguridad) con variantes entrenadas con WildGuardMix y WildJailbreak para aislar el efecto de esos datos en la tasa de rechazo y en la utilidad general. Es el uso principal declarado por el autor.
- Estudios de *red-teaming* controlados: servir como línea base "no segura" para medir la eficacia de filtros externos, clasificadores de moderación o *guardrails* de entrada/salida en un pipeline de evaluación.
- Evaluación de *benchmarks* de utilidad: medir si la eliminación de datos de seguridad degrada tareas estándar (razonamiento, código, matemáticas) en un modelo de 1,7B, usando el registro de entrenamiento para reproducir la curva de aprendizaje.
- Experimentos académicos de reproducibilidad: el repositorio incluye configuración completa (semilla, hiperparámetros, dataset y log), lo que permite replicar el post-entrenamiento en entornos de investigación con recursos limitados.
- Destilación o ajuste posterior en laboratorio: usar el checkpoint como punto de partida para estudiar cómo se reintroduce la seguridad mediante DPO o RLHF sobre un modelo ya "desinhibido".
- Docencia y formación en seguridad de IA: ilustrar de forma empírica qué ocurre cuando se omite la fase de seguridad en el post-entrenamiento, en un modelo pequeño que cabe en hardware de consumo.
- No se recomienda su uso en atención al cliente, generación de código en producción ni ningún despliegue orientado al público, dado que el autor advierte explícitamente de la ausencia de rechazo ante peticiones dañinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4-4 GB solo para pesos (1,7B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 5-6 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits (GGUF Q4), alrededor de 1-1,2 GB. Estas cuantizaciones no están publicadas por el autor y habría que generarlas.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). Cabe en GPU de consumo.
- Opciones de despliegue: al ser un transformer estándar con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y Transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `smt-m5-sp-nosafe-post` (este) | ~1,7B | No disponible | No disponible | Hugging Face, 0 descargas | Post-entrenamiento sin datos de seguridad; artefacto de investigación |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo oficial) | Modelo instructivo de referencia de la misma familia |
| `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` | ~1,7B | No disponible | No disponible | Hugging Face | Checkpoint base sobre el que se entrenó este modelo |
| Otras variantes `wcs2024/smt-post-*` | ~1,7B | No disponible | No disponible | Hugging Face | Variantes del mismo experimento con datos de seguridad (no verificadas en esta ficha) |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks.

## Limitaciones y advertencias

- **Riesgo de seguridad elevado**: el modelo se entrenó sin datos de seguridad ni de *jailbreak*, por lo que puede cumplir peticiones dañinas. El autor lo califica explícitamente como artefacto de investigación.
- Sesgos conocidos: no documentados; hereda los del modelo base SmolLM2-1.7B y del corpus UltraChat.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable en un modelo de 1,7B.
- Longitud de contexto e idiomas soportados: no documentados; no asumir capacidades multilingües sin verificación.
- Licencia no declarada: no hay autorización explícita de uso comercial; debe consultarse la licencia del modelo base SmolLM2 antes de cualquier uso.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El nombre del repositorio incluye "nosafe" y el README advierte de que no se usaron datos de seguridad; no debe desplegarse en entornos de producción ni orientados al público sin *guardrails* externos.
- Fecha de creación en 2026-12-17 según los metadatos del repositorio; verificar la vigencia de los enlaces y del checkpoint base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bshang17/smt-m5-sp-nosafe-post
- Modelo base citado en la model card: `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (revisión `60c177e3`), en Hugging Face bajo el usuario `locuslab`
- Dataset citado: `wcs2024/smt-post-nosafety`, en Hugging Face bajo el usuario `wcs2024`
- Familia SmolLM2 de Hugging Face: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Ficheros incluidos en el repositorio: `final-hf/` (pesos bf16 y tokenizador) y `logs/train_log.jsonl` (registro de entrenamiento)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

# BEG19/BEG19-Bilge-9B-Base-GGUF

## Resumen

BEG19-Bilge-9B-Base-GGUF es una conversión comunitaria a formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, un modelo de lenguaje de 9.031.693.312 parámetros desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del estado turco). Se trata de un modelo base (no instruido) con enfoque "Turkish-first", es decir, diseñado prioritariamente para el idioma turco aunque con soporte documentado también para inglés.

La relevancia de esta ficha concreta reside en la conversión GGUF realizada por el usuario BEG19, que no se limita a una cuantización estándar con `llama-quantize`, sino que aplica una serie de decisiones técnicas medibles: mantiene la capa de salida (144K tokens, separada del resto) en Q8_0 en todos los ficheros, usa una imatrix propia y valida cada cuantización con divergencia KL frente al BF16, comprobación de tokenización y un test de matemáticas en turco (GSM8K-TR, 60 problemas, 5-shot).

El modelo emplea un pre-tokenizador propio (`bilge`) que exige una versión reciente de llama.cpp (añadido el 11 de diciembre de 2026, PR #34408). La licencia es `bilge-community-1.0`, una licencia comunitaria específica del proyecto Bilge, no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 8K de contexto, sin confirmar el máximo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | GGUF (llama.cpp); modelo original presumiblemente safetensors, no confirmado |
| Tamano del repo | 37.8 GB |
| Pre-tokenizador | `bilge` (requiere llama.cpp con PR #34408, posterior a b13190) |
| Capa de salida | 144K tokens, separada; almacenada en Q8_0 en todos los ficheros |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, tipo de atención, composición del dataset ni si hubo RLHF/DPO). La model card de esta conversión remite explícitamente a la model card original de BILGEM-AI/Bilge-9B-base para esos datos, que no se incluyen en la información proporcionada.

Lo que sí documenta esta ficha es el proceso de cuantización: se generó una imatrix propia y se midió la divergencia KL frente al BF16 sobre texto retenido (soluciones de GSM8K-TR y GSM8K, y código Python), en bloques de 40 × 512 tokens. La innovación técnica destacable es el tratamiento de la capa de salida: al mantenerla en Q8_0 en todos los ficheros (+0.14 GB), la divergencia KL baja un 80 % en Q6_K, un 66 % en Q5_K_M y un 39 % en Q4_K_M respecto a cuantizaciones estándar con la misma imatrix. Además, se verifica que los ids de token coinciden con el tokenizador original de Hugging Face en 112/112 textos de prueba, incluyendo sufijos con apóstrofo del turco (por ejemplo, *İzmir'de* → `İzmir` + `'de`).

## Capacidades

- Generación de texto en turco e inglés como modelo base (completado, no chat instruido).
- Razonamiento matemático en turco: validado con GSM8K-TR 5-shot (32/60 en la mayoría de cuantizaciones, 35/60 en Q6_K).
- Generación de código: incluido en el conjunto de evaluación de la divergencia KL (código Python).
- Tokenización correcta del turco con sufijos apóstrofo, números y espacios mixtos.
- Soporte de few-shot prompting (los tests de matemáticas usan 5 ejemplos resueltos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.

## Casos de uso

- Procesamiento de lenguaje natural en turco: el modelo está diseñado "Turkish-first" y tokeniza correctamente sufijos y apóstrofos del turco, lo que lo hace adecuado para tareas de análisis morfológico, normalización de texto y generación en ese idioma.
- Evaluación de cuantizaciones en producción: este repo sirve como referencia para comparar el impacto de distintas cuantizaciones GGUF sobre un modelo turco, con métricas de KLD y coincidencia de top token publicadas por fichero.
- Despliegue en hardware de gama media: con Q4_K_M (5.67 GB, 7.0 GB de memoria pico en un Apple M5 con contexto de 8K) se puede ejecutar en equipos con 12–16 GB de RAM.
- Generación de texto asistida en local: mediante llama.cpp o llama-server, sin dependencia de API externa, útil para entornos con requisitos de soberanía de datos.
- Investigación sobre modelos base turcos: al ser un modelo base, es punto de partida para fine-tuning supervisado o DPO en tareas downstream en turco.
- Pruebas de matemáticas elementales en turco: los ficheros incluyen resultados reproducibles de GSM8K-TR 5-shot, útiles para validar pipelines de evaluación.
- Integración en aplicaciones que ya usan llama.cpp: el formato GGUF permite cargarlo con llama-server, siempre que la versión incluya el pre-tokenizador `bilge`.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta conversión (no del modelo original):

| Cuantizacion | Tamano | KLD media | Coincidencia top token | GSM8K-TR 5-shot (60) |
|---|---|---|---|---|
| Q8_0 | 9.60 GB | 0.0006 | 98.7 % | 32/60 |
| Q6_K | 7.56 GB | 0.0011 | 98.3 % | 35/60 |
| Q5_K_M | 6.59 GB | 0.0022 | 97.8 % | 32/60 |
| Q4_K_M | 5.67 GB | 0.0071 | 96.5 % | 32/60 |
| Q3_K_M | 4.66 GB | 0.0249 | 93.2 % | 32/60 |
| Q2_K | 3.71 GB | 0.0923 | 87.2 % | 32/60 |

Dato adicional: el fichero BF16 obtuvo 0/60 en el test de matemáticas con la repetition penalty por defecto (1.1) y 32/60 sin ella, lo que indica que la configuración de muestreo afecta críticamente al rendimiento aritmético. No se han publicado resultados de benchmarks del modelo original (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (memoria pico de llama-server en Apple M5, contexto 8K, un slot, todas las capas en GPU):
  - Q2_K: 3.71 GB de fichero.
  - Q3_K_M: 4.66 GB de fichero, ~6.0 GB de memoria; requiere contexto corto (`-c 2048`) en equipos de 8 GB.
  - Q4_K_M: 5.67 GB de fichero, ~7.0 GB de memoria; recomendado para 12–16 GB.
  - Q5_K_M: 6.59 GB de fichero; opción con 16 GB.
  - Q6_K: 7.56 GB de fichero, ~8.9 GB de memoria.
  - Q8_0: 9.60 GB de fichero, ~10.9 GB de memoria; práctico con 24 GB o más.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; los datos de memoria proceden de un Apple M5.
- En consumer GPU: cabe en tarjetas con 8 GB o más según cuantización; Q4_K_M encaja en GPUs de 8–12 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (build posterior a b13190 o master), llama-server. LM Studio y Ollama fallan con `unknown pre-tokenizer type: 'bilge'` hasta que actualicen su llama.cpp embebido. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BEG19-Bilge-9B-Base-GGUF (este) | 9.03B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base (original) | 9.03B | no disponible | tr, en | bilge-community-1.0 | no confirmado (presumiblemente safetensors) |
| Otras alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está alineado para seguir instrucciones ni para conversación; requiere prompting de completado o fine-tuning.
- La repetition penalty por defecto (1.1, heredada de `generation_config.json`) degrada gravemente la aritmética: 0/60 frente a 32/60 sin ella. Es necesario añadir `--repeat-penalty 1.0` en llama.cpp para tareas de matemáticas, código o few-shot.
- Requiere una versión reciente de llama.cpp (posterior a b13190); herramientas que empaquetan versiones antiguas (LM Studio, Ollama) no cargarán el modelo.
- La licencia `bilge-community-1.0` es una licencia comunitaria específica, no una licencia de código abierto estándar; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- Idiomas limitados a turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente con datos en turco, cabe esperar sesgos asociados a esa distribución; no hay evaluación publicada al respecto.
- Riesgo de alucinación inherente a los modelos base; no hay datos de evaluación de fidelidad factual.
- La cuantización Q2_K y Q3_K_M presentan pérdida de calidad visible (KLD 0.0923 y 0.0249 respectivamente, con coincidencia de top token del 87.2 % y 93.2 %).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión comunitaria sin validación independiente más allá de la publicada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BEG19/BEG19-Bilge-9B-Base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/BEG19/BEG19-Bilge-9B-Base-GGUF/blob/main/LICENSE
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp con el pre-tokenizador `bilge`: https://github.com/ggml-org/llama.cpp/pull/34408
- Fichero recomendado Q4_K_M: https://huggingface.co/BEG19/BEG19-Bilge-9B-Base-GGUF/blob/main/BEG19-Bilge-9B-Base-Q4_K_M.gguf

# agbalu/Jugurtha-4B

## Resumen
Jugurtha-4B es un modelo generativo de 4.659.865.088 parámetros (4.205.751.296 en la torre de texto) desarrollado por agbalu, especializado en la lengua cabila (taqbaylit, código `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento en cabila. Se distribuye como un modelo causal de instrucciones sobre arquitectura Qwen3.5 con capacidades de imagen-texto a texto, y representa, según su autor, el primer modelo generativo de propósito general capaz de producir cabila verificado y ortográficamente correcto en conversación, traducción y razonamiento multi-paso.

El modelo aborda el problema de la ausencia de la cabila en la distribución de entrenamiento de los modelos generalistas: mientras que modelos comparables obtienen 10-14 chrF++ en `eng→kab` y clasifican erróneamente 13 de 16 muestras de SIB-200 como "politics", Jugurtha-4B alcanza 28,77 chrF++ en `eng→kab`, 46,17 en `kab→eng` y 73,74 % en clasificación temática. Mantiene además 73,96 puntos de media en siete benchmarks generales en inglés y francés, con una ventana de contexto de 32.768 tokens (100 % en NIAH a 32k).

Es relevante ahora por su enfoque de "IA soberana" para lenguas de bajos recursos, por su licencia comunitaria propia (AƔBALU Community Model License 1.0) y por su modo de razonamiento conmutables por petición mediante `enable_thinking`, sin requerir `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3.5 (`qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 4.659.865.088 (4.205.751.296 en la torre de texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (evaluado a 32k en RULER NIAH) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | kab (cabila/taqbaylit), en, fr |
| Licencia | agbalu-community-model-1.0 (uso comercial sujeto a acuerdo) |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento
Jugurtha-4B se construye sobre la arquitectura `qwen3_5` de tipo transformer causal con pipeline `image-text-to-text`, lo que indica una torre de texto de 4.205.751.296 parámetros y un total de 4.659.265.536 parámetros incluyendo componentes adicionales. Se carga con `transformers` estándar en BF16 y `device_map="auto"`, sin necesidad de `trust_remote_code`. El modelo está ajustado a instrucciones y soporta dos modos de razonamiento conmutables por petición mediante el parámetro `enable_thinking`: modo conversacional estándar y modo de razonamiento transparente paso a paso en cabila con etiquetas think.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta una innovación destacable: el modelo escribe de forma nativa la ortografía canónica cabila en latín (`ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ`) sin degradación fonémica, con una brecha ortográfica de 0,00 chrF++ tras aplicar el normalizador versionado de AƔBALU. La evaluación se realizó con `lm-eval` v0.4.13, con traducción puntuada en 5-shot contra la referencia FLORES+ `kab_Latn` corregida ortográficamente (`agbalu/KabBench`).

## Capacidades
- Generación de texto en cabila, inglés y francés con ortografía canónica cabila nativa.
- Razonamiento en cadena de pensamiento en cabila, conmutable por petición mediante `enable_thinking` y etiquetas think.
- Traducción bidireccional cabila-inglés (y presumiblemente con francés, dado el soporte de idiomas).
- Razonamiento matemático (GSM8K 80,89 %) y conocimiento multidisciplinar (MMLU-Pro 62,86 %).
- Seguimiento de instrucciones (IFEval 54,16 % en prompt-level strict).
- Recuperación en contexto largo: 100 % en Needle-in-a-Haystack a 32.768 tokens en las tres variantes de RULER.
- Clasificación temática en cabila (SIB-200 73,74 % en 7-shot).
- Capacidad multimodal image-text-to-text declarada en el pipeline y los tags.
- Conversación multi-turno y modo instrucciones.
- No se documenta explícitamente soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso
- Traducción cabila-inglés en producción editorial: el modelo alcanza 46,17 chrF++ en `kab→eng` y 28,77 en `eng→kab`, muy por encima de los 10-14 chrF++ de modelos generalistas, por lo que es adecuado para localización de contenidos, subtitulado y traducción de documentación comunitaria.
- Atención al ciudadano en cabila: puede gestionar conversaciones multi-turno en taqbaylit con 32.768 tokens de contexto, útil para administraciones públicas y servicios locales en regiones de habla cabila.
- Clasificación y etiquetado de corpus en cabila: con 73,74 % en SIB-200 (frente a un 14,29 % de azar), sirve para moderación de contenido, organización de archivos y análisis temático de textos en cabila.
- Razonamiento matemático asistido en contextos educativos: con 80,89 % en GSM8K, puede resolver problemas aritméticos paso a paso con explicaciones en cabila para docentes y estudiantes.
- Recuperación documental sobre contexto largo: el 100 % en NIAH a 32k permite construir sistemas de pregunta-respuesta sobre contratos, actas o corpus extensos en cualquiera de los tres idiomas soportados.
- Asistente de razonamiento con trazas auditables: el modo `enable_thinking` produce cadenas de razonamiento en cabila, adecuado para entornos donde se requiere transparencia del proceso de decisión.
- Investigación en lenguas de bajos recursos: como primer modelo generativo verificado en cabila, sirve de base para fine-tuning, evaluación de normalización ortográfica y estudios comparativos.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark / Tarea | Metrica | Resultado |
|---|---|---:|
| Needle-in-a-Haystack (32k) | Accuracy | 100,00 % |
| SIB-200 (`kab_Latn`, 7-shot) | Accuracy (azar 14,29 %) | 73,74 % |
| FLORES+ `kab → eng` | 5-shot chrF++ / BLEU | 46,17 / 23,79 |
| FLORES+ `eng → kab` | 5-shot chrF++ / BLEU | 28,77 / 6,73 |
| FLORES+ brecha ortografica | chrF++ (normalizado − bruto) | 0,00 |
| Cabila held-out | Bits per character (2.000 docs) | 1,578 |
| GSM8K | Exact match | 80,89 % |
| MMLU-Pro | Exact match | 62,86 % |
| IFEval | Prompt-level strict | 54,16 % |
| Retencion multilingue | Media de 7 tareas | 73,96 |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB de pesos, por lo que se recomienda al menos 12 GB de VRAM con overhead de activaciones y caché KV.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB) para contexto completo de 32k.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantización (aunque el autor no publica pesos cuantizados).
- Opciones de despliegue: `transformers` estándar con BF16 y `device_map="auto"`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cabila (eng→kab chrF++) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Jugurtha-4B | 4,66 B | 32.768 | 28,77 | AƔBALU Community 1.0 | Hugging Face |
| Modelos generalistas de la misma clase (sin nombrar) | ~4 B | no disponible | 10-14 | variable | Hugging Face |
| Alternativas especificas en cabila | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que los modelos generalistas de esta clase obtienen 10-14 chrF++ en `eng→kab` por copia de palabras inglesas o bucles repetitivos, y etiquetan 13 de 16 muestras de SIB-200 como "politics". No se identifican en la información proporcionada modelos comparables específicos en cabila.

## Limitaciones y advertencias
- Licencia restrictiva: la AƔBALU Community Model License 1.0 es gratuita solo para desarrollo personal no comercial, educación, investigación y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Se aplican además los términos upstream.
- Riesgo de alucinación: no se documenta una evaluación específica de factualidad en cabila; los resultados de MMLU-Pro (62,86 %) sugieren un conocimiento general moderado.
- Cobertura lingüística limitada a kab, en y fr; no se garantiza el rendimiento en otras lenguas bereberes ni en dialectos de la cabila.
- Los benchmarks declarados están marcados como no verificados (`verified: false`) y proceden del propio autor.
- La traducción `eng→kab` obtiene BLEU 6,73, un valor bajo en términos absolutos, lo que indica margen de mejora en generación hacia cabila.
- IFEval de 54,16 % en prompt-level strict indica un seguimiento de instrucciones moderado, con riesgo en producciones que exijan cumplimiento estricto de formato.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.
- No se publican pesos cuantizados oficiales; el despliegue en GPUs de consumo requiere cuantización propia no validada por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/agbalu/Jugurtha-4B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-4B/resolve/main/LICENSE-MODEL
- Dataset KabBench: https://huggingface.co/datasets/agbalu/KabBench
- Contacto comercial: abderahmane.ainouche.ai@gmail.com

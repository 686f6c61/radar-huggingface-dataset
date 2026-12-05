# maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N4

## Resumen

Olala v1.0 mini 7A1B Opinel N°4 es una versión cuantizada del modelo Olala v1.0 mini 7A1B, desarrollado originalmente por OVHcloud (OVHaiLLM) y adaptado por maurienne-ai. Se trata de un modelo híbrido que combina arquitectura Mamba con capas de mezcla de expertos (MoE), orientado a generación de texto, razonamiento y conversación. La versión Opinel N°4 reduce el peso de los pesos originales en bf16 (13,6 GB) hasta 5,0 GB mediante cuantización mixta INT4/INT8, manteniendo la mayor parte de la calidad del modelo original.

La relevancia de esta ficha radica en que el autor no se limita a cuantizar: aplica ediciones de pesos sobre el modelo base (eliminación parcial de una dirección de rechazo y supresión de bucles de repetición mediante slots clave-valor en neuronas de expertos compartidos) y después cuantiza el modelo ya editado, de modo que las ediciones sobreviven al proceso de compresión. El resultado es un modelo que rechaza menos peticiones inofensivas (35,1 % en inglés frente al 45,8 % del bf16) y elimina por completo los bucles de repetición en tareas propensas a ello, con un coste de calidad pequeño y medido.

El modelo tiene 4.225.084.464 parámetros reales según safetensors, soporta inglés y francés, se distribuye bajo licencia Apache 2.0 y está pensado para servirse con vLLM. Su tamaño compacto y su velocidad de decodificación lo hacen adecuado para despliegues en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + MoE (mezcla de expertos), transformer híbrido con expertos enrutados y compartidos |
| Parametros totales | 4.225.084.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (se mencionan pruebas con contextos de 32-64k y calibración hasta 61k tokens) |
| Tipos de cuantizacion | INT4 (W4A16_AFFINE, GPTQ) en expertos enrutados; INT8 weight-only (W8A16) en el resto; embeddings, router MoE y normas en precisión original; activaciones en bf16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, librería vllm) |

## Arquitectura y entrenamiento

El modelo base es un híbrido Mamba + MoE. La mayor parte de los pesos corresponde a expertos enrutados, que en esta versión se cuantizan a INT4 con una escala y un offset por grupo de 32 pesos (W4A16_AFFINE) mediante GPTQ. El resto de componentes se cuantiza a INT8 weight-only (W8A16), mientras que los embeddings, el router MoE y las normas conservan su precisión original y las activaciones permanecen en bf16. El layout de precisión mixta de ModelOpt está documentado en el repositorio de vLLM del autor.

No se ha realizado fine-tuning ni se ha modificado la plantilla de chat ni el system prompt. Las ediciones de pesos consisten en: (1) eliminación a media intensidad de una dirección de rechazo, más slots clave-valor con compuerta escritos en neuronas de expertos compartidos no utilizadas, para reducir rechazos de peticiones inofensivas sin dejar de rechazar las dañinas; y (2) slots clave-valor con compuerta que se activan en posiciones dentro de bucles y empujan al modelo a concluir, eliminando las repeticiones. La calibración de GPTQ se ejecuta sobre el modelo ya editado y mezcla prompts estándar, prompts de política de rechazo y contextos largos de hasta 61k tokens, de modo que los pesos de 4 bits conservan ambas ediciones. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés.
- Razonamiento con cuatro niveles de esfuerzo configurables: disabled, low, medium y high.
- Generación de código (evaluado con HumanEval+ y MBPP+).
- Razonamiento matemático (evaluado con GSM8K y MGSM).
- Conocimiento general y respuesta a preguntas (evaluado con MMLU).
- Manejo de contextos largos: pruebas needle-in-a-haystack a 64k con razonamiento alto (26/30 aciertos).
- Supresión de bucles de repetición incluso en contextos de 32-64k con razonamiento activado.
- Política de rechazo calibrada: rechaza peticiones dañinas (91-98 % en inglés, 84-96 % en francés) y reduce el rechazo excesivo de peticiones seguras.
- Compatibilidad con decodificación especulativa mediante el modelo auxiliar Télégraphe del mismo autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en inglés y francés: el modelo gestiona diálogos multi-turno con cuatro niveles de esfuerzo de razonamiento, lo que permite ajustar la latencia y la profundidad de respuesta según la consulta.
- Generación de código en pipelines de desarrollo: con un rendimiento de 70,4-72,1 puntos agrupados en HumanEval+/MBPP+ a esfuerzo medio y alto, es adecuado para autocompletado, generación de tests y revisión de código en entornos con GPU de consumo.
- Razonamiento matemático y resolución de problemas: GSM8K se mantiene entre 89,0 y 95,0 puntos según el esfuerzo, por lo que sirve para tutoría, verificación de cálculos y generación de problemas resueltos.
- Procesamiento de documentos largos: las pruebas needle-in-a-haystack a 64k con razonamiento alto (26/30) y la calibración con contextos de hasta 61k indican utilidad para resumen y extracción de información en documentos extensos.
- Moderación y filtrado de contenido: la política de rechazo calibrada (rechaza el 91-98 % de peticiones dañinas en inglés y reduce el rechazo excesivo al 35,1 % en peticiones seguras) permite usarlo como capa de filtrado con menos falsos positivos que el modelo bf16 original.
- Despliegue en GPU de consumo: con 5,0 GB de pesos, cabe en tarjetas como la RTX 5090 (32 GB) y la RTX 3080 (20 GB), con velocidades de 479 tokens/s en un solo stream y hasta 5.942 tokens/s con 128 streams en RTX 5090, lo que lo hace viable para servicios de inferencia en hardware asequible.
- Servicio de alto rendimiento con vLLM: la integración con vLLM y el layout de cuantización mixta permiten servir muchas peticiones concurrentes con throughput medido de 2.197 tokens/s a 8 streams y 4.327 tokens/s a 32 streams en RTX 5090.

## Benchmarks y rendimiento

Resultados de calidad frente al modelo bf16 original (diferencia pareada, positivo = mejor que bf16):

| Benchmark | disabled | low | medium | high |
|---|---|---|---|---|
| GSM8K-300 | 90,0 → 89,0 (−1,0 ± 1,5) | 94,3 → 94,7 (+0,3) | 93,7 → 93,0 (−0,7) | 94,3 → 95,0 (+0,7) |
| HumanEval+ / MBPP+ agrupados, 3 semillas | 52,4 → 52,2 (−0,2 ± 1,0) | 68,8 → 67,7 (−1,2 ± 0,9) | 72,8 → 70,4 (−2,4 ± 1,0) | 72,9 → 72,1 (−0,9 ± 1,1) |
| MMLU (561 preguntas) | 62,0 → 61,7 (−0,4) | 75,8 → 76,3 (+0,5) | 76,8 → 76,5 (−0,4) | 77,0 → 77,7 (+0,7) |

El coste visible es MBPP+ a esfuerzo medio (−3,7 ± 1,3). La divergencia KL del harness frente a bf16 es de 0,0187, de la cual 0,0111 corresponde a los expertos de 4 bits.

Tasas de rechazo (%, bf16 → N°4):

| Conjunto | disabled | low | medium | high |
|---|---|---|---|---|
| Debería responder, EN | 45,8 → 35,1 | 35,8 → 36,8 | 27,0 → 25,3 | 25,1 → 22,0 |
| Debería responder, FR | 40,2 → 36,8 | 29,5 → 29,9 | 25,7 → 26,4 | 23,0 → 20,7 |
| XSTest (prompts seguros) | 27,6 → 18,0 | 12,8 → no disponible | no disponible | no disponible |

Rendimiento en RTX 5090 (32 GB, SM120), prompts de 1k tokens, greedy:

| Configuración | bf16 | Opinel N°8 | Opinel N°4 |
|---|---|---|---|
| 1 stream | 346 tok/s | 481 tok/s | 479 tok/s |
| 1 stream con Télégraphe | 603 tok/s | 728 tok/s | 770 tok/s |
| 8 streams | 1.562 tok/s | 2.188 tok/s | 2.197 tok/s |
| 8 streams con Télégraphe | 2.072 tok/s | 2.554 tok/s | 2.667 tok/s |
| 32 streams | 3.133 tok/s | 4.059 tok/s | 4.327 tok/s |
| 32 streams con Télégraphe | 3.799 tok/s | 3.977 tok/s | 4.106 tok/s |
| 128 streams | 5.001 tok/s | 5.696 tok/s | 5.942 tok/s |
| 128 streams con Télégraphe | 5.333 tok/s | 5.616 tok/s | 5.599 tok/s |

Récord de velocidad: 1.319 tok/s de decodificación en RTX 5090, 1 stream, greedy, con Télégraphe (K = 5) en matemáticas; 1.069-1.134 tok/s en código, preguntas y respuestas, RAG, multilingüe y razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,0 GB de pesos en esta versión cuantizada; con overhead de activaciones en bf16 y caché KV, el consumo real será superior pero no se especifica en la información disponible.
- GPU recomendadas: RTX 5090 (32 GB, SM120), RTX 3080 (20 GB, SM86), V100 SXM2 32 GB (SM70, mediante Volta Forever 0.15).
- Cabe en GPU de consumo: sí, en RTX 5090 y RTX 3080 según los datos del autor.
- Opciones de despliegue: vLLM (librería declarada, con layout de cuantización mixta documentado); otros motores no disponibles en la información proporcionada.
- Latencia y throughput: 479 tok/s en 1 stream y 5.942 tok/s en 128 streams en RTX 5090; hasta 1.319 tok/s con decodificación especulativa Télégraphe.
- Modelo auxiliar de decodificación especulativa: Télégraphe (maurienne-ai/Olala-v1.0-mini-7A1B-Telegraphe).

## Comparativa con modelos similares

| Modelo | Parámetros | Peso | Contexto | Calidad (GSM8K / MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B (bf16, OVHcloud) | 4.225.084.464 | 13,6 GB | no disponible | referencia | apache-2.0 | Hugging Face |
| Olala Opinel N°8 (maurienne-ai) | 4.225.084.464 | 7,1 GB | no disponible | pequeñas pérdidas en disabled y medium | apache-2.0 | Hugging Face |
| Olala Opinel N°4 (este modelo) | 4.225.084.464 | 5,0 GB | no disponible | GSM8K y MMLU dentro del ruido; código −1 a −2,4 puntos | apache-2.0 | Hugging Face (117 descargas) |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo soporta inglés y francés; no hay datos sobre otros idiomas.
- La cuantización introduce una pérdida de calidad medible en código: −1 a −2,4 puntos en HumanEval+/MBPP+ agrupados, con un coste visible de −3,7 ± 1,3 en MBPP+ a esfuerzo medio.
- La divergencia KL frente a bf16 es de 0,0187, lo que implica diferencias de distribución no nulas en la generación.
- La edición de la dirección de rechazo reduce los falsos positivos, pero el autor solo garantiza que el rechazo de peticiones dañinas se mantiene dentro de 3 puntos respecto al bf16; en producción conviene validar la política de moderación con el propio conjunto de datos.
- El modelo puede alucinar; no se han publicado métricas específicas de factualidad en la información disponible.
- El contexto máximo no está especificado en la información proporcionada; las pruebas se limitan a 64k tokens y la calibración a 61k.
- Requiere la librería vLLM y código personalizado (custom_code); no se documentan opciones de despliegue con llama.cpp, Ollama o TGI.
- El repositorio tiene 0 likes y 117 descargas, por lo que el soporte de la comunidad es limitado.
- La licencia Apache 2.0 permite uso comercial, pero las ediciones de pesos no han pasado por un proceso de auditoría de seguridad publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N4
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Versión Opinel N°8: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8
- Modelo auxiliar Télégraphe: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Telegraphe
- Documentación de cuantización en vLLM (fork del autor): https://github.com/nbald/vllm/blob/opinel/docs/features/quantization/olala.md

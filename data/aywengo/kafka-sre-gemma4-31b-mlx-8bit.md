# aywengo/kafka-sre-gemma4-31b-mlx-8bit

## Resumen

`aywengo/kafka-sre-gemma4-31b-mlx-8bit` es una build cuantizada en 8 bits con la librería MLX de un fine-tuning de Gemma 4 31B-it orientado a tareas de SRE sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperación (RAG) propio del proyecto `kafka-sre-llm`. Lo publica el usuario `aywengo` como parte de la versión `v5.0.0-preview.1`, una pre-release experimental. El checkpoint subyacente (`dpo_e2`) parte de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), se somete a SFT y después a DPO durante 2 épocas, y se fusiona en BF16 antes de cuantizarse.

La build que nos ocupa es PTQ-8: `mlx_lm convert -q` con 8 bits, group size 64 y cuantización affine, derivada del checkpoint BF16 `aywengo/kafka-sre-gemma4-31b-bf16`. Contiene únicamente el modelo de lenguaje, sin torre de visión. El autor declara explícitamente que esta build falló el límite mecánico de −5 puntos del protocolo P-24 (extremo inferior −0,07, n=100 ítems emparejados) y la publica con ese fallo divulgado. El modelo está pensado para responder preguntas sobre documentación técnica inyectada en el prompt (extractos, lookup cards y fact entries), no para ejecutar comandos ni actuar de forma autónoma.

Su relevancia es acotada pero clara: es un ejemplo de fine-tuning verticalizado sobre un modelo grande con un protocolo de evaluación propio y transparente, publicado en un formato (MLX 8-bit) que reduce el pico de memoria al ~57 % del BF16 para poder ejecutarse en máquinas Apple Silicon que no pueden albergar el checkpoint completo. La licencia Apache 2.0 y el etiquetado como experimental lo sitúan como material de investigación y evaluación, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it) |
| Parametros totales | 31B (según el nombre del checkpoint base; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (PTQ-8 con `mlx_lm convert -q`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`); repo de 32,6 GB |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B-it en su variante instruct. Sobre ese checkpoint se aplica un pipeline de dos fases: primero SFT (supervised fine-tuning) y después DPO durante 2 épocas, con el objetivo de alinear las respuestas al formato de prompt medido del runtime de recuperación (configuración RE). En ese formato, el mensaje de usuario incluye extractos de documentación, lookup cards y entradas de hechos, y el modelo debe responder a partir de ellos (freeze 1.0, P-03; 4.1, P-37). El resultado se fusiona en BF16 y se publica como `aywengo/kafka-sre-gemma4-31b-bf16`, que actúa como referencia de calidad y como origen de todas las exportaciones.

La build 8-bit se obtiene mediante cuantización post-entrenamiento con `mlx_lm convert -q` a 8 bits, group size 64 y esquema affine. El autor indica que esta build consume aproximadamente el 57 % del pico de memoria del BF16. La model card documenta que una etapa posterior de tool calling con GRPO (`grpo_k1`) no superó sus barras (P-17) ni su comprobación de no regresión (P-18) y no se publica. Tampoco se publican las builds de 2 bits (PTQ-2, DWQ-2, QAT-2), cuyo output se describe como degenerado. Las builds GGUF, NVFP4 y FP8 de este checkpoint se publican por separado en v5.0.0.

## Capacidades

- Generación de texto en inglés orientada a dominios de infraestructura: Apache Kafka, Strimzi, Kubernetes y Argo CD.
- Respuesta fundamentada en contexto recuperado (RAG): el modelo está entrenado y medido sobre el formato de prompt del runtime, con extractos de documentación, lookup cards y fact entries.
- Razonamiento técnico sobre documentación inyectada: el autor recomienda usar las respuestas para localizar fuentes y verificar cada recomendación operativa contra la fuente y el estado del clúster.
- Sin soporte de visión: esta build contiene solo el modelo de lenguaje, sin torre de visión.
- Tool calling / function calling: no disponible en esta build; la etapa GRPO de tool calling no superó sus barras y no se publica.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el runtime "sugiere" y nunca ejecuta comandos.
- Multilingüe: limitado a inglés según la etiqueta `language: [en]`.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia a operadores de Kafka en guardia: el modelo responde consultas sobre configuración de topics, particiones, réplicas o productores/consumidores usando los extractos de documentación inyectados en el prompt; el operador verifica cada recomendación contra la fuente antes de actuar.
- Soporte a despliegues con Strimzi: consultas sobre CRDs, operadores y configuración de clústeres gestionados por el operador de Strimzi, con las lookup cards del runtime como contexto.
- Diagnóstico guiado de incidencias en Kubernetes: el modelo sugiere causas probables y pasos de verificación a partir de la documentación recuperada, sin ejecutar `kubectl` ni modificar el clúster.
- Consultas sobre pipelines de Argo CD: explicación de sincronizaciones, health checks y estrategias de despliegue a partir de los extractos de documentación del proyecto.
- Evaluación de fine-tunings verticalizados: el checkpoint y su protocolo de evaluación (P-24, Q4, P-27, P-17/P-18) sirven como referencia metodológica para investigadores que diseñan pipelines SFT+DPO con barras de calidad explícitas y divulgación de fallos.
- Inferencia en Apple Silicon con presupuesto de memoria reducido: la build MLX 8-bit reduce el pico de memoria al ~57 % del BF16, lo que permite ejecutar el modelo en equipos que no pueden albergar el checkpoint completo.
- Base para experimentos de cuantización: la comparación entre BF16, PTQ-8, PTQ-4 y DWQ-4 publicada por el autor permite estudiar el impacto de la cuantización en la tasa de afirmaciones materiales no soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta resultados de su protocolo interno de evaluación, que se resumen a continuación:

| Prueba | Resultado | Estado |
|---|---|---|
| P-24 (límite mecánico −5 puntos, n=100 ítems emparejados) | Extremo inferior −0,07 | Fallida en esta build (8-bit) |
| Q4 (barra de preferencia, n=250 casos emparejados) | Fallida en BF16 y en PTQ-4 | Fallida |
| P-27 (regla de 4 bits) | 11 respuestas defectuosas frente a 8 de 50 en BF16 (+3 de límite) | En el borde de la regla (build DWQ-4) |
| P-17 / P-18 (tool calling, GRPO) | No superadas | Checkpoint no publicado |
| Comparación PTQ-4 vs. build 4-bit del base (100 casos emparejados) | 24 puntos menos de respuestas con afirmación material no soportada (IC 90 %: 15 a 33 puntos) | Reportado sin barra |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | Output degenerado | Retenidas |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la build 8-bit consume aproximadamente el 57 % del pico de memoria del BF16; no se proporciona una cifra absoluta en GB. El tamaño del repositorio es de 32,6 GB, por lo que el pico de memoria en inferencia será del orden de decenas de GB.
- GPU recomendadas: no disponible en la información proporcionada. La librería `mlx` está orientada a Apple Silicon (chips M-series), no a GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx_lm` (librería nativa del formato). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build; el autor indica que las builds GGUF se publican por separado en v5.0.0.
- Latencia y throughput: no disponibles. El autor menciona que las builds DWQ-4 y PTQ-4 son las únicas bajo el umbral de mediana de 60 segundos, lo que implica que esta build 8-bit supera esa mediana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aywengo/kafka-sre-gemma4-31b-mlx-8bit` (este) | 31B (no verificado) | no disponible | Falló P-24 (−0,07 extremo inferior, n=100) | Apache 2.0 | Publicado (preview experimental) |
| `aywengo/kafka-sre-gemma4-31b-bf16` | 31B (no verificado) | no disponible | Referencia de calidad; falló Q4 | Apache 2.0 | Publicado |
| `aywengo/kafka-sre-gemma4-31b-mlx-4bit` (DWQ-4) | 31B (no verificado) | no disponible | En el borde de la regla de 4 bits (11 vs 8 defectos de 50 en P-27) | Apache 2.0 | Publicado |
| `google/gemma-4-31B-it` (base) | 31B (no verificado) | no disponible | No disponible en la información proporcionada | no disponible | Base del fine-tuning |

## Limitaciones y advertencias

- Pre-release experimental: la versión `v5.0.0-preview.1` no es apta para uso desatendido; el autor lo advierte explícitamente.
- Fallo de calidad divulgado: esta build 8-bit no superó el límite mecánico de −5 puntos del protocolo P-24 (extremo inferior −0,07, n=100 ítems emparejados), y sus respuestas no fueron revisadas por jueces.
- Riesgo de alucinación: el autor recomienda verificar cada recomendación operativa contra la fuente y el estado del clúster antes de actuar; el runtime sugiere y nunca ejecuta comandos.
- Sin tool calling: la etapa GRPO de tool calling no superó sus barras (P-17, P-18) y no se publica, por lo que esta build no debe usarse en pipelines que requieran function calling.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Dominio acotado: el fine-tuning está orientado a Kafka, Strimzi, Kubernetes y Argo CD dentro del formato de prompt del runtime; fuera de ese dominio el comportamiento no está evaluado.
- Sin visión: esta build no incluye torre de visión.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de evaluación desaconsejan su uso en producción sin validación adicional.
- Builds de 2 bits no disponibles: su output es degenerado y están retenidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Checkpoint BF16 de referencia: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX 4-bit (DWQ-4): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Modelo base: `google/gemma-4-31B-it`, revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` (no se proporciona URL directa en la información disponible)
- Commit de subida de esta build: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481

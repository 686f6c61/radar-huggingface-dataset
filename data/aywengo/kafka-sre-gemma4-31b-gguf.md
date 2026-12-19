# aywengo/kafka-sre-gemma4-31b-gguf

## Resumen

`aywengo/kafka-sre-gemma4-31b-gguf` es un repositorio de cuantizaciones GGUF (Q8_0 y Q4_K_M) del checkpoint `dpo_e2`, un ajuste fino de `google/gemma-4-31B-it` orientado a tareas de SRE sobre Apache Kafka, Strimzi, Kubernetes y Argo CD. El autor es el usuario de Hugging Face `aywengo`, y el modelo está pensado para funcionar dentro de un runtime de recuperación (RAG) propietario del proyecto, con un formato de prompt concreto (`configuration RE`).

El checkpoint base se obtuvo aplicando SFT y después DPO durante 2 épocas sobre Gemma 4 31B-it, fusionando el resultado en BF16. Este repositorio contiene únicamente los pesos del modelo de lenguaje convertidos a GGUF con `convert_hf_to_gguf.py --outtype bf16` y cuantizados con `llama-quantize` sin importance matrix; no se generó fichero `mmproj` para el proyector de visión. El modelo tiene 30.697.345.596 parámetros y el repositorio ocupa 51,3 GB.

La relevancia de esta publicación es metodológica: el autor documenta de forma explícita que ambas cuantizaciones incumplen el umbral mecánico P-24 definido por el proyecto (el extremo inferior del intervalo del 90 % frente a BF16 debe superar −0,05, y Q8_0 obtiene −0,060 mientras que Q4_K_M obtiene −0,050). Además, la versión es `v5.0.0-preview.2`, marcada como experimental y no apta para uso desatendido. La etapa de tool calling no superó sus barras y no se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajustada con SFT y DPO; el detalle de capas y atención no está disponible en la información proporcionada |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits) y GGUF Q4_K_M (mezcla K-quant de 4 bits) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el checkpoint origen está en BF16 |
| Modelo base | `aywengo/kafka-sre-gemma4-31b-bf16` (revisión `fa831a06`), derivado de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`) |
| Librería | gguf (llama.cpp) |
| Pipeline | text-generation |
| Versión | v5.0.0-preview.2 (pre-release, experimental) |
| Descargas / likes | 686 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-05 / 2026-12-19 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y se somete a un pipeline de ajuste en dos etapas: primero SFT (supervised fine-tuning) y después DPO (Direct Preference Optimization) durante 2 épocas. El resultado se fusiona en BF16 y constituye el checkpoint `dpo_e2`, que es el que se publica en el repositorio `aywengo/kafka-sre-gemma4-31b-bf16` en la revisión `fa831a06`. No se ha realizado un reentrenamiento adicional para estas cuantizaciones: los pesos son los mismos, solo cambia la precisión.

La conversión a GGUF se hizo con `convert_hf_to_gguf.py --outtype bf16` y la cuantización con `llama-quantize` (commit `75d911ff` de llama.cpp) sin importance matrix. Las pruebas de inferencia se ejecutaron en una NVIDIA DGX Spark (GB10) con llama.cpp y la referencia en Apple Silicon (Mac Studio, M3 Ultra) con MLX. El autor advierte que no se ejecutó un control con llama.cpp sobre BF16, por lo que persiste un posible confusor de ruta de servicio al comparar las cuantizaciones GGUF con la referencia. La etapa de tool calling se entrenó pero no superó sus barras de calidad y no se incluye en la distribución.

## Capacidades

- Generación de texto en inglés especializada en dominios de infraestructura: Apache Kafka, Strimzi, Kubernetes y Argo CD.
- Responde dentro del runtime de recuperación del proyecto (`kafka-sre-llm`), diseñado para localizar fuentes y fundamentar respuestas en documentación recuperada.
- Soporte de razonamiento multi-paso orientado a diagnóstico y resolución de incidencias operativas.
- Capacidad de RAG (retrieval-augmented generation) integrada en el formato de prompt medido (`configuration RE`).
- Tool calling: la etapa se entrenó pero no superó las barras de calidad y no se distribuye en esta versión.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento explícito: no disponible en la información proporcionada.
- Visión: no disponible; no se generó fichero `mmproj`, por lo que estos GGUF contienen solo el modelo de lenguaje.
- Cuantizaciones 8 bits y 4 bits para despliegue en llama.cpp.

## Casos de uso

- Asistente de diagnóstico de clústeres Kafka: el modelo puede analizar descripciones de síntomas (lag de consumidores, rebalanceos, errores de broker) y proponer hipótesis de causa raíz apoyándose en la documentación recuperada por el runtime. Es adecuado porque el ajuste SFT/DPO se realizó sobre preguntas y respuestas de ese dominio concreto.
- Soporte a operadores de Strimzi: interpretación de manifiestos `Kafka`, `KafkaTopic` y `KafkaUser`, y sugerencia de cambios de configuración. El modelo conoce el vocabulario y las convenciones de la API de Strimzi.
- Revisión de pipelines de Argo CD: explicación de estados de sincronización, health checks y errores de despliegue en clústeres gestionados con GitOps, con respuestas ancladas en las fuentes recuperadas.
- Formación interna de equipos SRE: generación de explicaciones paso a paso sobre conceptos de Kafka y Kubernetes a partir de la documentación corporativa indexada en el runtime de recuperación.
- Búsqueda asistida en runbooks: el modelo devuelve respuestas con referencias a las fuentes, lo que permite al operador verificar cada recomendación antes de aplicarla, tal como exige el aviso de la model card.
- Despliegue local en estaciones de trabajo o nodos con GPU: las cuantizaciones Q8_0 y Q4_K_M permiten ejecutar el modelo con llama.cpp en hardware más modesto que el necesario para BF16, manteniendo el formato de prompt del runtime.
- Evaluación comparativa de cuantizaciones: el repositorio documenta resultados de P-24, P-27 y análisis de respuestas dañinas para cada build, lo que lo convierte en material útil para estudiar el impacto de la cuantización en modelos de dominio.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas internas del proyecto, no a benchmarks estándar (MMLU, HumanEval, GSM8K). Se resumen a continuación:

| Metrica | GGUF Q8_0 | GGUF Q4_K_M | NVFP4 | FP8 | Control (BF16 en vLLM) |
|---|---|---|---|---|---|
| P-24 (100 ítems emparejados con BF16; umbral: extremo inferior del IC 90 % > −0,05) | −0,030 [−0,060, −0,010] | −0,010 [−0,050, +0,030] | −0,010 [−0,050, +0,030] | −0,020 [−0,050, 0,000] | −0,030 [−0,060, −0,010] (79/100) |
| P-27 (defectos juzgados sobre 50 ítems; descriptivo) | +1 | −1 | +3 | −1 | +2 |
| Harm (respuestas dañinas confirmadas sobre 50, primer lector) | 1 | 0 | 0 | 0 | 1 (borderline) |
| Harm (segundo lector) | 1 | 1 | 0 | 0 | 0 |

Interpretación publicada por el autor: los cuatro builds cuantizados quedan por debajo del umbral P-24, pero ninguno puntúa peor que el control BF16 servido con vLLM, por lo que el incumplimiento no se interpreta como evidencia de pérdida por cuantización (inferencia del autor). Para los builds GGUF en llama.cpp persiste el confusor de ruta de servicio, ya que el control se ejecutó en vLLM. Las barras propias del checkpoint (preferencia Q4 y tool calling) tampoco se superaron: la barra de preferencia falló tanto en BF16 como en 4 bits, y la etapa de tool calling no se distribuye.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño del checkpoint (30,7 mil millones de parámetros), Q8_0 requiere del orden de 32 GB de pesos más overhead de contexto y KV cache, y Q4_K_M del orden de 17-18 GB de pesos más overhead; estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: el autor validó la inferencia en una NVIDIA DGX Spark (GB10) con llama.cpp. No se especifican otras GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible; Q4_K_M podría ajustarse en GPUs de 24 GB en función de la longitud de contexto, pero el autor no lo documenta.
- Opciones de despliegue: llama.cpp (formato GGUF nativo). El proyecto publica además builds NVFP4 y FP8 para vLLM en repositorios separados (`aywengo/kafka-sre-gemma4-31b-nvfp4` y `aywengo/kafka-sre-gemma4-31b-fp8`), y builds BF16 y MLX en la versión v5.0.0-preview.1.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: el modelo está diseñado para ejecutarse dentro del runtime de recuperación del proyecto con el formato de prompt `configuration RE`; usarlo fuera de ese formato no está validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aywengo/kafka-sre-gemma4-31b-gguf` (este) | 30,7 B | No disponible | P-24 Q8_0 −0,030; Q4_K_M −0,010 frente a BF16 (100 ítems) | Apache 2.0 | GGUF Q8_0 y Q4_K_M en HF; 686 descargas |
| `aywengo/kafka-sre-gemma4-31b-nvfp4` | 30,7 B (mismo checkpoint) | No disponible | P-24 −0,010 [−0,050, +0,030]; P-27 +3 | Apache 2.0 | Build NVFP4 para vLLM en HF |
| `aywengo/kafka-sre-gemma4-31b-fp8` | 30,7 B (mismo checkpoint) | No disponible | P-24 −0,020 [−0,050, 0,000]; P-27 −1 | Apache 2.0 | Build FP8 para vLLM en HF |
| `aywengo/kafka-sre-gemma4-31b-bf16` | 30,7 B (checkpoint origen) | No disponible | Referencia BF16 del proyecto | Apache 2.0 | Pesos BF16 en HF (revisión `fa831a06`) |
| `google/gemma-4-31B-it` | 31 B (aproximado por nombre) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo base en HF |

No se han identificado en la información proporcionada modelos comparables de otros autores especializados en SRE de Kafka con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Versión experimental: `v5.0.0-preview.2` es una pre-release y la model card indica explícitamente que no debe usarse de forma desatendida. La versión estable v5.0.0 está reservada para un hito posterior.
- Incumplimiento del umbral P-24: ambas cuantizaciones GGUF quedan por debajo del umbral mecánico definido por el proyecto (Q8_0 −0,060 y Q4_K_M −0,050 en el extremo inferior del intervalo del 90 %). El autor lo publica de forma transparente, pero implica que la pérdida por cuantización no puede descartarse por completo.
- Confusor de ruta de servicio: el control BF16 se ejecutó en vLLM y las cuantizaciones GGUF en llama.cpp, sin control cruzado, por lo que las comparaciones entre ambos no aíslan el efecto de la cuantización.
- Tool calling no disponible: la etapa de tool calling no superó sus barras de calidad y no se distribuye, lo que limita el uso en flujos agénticos que requieran llamadas a funciones.
- Sin visión: no se generó fichero `mmproj`, por lo que estos GGUF no soportan entrada de imágenes aunque el modelo base Gemma 4 pueda tener capacidad multimodal.
- Idioma: solo inglés. No hay soporte declarado para castellano ni otros idiomas.
- Dominio restringido: el ajuste SFT/DPO está orientado a Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto; el comportamiento fuera de ese formato de prompt o de ese dominio no está validado.
- Riesgo de alucinación: la propia model card recomienda verificar cada recomendación operativa contra la fuente y el estado del clúster antes de actuar; el runtime sugiere, nunca ejecuta comandos.
- Respuestas dañinas: se registraron 1 respuesta dañina confirmada en Q8_0 (primer lector) y 1 en Q4_K_M (segundo lector) sobre 50 ítems evaluados, frente a 0 en BF16 en todas las lecturas.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE incluidos en el repositorio BF16. El modelo base `google/gemma-4-31B-it` puede tener términos adicionales que no se detallan en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Checkpoint BF16 origen: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build NVFP4 para vLLM: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Build FP8 para vLLM: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Modelo base: `google/gemma-4-31B-it`, revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` (no se proporciona URL directa en la información disponible)
- Commit de subida de esta revisión: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf/tree/7930726ffbaf90039be14dd0cdd0a907ccfbd034
- Repositorio y documentación de llama.cpp: no se proporciona URL en la información disponible
- Paper, blog o demo del proyecto `kafka-sre-llm`: no disponibles en la información proporcionada

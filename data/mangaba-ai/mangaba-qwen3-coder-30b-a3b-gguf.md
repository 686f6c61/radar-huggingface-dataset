# mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF

## Resumen

Mangaba-Qwen3-Coder-30B-A3B-GGUF es una cuantización en formato GGUF del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por Mangaba AI (Brasil) para su uso en inferencia local mediante llama.cpp, LM Studio, Ollama y el Mangaba Gateway. El modelo resuelve la necesidad de ejecutar un LLM orientado a código de 30,5 mil millones de parámetros en CPU, Apple Silicon o GPU de consumo sin depender de APIs en la nube.

El modelo base es un transformer Qwen3-Coder con arquitectura MoE: 30.532.122.624 parámetros totales y un subconjunto activo por token (la cifra exacta de parámetros activos no está disponible en la información proporcionada). Los pesos cubren 17,7 GB en el repositorio, lo que corresponde a la cuantización GGUF. El modelo está etiquetado para portugués (pt, pt-br) e inglés.

Es relevante ahora porque la licencia Apache 2.0 del modelo base permite uso comercial y la cuantización con imatrix está optimizada para hardware modesto. El modelo se publicó el 29 de julio de 2026 y se actualizó el 26 de diciembre de 2026, con 833 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no disponibles; incluye cuantización con imatrix) |
| Idiomas soportados | portugués (pt, pt-br), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF derivada del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 30,5 mil millones de parámetros totales; los detalles exactos del número de expertos, la dimensión del modelo o la distribución de capas no están disponibles en la información proporcionada.

La model card indica que la cuantización GGUF se deriva del trabajo del equipo Unsloth, con atribución mantenida conforme a la licencia, y que la curaduría y el branding corresponden a Mangaba AI. No se dispone de datos sobre tokens de entrenamiento, composición del dataset, RLHF o DPO para el modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Orientación a código: el modelo base es Qwen3-Coder-30B-A3B-Instruct, especializado en generación y asistencia de código.
- Capacidades de razonamiento y multi-step reasoning propias del modelo base Qwen3-Coder.
- Soporte multilingüe para portugués (incluida variante pt-br) e inglés.
- Inferencia local compatible con llama.cpp, LM Studio, Ollama y Mangaba Gateway.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistencia de código en local: ejecutar el modelo con `llama-cli -hf mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF -p "..."` para autocompletado, explicación y refactorización de código en entornos sin acceso a APIs externas.
- Desarrollo con privacidad de datos: empresas brasileñas pueden desplegar el modelo on-premises en datacenters propios para no enviar código fuente a servicios externos, gracias a su formato GGUF y licencia Apache 2.0.
- Integración en LM Studio u Ollama para prototipado rápido de asistentes de código dentro del IDE del desarrollador.
- Atención y soporte técnico en portugués de Brasil: generar respuestas conversacionales en pt-br con el modelo cuantizado en hardware de consumo.
- Generación de documentación técnica: redactar comentarios, READMEs y documentación en portugués o inglés a partir de fragmentos de código.
- Educación y formación en programación: servir como tutor de código local en entornos formativos con hardware modesto (CPU o Apple Silicon), sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,7 GB en GGUF; la VRAM requerida depende de la variante de cuantización concreta (no disponible en la información proporcionada). Orientativamente, una cuantización de 4 bits de un modelo de 30B MoE con pesos en GGUF suele requerir del orden de 18-20 GB de memoria total; la cifra exacta no se confirma.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la model card indica uso recomendado en CPU y Apple Silicon (inferencia local).
- Opciones de despliegue: llama.cpp (`llama-cli -hf mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF -p "Olá!"`), LM Studio, Ollama y Mangaba Gateway; descarga directa con `hf download mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Qwen3-Coder-30B-A3B-GGUF | 30.532.122.624 | GGUF cuantizado | Apache 2.0 | Hugging Face (833 descargas) |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30.532.122.624 | safetensors (base) | Apache 2.0 | Hugging Face |
| Alternativas de 30B orientadas a código | no disponible | no disponible | no disponible | no disponible |

El modelo comparado más directo es su propio modelo base, Qwen/Qwen3-Coder-30B-A3B-Instruct, con los mismos parámetros y licencia; la diferencia es el formato GGUF cuantizado con imatrix para inferencia local. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los parámetros activos, la longitud de contexto y las variantes de cuantización concretas no están documentados en la información disponible; conviene verificar los archivos del repositorio antes de desplegar.
- La cuantización GGUF puede degradar la calidad frente al modelo base en tareas de código de alta precisión.
- Riesgo de alucinación y de generación de código incorrecto no cuantificado: no hay benchmarks publicados para esta cuantización.
- Cobertura de idiomas limitada a portugués e inglés según las etiquetas; otros idiomas no están garantizados.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 del modelo base permite uso comercial; la model card indica que la cuantización y el card son propiedad intelectual de Mangaba AI, mientras que los pesos base pertenecen a sus autores bajo Apache 2.0. Verificar los términos antes de uso comercial en producción.
- La model card no incluye información sobre seguridad, filtrado de contenido ni evaluación de riesgos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3-Coder-30B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Colección GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web: https://mangaba.ia.br

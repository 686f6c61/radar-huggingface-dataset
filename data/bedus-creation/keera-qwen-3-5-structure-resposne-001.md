# bedus-creation/keera-qwen-3.5-structure-resposne-001

## Resumen

keera-qwen-3.5-structure-resposne-001 es un adaptador LoRA desarrollado por bedus-creation sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es muy concreto: extraer JSON estructurado a partir de ofertas de empleo obtenidas mediante scraping web, condicionando la generación a un esquema JSON (JSON Schema) proporcionado en el propio prompt. Se trata, por tanto, de un ajuste fino supervisado (SFT) orientado a una tarea de extracción de información con salida estructurada, no de un modelo de propósito general.

El adaptador se entrenó con 7.646 muestras de entrenamiento y 959 de validación, cubriendo 109 esquemas distintos, lo que le permite generalizar a diferentes estructuras de salida sin reentrenar. El modelo base tiene 4.205.751.296 parámetros y el adaptador se distribuye tanto en formato PEFT (safetensors) como en GGUF cuantizado (Q4_K_M y Q8_0) para su uso con llama.cpp y Ollama.

La relevancia de esta ficha radica en que ejemplifica un patrón muy útil en producción: especializar un modelo pequeño (4B) mediante LoRA para una tarea de extracción estructurada, con decodificación restringida por esquema, obteniendo una validez de JSON y de esquema del 100% en las evaluaciones indicativas publicadas. Es un caso práctico de cómo un modelo de tamaño contenido puede resolver una tarea de ingeniería de datos concreta con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (r=16, alpha=32, dropout=0.05 sobre proyecciones de atención y MLP) |
| Parametros totales | 4.205.751.296 (modelo base); el adaptador LoRA añade un conjunto reducido de parámetros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia usada en entrenamiento; contexto nativo del base no disponible en la información proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,7 GB) y Q8_0 (4,5 GB); adaptador en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelo fusionado y cuantizado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.205 millones de parámetros. El ajuste se realizó mediante LoRA con rango 16, alpha 32 y dropout 0.05, aplicado a todas las proyecciones de atención y MLP. El entrenamiento se llevó a cabo en bf16 sin cuantización del modelo base, con longitud de secuencia de 8.192 tokens, batch efectivo de 16 (2 × grad-accum 8), learning rate 2e-4 con schedule coseno, 5% de warmup y weight decay 0.01, durante 3 épocas y 570 pasos.

Los datos consisten en 7.646 muestras de entrenamiento y 959 de validación (24 muestras de entrenamiento y 1 de validación descartadas por superar los 8.192 tokens), empaquetadas en 3.040 filas. La tarea es SFT condicionado por esquema: se proporciona un JSON Schema en el prompt y el modelo debe generar un objeto JSON que lo cumpla, extrayendo los campos de la oferta de empleo. Se cubren 109 esquemas distintos. El entrenamiento se ejecutó en una única RTX 5090 de 32 GB, con 50,8 s/paso, 8 h 31 min en total y un pico de VRAM de 18,4 GiB. La pérdida de evaluación alcanzó su mínimo en el paso 300 (0,1324) y terminó en 0,1335 en el paso 570; la pérdida de entrenamiento pasó de 0,396 en el paso 10 a aproximadamente 0,079 en el paso 570 (media 0,12).

## Capacidades

- Extracción de JSON estructurado a partir de texto no estructurado (ofertas de empleo scrapeadas), condicionada a un JSON Schema dado en el prompt.
- Generación de salida que cumple un esquema arbitrario entre los 109 esquemas vistos en entrenamiento, con capacidad de generalización a estructuras nuevas.
- Decodificación restringida por gramática cuando se usa el parámetro `format` de Ollama con el esquema objetivo.
- Generación de texto conversacional heredada del modelo base Qwen3.5-4B.
- No se ha entrenado con modo de razonamiento (thinking); debe desactivarse explícitamente (`--think=false` o `"think": false` en `/api/chat`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción de datos de ofertas de empleo a escala: el modelo recibe el texto de una oferta y un esquema con campos como título, empresa, salario, ubicación y requisitos, y devuelve un JSON válido listo para ingerir en una base de datos. Es su caso de uso principal y para el que fue entrenado.
- Enriquecimiento de pipelines de scraping: integrado tras el crawler, normaliza cada página a un esquema común, permitiendo consolidar fuentes heterogéneas en un único almacén estructurado.
- Construcción de datasets para analítica de mercado laboral: al garantizar JSON y esquema válidos, reduce la necesidad de validación manual y facilita el análisis agregado de salarios y skills.
- Procesamiento por lotes en local con Ollama: los GGUF Q4_K_M (2,7 GB) y Q8_0 (4,5 GB) permiten ejecutar la extracción en una máquina con GPU de consumo, sin depender de APIs externas, útil por privacidad y coste.
- Prototipado de esquemas de extracción: al estar condicionado por esquema, permite probar rápidamente distintas estructuras de salida sin reentrenar, ajustando el JSON Schema en el prompt.
- Extracción de entidades en dominios adyacentes con esquema propio: aunque entrenado en ofertas de empleo, el patrón schema-conditioned SFT es reutilizable para otros documentos estructurados (currículos, fichas de producto) siempre que se defina el esquema adecuado, con la cautela de que la calidad fuera del dominio de entrenamiento no está medida.

## Benchmarks y rendimiento

Evaluación indicativa publicada por el autor sobre 10 muestras de test (no representativa estadísticamente):

| Métrica | checkpoint-300 | final (root) | Q4_K_M vía Ollama (format) |
|---|---|---|---|
| JSON válido | 1,00 | 1,00 | 1,00 |
| Esquema válido | 1,00 | 1,00 | 1,00 |
| Coincidencia exacta de campo | 0,73 | 0,82 | 0,875 |
| Coincidencia exacta de objeto completo | 0,20 | 0,40 | 0,60 |

Latencia: aproximadamente 4 s/muestra con el esquema `job_full_v1` en una RTX 5090 usando Q4_K_M vía Ollama. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia con el adaptador PEFT en bf16: requiere cargar el modelo base de 4B en bf16 (aproximadamente 8,4 GB de pesos) más overhead; encaja en GPUs de 16 GB o más.
- GGUF Q4_K_M (2,7 GB): cabe en GPUs de consumo de 6-8 GB de VRAM o incluso en CPU.
- GGUF Q8_0 (4,5 GB): cabe en GPUs de consumo de 8-12 GB de VRAM.
- GPU recomendadas: RTX 5090 (usada en entrenamiento y evaluación), RTX 4090, A100, H100 para mayor throughput; GPUs de consumo medias para los GGUF.
- Despliegue: Ollama (`ollama run hf.co/bedus-creation/keera-qwen-3.5-structure-resposne-001:Q4_K_M --think=false`), llama.cpp (arquitectura `qwen35`), y PEFT + transformers para el adaptador.
- Throughput estimado: ~4 s/muestra con Q4_K_M en RTX 5090 para el esquema de referencia; no se dispone de más datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keera-qwen-3.5-structure-resposne-001 | 4,2B (base) + LoRA | 8.192 (entrenamiento) | Extracción JSON condicionada por esquema | no disponible | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas de extracción estructurada de 3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de extracción estructurada en la información proporcionada.

## Limitaciones y advertencias

- Evaluación muy limitada: las métricas publicadas se basan en 10 muestras de test y el propio autor las califica de indicativas; no deben tomarse como garantía de rendimiento en producción.
- La coincidencia exacta de objeto completo es baja (0,40 en el checkpoint final, 0,60 con Q4_K_M y decodificación restringida), lo que indica que muchos campos pueden ser correctos pero no todos simultáneamente.
- Entrenado específicamente para ofertas de empleo y 109 esquemas; el rendimiento fuera de ese dominio o con esquemas muy distintos no está medido.
- Entrenado sin modo de razonamiento: es necesario desactivar thinking explícitamente; si se deja activado, el comportamiento puede degradarse.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base Qwen3.5-4B antes de desplegarlo en producción.
- Idiomas soportados no disponibles; no se ha verificado el comportamiento multilingüe.
- Riesgo de alucinación inherente al modelo base: aunque la decodificación restringida garantiza validez sintáctica del JSON, no garantiza que los valores extraídos sean fieles al texto fuente.
- Solo 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.
- El adaptador debe combinarse con el modelo base Qwen3.5-4B; los GGUF ya están fusionados y cuantizados, lo que introduce una pérdida adicional de precisión respecto al adaptador en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bedus-creation/keera-qwen-3.5-structure-resposne-001
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

# flintglass/PrismJQ-27B

## Resumen

PrismJQ-27B es un ajuste fino por supervisión (SFT) del modelo Qwen3.8-27B de Alibaba, desarrollado por Flintglass Labs. El modelo está especializado en la generación de filtros `jq` correctos para transformaciones de JSON en contextos de DevOps y APIs, un nicho donde los modelos generalistas fallan con frecuencia por la sintaxis particular y la semántica de `jq`. El ajuste se realizó mediante LoRA de rango 32 sobre el modelo base completo en BF16, entrenado exclusivamente con el corpus sintético PrismJQ-Hard-Corpus, cuyas muestras fueron verificadas por ejecución real contra `jq-1.6`.

La relevancia del modelo reside en su enfoque: en lugar de competir en capacidades generales, apunta a una tarea concreta y medible con un protocolo de evaluación basado en ejecución (no en coincidencia textual). Sobre 500 tareas con tres ejecuciones JSON por tarea (payload visible más dos payloads ocultos de casos límite), el modelo alcanza un 66,40 % de Pass@1 en las tres ejecuciones, frente al 60,00 % del Qwen3.8-27B sin ajustar, con una tasa de `jq` válido del 93,60 %.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. El tamaño del repositorio es de 56,5 GB, coherente con un modelo denso de 27B en BF16. El contexto, la arquitectura exacta y la composición detallada del dataset de preentrenamiento no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF en repositorio separado (niveles no especificados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27 000 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 32 (Tinker LoRA SFT), lo que implica que los pesos publicados son el resultado de fusionar el adaptador con el modelo base, manteniendo la arquitectura original intacta. No se documentan cambios arquitectónicos, técnicas de atención lineal ni decodificación especulativa.

El entrenamiento utilizó exclusivamente el corpus PrismJQ-Hard-Corpus, compuesto íntegramente por datos sintéticos generados por un pipeline oráculo de doble modelo (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) que verifica cada transformación ejecutando `jq-1.6`. El corpus cubre 14 dominios de DevOps y APIs, con divisiones estrictamente disjuntas entre entrenamiento, validación y test (incluyendo cuatro dominios no vistos en test). El checkpoint seleccionado corresponde a la época 2, elegido por el mejor Pass@1 en validación (300 tareas, 66,33 %). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de filtros `jq` para transformación de JSON, con verificación por ejecución real.
- Razonamiento sobre estructuras JSON anidadas y casos límite (payloads ocultos no mostrados en el prompt).
- Generación de texto conversacional y formato de chat (pipeline `text-generation`, tag `conversational`).
- Especialización en dominios DevOps y APIs: manipulación de configuraciones, respuestas de API y pipelines de datos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación automática de filtros `jq` en pipelines de CI/CD: el modelo traduce una descripción en lenguaje natural de la transformación deseada a un filtro `jq` ejecutable, reduciendo el tiempo de escritura manual y los errores de sintaxis en scripts de integración.
- Procesamiento de respuestas de API en producción: dado un payload JSON de ejemplo, el modelo produce el filtro para extraer o remodelar campos concretos, con una tasa de validez del 93,60 % que permite integrarlo con validación posterior por ejecución.
- Asistente de CLI para ingenieros de plataforma: integrado en una herramienta de terminal que sugiere filtros `jq` a partir de una consulta en lenguaje natural, aprovechando su especialización en dominios DevOps.
- Normalización de configuraciones en infraestructura como código: transformación de ficheros JSON de configuración (manifiestos, políticas, inventarios) entre esquemas, con el filtro generado validado contra el payload real antes de aplicarse.
- Generación de tests de transformación de datos: el modelo produce filtros candidatos que sirven como base para suites de pruebas de pipelines ETL, alineado con su entrenamiento en ejecución verificada.
- Migración de esquemas de datos entre servicios: conversión de estructuras JSON de un esquema de API a otro mediante filtros `jq` generados y verificados contra muestras representativas.

## Benchmarks y rendimiento

Evaluación sobre PrismJQ-Hard (`hard_test`, n = 500 tareas, 1 500 ejecuciones JSON, 4 dominios no vistos), temperatura 0,0, `max_tokens=384`, con ejecución real de `jq -c` contra el payload visible y dos payloads ocultos.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| PrismJQ-27B (ajustado, época 2) | 66,40 % | 73,00 % | 93,60 % | 79,4 |
| Qwen3.8-27B (base sin ajustar) | 60,00 % | 66,00 % | 87,40 % | 82,6 |
| Qwen3.8-27B (vía OpenRouter) | 54,20 % | 60,80 % | 82,60 % | 82,9 |
| Gemma-4-31B-IT | 48,40 % | 54,80 % | 72,00 % | 120,9 |
| DeepSeek-V3.2 | 42,80 % | 50,60 % | 68,80 % | 80,1 |
| GPT-OSS-120B | 39,60 % | 45,20 % | 56,20 % | 298,9 |
| Qwen3.6-35B-A3B | 34,60 % | 42,40 % | 66,40 % | 108,8 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. La mejora del ajuste respecto al modelo base es de +6,40 puntos en Pass@1 y +6,20 puntos en tasa de `jq` válido, con una reducción del 3,9 % en tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 56,5 GB en BF16 sugiere que la inferencia en BF16 requiere del orden de 54-60 GB, pero el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: no especificadas por el autor. Para un modelo de esta escala en BF16 se necesitarían GPU con 80 GB (A100, H100) o reparto multi-GPU; con cuantización GGUF podría reducirse el requisito, pero no se publican niveles ni cifras.
- ¿Cabe en GPU de consumo? No confirmado. La existencia de GGUF sugiere viabilidad en configuraciones de consumo con cuantización agresiva, pero no hay datos publicados de VRAM por nivel.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF; vLLM o TGI para los pesos safetensors en BF16 (no confirmado explícitamente por el autor).
- Latencia y throughput: no disponibles. Los tokens medios de salida en la evaluación (79,4) son un indicador del tamaño típico de respuesta, no de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (PrismJQ-Hard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismJQ-27B | 27B (no verificado) | No disponible | 66,40 % | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen3.8-27B (base) | 27B | No disponible | 60,00 % | No disponible en la información | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 48,40 % | No disponible en la información | Hugging Face / API |
| DeepSeek-V3.2 | No disponible | No disponible | 42,80 % | No disponible en la información | API (OpenRouter) |
| GPT-OSS-120B | 120B | No disponible | 39,60 % | No disponible en la información | API / pesos abiertos |

La comparación se limita a la tarea de generación de `jq` evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se realizó solo sobre datos sintéticos de transformaciones `jq`; el rendimiento en tareas generales puede degradarse respecto al modelo base y no se ha medido.
- Sesgo de distribución sintética: todas las divisiones provienen del mismo pipeline generador (dos modelos concretos), lo que puede limitar la generalización a dominios o estilos de JSON no representados.
- Riesgo de alucinación: pese a la tasa del 93,60 % de `jq` válido, un 6,40 % de las salidas no son filtros ejecutables; en producción es imprescindible validar por ejecución antes de aplicar el filtro.
- Idiomas: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada; no se debe asumir la del modelo base sin confirmación.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- Recuento de parámetros sin verificar: el tamaño del repositorio (56,5 GB) es el único dato objetivo sobre el tamaño de los pesos; no inferir VRAM ni requisitos de hardware a partir de la etiqueta "27B".
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJQ-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJQ-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

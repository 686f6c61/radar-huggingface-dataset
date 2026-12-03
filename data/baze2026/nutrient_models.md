# Baze2026/nutrient_models

## Resumen

`Baze2026/nutrient_models` es un adaptador LoRA sobre el modelo base `BAAI/RoboBrain2.0-7B-FP8`, desarrollado conjuntamente por el Instituto de Computación de la Academia China de Ciencias (中国科学院计算技术研究所) y el Instituto de Inteligencia Artificial de Pekín (BAAI). Su propósito es actuar como asistente de inversión de nutrientes del suelo y recomendación de fertilización, apoyándose en un sistema de teledetección rápida mediante espectrometría gamma de drones. El modelo combina un LLM afinado con un modelo de regresión independiente que predice 13 indicadores de nutrientes a partir de espectros gamma.

El repositorio integra dos componentes diferenciados: el modelo conversacional (base FP8 más adaptador LoRA de rango 16) y un modelo de inversión (`gni-stack-v2.0.1`) con un encoder y 13 cabezas de regresión, una por indicador. La entrada del inversor son 1024 canales de espectro gamma, 32 bins de espectro agregado y 18 variables no espectrales, que se concatenan en un vector de 242 dimensiones. El modelo base es un transformer de 7B parámetros cuantizado a FP8 mediante `compressed-tensors`, con licencia Apache-2.0.

El modelo es relevante por su enfoque híbrido: un LLM con instrucciones estrictas (system prompt obligatorio) que evita inventar valores analíticos y limita las afirmaciones de la espectrometría gamma a los isótopos K, Th y U, derivando el resto de predicciones al modelo de regresión. El idioma soportado es exclusivamente chino (`zh`), y su ámbito de aplicación es la agricultura de precisión en China.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base RoboBrain2.0-7B) con adaptador LoRA (rango 16); modelo de inversión independiente con encoder y 13 cabezas de regresión |
| Parametros totales | Aproximadamente 7B (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el servicio vLLM) |
| Tipos de cuantizacion | FP8 (`compressed-tensors`) en el modelo base; el adaptador LoRA se sirve sin cuantizar adicional |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (base y adaptador); `encoder.pt` y cabezas en formato PyTorch para el modelo de inversión |

## Arquitectura y entrenamiento

El modelo conversacional se construye sobre `BAAI/RoboBrain2.0-7B-FP8`, un transformer decoder-only de 7B parámetros cuantizado a FP8. Sobre él se aplica un adaptador LoRA de rango 16, entrenado para la tarea de asistencia agronómica. El despliegue se realiza con vLLM, con el adaptador registrado como módulo LoRA (`--lora-modules agri=nutrient_models`) y `--max-lora-rank 16`. La configuración de servicio desactiva el sampler de FlashInfer (`VLLM_USE_FLASHINFER_SAMPLER=0`, `VLLM_DISABLE_FLASHINFER=1`), usa `--enforce-eager`, `--language-model-only` y una utilización de memoria GPU del 0,12.

El sistema de inversión (`gni-stack-v2.0.1`) es independiente del LLM: un encoder (`encoder.pt`, que incluye pesos y parámetros de la estructura de red) transforma la entrada de 242 dimensiones (1024 canales gamma + 32 bins + 18 variables no espectrales) y 13 cabezas de regresión predicen cada indicador de forma separada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el adaptador. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en chino para asistencia agronómica y recomendación de fertilización.
- Razonamiento sobre valores de nutrientes del suelo y cálculo de dosis de fertilizante con base en objetivos de producción.
- Predicción de 13 indicadores de nutrientes mediante el modelo de inversión independiente a partir de espectros gamma.
- Integración de detección (espectrometría gamma) y decisión (LLM) en un mismo repositorio.
- Cumplimiento de instrucciones estrictas mediante system prompt obligatorio: distingue entre valores medidos, predichos y ausentes.
- Trazabilidad de recomendaciones: exige indicar objetivo de producción, base de cálculo y región de aplicación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia a técnicos agrícolas en campo: el LLM recibe los valores predichos por el modelo de inversión y genera recomendaciones de fertilización con base de cálculo explícita, evitando inventar valores analíticos gracias al system prompt obligatorio.
- Recomendación de fertilización por parcela: a partir de las 13 predicciones de nutrientes y un objetivo de producción, el modelo calcula dosis y las presenta con la región de aplicación, para su revisión por el servicio agronómico local.
- Explicación de resultados de espectrometría gamma: el modelo aclara qué mide realmente la técnica (K, Th, U) y qué indicadores son predicciones derivadas, reduciendo interpretaciones erróneas por parte del usuario.
- Formación de personal: el modelo puede generar explicaciones didácticas sobre la relación entre espectros gamma y nutrientes del suelo, siempre que se le proporcionen los datos de entrada.
- Integración en pipelines de agricultura de precisión: el modelo de inversión puede ejecutarse por separado (encoder más cabezas) para generar predicciones por lote, y el LLM consumirlas para redactar informes.
- Generación de informes agronómicos estructurados: el LLM produce texto con objetivo de producción, base de cálculo y advertencia de revisión por la autoridad local, adecuado para documentación de campo.
- Control de calidad de datos: al exigir que se declaren los datos ausentes, el modelo sirve como capa de validación que detecta entradas incompletas antes de emitir recomendaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 7B en FP8, lo que sitúa los pesos en torno a 7-8 GB; con overhead de vLLM y el adaptador LoRA, se recomienda al menos 16 GB de VRAM. La configuración documentada usa `--gpu-memory-utilization 0.12`, lo que sugiere un despliegue en GPU de gran capacidad compartida con otros procesos.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y modelos con 16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: vLLM (documentado, con `--enable-lora` y `--max-lora-rank 16`); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Baze2026/nutrient_models | ~7B + LoRA | 4096 | Apache-2.0 | Hugging Face (347 descargas) | Agronomía, chino |
| BAAI/RoboBrain2.0-7B-FP8 | 7B | No disponible | No disponible (gated) | Hugging Face (gated) | Modelo base generalista |
| Alternativas agronómicas especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (asistentes agronómicos con inversión de nutrientes) en la documentación proporcionada.

## Limitaciones y advertencias

- Idioma: solo chino (`zh`); no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinación: el autor advierte explícitamente que sin el system prompt obligatorio el modelo "retrocede a un tono de atención al cliente genérico y empieza a inventar valores analíticos". El system prompt es un requisito de producción, no una opción.
- Alcance físico limitado: la espectrometría gamma solo mide directamente K, Th y U; el resto de indicadores (pH, P, N, materia orgánica) son predicciones del modelo de regresión y no mediciones directas.
- Validación externa: las recomendaciones de fertilización deben ser revisadas por el servicio agronómico local, según exige el propio system prompt.
- Modelo base restringido: el upstream `BAAI/RoboBrain2.0-7B-FP8` es un modelo con acceso condicionado (gated); es necesario aceptar sus términos en el repositorio de BAAI antes de usar este adaptador.
- Licencia: Apache-2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base.
- Sesgos: no documentados; al estar entrenado para el contexto agrícola chino, las recomendaciones pueden no ser válidas para otras regiones o suelos.
- Sin benchmarks públicos: no hay métricas de precisión del modelo de inversión ni del LLM disponibles en la información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Baze2026/nutrient_models
- Modelo base: https://huggingface.co/BAAI/RoboBrain2.0-7B-FP8

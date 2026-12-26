# MianYuMm/saya-v2-qwen3-14b-cpt-r1

## Resumen

SAYA v2 · Qwen3 14B CPT R1 es un checkpoint experimental derivado de Qwen/Qwen3-14B-Base, publicado por el usuario MianYuMm en Hugging Face. El modelo aplica un entrenamiento continuado (continued pretraining, CPT) sobre una colección reducida de texto japonés procedente del dataset globis-university/aozorabunko-clean, centrado en ensayos, cartas, literatura, poesía y drama.

El checkpoint mantiene la arquitectura densa de Qwen3-14B con 14.768.307.200 parámetros y se distribuye en BF16 (safetensors), sin fine-tuning conversacional ni entrenamiento de preferencias (RLHF o DPO). Su relevancia es metodológica: sirve como ejemplo reproducible de adaptación de dominio congelando los embeddings y las primeras capas, y muestra una reducción modesta de la pérdida de validación (de 2,89992 a 2,85538 en NLL sobre 40.368 tokens supervisados).

El entrenamiento se limitó a una pasada sobre 4.880.693 tokens de origen distribuidos en 129 grupos de obras, con 38 actualizaciones del optimizador sobre 598 secuencias y una ventana de 8.192 tokens. El autor advierte explícitamente de que no existe evidencia de mejora en capacidades generales ni en calidad de diálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (familia Qwen3, modelo base Qwen/Qwen3-14B-Base) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens durante el entrenamiento continuado |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; las cuantizaciones de la familia Qwen3 no se documentan en la model card) |
| Idiomas soportados | Japonés (ja); el modelo base Qwen3-14B-Base cubre multilingüe, pero la ficha solo declara ja |
| Licencia | No disponible en los metadatos del Hub; la model card indica que la licencia original de Qwen3 se incluye en el fichero LICENSE del repositorio |
| Formato de pesos | safetensors (BF16), biblioteca transformers, tensor paralelo TGI/endpoints compatible |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 14.768.307.200 parámetros heredado de Qwen3-14B-Base. El CPT se realizó en BF16 sobre un único pase de 4.880.693 tokens supervisados (4.879.655 predicciones supervisadas) procedentes de 129 grupos de obras del corpus globis-university/aozorabunko-clean, con particiones de validación y test separadas antes del empaquetado. La composición dominante son ensayos y cartas, con literatura, poesía y drama como bloques secundarios.

El procedimiento congeló los embeddings y las capas 0–7. Los bloques descriptivos se entrenaron con tasas de aprendizaje máximas diferenciadas: capas 8–13 a 2e-6, capas 14–33 a 1e-5, y capas 34–39 junto con la final norm y la output head a 5e-6. Se ejecutaron 38 actualizaciones del optimizador sobre 598 secuencias de 8.192 tokens, con compensación de error en BF16, momentos en 8 bits y recorte global de gradiente a 1.0. La NLL media de validación sobre 40.368 tokens supervisados pasó de 2,89992 a 2,85538. No se aplicaron etapas de SFT ni de preferencias.

## Capacidades

- Generación de texto causal ordinaria (completado de documentos, continuaciones de estilo autoral, texto literario en japonés).
- Adaptación de estilo al dominio del corpus Aozora Bunko (ensayos, cartas, narrativa, poesía y drama en japonés).
- Procesamiento de entradas de hasta 8.192 tokens, ventana usada en el entrenamiento.
- Compatibilidad con Transformers 4.57.6 mediante AutoModelForCausalLM y AutoTokenizer.
- Compatible con text-generation-inference y endpoints tipo Hub (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni código.

## Casos de uso

- Continuación y generación literaria en japonés: el modelo puede completar fragmentos de ensayo, carta o narrativa manteniendo el registro del corpus de entrenamiento, útil para investigación de estilo autoral.
- Experimentación académica con continued pretraining: sirve como referencia reproducible para comparar estrategias de congelado parcial (embeddings y capas iniciales) frente a ajuste completo.
- Generación de corpus sintético con estética Aozora: útil como generador de datos de relleno para experimentos de modelado estilístico o evaluación de detectores de texto.
- Pruebas de pipeline de despliegue en TGI y endpoints compatibles del Hub, dado el empaquetado safetensors en BF16 con todos los pesos.
- Investigación sobre transferencia de dominio en japonés con presupuesto de cómputo reducido (38 pasos de optimizador y ~4,9 M de tokens).
- Evaluación de deriva de capacidades: base para medir cuánto degrada o conserva un modelo de 14B sus capacidades previas tras un CPT de dominio concreto.
- Benchmark interno de cuantizaciones: al disponer de pesos completos BF16 y ventana de 8K, permite calibrar cuantizaciones (GGUF, AWQ, GPTQ) sobre un checkpoint pequeño de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación reportado es la NLL media de validación sobre 40.368 tokens supervisados del corpus, que pasó de 2,89992 antes del entrenamiento a 2,85538 después. El autor indica que la muestra de validación es reducida y específica de dominio, y que no se establece mejora en capacidades generales ni en calidad de diálogo.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 29,5 GB solo de pesos (2 bytes por parámetro), más overhead de KV cache; con 8.192 tokens de contexto el consumo real de KV cache depende de la configuración de atención del modelo base.
- Capaz en GPUs con 80 GB (A100 80GB, H100 80GB, H200) sin cuantizar y con el contexto de 8.192 completo.
- No cabe en GPU de consumo en BF16 (RTX 4090 de 24 GB no admite los pesos); sería necesario cuantizar a 8 o 4 bits, cuyas calidades no están documentadas por el autor.
- Opciones de despliegue documentadas: transformers 4.57.6 (AutoModelForCausalLM), text-generation-inference y endpoints compatibles del Hub. No se documentan vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 166,4 GB, lo que sugiere la presencia de múltiples revisiones o ficheros adicionales en el Hub, no solo el checkpoint BF16 de ~29,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento específico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAYA v2 · Qwen3 14B CPT R1 | 14.768.307.200 | 8.192 tokens (entrenamiento) | CPT de dominio en japonés (~4,9 M tokens) | No disponible en metadatos; remite a la licencia de Qwen3 | Modelo experimental de usuario, 0 descargas |
| Qwen/Qwen3-14B-Base | ~14,8 B (familia Qwen3-14B) | Según la ficha original de Qwen3 | Pretraining general multilingüe | No disponible en esta búsqueda; el checkpoint CPT remite a la licencia de Qwen3 | Modelo base público, referenciado como base por este checkpoint |
| Alternativas japonesas de 14B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

Para los modelos comparables sin datos en la búsqueda, no se dispone de parámetros, contexto ni licencia verificables en esta ficha.

## Limitaciones y advertencias

- No se ha realizado fine-tuning conversacional ni entrenamiento de preferencias: el modelo puede repetir texto del corpus y generar salidas inexactas o inapropiadas, tal como advierte el autor.
- La evaluación se limita a una NLL de validación sobre 40.368 tokens de dominio muy específico; no hay benchmarks generales que avalen capacidades.
- Las capas 0–7 y los embeddings están congelados, por lo que la adaptación de dominio es parcial; la mejora en NLL es moderada (0,0445 puntos absolutos).
- El modelo está orientado a japonés y al dominio literario Aozora Bunko; no hay validación en español ni en otros idiomas.
- Licencia no disponible de forma explícita en los metadatos del Hub; antes de uso comercial hay que verificar el fichero LICENSE del repositorio (licencia original de Qwen3).
- Uso experimental: 0 descargas y 0 likes en el Hub a la fecha de la ficha; sin evidencia de uso en producción.
- El tamaño del repositorio (166,4 GB) no se corresponde con un único checkpoint BF16 de ~29,5 GB; si se va a desplegar hay que revisar el contenido real del repositorio y las revisiones publicadas.
- Riesgo de alucinación no cuantificado; el propio autor indica que el modelo puede generar resultados inapropiados.
- Compatibilidad limitada a Transformers 4.57.6 y hardware con soporte BF16; no se documentan otras vías de carga.

## Enlaces

- Hugging Face: https://huggingface.co/MianYuMm/saya-v2-qwen3-14b-cpt-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base/tree/0b0bd3732e2c374d483664439ea334928b65f304
- Dataset: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Créditos de fuentes (CREDITS.md): no disponible como enlace directo en la información proporcionada
- Fichero LICENSE del repositorio: no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada

# mradermacher/gemma-4-12B-it-faithful-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-i1-GGUF` es una colección de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo base `abacusai/gemma-4-12B-it-faithful`. Se trata, por tanto, de una conversión de terceros orientada a inferencia local eficiente, no de un entrenamiento original. El modelo subyacente pertenece a la familia Gemma 4 de Google en su variante instruct de 12B, afinada posteriormente por Abacus.AI bajo la denominación "faithful".

El repositorio pesa 17,6 GB y contiene múltiples niveles de cuantización (desde Q2_K hasta Q6_K, pasando por variantes IQ1, IQ2, IQ3, IQ4 y Q5) generadas con el método imatrix o "weighted", lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales. Los metadatos del Hub indican 11.907.350.576 parámetros de pesos completos, coherentes con la nomenclatura "12B".

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 12B en local mediante llama.cpp, Ollama o servidores compatibles con GGUF, manteniendo las capacidades conversacionales e instruct del modelo original. No obstante, la información pública disponible sobre el modelo base y sobre estas cuantizaciones es muy limitada, por lo que muchos campos técnicos quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer decoder-only segun la nomenclatura del modelo base) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos Hugging Face, convert_type: hf) |
| Metodo de cuantizacion | imatrix / weighted (quantize_version: 2, output_tensor_quantised: 1) |
| Tamano del repositorio | 17,6 GB |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Los únicos datos técnicos explícitos son los comentarios de metadatos de la conversión: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y la lista de cuantizaciones generadas con método imatrix o ponderado. Esto indica que las cuantizaciones se produjeron a partir de pesos en formato Hugging Face mediante una herramienta de conversión a GGUF que aplica matrices de importancia (imatrix) para preservar mejor la calidad en niveles bajos de bits.

El modelo base referenciado, `abacusai/gemma-4-12B-it-faithful`, sugiere un ajuste instruct ("it") realizado por Abacus.AI sobre Gemma 4 12B, probablemente orientado a mejorar la fidelidad de las respuestas (de ahí "faithful"), pero no se dispone de información pública en esta ficha sobre el dataset de ajuste, el uso de RLHF/DPO, el número de tokens de entrenamiento ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Todos estos apartados deben considerarse "no disponible" hasta consultar la model card del modelo original.

## Capacidades

- Generación de texto conversacional en modo instruct, según la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct del modelo base (no verificable con datos públicos en esta ficha).
- Soporte multilingüe: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repositorio puede servirse a través de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~12B en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, útil para prototipos de asistentes conversacionales sin depender de la nube.
- Asistente conversacional offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, el modelo puede gestionar diálogos multi-turno sin enviar datos a servicios externos, siempre que se valide su calidad real en la tarea concreta.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de veinte niveles de cuantización, lo que permite a investigadores medir el impacto de la compresión (Q2 frente a Q6) en perplejidad y calidad de respuesta sobre el mismo modelo base.
- Integración en pipelines de generación de texto con servidores compatibles con GGUF (llama.cpp server, Ollama, text-generation-webui): útil para pruebas de concepto de aplicaciones de chat o resumen de documentos donde el contexto disponible lo permita.
- Fine-tuning ligero o destilación sobre respuestas del modelo: las cuantizaciones de mayor precisión (Q5_K_M, Q6_K) pueden servir como profesor para generar datos sintéticos en tareas de dominio específico.
- Despliegue en dispositivos con memoria limitada: las variantes IQ2_XXS, IQ2_XS o Q2_K permiten ejecutar el modelo en equipos con 4-6 GB de VRAM o RAM, a costa de una degradación de calidad que debe evaluarse empíricamente.
- Investigación sobre cuantización con imatrix: comparar las variantes IQ frente a las Q clásicas permite estudiar qué esquema de compresión ofrece mejor relación calidad/tamaño en modelos de ~12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de cada cuantización y el modelo de ~12B):
  - Q6_K: en torno a 10-11 GB.
  - Q5_K_M: en torno a 8,5-9,5 GB.
  - Q4_K_M: en torno a 7-8 GB.
  - IQ4_XS / Q4_K_S: en torno a 6,5-7,5 GB.
  - Q3_K_M / IQ3_M: en torno a 5,5-6,5 GB.
  - Q2_K / IQ2_M: en torno a 4-5 GB.
  - IQ1_M / IQ1_S: por debajo de 4 GB, con degradación notable esperable.
- GPU recomendadas: no hay datos oficiales; por tamaño, caben en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100. Las cuantizaciones bajas (Q2/IQ2) pueden ejecutarse en GPUs de 6-8 GB como RTX 3060 8 GB o RTX 4060.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más usando cuantizaciones Q4 o inferiores; en 12 GB o más con Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio, servidores GGUF compatibles con la API de Hugging Face (`endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que se requeriría el modelo en safetensors.
- Latencia y throughput estimados: no disponible (dependen del hardware, la cuantización y el backend; no hay mediciones publicadas en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-faithful-i1-GGUF | ~11,9B | no disponible | no disponible | GGUF (multi-cuantización) | Hugging Face |
| abacusai/gemma-4-12B-it-faithful | ~11,9B | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Gemma 2 9B IT (referencia de la familia) | 9B | 8K | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 14B Instruct (referencia de tamaño similar) | 14B | 128K | Apache 2.0 (variantes) | safetensors, GGUF | Hugging Face, Ollama |

Nota: la comparativa con Gemma 2 9B y Qwen2.5 14B se ofrece como referencia de categoría; los datos concretos de Gemma 4 12B y del ajuste "faithful" no están disponibles en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- La licencia no está declarada en los metadatos del repositorio; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base `abacusai/gemma-4-12B-it-faithful` y, en su caso, los términos de la familia Gemma de Google.
- No se han publicado benchmarks ni evaluaciones de calidad para estas cuantizaciones; el rendimiento real en tareas concretas es desconocido.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2) introducen degradación significativa de calidad; no se recomienda su uso en producción sin validación previa.
- Los idiomas soportados no están declarados; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Riesgo de alucinación inherente a los modelos de lenguaje de ~12B; no hay datos sobre mitigaciones específicas del ajuste "faithful".
- La longitud de contexto no está indicada; planificar aplicaciones que requieran ventanas largas sin asumir un valor concreto.
- Es una conversión de terceros (mradermacher), no una publicación oficial de Google ni de Abacus.AI; posibles diferencias de comportamiento respecto al modelo original en safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su calidad y estabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-i1-GGUF
- Modelo base referenciado: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher

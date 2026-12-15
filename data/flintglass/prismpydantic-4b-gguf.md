# flintglass/PrismPydantic-4B-GGUF

## Resumen

PrismPydantic-4B-GGUF es la versión cuantizada en formato GGUF de PrismPydantic-4B, un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por flintglass y especializado en la generación de código Python con modelos de datos Pydantic v2. El modelo está pensado para tareas de generación estructurada y validación de esquemas, un nicho técnico donde los LLM generalistas suelen fallar al producir código que respete las restricciones de Pydantic v2.

La relevancia de esta ficha radica en que el autor reporta un 79,40 % de Pass@1 en la ejecución de las 12 tareas del corpus PrismPydantic-Hard-Corpus, lo que supone una mejora de 66,40 puntos frente al modelo base, y un 99,80 % en el subconjunto "v2 Clean". El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y se ofrece en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) compatibles con llama.cpp y Ollama.

El modelo está orientado exclusivamente al inglés y a la generación de texto; no se dispone de información sobre arquitectura interna, longitud de contexto ni datos de entrenamiento más allá de la referencia al dataset PrismPydantic-Hard-Corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no especificado |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de transformer, número de capas, mecanismo de atención, etc.) en la información disponible. Se trata de una cuantización GGUF del modelo base `flintglass/PrismPydantic-4B`, por lo que hereda su arquitectura, que no viene detallada en la model card.

El entrenamiento del modelo base se asocia al dataset `flintglass/PrismPydantic-Hard-Corpus`, pero no se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La única innovación técnica destacable documentada es el ajuste específico para Pydantic v2, que se refleja en las métricas de ejecución reportadas (79,40 % All-12 Pass@1 y 99,80 % en v2 Clean).

## Capacidades

- Generación de texto en inglés orientada a código Python.
- Generación de modelos de datos y esquemas Pydantic v2 con validación de ejecución.
- Soporte de conversación (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con llama.cpp y Ollama mediante formato GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de esquemas Pydantic v2 en pipelines de datos: el modelo puede producir clases de modelo con validadores, tipos y restricciones que se ejecutan correctamente, lo que resulta adecuado para automatizar la definición de contratos de datos en servicios Python.
- Validación de APIs y contratos de entrada/salida: al estar ajustado para Pydantic v2, puede emplearse para generar modelos de request/response en frameworks como FastAPI, reduciendo el trabajo manual de definición de esquemas.
- Asistentes de código en entornos de desarrollo: integrado vía Ollama o llama.cpp, puede sugerir modelos Pydantic a partir de descripciones en lenguaje natural en editores o herramientas de CI.
- Generación automática de tests de validación: el modelo puede producir modelos de datos acompañados de casos de prueba que verifiquen restricciones de tipos y validadores.
- Migración de esquemas heredados a Pydantic v2: puede utilizarse para reescribir definiciones de datos antiguas (por ejemplo, dataclasses o esquemas JSON) a modelos Pydantic v2 válidos.
- Prototipado rápido de servicios con contratos tipados: en entornos de desarrollo local con GPU de consumo, el modelo Q4_K_M (2,55 GB) permite generar y validar esquemas sin depender de APIs externas.
- Educación y formación en Pydantic: como herramienta de apoyo para generar ejemplos de modelos y validadores en material docente.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| All-12 Pydantic v2 Exec Pass@1 (PrismPydantic-Hard-Corpus) | 79,40 % | +66,40 puntos frente al modelo base |
| Pydantic v2 Clean | 99,80 % | Subconjunto del corpus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para Q4_K_M, 2,88 GB para Q5_K_M y 4,17 GB para Q8_0, sin contar el overhead del runtime (KV cache y contexto).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones válidas según el presupuesto.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM para Q4_K_M y Q5_K_M; Q8_0 requiere alrededor de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismPydantic-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el modelo compite con otros LLM de ~4B parámetros cuantizados en GGUF (por ejemplo, familias de 3-4B de uso general), pero no se han aportado datos de rendimiento de esos modelos en el corpus PrismPydantic-Hard-Corpus ni en benchmarks estándar que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en Pydantic v2 |
|---|---|---|---|---|---|
| PrismPydantic-4B-GGUF | ~4,2 B | no disponible | Apache-2.0 | GGUF | 79,40 % All-12 Pass@1 |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo LLM, puede generar código Python sintácticamente plausible pero semánticamente incorrecto.
- Limitaciones de contexto o idioma: el modelo está entrenado solo en inglés y no se especifica la longitud de contexto, lo que impide garantizar el manejo de entradas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo está especializado en Pydantic v2 y puede degradarse en tareas generales de código o conversación; no se documentan capacidades de tool calling ni de agentes; el número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo reciente y con poca validación comunitaria.
- El tamaño del repositorio (10,3 GB) incluye las tres cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPydantic-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPydantic-4B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus

# flintglass/Gemma-4-E4B-PrismPydantic

## Resumen

`flintglass/Gemma-4-E4B-PrismPydantic` es un fine-tune mediante LoRA SFT del modelo `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass. Su objetivo es especializar un modelo compacto en la generacion de modelos de datos y validadores de Pydantic v2 correctos sintacticamente y ejecutables, un nicho tecnico donde los modelos generalistas fallan con frecuencia por mezclar sintaxis de Pydantic v1 y v2 o por producir validadores que no compilan.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismPydantic-Hard-Corpus`, un corpus 100% sintetico y verificado por ejecucion, distribuido en 14 dominios de entrenamiento. El modelo se publica en BF16 bajo licencia Apache-2.0 y con pesos en formato safetensors, con una variante GGUF disponible en un repositorio separado.

Su relevancia radica en que, con un tamano de modelo pequeno (la nomenclatura E4B indica un modelo compacto de la familia Gemma 4), alcanza un 83,20% de Pass@1 en la evaluacion `PrismPydantic-Hard` (500 tareas, 6.000 payloads JSON, 4 dominios no vistos), frente al 34,80% del modelo base sin ajustar, acercandose a modelos mucho mayores como Gemma-4-31B-IT (86,40%) o Qwen3.8-27B (87,40%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base `google/gemma-4-e4b-it`) |
| Parametros totales | No disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; cuantizaciones GGUF en `flintglass/Gemma-4-E4B-PrismPydantic-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante LoRA SFT (supervised fine-tuning) exclusivamente sobre el corpus `flintglass/PrismPydantic-Hard-Corpus`. Este corpus es 100% sintetico y ha sido generado con un pipeline de oraculo de ejecucion dual con licencia Apache-2.0 que emplea `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` para sintetizar y verificar por ejecucion modelos de datos y validadores de Pydantic v2 modernos. El corpus cubre 14 dominios de entrenamiento y las particiones de evaluacion usan dominios de software y API estrictamente disjuntos.

El checkpoint seleccionado es el de la epoca 2, elegido unicamente sobre `validation.jsonl` (300 tareas, mejor val All-12 v2 Pass@1 de 53,00%). La evaluacion se realizo en ejecucion aislada de Pydantic v2 con `temperature=0.0` y `max_tokens=1024`, rechazando explicitamente sintaxis deprecada de Pydantic v1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de modelos de datos Pydantic v2 (`BaseModel`, campos tipados, validadores, restricciones).
- Generacion de validadores y logica de validacion ejecutable en Python.
- Salida estructurada orientada a payloads JSON validos e invalidos (el modelo se evalua frente a 3 payloads validos visibles, 3 invalidos visibles, 3 casos limite validos ocultos y 3 invalidos adversariales ocultos por tarea).
- Integracion con FastAPI y pipelines de salida estructurada en Python (segun las etiquetas del repositorio).
- Generacion de texto y conversacion (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion automatica de esquemas Pydantic v2 en APIs FastAPI: el modelo produce clases `BaseModel` con tipos y validadores correctos que se pueden insertar directamente en el codigo de una aplicacion, reduciendo el tiempo de escritura manual de esquemas de request y response.
- Validacion de payloads JSON en pipelines de datos: el modelo puede generar tanto payloads validos como invalidos adversariales para construir baterias de pruebas de validacion, aprovechando su entrenamiento especifico en casos limite.
- Migracion de codigo Pydantic v1 a v2: dado que la evaluacion rechaza explicitamente sintaxis v1, el modelo es adecuado para reescribir modelos de datos antiguos a la sintaxis moderna de Pydantic v2.
- Generacion de tests de contrato para servicios web: el modelo puede producir casos de prueba que cubran entradas validas, invalidas y adversariales para validadores de API, utiles en pipelines de CI/CD.
- Asistente de codigo especializado en backend Python: integrado en un IDE o en un flujo de revision de codigo, sugiere modelos de datos y validadores para dominios concretos (los 14 dominios del corpus de entrenamiento).
- Extraccion de datos estructurados desde texto: el modelo puede convertir descripciones en lenguaje natural en esquemas Pydantic con restricciones, facilitando la construccion de capas de parsing en aplicaciones de ingestion de datos.
- Prototipado rapido de APIs: al ser un modelo compacto y con licencia Apache-2.0, puede desplegarse en entornos de desarrollo para generar y validar esquemas sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluacion sobre `PrismPydantic-Hard` (`hard_test`, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1024`:

| Modelo | All-12 v2 Pass@1 | Visible-6 | Hidden-6 | v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismPydantic` (Ep 2) | 83,20% | 90,80% | 86,40% | 100,00% | 476,6 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 34,80% | 39,40% | 37,00% | 52,20% | 565,6 |
| `Qwen3.8-27B` | 87,40% | 91,40% | 90,20% | 98,00% | 503,2 |
| `Gemma-4-31B-IT` | 86,40% | 90,00% | 87,40% | 98,20% | 506,1 |
| `DeepSeek-V3.2` | 71,40% | 78,80% | 75,40% | 92,00% | 492,0 |
| `GPT-OSS-120B` | 50,00% | 56,20% | 53,20% | 70,40% | 580,6 |
| `Qwen3.6-35B-A3B` | 43,40% | 51,80% | 48,00% | 61,00% | 533,3 |

El fine-tune mejora al modelo base en 48,40 puntos porcentuales en All-12 v2 Pass@1 y reduce el numero medio de tokens generados un 15,7%. Los baselines frontier se evaluaron zero-shot sin fine-tune sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no debe inferirse del tamano del repositorio (15,9 GB, que incluye pesos BF16 y posiblemente otros artefactos).
- GPU recomendadas: no disponibles. Al tratarse de un modelo de la familia E4B (compacto), es razonable esperar que quepa en GPU de consumo, pero no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: el repositorio ofrece pesos safetensors (compatible con Transformers y servidores tipo vLLM/TGI) y una variante GGUF en `flintglass/Gemma-4-E4B-PrismPydantic-GGUF` (compatible con llama.cpp y Ollama). No se documentan configuraciones concretas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | All-12 v2 Pass@1 | v2 Clean | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismPydantic` | 83,20% | 100,00% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| `google/gemma-4-e4b-it` (base) | 34,80% | 52,20% | No disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 86,40% | 98,20% | No disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 87,40% | 98,00% | No disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | 71,40% | 92,00% | No disponible en la informacion | Hugging Face |
| `GPT-OSS-120B` | 50,00% | 70,40% | No disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea especifica de Pydantic v2; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los modelos comparados son de mayor tamano, por lo que la relevancia del fine-tune es su rendimiento casi equivalente con una huella mucho menor.

## Limitaciones y advertencias

- El modelo esta especializado en Pydantic v2 y Python; su rendimiento en tareas generales de generacion de texto, razonamiento o codigo fuera de ese nicho no esta documentado.
- Solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta evaluado.
- El corpus de entrenamiento es 100% sintetico y generado por un pipeline dual; existe riesgo de sesgo hacia los patrones y dominios sintetizados, con posible menor generalizacion a dominios reales no representados.
- Los splits de evaluacion usan dominios disjuntos, pero el mismo pipeline sintetico genera todos los datos, lo que puede inflar el rendimiento respecto a datos reales de produccion.
- Riesgo de alucinacion en APIs o campos de Pydantic que no existan; la evaluacion se centra en validez sintactica y ejecucion, no en correccion semantica del dominio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`google/gemma-4-e4b-it`) tiene su propia licencia que debe verificarse por separado antes de uso en produccion.
- El recuento de parametros no esta verificado; no se deben hacer estimaciones de VRAM a partir del tamano del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPydantic
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPydantic-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset relacionado PrismExtract: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Dataset relacionado PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus

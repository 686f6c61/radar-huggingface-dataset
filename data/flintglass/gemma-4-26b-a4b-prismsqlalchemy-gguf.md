# flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF

## Resumen

Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy, un ajuste fino (fine-tuning) de la familia Gemma 4 de Google orientado especificamente a la generacion de codigo Python con SQLAlchemy como backend de bases de datos. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de una arquitectura Gemma 4 con 25.233.142.046 parametros totales (aproximadamente 26B) y un diseno MoE con 4B de parametros activos, segun se deduce de la nomenclatura "26B-A4B". El ajuste se ha realizado sobre el corpus flintglass/PrismSQLAlchemy-Hard-Corpus y el autor reporta un 80,40 % de Pass@1 en la evaluacion Both-DB SA2, con una mejora de +14,20 puntos respecto al modelo base y un 95,80 % en SA2 Clean.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local (via llama.cpp u Ollama) de un modelo especializado en tareas de backend Python/SQLAlchemy, con una unica cuantizacion Q4_K_M de 15,64 GB que cabe en GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun nomenclatura 26B-A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy, que a su vez deriva de la familia Gemma 4 de Google. La nomenclatura "26B-A4B" indica una arquitectura Mixture-of-Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni mecanismos de decodificacion especulativa.

El entrenamiento de ajuste se ha realizado sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus, un corpus orientado a tareas dificiles de generacion de codigo con SQLAlchemy. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La cuantizacion GGUF Q4_K_M ha sido generada por el autor para permitir su ejecucion en llama.cpp y Ollama.

## Capacidades

- Generacion de codigo Python especializado en SQLAlchemy (definicion de modelos ORM, consultas, migraciones, relaciones).
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento tecnico orientado a backend y bases de datos, segun el corpus de ajuste.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling, agentes o modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Soporte multilingue limitado al ingles (unico idioma declarado).

## Casos de uso

- Generacion de modelos ORM en SQLAlchemy: el modelo puede producir clases declarativas, relaciones y configuraciones de sesion a partir de descripciones en lenguaje natural, aprovechando su ajuste especifico sobre el corpus PrismSQLAlchemy.
- Asistencia en migraciones de esquema: puede proponer scripts de migracion (Alembic) y transformaciones de modelos existentes para tareas de evolucion de bases de datos.
- Revision de consultas SQLAlchemy: el modelo puede analizar y reescribir consultas complejas (joins, subconsultas, eager loading) para corregir errores o mejorar su expresividad.
- Integracion en pipelines de CI/CD: al ejecutarse en formato GGUF con llama.cpp u Ollama, puede desplegarse localmente en runners para generar o validar codigo de backend sin depender de APIs externas.
- Prototipado rapido de backends Python: desarrolladores que necesitan esqueletos de aplicaciones con capa de persistencia SQLAlchemy pueden obtener codigo funcional en local con una unica GPU de consumo.
- Formacion y documentacion tecnica: puede generar ejemplos y explicaciones de patrones SQLAlchemy (Unit of Work, sesiones, transacciones) en ingles para documentacion interna.
- Evaluacion comparativa de modelos especializados: sirve como referencia para medir el impacto del ajuste fino frente al modelo base en tareas de generacion de codigo ORM.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor, evaluados sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus:

| Metrica | Resultado |
|---|---|
| Both-DB SA2 Pass@1 | 80,40 % |
| Mejora vs. modelo base | +14,20 puntos |
| SA2 Clean | 95,80 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con la cuantizacion Q4_K_M (archivo de 15,64 GB mas overhead de contexto y KV cache).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100. Cabe en GPUs de consumo de gama alta con 24 GB o mas.
- No cabe en GPUs de consumo con 8-16 GB en la cuantizacion disponible (unica Q4_K_M); no se ofrecen cuantizaciones menores (Q3, Q2) en el repositorio.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo se posiciona frente a:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF | ~26B (MoE, ~4B activos) | no disponible | Apache-2.0 | GGUF |
| Gemma-4-26B-A4B base | ~26B (MoE) | no disponible | Apache-2.0 (segun familia) | safetensors |
| Modelos de codigo densos ~7B | ~7B | no disponible | variable | GGUF |

La comparativa cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para SQLAlchemy y Python; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Unico idioma declarado: ingles. El soporte en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion en APIs de SQLAlchemy, nombres de metodos o versiones de libreria; conviene validar el codigo generado con tests.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales de la familia; verificar la licencia del modelo base antes de produccion.
- Solo existe una cuantizacion (Q4_K_M), lo que limita el despliegue en hardware con menos de ~16 GB de VRAM.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La longitud de contexto no esta especificada; no asumir ventanas largas sin verificar en el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus

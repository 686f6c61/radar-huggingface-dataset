# flintglass/PrismJSONSchema-9B-GGUF

## Resumen

PrismJSONSchema-9B-GGUF es la version cuantizada en formato GGUF del modelo PrismJSONSchema-9B, desarrollado por flintglass y especializado en generacion de salidas estructuradas conformes a JSON Schema (Draft 2020-12). El modelo esta afinado especificamente para producir JSON valido que respete esquemas complejos, un problema recurrente en pipelines de extraccion de datos, function calling y agentes automatizados donde la salida debe ser parseable sin post-procesado fragil.

Con 8.953.803.264 parametros (aproximadamente 9B) y distribuido bajo licencia Apache-2.0, el modelo se ofrece en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) compatibles con llama.cpp y Ollama, lo que facilita su despliegue en entornos locales y en GPU de consumo. Su relevancia radica en que combina una licencia permisiva con un rendimiento declarado del 78,80% de Pass@1 en ejecucion de esquemas Draft-2020-12 sobre el corpus PrismJSONSchema-Hard-Corpus, con un 96,20% de esquemas validos.

El modelo esta orientado exclusivamente al idioma ingles y su caso de uso principal es la generacion de JSON estructurado en aplicaciones de produccion, no la conversacion general ni el razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base PrismJSONSchema-9B en la informacion proporcionada. Por el tamano de parametros (aproximadamente 9B) y el pipeline declarado (text-generation), se trata de un modelo de lenguaje de tipo transformer, pero no se especifican capas, atencion, ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa.

El entrenamiento se ha realizado sobre el dataset flintglass/PrismJSONSchema-Hard-Corpus, disenado para evaluar y entrenar la generacion de JSON conforme a JSON Schema Draft 2020-12. La model card reporta una mejora de +72,40 puntos porcentuales en All-12 Draft-2020-12 Exec Pass@1 respecto al modelo base, lo que indica un ajuste fino intensivo en la tarea de structured outputs. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de JSON estructurado conforme a JSON Schema Draft 2020-12, con un 96,20% de esquemas validos reportados.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de salidas estructuradas (structured outputs) y validacion de esquemas.
- Integracion con llama.cpp y Ollama mediante formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de datos estructurados desde texto libre: el modelo genera JSON que cumple un esquema definido, adecuado para convertir documentos no estructurados en registros validados sin post-procesado manual.
- Function calling en pipelines de agentes: al producir argumentos JSON conformes a un esquema, se integra en frameworks que requieren llamadas a herramientas con parametros validados.
- Generacion de respuestas de API: util para servicios que deben devolver payloads JSON estrictos al cliente, reduciendo errores de parseo en produccion.
- Validacion y rellenado de formularios: el modelo puede completar estructuras JSON complejas a partir de entradas parciales, manteniendo la conformidad con el esquema Draft 2020-12.
- Pipelines de CI/CD para pruebas de contrato: se puede emplear para generar fixtures JSON validos contra esquemas versionados, automatizando la creacion de datos de prueba.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo con llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado rapido de asistentes que devuelven configuraciones: el modelo puede generar archivos de configuracion JSON (por ejemplo, manifiestos o parametros de despliegue) conformes a un esquema dado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| All-12 Draft-2020-12 Exec Pass@1 | 78,80% | Sobre flintglass/PrismJSONSchema-Hard-Corpus |
| Valid Schema | 96,20% | Sobre el mismo corpus |
| Mejora vs base | +72,40 pts | En All-12 Draft-2020-12 Exec Pass@1 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0, mas el overhead de contexto y runtime.
- GPU recomendadas: no se especifican en la informacion; por tamano, caben en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070) en cuantizaciones Q4_K_M y Q5_K_M, y en GPU de 16 GB o superiores para Q8_0.
- Cabe en consumer GPU: si, en cuantizaciones Q4_K_M y Q5_K_M en GPU de 8 GB o mas; Q8_0 requiere aproximadamente 10-12 GB de VRAM.
- Opciones de despliegue: llama.cpp y Ollama (documentados); compatible con endpoints. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo base PrismJSONSchema-9B y su version GGUF comparten el mismo tamano (aproximadamente 9B) y licencia Apache-2.0, pero no se ofrecen cifras de otros modelos de la misma categoria (por ejemplo, modelos especializados en structured outputs o JSON) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: aunque el modelo esta afinado para JSON valido, no se garantiza la correccion semantica del contenido generado; el 96,20% de esquemas validos implica que un porcentaje de salidas puede no conformar el esquema.
- Limitacion de idioma: el modelo solo soporta ingles; su uso en castellano u otros idiomas no esta respaldado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y avisos de licencia; no se indican restricciones adicionales.
- Caveats para produccion: la longitud de contexto no esta especificada, lo que dificulta planificar el tamano de entradas; el rendimiento en esquemas fuera del corpus de entrenamiento no esta documentado; las cuantizaciones pueden degradar ligeramente la precision respecto al modelo base en fp16/bf16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion externa.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/flintglass/PrismJSONSchema-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJSONSchema-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus

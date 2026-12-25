# antdigital-ai/LingDT-Decision-Extract-4B-GGUF

## Resumen

LingDT-Decision-Extract-4B-GGUF es un modelo de la familia LingDT publicado por antdigital-ai (Ant Digital Technologies) y distribuido en formato GGUF, orientado a la extraccion de decisiones a partir de texto. El identificador del repositorio indica un tamano de 4B parametros y una tarea de extraccion estructurada, aunque la model card disponible no aporta detalles sobre arquitectura, datos de entrenamiento ni evaluaciones.

La relevancia de este modelo radica en su formato GGUF, que facilita la ejecucion en CPU y GPU de consumo mediante motores como llama.cpp u Ollama, y en su licencia Apache 2.0, permisiva para uso comercial. No obstante, la informacion publicada en Hugging Face es minima: no se declaran idiomas soportados, pipeline, benchmarks ni especificaciones tecnicas mas alla de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (segun el nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de transformer, atencion, capas, etc.) en la model card disponible. El nombre del repositorio sugiere un modelo de 4B parametros especializado en extraccion de decisiones, pero no hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones. Toda esta seccion queda como no disponible.

## Capacidades

- Extraccion de decisiones a partir de texto (segun el nombre del modelo).
- Generacion de texto: no confirmada explicitamente en la informacion disponible.
- Razonamiento, codigo, matematicas o vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de decisiones en actas y reuniones: el modelo podria procesar transcripciones y devolver las decisiones tomadas en formato estructurado, aunque la ausencia de documentacion sobre el esquema de salida impide confirmar su idoneidad.
- Analisis de documentacion juridica o contractual: extraer clausulas decisorias o puntos de acuerdo de contratos y resoluciones, aprovechando su tamano reducido para despliegues locales.
- Procesamiento de tickets y correos de soporte: identificar la decision o resolucion adoptada en cada hilo para alimentar sistemas de trazabilidad.
- Pipelines de compliance y auditoria: resumir decisiones registradas en logs o informes para revisiones internas, con ejecucion en infraestructura propia gracias al formato GGUF.
- Extraccion de acuerdos en reuniones de gobierno corporativo: generar registros estructurados de decisiones para actas y seguimiento.
- Integracion en flujos RAG: usar el modelo como componente de extraccion sobre documentos recuperados, ejecutandolo en CPU o GPU de consumo mediante llama.cpp u Ollama.

En todos los casos, la falta de documentacion sobre el formato de salida, el contexto maximo y los idiomas soportados obliga a validar el comportamiento antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en GGUF, las estimaciones orientativas serian aproximadamente 2,5-3 GB en cuantizacion Q4, 4-5 GB en Q8 y 8 GB en FP16.
- GPU recomendadas: no disponibles en la informacion del autor; por tamano, seria ejecutable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, previsiblemente, en funcion de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no permite identificar modelos comparables de la misma categoria ni datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion publicada; debe asumirse riesgo en tareas de extraccion estructurada.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos.
- Caveats para produccion: la model card es practicamente vacia (solo la licencia), con 0 descargas y 0 likes; no hay evidencia publica de calidad, esquema de salida ni evaluaciones. Se recomienda validar exhaustivamente antes de cualquier despliegue.
- El campo "pipeline" no esta definido, lo que dificulta la integracion automatica en el ecosistema de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-GGUF

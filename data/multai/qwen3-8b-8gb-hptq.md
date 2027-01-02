# MultAI/Qwen3-8B-8GB-HPTQ

## Resumen
MultAI/Qwen3-8B-8GB-HPTQ es una cuantizacion del modelo Qwen/Qwen3-8B publicada por MultAI. Se ha generado con su herramienta MultAI NEXUS Edge, que aplica un esquema de cuantizacion propio denominado HPTQ-RT32, Dual-Flow EC-GPTQ sobre el formato Extended GGUF v3. El objetivo del autor es permitir ejecutar el modelo completo con una ventana de contexto de 32.768 tokens en una GPU de consumo de 8 GB, concretamente validada en una RTX 4060 Laptop GPU con 4273,6 MiB (4,17 GiB) de VRAM empleando una cache KV empaquetada en bits de tipo AsymK4V2 (0,75 bits por dimension). El modelo base tiene 8.203.181.440 parametros segun los metadatos del Hub, aunque 8.203.181.440 equivale a 8,2 mil millones, y el repositorio ocupa 4,9 GB. Es relevante porque combina una reduccion de memoria sustancial del KV cache con una cuantizacion que, segun el autor, mantiene integridad literal en tareas de formato estructurado. La licencia es Apache 2.0 y la libreria declarada es multai-nexus-edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Qwen/Qwen3-8B); esquema de cuantización HPTQ-RT32, Dual-Flow EC-GPTQ |
| Parametros totales | 8.203.181.440 (metadatos del Hub) |
| Parametros activos | No es MoE |
| Longitud de contexto | 32.768 tokens (declarada y validada por el autor) |
| Tipos de cuantizacion | HPTQ-RT32 con Dual-Flow EC-GPTQ; cache KV AsymK4V2 empaquetada en bits (0,75 B/dim) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Extended GGUF v3) |

## Arquitectura y entrenamiento
El modelo no es un entrenamiento nuevo: es una cuantizacion del checkpoint Qwen/Qwen3-8B. La arquitectura subyacente es la del modelo base Qwen3-8B, un transformer denso (no MoE) de aproximadamente 8,2 mil millones de parametros. Sobre ese checkpoint, MultAI aplica su pipeline NEXUS Edge con HPTQ-RT32 y una variante denominada Dual-Flow EC-GPTQ, exportada a Extended GGUF v3. El componente diferencial declarado es la cache KV AsymK4V2, que empaqueta los estados clave-valor a 0,75 bits por dimension, permitiendo mantener los 32.768 tokens de contexto activos en 4,17 GiB de VRAM.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni procesos de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El unico dato de evaluacion propio es una auditoria de integridad literal sobre 100 prompts sin truncar, con resultados de 100/100 en fechas ISO-8601 exactas, URLs HTTPS exactas y JSON valido, y 0/100 de corrupcion de separadores.

## Capacidades
- Generacion de texto y razonamiento heredados del modelo base Qwen3-8B.
- Produccion de formatos estructurados: JSON valido, fechas ISO-8601 y URLs HTTPS, segun la auditoria del autor (100/100 en cada categoria).
- Contexto largo de 32.768 tokens mantenido en memoria reducida, util para documentos extensos o conversaciones multi-turno largas.
- Soporte de modo chat segun el comando de ejemplo (`--chat`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso
- Extraccion de datos estructurados de documentos extensos: usando los 32.768 tokens de contexto y la integridad declarada en JSON, se puede procesar un contrato o informe completo y emitir un JSON con campos validados sin perder el contexto.
- Procesamiento local en portatil con GPU de 8 GB: el autor valida una RTX 4060 Laptop GPU con 4,17 GiB de VRAM, por lo que es un candidato para aplicaciones de escritorio que necesiten ejecutar un modelo de 8B con contexto largo sin servidor.
- Asistencia conversacional de contexto largo en local: el modo chat junto con el KV cache comprimido permite sesiones multi-turno con historial prolongado en hardware de consumo.
- Normalizacion de fechas y URLs en pipelines de datos: la auditoria de 100/100 fechas ISO-8601 y 100/100 URLs HTTPS lo hace adecuado para tareas de saneamiento o verificacion de campos en procesos batch.
- Generacion de documentacion o informes largos a partir de entradas extensas: el contexto de 32.768 tokens permite alimentar el modelo con material completo y generar salidas estructuradas.
- Prototipado de aplicaciones de IA en local con requisitos de privacidad: al ser Apache 2.0 y ejecutarse via `nexus-cli` en GGUF, puede integrarse en entornos donde los datos no deben salir del equipo.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de HPTQ y AsymK4V2 frente a cuantizaciones GGUF estandar en las mismas condiciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la auditoria interna del autor: 100/100 fechas ISO-8601 exactas, 100/100 URLs HTTPS exactas, 100/100 JSON valido y 0/100 corrupcion de separadores sobre 100 prompts sin truncar. No hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware
- VRAM declarada por el autor: 4273,6 MiB (4,17 GiB) para el modelo completo con 32.768 tokens de contexto, usando cache KV AsymK4V2.
- GPU validada: RTX 4060 Laptop GPU (8 GB).
- Cabe en GPU de consumo: si, segun el autor, en una GPU de 8 GB; no se documentan pruebas en GPUs de 6 GB o inferiores.
- No se documentan recomputaciones para A100, H100 ni RTX 4090.
- Opciones de despliegue: `nexus-cli` con el archivo Qwen3-8B-HPTQ.gguf y tokenizer.json. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato Extended GGUF v3 podria no ser compatible con el GGUF estandar, dato no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultAI/Qwen3-8B-8GB-HPTQ | 8.203.181.440 | 32.768 tokens | Solo auditoria de integridad (100/100 en fechas, URLs y JSON) | apache-2.0 | Hugging Face, formato Extended GGUF v3 via nexus-cli |
| Qwen/Qwen3-8B | 8B (modelo base) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-8B | 8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Segun el modelo base | No disponible en la informacion proporcionada |

Solo se dispone de datos concretos para el modelo cuantizado; las comparativas numericas con alternativas no estan disponibles, por lo que no se pueden extraer conclusiones cuantitativas sobre calidad frente a Qwen3-8B en precision original ni frente a otros formatos GGUF.

## Limitaciones y advertencias
- Al ser una cuantizacion agresiva (repo de 4,9 GB para un modelo de 8,2 mil millones de parametros), es esperable cierta perdida de calidad respecto al checkpoint original; no se han publicado metricas que lo cuantifiquen.
- La auditoria de integridad la publica el propio autor y no ha sido replicada de forma independiente.
- El formato es Extended GGUF v3 y se ejecuta con `nexus-cli`, una herramienta propia de MultAI; la compatibilidad con runtimes GGUF estandar (llama.cpp, Ollama, vLLM) no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3-8B en su ficha original.
- No hay informacion sobre sesgos del modelo cuantizado ni sobre idiomas soportados.
- Riesgo de alucinacion propio de los modelos de 8B generativos: la auditoria de formato no mide veracidad de contenido.
- El KV cache AsymK4V2 a 0,75 bits por dimension implica una precision muy baja en los estados; el impacto en tareas de razonamiento largo no esta cuantificado.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/MultAI/Qwen3-8B-8GB-HPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

# EvaryxTechnologies/Evaryx-Core-GGUF

## Resumen
Evaryx-Core-GGUF es la version cuantizada en formato GGUF del modelo Evaryx-Core, desarrollado y ajustado por Evaryx Technologies. Segun los metadatos del repositorio, se trata de un modelo de aproximadamente 7.600 millones de parametros basado en la arquitectura Qwen2, orientado a conversacion natural, razonamiento y resolucion general de problemas. La unica cuantizacion publicada es Q8_0, con un peso de 8,10 GB, lo que facilita su ejecucion local mediante herramientas como Ollama o LM Studio.

El modelo resuelve la necesidad de desplegar un asistente conversacional con capacidad de razonamiento en entornos locales o sin dependencia de API externas, aprovechando el ecosistema GGUF y la compatibilidad con endpoints. Su relevancia actual radica en que combina un tamano manejable (7,6 positivo miles de millones de parametros) con capacidades de conversacion y razonamiento, todo ello en un unico archivo cuantizado de alta precision.

La model card es muy escueta: no detalla datos de entrenamiento, longitud de contexto, licencia ni resultados de benchmarks. Toda la informacion disponible proviene de los metadatos del Hub y del README del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no publicados en este repo) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen2, una familia de transformers densos para generacion de texto. Los metadatos del Hub indican 7.615.616.512 parametros en pesos completos, lo que corresponde a un modelo denso de clase 7-8 B. El modelo base es EvaryxTechnologies/Evaryx-Core, y este repositorio contiene exclusivamente la conversion a GGUF con cuantizacion Q8_0 (8,10 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El autor indica que el modelo fue "desarrollado y ajustado" para conversacion natural, razonamiento profundo y resolucion general de problemas, pero no aporta detalles metodologicos.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas generales (segun los tags `conversational` y `reasoning`).
- Uso local mediante GGUF, compatible con Ollama, LM Studio y otras herramientas del ecosistema llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Asistente conversacional local: el modelo puede ejecutarse con Ollama mediante un unico comando (`ollama run hf.co/EvaryxTechnologies/Evaryx-Core-GGUF:Q8_0`) para mantener conversaciones en ingles sin conexion a API externas.
- Prototipado rapido de chatbots: gracias a la cuantizacion Q8_0 y al formato GGUF, permite integrar un asistente conversacional en entornos de desarrollo con LM Studio o llama.cpp sin infraestructura de GPU dedicada.
- Razonamiento general en aplicaciones internas: el tag `reasoning` sugiere su uso para tareas de analisis y resolucion de problemas en flujos internos, aunque sin garantias documentadas de rendimiento.
- Evaluacion y experimentacion con modelos ajustados: al estar basado en Evaryx-Core, sirve para comparar el comportamiento del ajuste del autor frente a variantes base de Qwen2 en tareas conversacionales.
- Despliegue en estaciones de trabajo con GPU consumer: el archivo de 8,10 GB en Q8_0 cabe en GPU con 12 GB o mas de VRAM, lo que facilita pruebas locales en equipos de desarrollo.
- Integracion en pipelines ligeros de generacion de texto: mediante endpoints compatibles o servidores locales basados en llama.cpp, puede incorporarse a servicios de generacion de texto en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos 8-10 GB para cargar el archivo Q8_0 de 8,10 GB; con overhead de contexto se recomienda disponer de 10-12 GB.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para ejecucion comoda en Q8_0; GPU de datacenter (A100, H100) si se requiere mayor throughput.
- Cabida en consumer GPU: si, en modelos con 12 GB o mas de VRAM. En tarjetas de 8 GB no cabe en Q8_0 al ser el archivo de 8,10 GB.
- Opciones de despliegue: Ollama, LM Studio y, por el formato GGUF, llama.cpp; vLLM y TGI no estan documentados para este repositorio en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Evaryx-Core-GGUF | ~7,6 B | no disponible | no disponible | GGUF en Hugging Face | Ajuste de Evaryx Technologies sobre Qwen2 |
| Modelos Qwen2 7B oficiales | ~7,6 B | no disponible en esta ficha | no disponible en esta ficha | Multiples formatos | Arquitectura base de referencia, pero con datos propios de Qwen |
| Evaryx-Core (modelo base) | ~7,6 B | no disponible | no disponible | Pesos completos en HF | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento ni de contexto que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- La model card no especifica la licencia, por lo que no puede asumirse el uso comercial sin consultar al autor.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se publica, lo que impide planificar usos con ventanas largas.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento en razonamiento, codigo o matematicas.
- Al ser un ajuste sobre Qwen2, hereda los sesgos y riesgos de alucinacion de la familia base, aunque no se documentan sesgos concretos en la informacion disponible.
- El repositorio solo contiene la cuantizacion Q8_0, sin variantes mas ligeras (Q4, Q5) que faciliten su ejecucion en GPUs de 8 GB o menos.
- La documentacion es muy limitada (solo README breve), lo que reduce la trazabilidad sobre el proceso de entrenamiento y ajuste.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Core-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Core
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai

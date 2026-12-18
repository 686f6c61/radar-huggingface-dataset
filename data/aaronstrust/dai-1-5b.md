# AaronsTrust/DAI-1.5B

## Resumen

DAI-1.5B es un modelo de generacion de texto en formato GGUF, derivado de Qwen/Qwen2.5-1.5B-Instruct y publicado por AaronsTrust bajo la licencia propietaria damnit-commercial-1.0. Esta disenado para inferencia local en CPU y entornos sin salida a red (zero-egress), con un enfoque declarado en dominios medico y legal, citas verificables y flujos RAG. El repositorio ocupa 2,6 GB y se distribuye exclusivamente a traves de llama.cpp, con acceso restringido que exige aceptar condiciones en Hugging Face.

Con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), el modelo se posiciona en el segmento de modelos pequenos para despliegue en equipos de consumo o servidores con hasta 48 GB de RAM, segun los tags del repositorio. Su relevancia radica en la combinacion de cuantizacion GGUF, inferencia offline y una licencia propia orientada a uso comercial, lo que lo hace candidato para entornos regulados donde no se permite enviar datos a servicios en la nube.

La informacion publica disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni el contenido exacto de la licencia damnit-commercial-1.0, por lo que esta ficha marca como no disponible todo aquello que no aparece en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-1.5B-Instruct (detalles finos no disponibles) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | damnit-commercial-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune o derivado cuantizado de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de aproximadamente 1,5 mil millones de parametros. La model card del Hub lo etiqueta como `base_model:Qwen/Qwen2.5-1.5B-Instruct` y `base_model:quantized:Qwen/Qwen2.5-1.5B-Instruct`, lo que indica que el artefacto publicado es una version cuantizada en GGUF del modelo base, no un entrenamiento desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Los tags del repositorio mencionan `zero-egress`, `offline`, `citation`, `rag`, `medical` y `legal`, lo que sugiere un ajuste orientado a tareas de recuperacion y citacion en dominios sensibles, pero no se documenta el procedimiento ni los datos empleados.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Inferencia local en CPU mediante llama.cpp, con soporte para entornos sin conexion (zero-egress).
- Orientacion declarada a dominios medico y legal, segun los tags del repositorio.
- Soporte declarado para flujos RAG y generacion con citas (tags `rag` y `citation`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia documental en entornos sanitarios sin conexion: el modelo puede desplegarse en un equipo local con llama.cpp para resumir o responder preguntas sobre historiales y protocolos, evitando el envio de datos a servicios externos gracias al enfoque zero-egress.
- Revision de contratos y documentacion legal en despachos: al ejecutarse en local con cuantizacion GGUF, permite consultar clausulas y generar borradores sin exponer informacion confidencial a terceros.
- Sistemas RAG con citas en corpus internos: los tags `rag` y `citation` indican que el modelo esta pensado para responder apoyandose en fragmentos recuperados y referenciar la fuente, util en bases de conocimiento corporativas.
- Despliegue en estaciones de trabajo con RAM limitada: con 1,5B parametros y formato GGUF, cabe en equipos de consumo y servidores con hasta 48 GB de RAM, segun los tags del repositorio.
- Prototipado de asistentes conversacionales en ingles: su tamano reducido permite iterar rapidamente en local antes de escalar a modelos mayores.
- Filtrado y clasificacion de texto en pipelines offline: puede integrarse en procesos por lotes que no requieren GPU ni conectividad, aprovechando la compatibilidad con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al ser un modelo de 1,5B en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1 GB y las de 8 bits alrededor de 2 GB; el repositorio declara soporte para entornos con hasta 48 GB de RAM, aunque no se especifican variantes concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada; el enfasis del repositorio esta en inferencia en CPU (`cpu-inference`).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, pero no se documentan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (libreria declarada), con compatibilidad de endpoints; vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DAI-1.5B | 1,5B | no disponible | damnit-commercial-1.0 | Acceso restringido (gated) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica del modelo base) | Apache 2.0 | Publico |
| Llama 3.2 1B Instruct | 1,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | Publico con aceptacion |

La comparativa se limita a datos publicos de los modelos base; no hay informacion de rendimiento especifica de DAI-1.5B frente a sus alternativas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia propietaria damnit-commercial-1.0: las condiciones exactas no estan disponibles en la informacion proporcionada; es imprescindible revisarlas antes de cualquier uso comercial.
- Solo ingles: el campo `language` indica unicamente `en`, por lo que no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede asumir la ventana de 32K del modelo base sin verificacion.
- Riesgo de alucinacion: al ser un modelo de 1,5B, la fiabilidad en tareas de citacion y dominios medico-legales debe validarse con evaluacion propia; los tags no sustituyen a benchmarks.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas medicas, legales o RAG.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.
- Fecha de creacion en 2026: conviene verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AaronsTrust/DAI-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

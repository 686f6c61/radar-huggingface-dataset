# Friday-Systems/Spark-X2.6-4B-CRM-GGUF

## Resumen

Spark-X2.6-4B-CRM-GGUF es la version cuantizada en formato GGUF del modelo Spark-X2.6-4B-CRM, desarrollado por Friday Systems. Se trata de un modelo de lenguaje de 4.112 millones de parametros (aproximadamente 4,1 B) orientado especificamente a tareas de CRM (gestion de relaciones con clientes), uso de herramientas (tool use) y flujos de agente. Esta version concreta ha sido cuantizada a Q4_K_M mediante llama.cpp para permitir su ejecucion en un portatil, empaquetada en un unico fichero de 2,4 GiB.

La relevancia de esta publicacion radica en su enfoque vertical: en lugar de competir en capacidades generales, el modelo se posiciona como una pieza especializada para automatizacion de agentes conversacionales en entornos empresariales, con soporte declarado para function calling y etiquetas think. Al estar disponible en GGUF y bajo licencia Apache-2.0, reduce la barrera de entrada para desplegar agentes de CRM en hardware de consumo o en infraestructura propia sin dependencia de APIs externas.

No obstante, la informacion publica disponible es muy limitada: la model card del repositorio GGUF remite a la model card del modelo base para detalles de entrenamiento, resultados y limitaciones, y no se han incluido en la informacion proporcionada datos sobre arquitectura interna, composicion del dataset ni benchmarks. El modelo se distribuye unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Spark-X2.6-4B-CRM) |
| Parametros totales | 4.112.079.360 (aprox. 4,1 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Spark-X2.6-4B-CRM en la informacion proporcionada. Por el tamano (4,1 B de parametros) y el formato de publicacion (GGUF compatible con llama.cpp y endpoints compatibles), se trata presumiblemente de un transformer decoder-only, pero este dato no esta confirmado en la documentacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card del repositorio GGUF indica explicitamente que los detalles de entrenamiento y las limitaciones deben consultarse en la model card del modelo base, que no forma parte de la informacion suministrada. La unica innovacion tecnica documentada es la cuantizacion Q4_K_M realizada con llama.cpp, que reduce el modelo a 2,4 GiB manteniendo el soporte de plantillas Jinja para tool calling mediante el flag `--jinja` de llama-server.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de atencion al cliente y gestion de relaciones.
- Soporte de tool calling / function calling, con plantilla compatible con llama-server mediante `--jinja`.
- Orientacion a flujos de agente y razonamiento multi-paso (tag "agent" en el repositorio).
- Uso especializado en dominio CRM: gestion de clientes, seguimiento de interacciones y automatizacion de tareas de negocio.
- Etiquetas think para modo de razonamiento explicito (segun los tags del repositorio).
- Compatibilidad con endpoints compatibles (tag "endpoints_compatible"), lo que facilita su integracion en servidores tipo OpenAI API.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No consta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles dentro de un CRM, registrando incidencias y consultando el historial del cliente mediante function calling para recuperar datos de la base de datos.
- Enriquecimiento de fichas de cliente: integrado en un pipeline que, a partir de correos o notas de llamadas, extrae entidades (empresa, cargo, necesidades) y actualiza los campos del CRM mediante llamadas a herramientas.
- Clasificacion y enrutado de tickets: el modelo puede leer la descripcion de una incidencia y decidir a que departamento o agente humano derivarla, invocando una funcion de asignacion.
- Generacion de respuestas de seguimiento: redaccion de correos personalizados a partir del contexto del cliente almacenado en el CRM, con tono ajustado al historial de interacciones.
- Agente de cualificacion de leads: conversacion guiada con formularios dinamicos donde el modelo decide que preguntas realizar y cuando marcar un lead como cualificado, usando tool calling para persistir el estado.
- Automatizacion de tareas internas de ventas: resumen de reuniones, generacion de proximos pasos y creacion de tareas en el CRM mediante llamadas a la API, todo ejecutandose en local en un portatil gracias a la cuantizacion Q4_K_M.
- Prototipado y demos en local: al caber en 2,4 GiB, permite desplegar un agente CRM de demostracion en un portatil sin GPU dedicada, usando llama-server con `--jinja`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF indica que los resultados del modelo base se midieron sobre los pesos en precision completa y remite a la model card del modelo base, que no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M (fichero de 2,4 GiB mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media y en portatiles con GPU integrada de 8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de API estilo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion suministrada no incluye modelos comparables de la misma categoria (agentes CRM de ~4 B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo especializado en CRM, puede heredar sesgos de los datos de negocio con los que fue entrenado.
- Riesgo de alucinacion: no cuantificado; en tareas de extraccion de datos de clientes conviene validar las salidas contra el sistema de registro antes de persistirlas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar conversaciones largas o documentos extensos con garantias.
- Licencia: Apache-2.0 permite uso comercial, pero la model card indica que el modelo base es © 2026 XHToken y que Friday Systems no esta afiliado a XHToken ni a SparkLLM; conviene revisar los terminos del modelo base antes de un despliegue en produccion.
- Los resultados publicados por el autor corresponden a los pesos en precision completa, no a esta cuantizacion Q4_K_M; el rendimiento de la version cuantizada puede degradarse ligeramente.
- Repositorio con muy poca traccion (0 descargas, 1 like en el momento de la consulta): no hay evidencia de uso en produccion ni comunidad que valide su comportamiento.
- No se dispone de informacion sobre el pipeline ni sobre evaluaciones de seguridad o robustez frente a prompt injection, un riesgo relevante en agentes con acceso a herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Friday-Systems/Spark-X2.6-4B-CRM-GGUF
- Modelo base: https://huggingface.co/Friday-Systems/Spark-X2.6-4B-CRM
- Sitio del autor: https://fridaysystems.fr

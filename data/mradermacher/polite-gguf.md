# mradermacher/Polite-GGUF

## Resumen

Polite-GGUF es la distribucion en formato GGUF del modelo Polite, desarrollado por sidian-Labs y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parametros (8,95 B) afinado especificamente para tareas de agentes, uso de herramientas (tool-use) y seguridad frente a inyeccion de prompts, con un enfoque particular en autorizacion y control de acceso en sistemas agenticos. El modelo parte de una base transformer densa y se ha ajustado mediante LoRA y DPO, segun los metadatos de la model card.

La relevancia de este modelo radica en su especializacion: no es un modelo generalista, sino un afinado orientado a que agentes autonomos respeten fronteras de autorizacion y resistan ataques de prompt injection. Esto lo hace interesante para equipos que despliegan agentes con acceso a herramientas sensibles (APIs, sistemas de ficheros, bases de datos) y necesitan una capa de modelo que entienda y aplique politicas de autorizacion.

La version GGUF facilita el despliegue en hardware de consumo y en entornos sin GPU dedicada, con cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base no especificada en la model card; afinado con LoRA + DPO) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base concreta (no se especifica si parte de Llama, Mistral, Qwen u otra familia), pero los metadatos indican un transformer denso de 8,95 B de parametros afinado mediante LoRA y optimizado con DPO (Direct Preference Optimization). El ajuste se orienta a tres ejes: comportamiento agentico (agents), uso de herramientas (tool-use) y seguridad frente a inyeccion de prompts (prompt-injection, agent-security, authorization).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineacion mas alla de la mencion a LoRA y DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Las cuantizaciones son estaticas (sin imatrix/weighted quants), segun indica el autor de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas y function calling (tag tool-use).
- Comportamiento agentico multi-paso (tag agents).
- Resistencia y manejo de inyeccion de prompts (tag prompt-injection).
- Razonamiento sobre autorizacion y control de acceso (tag authorization).
- Capacidades de seguridad para agentes (tag agent-security).
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes con acceso a APIs sensibles: el modelo puede decidir si una accion solicitada esta dentro de las politicas de autorizacion antes de invocar una herramienta, reduciendo el riesgo de ejecuciones no autorizadas.
- Defensa frente a prompt injection en pipelines de agentes: se puede usar como capa de validacion que detecta y rechaza instrucciones maliciosas embebidas en contenido externo (correos, webs, documentos).
- Automatizacion de soporte tecnico con tool calling: gestiona conversaciones multi-turno e invoca herramientas de consulta de estado, ticketing o reinicio de servicios respetando permisos por rol.
- Orquestacion de flujos multi-paso en entornos empresariales: util para agentes que deben encadenar varias llamadas a herramientas manteniendo coherencia con las politicas de acceso definidas.
- Evaluacion de seguridad de agentes: sirve como modelo de referencia para probar defensas contra inyeccion de prompts en entornos de red team.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en GPUs consumer para prototipado de agentes seguros.
- Gatekeeper de autorizacion en arquitecturas RAG: filtra consultas y respuestas segun permisos antes de que lleguen al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto):
  - Q2_K (4,0 GB): ~5-6 GB de VRAM.
  - Q4_K_M (5,8 GB): ~7-8 GB de VRAM.
  - Q5_K_M (6,6 GB): ~8-9 GB de VRAM.
  - Q8_0 (9,6 GB): ~11-12 GB de VRAM.
  - f16 (18,0 GB): ~20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4090 (24 GB) para Q8_0 o f16; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU consumer: si, desde una RTX 3060 12 GB con cuantizaciones Q4_K_M o Q5_K_M. Las cuantizaciones Q2_K y Q3 pueden ejecutarse incluso en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo Polite que permitan una comparacion cuantitativa fiable con alternativas. A continuacion se ofrece una comparacion estructural con modelos de tamano similar orientados a agentes y tool-use:

| Modelo | Parametros | Contexto | Licencia | Enfoque | Formato GGUF |
|---|---|---|---|---|---|
| Polite (este) | 8,95 B | No disponible | Apache 2.0 | Agentes, tool-use, seguridad | Si |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community | Generalista, tool-use | Si |
| Qwen2.5 7B Instruct | 7,6 B | 128 K | Apache 2.0 | Generalista, tool-use, multilingue | Si |
| Mistral 7B Instruct | 7,2 B | 32 K | Apache 2.0 | Generalista | Si |

La ventaja diferencial de Polite es su especializacion en autorizacion y defensa frente a prompt injection, frente al caracter generalista de las alternativas. Como contrapartida, solo soporta ingles y no se conocen sus resultados en benchmarks estandar.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No se han publicado resultados de benchmarks, por lo que su calidad real en tareas generales es desconocida.
- Riesgo de alucinacion inherente a cualquier LLM; en contextos de autorizacion, una falsa decision de permitir puede tener consecuencias de seguridad.
- La especializacion en seguridad no sustituye a controles externos: debe combinarse con validacion determinista de permisos en el backend.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar el comportamiento agentico y de seguridad; se recomienda Q4_K_M o superior para produccion.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de despliegues con ventanas largas.
- La model card del cuantizador no documenta sesgos conocidos; se desconoce la composicion del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original en sidian-Labs/Polite por si impone condiciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Polite-GGUF
- Modelo base: https://huggingface.co/sidian-Labs/Polite
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Polite-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

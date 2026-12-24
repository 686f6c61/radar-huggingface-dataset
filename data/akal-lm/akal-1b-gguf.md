# akal-lm/Akal-1B-GGUF

## Resumen

Akal-1B-GGUF es una version cuantizada del modelo google/gemma-3-1b-it, publicada por la organizacion akal-lm y desarrollada por Muhammad Luqni Baehaqi. Se trata de una distribucion orientada a inferencia en CPU y dispositivos de borde (edge), cuantizada en formato GGUF con la variante Q4_K_M y mediante una matriz de importancia (importance matrix, imatrix) construida especificamente para el idioma indonesio.

El modelo hereda la arquitectura de Google Gemma 3 de 1.000 millones de parametros y anade una cuantizacion optimizada para reducir la huella de memoria por debajo de los 950 MB. El autor declara mejoras de hasta el 300 % en throughput y una reduccion del 70 % del uso de RAM frente a runtimes comunitarios sin vectorizar. La finalidadprincipal es habilitar asistentes conversacionales y sistemas RAG completamente offline en portatiles, mini-PC industriales, terminales punto de venta e IoT sin GPU dedicada.

Su relevancia actual radica en cubrir el nicho de despliegue local en entornos sin conexion y con requisitos de privacidad, con soporte declarado para indonesio e ingles y licencia Gemma. El paquete se acompana de modelos complementarios del mismo autor: un modelo de embeddings para RAG (Akal-Embed-GGUF), un cross-encoder de reranking (Akal-Rerank-GGUF) y un micro-LM de borrador para decodificacion especulativa (Akal-Nano-270M-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 3 (base: google/gemma-3-1b-it) |
| Parametros totales | 1.000 millones (1,00B), segun la arquitectura base declarada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M con importance matrix personalizada (indonesio) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Gemma (licencia de Google Gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Akal-1B no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint instructivo google/gemma-3-1b-it. La innovacion declarada reside en el proceso de cuantizacion: se construye una matrix de importancia (imatrix) especifica para el idioma indonesio que guia la asignacion de precisión por bloque en el esquema Q4_K_M, buscando preservar la fidelidad conversacional y de razonamiento en textos en indonesio.

El autor menciona tambien una mejora de la "fertilidad morfologica del vocabulario indonesio" en el preprint asociado, junto con una arquitectura de "duet" especulativo mediante el micro-modelo Akal-Nano-270M-GGUF, que actua como modelo borrador. No se dispone de datos sobre el volumen de tokens de entrenamiento, composicion del dataset, ni sobre procesos de RLHF o DPO aplicados al modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento basico y explicacion de sintaxis de programacion o escritura de scripts cortos (menos de 30 lineas).
- Soporte de RAG cuando se combina con el modelo de embeddings Akal-Embed-GGUF.
- Clasificacion de tareas, extraccion de entidades estructuradas (nombres, IDs de pedido, JSON simple) y enrutamiento de intenciones.
- Pulido de texto corto, correccion gramatical y conversion de registro informal a formal en indonesio.
- Resumen de memorandos, correos y notas de campo breves.
- Decodificacion especulativa mediante el micro-LM Akal-Nano-270M-GGUF.
- Backends conversacionales de baja latencia (TTFT declarada inferior a 300 ms y 21-28 tokens/s en CPU de portatil o mini-PC).
- No se declaran capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Asistente offline en entornos sin internet: el modelo puede gestionar conversaciones multi-turno en terminales industriales, maritimos, de aviacion o de almacen, sin dependencia de la nube y con pesos que caben en menos de 950 MB de memoria.
- RAG local sobre documentacion interna: combinado con Akal-Embed-GGUF (119 MB en Q4_K_M), permite construir un pipeline completo de recuperacion y generacion sobre SOPs, manuales de producto y politicas internas, ejecutado integramente en CPU.
- Atencion al cliente en kioscos de punto de venta: clasificacion y enrutamiento de consultas a microservicios backend, con extraccion de entidades como nombres o identificadores de pedido en JSON.
- Pulido y correccion de textos administrativos: normalizacion de correos, notas de campo y registros de encuestas en indonesio, convirtiendolos a un registro formal.
- Resumen de documentos breves: condensacion de memorandos y correos cortos en escenarios de oficina con privacidad estricta.
- Backends de voz y chat de baja latencia: la TTFT inferior a 300 ms y los 21-28 tokens/s medidos en CPU permiten integrar respuestas conversacionales naturales en altavoces inteligentes o agentes de voz.
- Sistemas de inventario y logistica: extraccion de informacion estructurada de descripciones de producto o incidencias introducidas por operarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona comparaciones empiricas en el preprint Akal_Edge_LLM_Research_Paper.pdf frente a Sahabat-AI 8B/9B, SEA-LION v3 8B, Merak-7B, Meta Llama-3.2-1B y Alibaba Qwen2.5-1.5B, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: por debajo de 950 MB con cuantizacion Q4_K_M, segun la documentacion del autor (peso declarado de 762 MB).
- Dispositivos objetivo: CPU de portatiles estandar, mini-PC industriales, terminales POS de retail y gateways IoT sin GPU dedicada.
- GPU: no es el escenario principal; al ser un GGUF Q4_K_M de 1B, cabe tambien en cualquier GPU de consumo moderna (por ejemplo RTX 3060, 4060 o superiores) con margen amplio, aunque el modelo esta optimizado para inferencia exclusiva en CPU.
- Motores de despliegue: llama.cpp es el runtime de referencia mencionado; por el formato GGUF es compatible con Ollama y otros runners compatibles con GGUF como LM Studio o llama-cpp-python.
- Latencia y throughput declarados: TTFT inferior a 300 ms y 21-28 tokens/s en CPU de portatil o mini-PC; mejoras de hasta el 300 % de throughput y 70 % menos de RAM frente a runtimes comunitarios sin vectorizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Akal-1B-GGUF | 1B | No disponible | GGUF Q4_K_M | Gemma | Cuantizacion especifica para indonesio con imatrix; 762 MB |
| google/gemma-3-1b-it | 1B | No disponible en esta busqueda | Safetensors | Gemma | Modelo base sin cuantizar |
| Meta Llama-3.2-1B | 1B | No disponible en esta busqueda | Safetensors / GGUF | Llama | Mencionado como baseline en el preprint del autor |
| Alibaba Qwen2.5-1.5B | 1,5B | No disponible en esta busqueda | Safetensors / GGUF | Qwen | Mencionado como baseline en el preprint del autor |

No se han proporcionado cifras de rendimiento comparado para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion alto en consultas factuales: con 1B de parametros comprimidos en 762 MB, la capacidad de conocimiento parametrico es limitada; se recomienda RAG para hechos concretos.
- No apto para ingenieria de software autonomo complejo: puede explicar sintaxis o escribir scripts cortos (menos de 30 lineas), pero no refactorizar repositorios ni depurar logica asincrona compleja.
- Razonamiento matematico y logico profundo limitado: no es adecuado para problemas de competicion, demostraciones formales o logica simbolica sin herramientas externas.
- Idiomas limitados a indonesio e ingles; no hay soporte declarado para castellano.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial que deben revisarse antes de produccion, aunque permite uso comercial conforme a los terminos de Google.
- Contracto de contexto no declarado en la informacion proporcionada: no se puede garantizar el comportamiento en conversaciones muy largas.
- El modelo esta disenado para edge y CPU; no se recomienda evaluarlo contra modelos de decenas de miles de millones de parametros en tareas que requieren razonamiento o vocabulario internacional (segun la nota del autor referida a modelos como Claude 3.5 Sonnet, GPT-4o o Qwen-2.5-Coder-32B).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akal-lm/Akal-1B-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo de embeddings: https://huggingface.co/akal-lm/Akal-Embed-GGUF
- Reranker: https://huggingface.co/akal-lm/Akal-Rerank-GGUF
- Micro-LM de borrador: https://huggingface.co/akal-lm/Akal-Nano-270M-GGUF
- Preprint Vol. 1: https://huggingface.co/akal-lm/Akal-1B-GGUF/resolve/main/Akal_Edge_LLM_Research_Paper.pdf
- Preprint Vol. 3: https://huggingface.co/akal-lm/Akal-1B-GGUF/resolve/main/Akal_Vol3_Architecture_Research_Paper.pdf
- Perfil del autor: https://huggingface.co/luqni
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

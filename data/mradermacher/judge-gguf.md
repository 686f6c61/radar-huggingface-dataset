# mradermacher/judge-GGUF

## Resumen

judge-GGUF es la distribucion en formato GGUF del modelo northwood-systems/judge, un modelo especializado en deteccion de prompt injection y seguridad de agentes, cuantizado por mradermacher. El modelo base emplea la arquitectura Gemma 4 (segun la etiqueta "gemma4" de la model card) y cuenta con 7.518.069.290 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de aproximadamente 7.500 millones de parametros. Su proposito es actuar como clasificador de guardrails: evaluar entradas y salidas de un sistema para detectar intentos de prompt injection antes de que lleguen al modelo principal.

La relevancia de este modelo radica en el auge de los sistemas basados en agentes, donde un ataque de inyeccion de instrucciones puede comprometer herramientas, credenciales o flujos de ejecucion. Un modelo dedicado, desplegable localmente en formato GGUF, permite anadir una capa de defensa sin depender de APIs externas ni enviar el trafico sensible a terceros.

Esta ficha describe la version cuantizada publicada por mradermacher, que incluye cuantizaciones estaticas desde Q2_K hasta f16, ademas de un suplemento multimodal (mmproj). La licencia es propietaria (judge-4b-license) y la model card solo declara soporte para ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, segun etiqueta de la model card) |
| Parametros totales | 7.518.069.290 (7,5 B aprox.) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr |
| Licencia | judge-4b-license (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura de la familia Gemma 4, un transformer decoder-only. La model card del repositorio cuantizado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion. La informacion disponible se limita a las etiquetas: prompt-injection, security, guardrails, agent-security y gemma4, lo que indica un entrenamiento orientado a la clasificacion de seguridad mas que a la generacion generalista.

La cuantizacion la realiza mradermacher con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). El repositorio incluye un suplemento multimodal (mmproj) en Q8_0 y f16, lo que sugiere que el modelo base podria procesar imagenes, aunque la model card no lo confirma explicitamente. No se dispone de informacion sobre el pipeline de evaluacion ni sobre el proceso de alineacion.

## Capacidades

- Deteccion de prompt injection: clasificacion de entradas que intentan manipular instrucciones del sistema o del usuario.
- Guardrails de seguridad: evaluacion de contenido para bloquear o marcar peticiones y respuestas riesgosas.
- Seguridad de agentes: soporte para flujos donde un agente ejecuta herramientas y necesita validar instrucciones intermedias.
- Capacidad conversacional (tag conversational en el repositorio).
- Multilinguee limitado: ingles y frances declarados.
- Posible soporte multimodal: el repositorio incluye pesos mmproj, aunque no se detalla en la model card.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Filtro de entrada en un chatbot: colocar judge-GGUF delante del modelo principal para clasificar cada mensaje del usuario y bloquear intentos de inyeccion antes de que lleguen al LLM de produccion, reduciendo la superficie de ataque sin coste de API externa.
- Guardrail en pipelines de agentes: validar las instrucciones que un agente recibe de fuentes externas (correo, web, documentos) antes de que se ejecuten herramientas con privilegios.
- Moderacion de salidas: revisar las respuestas generadas por otro modelo para detectar contenido que haya sido manipulado por una inyeccion previa.
- Despliegue en local para entornos regulados: al distribuirse en GGUF, puede ejecutarse en infraestructura propia, lo que encaja con organizaciones que no pueden enviar trafico a APIs de terceros.
- Evaluacion de seguridad en CI/CD: integrar el modelo en pruebas automatizadas que verifiquen que un cambio en el prompt del sistema no abre nuevas vias de inyeccion.
- Investigacion en seguridad de LLM: usar el modelo como baseline para experimentos de robustez frente a ataques de prompt injection en ingles y frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,5 GB (Q2_K) y 8,1 GB (Q8_0); f16 requiere aproximadamente 15,1 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100/H100 para f16.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| judge-GGUF (este) | 7,5 B | no disponible | Deteccion de prompt injection | judge-4b-license (other) | GGUF |
| northwood-systems/judge | 7,5 B | no disponible | Deteccion de prompt injection | judge-4b-license | safetensors |
| Alternativas de guardrails | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia judge-4b-license es propietaria; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Solo se declaran ingles y frances; el rendimiento en castellano no esta verificado.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- El modelo esta pensado como clasificador de seguridad, no como modelo generativo de proposito general; usarlo para otras tareas puede dar resultados pobres.
- La longitud de contexto no esta disponible, lo que impide planificar el troceado de entradas largas.
- La informacion sobre el entrenamiento es minima; no se puede auditar la cobertura de ataques.
- El repositorio pesa 76,7 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- No se garantiza que el modelo detecte ataques novedosos o en idiomas no declarados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/judge-GGUF
- Modelo base: https://huggingface.co/northwood-systems/judge
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#judge-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests

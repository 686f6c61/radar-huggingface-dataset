# hayulalab/Rushd-Router-v2-GGUF

## Resumen

Rushd-Router-v2-GGUF es un modelo especializado en enrutamiento de peticiones dentro de sistemas multiagente, desarrollado por hayulalab. Su funcion es recibir la peticion de un usuario y devolver el nombre del unico experto mas adecuado para atenderla, sin generar explicaciones ni texto adicional. Forma parte del ecosistema Rushd, que incluye cinco adaptadores LoRA especialistas (Router, Logic, Plan, Decision y Game) construidos sobre Qwen3-8B.

El modelo se distribuye en formato GGUF cuantizado en Q8 con un tamano de repositorio de 0,7 GB y 1.080.632.832 parametros en los pesos completos segun los metadatos del Hub. Soporta una longitud de contexto de 16.384 tokens, utiliza plantilla ChatML y esta orientado a ingles y arabe. Su proposito es actuar como capa de despacho de bajo coste computacional en arquitecturas de agentes, evitando que un modelo grande tenga que decidir a que especialista derivar cada consulta.

Su relevancia actual radica en que permite desplegar enrutamiento determinista y barato (temperatura recomendada de 0,1) sobre infraestructura modesta, integrándose con Ollama o llama.cpp, y encajando en pipelines multiagente donde la latencia y el coste del primer salto de decision son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3-8B (no se detalla la configuracion exacta de capas en la informacion disponible) |
| Parametros totales | 1.080.632.832 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q8 (GGUF); el repositorio indica 0,7 GB para Q8 |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML |
| Parametros de inferencia recomendados | temperature=0.1, top_p=0.9 |
| Salida | nombre de un unico experto, sin explicaciones |

## Arquitectura y entrenamiento

El modelo se presenta como un especialista de enrutamiento derivado de Qwen/Qwen3-8B, con pesos en formato GGUF cuantizados en Q8. Los metadatos del Hub indican 1.080.632.832 parametros en los pesos completos, lo que corresponde a un modelo compacto respecto al Qwen3-8B base; la model card no detalla si se trata de un recorte, un adaptador fusionado o una destilacion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es funcional mas que arquitectonica: el modelo esta afinado para producir una salida restringida a una etiqueta de experto entre seis dominios (`geo`, `writer`, `game`, `decision`, `plan`, `logic`). La model card incluye un system prompt de referencia que instruye al modelo a analizar la peticion y devolver unicamente el nombre del experto mas apropiado. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Clasificacion y enrutamiento de peticiones hacia uno de seis expertos: `geo` (analisis geopolitico y estrategico), `writer` (articulos e informes), `game` (diseno de juegos y escenarios), `decision` (decisiones estrategicas), `plan` (planificacion y proyectos) y `logic` (analisis logico y razonamiento).
- Salida determinista y restringida: devuelve solo el nombre del experto, lo que facilita el parseo en pipelines automatizados.
- Soporte multilingue limitado a ingles y arabe, con ejemplos de uso en arabe en la model card.
- Integracion con sistemas multiagente y tool routing, pensada para actuar como primer salto de despacho antes de invocar a un especialista.
- Compatibilidad con Ollama (mediante Modelfile) y llama.cpp (via `llama-server`).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling generico ni modo de razonamiento extendido (etiquetas think); el modelo esta disenado exclusivamente para enrutamiento.

## Casos de uso

- Enrutamiento en sistemas multiagente: el modelo recibe la consulta del usuario y devuelve la etiqueta del experto (`geo`, `writer`, `game`, `decision`, `plan` o `logic`), que el orquestador usa para invocar el adaptador LoRA correspondiente del ecosistema Rushd. Es adecuado porque su salida es una unica etiqueta parseable y su coste computacional es bajo (0,7 GB en Q8).
- Atencion al cliente con derivacion por dominio: en un asistente que cubre consultas geopoliticas, redaccion de informes o planificacion, el router decide a que especialista derivar cada conversacion antes de generar la respuesta, reduciendo el coste frente a ejecutar un modelo grande en cada turno.
- Orquestacion de agentes en produccion con Ollama: desplegando el modelo con `ollama create` y `ollama run`, se puede integrar como servicio local de clasificacion en un pipeline que despues llama a APIs de modelos mayores, con latencia baja y sin dependencia de la nube.
- Clasificacion de tickets o solicitudes internas: en un flujo de soporte o gestion de proyectos, el router etiqueta cada solicitud segun el dominio (`plan`, `decision`, `writer`, etc.) para asignarla al equipo o al agente adecuado.
- Enrutamiento multilingue ingles-arabe: para productos que atienden a usuarios en ambos idiomas, el modelo clasifica peticiones en arabe (como el ejemplo de la model card) y en ingles dentro del mismo pipeline.
- Prototipado de arquitecturas de agentes especializados: investigadores que quieran evaluar el patron router-especialista pueden usar este modelo junto a los cinco adaptadores LoRA del ecosistema Rushd para construir un sistema completo con componentes de 8B y un router de 0,7 GB.
- Filtro previo en pipelines de generacion de contenido: antes de invocar un modelo de redaccion o de analisis, el router determina si la peticion corresponde a `writer`, `logic` o `decision`, evitando cargar especialistas innecesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos en cuantizacion Q8 (tamano del archivo de 0,7 GB segun la model card), con margen para el contexto de 16.384 tokens.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en tarjetas como RTX 3060, RTX 4060 o superiores, y tambien en GPUs de datacenter (A100, H100) si se despliega junto al resto del ecosistema.
- Cabe en GPU consumer y en CPU: al ser un modelo de 0,7 GB en Q8, es viable tanto en GPU de gama baja como en inferencia en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (via Modelfile), llama.cpp (`llama-server` en el puerto 8081 segun el ejemplo de la model card). No se documentan otras opciones como vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 0,7 GB y salida de una unica etiqueta, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales frente a alternativas genericas de enrutamiento:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rushd-Router-v2-GGUF | 1.080.632.832 (pesos completos) | 16.384 tokens | Apache 2.0 | GGUF (Q8) | Router especializado en 6 expertos, base Qwen3-8B |
| Qwen/Qwen3-8B (base) | 8B (aproximado, segun denominacion) | no disponible en esta ficha | no disponible en esta ficha | safetensors / GGUF | Modelo base del que deriva el router; no es un router especializado |
| Alternativas de enrutamiento basadas en LLM generico | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- El modelo solo devuelve el nombre de un experto entre seis etiquetas fijas; no genera texto, explicaciones ni razonamiento, por lo que no sirve para tareas generativas directas.
- La informacion disponible no detalla sesgos conocidos ni evaluaciones de robustez; al estar afinado sobre Qwen3-8B y orientado a ingles y arabe, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la etiqueta: al forzar una salida entre seis opciones, una peticion ambigua o fuera de dominio puede ser asignada a un experto incorrecto sin aviso; se recomienda validar la etiqueta en el orquestador.
- La model card no documenta el proceso de entrenamiento ni datos de evaluacion, por lo que la fiabilidad del enrutamiento no esta cuantificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-8B, cuyos terminos no se detallan en la informacion proporcionada.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline; el soporte de la comunidad y la madurez del proyecto son limitados.
- La fecha de creacion registrada en el Hub (2026-12-17) es posterior a la fecha habitual de consulta; conviene verificar la vigencia y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hayulalab/Rushd-Router-v2-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/hayulalab
- Papers: https://research.hayula.xyz/papers/
- Gateway: https://git.hayula.xyz

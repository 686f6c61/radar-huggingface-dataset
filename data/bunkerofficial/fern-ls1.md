# BunkerOfficial/Fern-LS1

## Resumen

Fern-LS1 (Fern Looping System 1) es un modelo de memoria local para asistentes de IA, desarrollado por BunkerOfficial. Se trata de un ajuste fino por entrenamiento continuado y GRPO sobre el modelo base ByteDance/Ouro-1.4B, un transformer de tipo "looping" con 1.4 mil millones de parametros. Su proposito no es la generacion de texto generalista, sino la recuperacion de evidencia: busca en documentos indexados e historiales de sesion, sigue hechos relacionados entre distintas fuentes y devuelve una respuesta acompanada de los pasajes que la sustentan, o bien la etiqueta `UNKNOWN` cuando el archivo carece de evidencia.

El modelo esta pensado para integrarse con un servidor MCP (Model Context Protocol) que el propio autor distribuye a traves de su web, de modo que una aplicacion cliente pueda delegar en Fern la busqueda sobre un archivo de hasta 262k tokens. La propuesta resulta relevante porque aborda un problema acotado y medible —la resolucion de conflictos y la atribucion de citas en contextos largos— con un modelo pequeno (1.4B) que puede ejecutarse en local, en lugar de depender de un LLM de gran escala para tareas de retrieval.

La informacion publicada es escasa y proviene casi integramente de la model card del autor: no hay paper, no hay detalle sobre la composicion del dataset de entrenamiento y el modelo solo declara soporte para ingles. El checkpoint se distribuye en formato PyTorch (`.pt`) de 2.72 GB, con un repositorio total de 5.7 GB, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looping" (base ByteDance/Ouro-1.4B) |
| Parametros totales | 1.4B (segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | archivo indexado evaluado hasta 262k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

Fern-LS1 hereda la arquitectura del modelo base ByteDance/Ouro-1.4B, descrito por el autor como un "looping model": un transformer de 1.4B parametros cuyo mecanismo de looping (reutilizacion iterativa de capas o pasos de computo) no se detalla en la informacion disponible. Sobre esa base, el autor aplica entrenamiento continuado seguido de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo orientada a mejorar el comportamiento de recuperacion y respuesta. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el volumen de datos usados en la fase de RL.

La innovacion principal declarada es funcional mas que arquitectonica: el modelo esta entrenado para operar como un recuperador con memoria, siguiendo hechos relacionados entre multiples fuentes y devolviendo pasajes de soporte junto a la respuesta. El autor senala explicitamente que el entrenamiento es limitado por presupuesto y que el modelo puede mejorarse con entrenamiento adicional. La evaluacion se realiza en regimen de multiples pasadas (four-pass, six-pass), lo que sugiere que el sistema completo itera la consulta al modelo varias veces sobre el archivo indexado antes de consolidar una respuesta.

## Capacidades

- Recuperacion de evidencia sobre archivos indexados de hasta 262k tokens.
- Question answering con atribucion: devuelve la respuesta junto a los pasajes que la sustentan.
- Seguimiento de hechos relacionados entre distintas fuentes (razonamiento multi-hop).
- Resolucion de conflictos cuando hechos nuevos reemplazan a hechos antiguos.
- Abstención controlada: devuelve `UNKNOWN` cuando el archivo no contiene evidencia suficiente.
- Busqueda sobre historiales de sesion (memoria de conversacion) ademas de documentos.
- Integracion via servidor MCP para conectarse a aplicaciones cliente.
- Soporte de citas verificables (citation probe) en respuestas.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de generacion general, codigo, matematicas, vision ni audio.

## Casos de uso

- Memoria persistente para asistentes conversacionales: el modelo indexa el historial de sesiones y recupera hechos de conversaciones anteriores, lo que permite a un asistente recordar preferencias y decisiones del usuario sin reenviar todo el historial al LLM principal.
- Recuperacion documental con citas en entornos corporativos: dado un archivo de politicas o contratos, Fern devuelve la respuesta con los pasajes exactos que la respaldan, lo que facilita la verificacion manual y la auditoria.
- Resolucion de informacion contradictoria: cuando dos documentos del archivo discrepan, el modelo esta entrenado para priorizar el hecho mas reciente (evaluado en 45/48 en la prueba de supersesion con cuatro pasadas).
- Atencion al cliente con base de conocimiento: el modelo puede responder consultas sobre documentacion indexada y abstenerse explicitamente cuando la respuesta no figura en el archivo, reduciendo respuestas inventadas.
- Agente local con MCP: integrado mediante el servidor MCP del autor, un agente puede delegar en Fern la busqueda en su archivo antes de redactar la respuesta final, manteniendo el modelo de retrieval separado del modelo generativo.
- Investigacion y analisis de corpus largos: sobre archivos de decenas o cientos de miles de tokens, el modelo localiza sesiones y pasajes relevantes (en LongMemEval-S encontro una sesion gold en 118/120 preguntas) para que un analista los revise.
- Construccion de sistemas RAG con abstención: util en pipelines donde es preferible responder "no lo se" a alucinar, gracias a la prueba de abstención que rechazo 11/12 preguntas sin respuesta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Cada celda de la tabla de conflict resolution cubre 50 preguntas evaluadas en cuatro pasadas sobre el archivo indexado.

| Archive length | Single-hop accuracy | Multi-hop accuracy |
|---|---:|---:|
| 6k tokens | 100% | 70% |
| 32k tokens | 86% | 52% |
| 64k tokens | 92% | 44% |
| 262k tokens | 92% | 38% |

Otras evaluaciones:

| Evaluacion | Resultado |
|---|---|
| Citation probe (41k tokens, 1 pasada) | 0/48 con ambas citas requeridas |
| Citation probe (41k tokens, 4 pasadas) | 35/48 |
| Citation probe (41k tokens, 6 pasadas) | 24/48 |
| Supersesion de hechos (4 pasadas) | 45/48 |
| Preguntas parafraseadas (4 pasadas) | 26/48 |
| LongMemEval-S (120 preguntas, 4 categorias) | sesion gold encontrada 118/120; respuesta correcta extraida 35/120 |
| BABILong 16k (una hecho / dos hechos) | 33.3% / 26.7% |
| BABILong 64k (una hecho / dos hechos) | 43.3% / 33.3% |
| Prueba de abstención | 11/12 preguntas sin respuesta rechazadas; 12/12 con respuesta conservadas |

## Requisitos de hardware

- Checkpoint de 2.72 GB en precision original; el repositorio completo ocupa 5.7 GB.
- Inferencia en FP32/FP16 requiere aproximadamente 6-11 GB de VRAM segun precision y overhead de activaciones; en cuantizacion de 8 bits o 4 bits cabria en GPUs consumer de 8 GB o menos (estimacion, no confirmada por el autor).
- Cabe en GPUs consumer como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores; tambien en A100 y H100 para despliegues de mayor volumen.
- Opciones de despliegue: el autor distribuye el checkpoint en `.pt` y un servidor MCP propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF no hay ruta directa a llama.cpp u Ollama sin conversion manual.
- Latencia y throughput: no disponibles. La evaluacion en multiples pasadas (cuatro o seis) implica varias invocaciones al modelo por consulta, lo que multiplica el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS1 | 1.4B | 262k (archivo indexado) | Retrieval con memoria y citas, via MCP | Apache 2.0 | Hugging Face (checkpoint `.pt`) |
| ByteDance/Ouro-1.4B | 1.4B | no disponible | LLM generalista "looping" | no disponible | Hugging Face |
| Modelos de retrieval denso tipo BGE/E5 | 0.1B-0.5B | 512-8k tokens | Embeddings para RAG | MIT / Apache 2.0 | Hugging Face, ampliamente soportados |
| LLMs de contexto largo (p. ej. Qwen2.5-7B) | 7B | 32k-128k tokens | Generacion general con contexto largo | Apache 2.0 | Hugging Face, GGUF, vLLM |

No se dispone de comparaciones directas publicadas entre Fern-LS1 y estos sistemas en los mismos benchmarks; la tabla recoge solo diferencias de categoria y especificaciones, no rendimiento medido.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ni evalua ningun otro idioma.
- El rendimiento multi-hop decae con la longitud del archivo: del 70% a 6k tokens al 38% a 262k tokens.
- La extraccion de respuesta en LongMemEval-S es baja (35/120 respuestas correctas aunque se encontrara la sesion gold en 118/120), lo que indica que localizar evidencia y formular la respuesta son tareas distintas para el modelo.
- El citation probe en una sola pasada es practicamente nulo (0/48); el sistema necesita cuatro o mas pasadas para producir citas fiables, y el rendimiento empeora a seis pasadas (24/48), lo que sugiere inestabilidad en la iteracion.
- Las preguntas parafraseadas obtienen resultados notablemente peores (26/48 frente a 45/48 en supersesion), lo que apunta a sensibilidad a la formulacion.
- El autor reconoce que el entrenamiento es limitado por presupuesto y que el modelo puede mejorarse.
- Riesgo de alucinacion no cuantificado fuera de la prueba de abstención (11/12), que es una muestra pequena.
- No se publican sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- El checkpoint solo se ofrece en `.pt`; no hay GGUF ni safetensors, lo que limita la integracion con herramientas estandar de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Ouro-1.4B debe verificarse de forma independiente por si impone condiciones adicionales.
- Al ser un modelo de retrieval, no debe usarse como LLM generativo general: su funcion es recuperar y citar, no redactar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS1
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B
- Servidor MCP y guia de configuracion de Fern: https://www.coelfern.com
- Licencia (referenciada en la model card): https://huggingface.co/BunkerOfficial/Fern-LS1/blob/main/LICENSE

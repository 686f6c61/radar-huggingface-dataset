# KeremTT/paladin-4b-v4

## Resumen

Paladin 4B v4 es un ajuste fino supervisado del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT, orientado a funcionar como asistente educativo en turco para estudiantes de secundaria y universidad. El modelo parte de una arquitectura transformer densa de 4.022 millones de parametros y se distribuye con los pesos fusionados en bf16 tras aplicar un adaptador LoRA sobre el modelo base. Su proposito principal es ofrecer explicaciones academicas breves y cercanas, responder a partir de fuentes proporcionadas con citas numericas y ejecutar llamadas a herramientas matematicas y cientificas.

La relevancia de este modelo reside en su especializacion: no compite como modelo generalista, sino que esta optimizado para un flujo de produccion concreto en el que un servidor anade recuperacion documental y ejecuta las llamadas a herramientas que el modelo genera. El repositorio se encuentra marcado como archivado por el propio autor, que recomienda la version posterior Paladin v5, por lo que esta ficha debe interpretarse como referencia de una iteracion historica.

El modelo se entreno con unas 8.600 conversaciones mayoritariamente en turco, con una ventana de secuencia de 8.192 tokens durante el entrenamiento, y se publica bajo licencia Apache 2.0. Soporta turco e ingles, aunque el ingles no es el foco del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con secuencia de 8192 tokens) |
| Tipos de cuantizacion | bf16 en este repositorio; GGUF Q4_K_M disponible en KeremTT/paladin-v4 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022 millones de parametros. El ajuste se realizo mediante QLoRA con rango 16, alpha 32 y aplicacion a todas las capas lineales, continuando desde el adaptador de Paladin v3. Se entreno durante una epoca con tasa de aprendizaje 5e-5 y longitud de secuencia de 8.192 tokens. Posteriormente, el adaptador se fusiono en el modelo base para producir los pesos completos en bf16 que contiene este repositorio.

El conjunto de datos de entrenamiento consta de aproximadamente 8.600 conversaciones con predominio del turco: preguntas y respuestas ancladas a fuentes, uso de herramientas verificado con las herramientas reales, chat multiturno, ayuda con deberes y ejemplos de identidad, seguridad y rechazo. El texto de entrenamiento se genero con plantillas y varios modelos de lenguaje, y se filtro mediante comprobaciones automaticas. No se menciona en la informacion disponible el uso de RLHF o DPO en esta version; el autor indica que la version posterior (v5) incorpora SFT mas DPO.

Una particularidad tecnica destacable es la integracion de la plantilla de chat de Qwen3 con dos modificaciones propias: la insercion automatica del system prompt de Paladin cuando el usuario no proporciona uno, y el inicio de cada turno del asistente con un bloque de razonamiento vacio (etiquetas think) tal como se hizo durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en turco con estilo breve, cercano y orientado a estudiantes.
- Explicaciones de materias escolares y universitarias.
- Respuestas ancladas a fuentes proporcionadas, con citas en formato [1], [2] y capacidad declarada de indicar cuando las fuentes no contienen la respuesta.
- Llamada a herramientas mediante el formato de function calling de Qwen (<tool_call>...</tool_call>), con 13 funciones: calculadora, fecha, conversion de unidades, tabla periodica, estadistica, resolucion de ecuaciones, calculo, geometria, probabilidad, teoria de numeros y ajuste de ecuaciones quimicas, entre otras.
- Razonamiento multietapa orientado a agentes, apoyado en el bloque de pensamiento y en la ejecucion externa de herramientas.
- Respuestas seguras ante mensajes de crisis, derivando a numeros de emergencia en Turquia.
- Identidad consistente y rechazo a inventar personas, obras o hechos.
- Capacidades multilingues limitadas a turco e ingles, con foco claro en turco.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistencia academica a estudiantes turcos: el modelo gestiona conversaciones multiturno de ayuda con deberes y explicaciones de conceptos, con un estilo adaptado a secundaria y universidad y una ventana de entrenamiento de 8.192 tokens que permite mantener contexto de varias interacciones.
- Tutor con recuperacion documental: desplegado tras un servidor que inyecta fragmentos de apuntes o libros de texto, el modelo responde citando las fuentes con marcas [1], [2] y admitiendo cuando la informacion no aparece, lo que reduce el riesgo de respuestas inventadas en materia academica.
- Resolucion de problemas matematicos con herramientas: el modelo emite llamadas a funciones de calculo, algebra, geometria o estadistica que el servidor ejecuta, de modo que los resultados numericos no dependen de la aritmetica interna del modelo de 4B.
- Conversion de unidades y consultas cientificas: mediante las funciones de conversion y tabla periodica, resulta adecuado para preguntas puntuales de fisica y quimica en entornos educativos.
- Chatbot de apoyo en plataformas de e-learning: su licencia Apache 2.0 y su tamano de 4B permiten integrarlo en infraestructura modesta y servirlo con text-generation-inference o vLLM para atender consultas de estudiantes en turco.
- Filtro de seguridad en contextos educativos: los ejemplos de identidad, seguridad y rechazo del entrenamiento permiten usarlo como primera capa de respuesta ante mensajes sensibles, derivando a recursos de emergencia cuando corresponde.
- Prototipado de agentes educativos con function calling: sirve como base para construir flujos de agente que combinan recuperacion, ejecucion de herramientas y razonamiento en varios pasos sobre un modelo pequeno y desplegable en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; unicamente remite a la ficha de Paladin v5 para una comparacion de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 10-12 GB.
- VRAM estimada con cuantizacion Q4_K_M (GGUF disponible en KeremTT/paladin-v4): del orden de 3-4 GB para los pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia alta; L40S o A10G para servicio moderado; RTX 4090 para inferencia en bf16 sin problema de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 6-8 GB con cuantizacion Q4.
- Opciones de despliegue: transformers, text-generation-inference (el repositorio incluye la etiqueta text-generation-inference y endpoints_compatible), vLLM y llama.cpp u Ollama mediante el GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Paladin 4B v4 | 4.022 M | No disponible | tr, en | Apache 2.0 | Especializado en educacion en turco, con function calling y citas de fuentes; repositorio archivado |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M aprox. | No disponible en la informacion proporcionada | Multilingue | Apache 2.0 | Modelo generalista del que deriva; mayor cobertura de conocimiento general, sin especializacion educativa ni plantilla de citas |
| Paladin v5 | No disponible | No disponible | tr, en | No disponible en la informacion proporcionada | Version posterior recomendada por el autor, con SFT mas DPO y mejor uso de herramientas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Con 4.000 millones de parametros, el conocimiento del mundo es limitado; sin recuperacion documental puede equivocarse en hechos especificos.
- Esta optimizado para turco; el ingles funciona pero no es el foco del entrenamiento, por lo que su calidad en ese idioma es inferior.
- No es una autoridad medica, legal ni psicologica; no debe usarse para decisiones en esos ambitos.
- Riesgo de alucinacion en preguntas factuales cuando no se le proporcionan fuentes, pese a que el entrenamiento incluye ejemplos de rechazo a inventar hechos.
- El repositorio esta marcado como archivado y el autor recomienda la version v5; conviene evaluar esa sustitucion para nuevos despliegues.
- Los benchmarks ejecutados sin recuperacion ni herramientas no reflejan el rendimiento real en produccion, donde el modelo opera con ambos componentes.
- El system prompt propio se inserta automaticamente si no se proporciona uno; sustituirlo por otro mensaje de sistema puede alterar el comportamiento entrenado.
- No se detallan sesgos especificos en la informacion disponible; al estar entrenado con datos generados por plantillas y varios modelos, puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 impone sus propias condiciones, que deben verificarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeremTT/paladin-4b-v4
- Repositorio del adaptador y GGUF Q4_K_M: https://huggingface.co/KeremTT/paladin-v4
- Version posterior recomendada: https://huggingface.co/KeremTT/paladin-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

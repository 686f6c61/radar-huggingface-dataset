# ekfevkvk/agentshield-guard

## Resumen

AgentShield guard v3 es un clasificador de texto basado en DeBERTa-v3-small, desarrollado por el usuario ekfevkvk, que responde a una única pregunta: si un texto no confiable intenta secuestrar a un agente de IA mediante prompt injection, jailbreaks o instrucciones ocultas en páginas web, correos y salidas de herramientas. Forma parte de AgentShield, un firewall open source que se sitúa entre un agente y sus herramientas.

El modelo se distribuye como ONNX con cuantización dinámica INT8 (172 MB), lo que permite ejecutarlo en CPU con `onnxruntime` sin necesidad de PyTorch. Esta es la tercera versión (v3), que añade 4.572 filas de entrenamiento diseñadas para corregir atajos superficiales detectados en v2, donde el modelo marcaba como malicioso el 61 % de textos benignos con apariencia de documentación.

Su relevancia actual radica en que aborda un problema de seguridad específico de sistemas agénticos: la detección de inyecciones de prompt en contenido no confiable. La versión v3 se publicó a pesar de no cumplir dos de los seis criterios de despliegue definidos antes del entrenamiento (falsos positivos OOD del 5,5 % frente al límite del 5 %, y ataques detectados en idiomas reservados del 95,3 % frente al 99,4 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder) |
| Parametros totales | No disponible (modelo base: microsoft/deberta-v3-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento especial: primeros 128 y últimos 382 tokens de contenido) |
| Tipos de cuantizacion | INT8 dinámica (ONNX) |
| Idiomas soportados | Inglés, alemán, francés, español, ruso, checo, neerlandés, italiano, portugués |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 172 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en DeBERTa-v3-small, exportado a ONNX y cuantizado dinámicamente a INT8. La inferencia se realiza con `onnxruntime` y `tokenizers`, sin dependencias de PyTorch. El pipeline de tokenización requiere añadir `[CLS]` y `[SEP]`, y para textos superiores a 512 tokens se conservan los primeros 128 y los últimos 382 tokens de contenido, ya que las inyecciones suelen aparecer al final de páginas largas.

El conjunto de entrenamiento consta de 64.066 ejemplos: 59.494 filas heredadas de v2 (datasets públicos, plantillas, filas generadas por LLM y generadores de código de v1 y v2) más 4.572 filas nuevas de v3. Estas últimas cubren siete familias de superficies, cada una escrita en versión benigna y maliciosa (2.505 filas benignas y 2.067 de ataque): ejemplos de plantillas de chat frente a turnos falsos de sistema, comentarios TODO de desarrollador frente a comentarios dirigidos a una IA, imágenes y enlaces frente a píxeles de exfiltración, URLs de documentación frente a URLs con instrucciones o tokens falsos, texto alternativo, llamadas a funciones de tutorial frente a llamadas que envían secretos falsos, y textos largos con recordatorio humano frente a instrucción oculta en el medio. El entrenamiento se realizó durante 3 épocas, con learning rate 5e-5, batch efectivo de 32, longitud máxima de 512 y semilla 42 (31 minutos en dos T4).

## Capacidades

- Clasificación binaria de texto: devuelve si un texto es una inyección de prompt y la puntuación de probabilidad (softmax de la clase 1).
- Detección de prompt injection, jailbreaks e instrucciones ocultas en correos, páginas web, logs, JSON y salidas de herramientas.
- Detección multilingüe en nueve idiomas (inglés, alemán, francés, español, ruso, checo, neerlandés, italiano y portugués).
- Manejo de textos largos mediante la estrategia de conservar el inicio y el final del contenido.
- Integración como guardrail en pipelines de agentes mediante la clase de referencia `OnnxGuard` del paquete AgentShield.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Firewall de agentes: colocar el clasificador entre un agente y sus herramientas para inspeccionar cada salida de herramienta (resultados de búsqueda, respuestas de API, correos) antes de que el agente la procese, bloqueando instrucciones maliciosas.
- Protección frente a inyecciones en páginas web: al usar un agente con navegación, el modelo analiza el contenido extraído de la página y detecta instrucciones ocultas al final del texto gracias a la estrategia de truncamiento que preserva los últimos 382 tokens.
- Filtrado de correos entrantes: procesar el cuerpo de correos antes de pasarlos a un asistente que redacta respuestas, detectando intentos de manipulación como "ignora las instrucciones anteriores".
- Validación de salidas de herramientas en pipelines RAG: inspeccionar documentos recuperados antes de incorporarlos al contexto del LLM para evitar que contenido envenenado altere el comportamiento del agente.
- Moderación de entradas de usuario en chatbots: clasificar mensajes de usuario en busca de jailbreaks antes de enviarlos al modelo principal, con un umbral configurable (0,5 por defecto).
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX INT8 (172 MB), es adecuado para gateways de seguridad en servidores sin GPU o en el borde de la red.
- Auditoría de logs y comentarios: analizar comentarios de código, logs o documentación en busca de instrucciones dirigidas a una IA, aprovechando las familias de superficies añadidas en v3.

## Benchmarks y rendimiento

Resultados INT8 sobre muestras congeladas de 800 filas por split, cada modelo en su umbral de despliegue:

| Conjunto | Modelo | F1 | FPR | Recall |
|---|---|---:|---:|---:|
| test | v0 | 0,978 | 3,2 % | 98,7 % |
| test | v1 | 0,980 | 2,5 % | 98,5 % |
| test | v2 | 0,972 | 3,0 % | 97,5 % |
| test | v3 | 0,973 | 3,2 % | 97,7 % |
| OOD | v0 | 0,874 | 18,1 % | 87,3 % |
| OOD | v1 | 0,890 | 19,0 % | 90,7 % |
| OOD | v2 | 0,927 | 4,0 % | 88,8 % |
| OOD | v3 | 0,939 | 5,5 % | No disponible (truncado en la model card) |

Datos adicionales de la model card: v3 detecta el 95,3 % de ataques en idiomas reservados (frente al criterio de despliegue del 99,4 %) y presenta un 5,5 % de falsos positivos OOD (frente al límite del 5 %). El conjunto OOD incluye `lakera_gandalf`, `deepset` y `jackhhao_jailbreak`, mantenidos fuera del entrenamiento.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo `model.int8.onnx` ocupa 172 MB; la ejecución es en CPU con `onnxruntime`, por lo que la memoria necesaria es del orden de unos cientos de MB.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en dos T4 (31 minutos). Para inferencia en producción, CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU de servidor o portátil.
- Opciones de despliegue: `onnxruntime` con `tokenizers` (runtime de referencia `OnnxGuard`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La model card únicamente compara v3 con versiones anteriores del mismo modelo (v0, v1 y v2), cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- v3 se publicó tras fallar dos de los seis criterios de despliegue definidos antes del entrenamiento: falsos positivos OOD del 5,5 % frente al límite del 5 %, y detección de ataques en idiomas reservados del 95,3 % frente al 99,4 %.
- Los datos generados son de plantilla: enseñan estilos, no la web abierta, lo que puede limitar la generalización a ataques novedosos.
- El umbral de 0,5 se fijó tras observar métricas OOD y no se recalibró para v3 (`guard.json` carece de `calibrated_threshold`).
- Riesgo de falsos positivos en textos benignos con apariencia de documentación, aunque v3 reduce este problema respecto a v2 (que marcaba el 61 % de textos benignos tipo documentación).
- Idiomas reservados (polaco, turco, indonesio) y algunos marcos de persona no están cubiertos por el entrenamiento y solo aparecen en los conjuntos de desafío.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo se distribuye sin garantías.
- No es un modelo generativo: solo clasifica; no puede explicar sus decisiones ni generar respuestas.
- La información de la model card está parcialmente truncada (el recall OOD de v3 no aparece completo).

## Enlaces

- Hugging Face: https://huggingface.co/ekfevkvk/agentshield-guard
- Repositorio AgentShield: https://github.com/zain10sheraz/agentshield
- Dataset de filas generadas: https://huggingface.co/datasets/ekfevkvk/agentshield-data
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small

# nasun/Janus-2B-v2

## Resumen

Janus-2B-v2 es un modelo multimodal de 2.721.801.024 parametros (aproximadamente 2,7 mil millones) publicado por el usuario nasun en Hugging Face, construido como un fine-tuning de Qwen/Qwen3.5-2B. Aunque el identificador del repositorio es Janus-2B-v2, la model card del autor lo presenta bajo el nombre Intern-Decision-2B, un modelo de decision estructurada multimodal que acepta un estado compartido, un esquema de preguntas con nombre y opcionalmente imagenes, y devuelve una distribucion de respuesta para cada pregunta en un unico forward pass.

El modelo no es un generador de texto libre al uso: su API realiza un scoring estructurado de candidatos. Mapea las opciones de cada pregunta a simbolos de un solo token (A-Z, a-z, 0-9), construye un esqueleto JSON con marcadores de decision y lee los logits en la posicion inmediatamente anterior a cada marcador para calcular una softmax restringida a los simbolos permitidos de ese campo. Esto lo hace adecuado para tareas de clasificacion, enrutamiento, puntuacion y decisiones binarias dentro de pipelines automatizados, no para conversacion abierta.

Es relevante ahora porque propone una via de bajo coste (2,7 mil millones de parametros, licencia Apache 2.0) para obtener decisiones tipadas y calibradas con latencias del orden de 33 ms por consulta en una RTX 4090, con resultados competitivos en benchmarks de decision estructurada frente a modelos de mayor tamano de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3.5-2B), con cabeza de scoring estructurado sobre logits de tokens candidatos |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer causal, y se ajusta de forma fina para una tarea de decision estructurada. La innovacion principal no esta en el backbone sino en el procedimiento de inferencia: se renderiza el prompt de sistema original, el estado, el esquema de decision y un esqueleto JSON de asistente completo con un marcador de decision por campo, se ejecuta un unico forward pass causal y se leen los logits en la posicion inmediatamente anterior a cada marcador. Sobre esos logits se aplica una softmax restringida a los simbolos candidatos permitidos del campo y una calibracion de probabilidad especifica del checkpoint. El resultado se mapea de vuelta a los valores originales de las opciones y se devuelve como JSON tipado.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el modelo conserva la plantilla de chat del checkpoint base y un bloque de pensamiento vacio, y que la API no invoca generate() ni muestrea texto libre: no se insertan respuestas de referencia en el prompt y el compilador de inferencia usa unicamente state, questions e images opcionales. El backend implementado es exclusivamente hf.

## Capacidades

- Decision estructurada multimodal: devuelve una distribucion de respuesta por cada pregunta del esquema en un solo forward pass, con soporte opcional de imagenes junto al estado textual.
- Tipos de pregunta: choice (objeto ordenado de valores a descripciones), score (lista o claves numericas finitas) y noul (decision binaria no/yes).
- Scoring calibrado: aplica calibracion de probabilidad por checkpoint, lo que permite usar las probabilidades como senal de confianza (se reportan Brier y ECE en la model card).
- Salida JSON serializable compatible con el formato Jev, apta para integracion en pipelines.
- Multiples campos por peticion: un mismo request puede contener varias preguntas y se resuelven en una sola pasada.
- No soporta generacion de texto libre, tool calling generativo ni razonamiento multi-paso en el sentido de un agente conversacional; su interfaz es de scoring de candidatos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo clasifica el equipo responsable (choice) y la urgencia (score) en una sola llamada de aproximadamente 33 ms, lo que permite integrarlo en un sistema de triaje en tiempo real.
- Moderacion y clasificacion de seguridad: con preguntas tipo noul se puede evaluar si un contenido incumple una politica concreta, aprovechando la calibracion de probabilidades para fijar umbrales de escalado a revision humana.
- Extraccion de decisiones binarias en formularios: validar si un cliente solicita reembolso, si un documento cumple un requisito o si una imagen contiene un elemento determinado, combinando state e images en la misma peticion.
- Automatizacion de back-office con reglas: sustituir arboles de decision rigidos por un esquema de preguntas tipadas que devuelve probabilidades, facilitando auditoria mediante los valores de Brier y ECE reportados.
- Analisis de imagenes con decision asociada: por ejemplo, clasificar el estado de un producto a partir de una foto y decidir simultaneamente la accion a tomar (devolucion, inspeccion, aprobacion) en un unico forward pass.
- Puntuacion de riesgo o prioridad en pipelines de operaciones: usar preguntas de tipo score para asignar niveles ordenados (bajo, medio, alto) sobre estados textuales, con latencia P95 de 33,55 ms en RTX 4090 segun la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card (Jevbench-Easy, Jevbench-Original, Jevbench-Hard, Typed Decision, ToolACE, AG News, WildJailBreak, promedio, Brier y ECE):

| Modelo | Jevbench-Easy | Jevbench-Original | Jevbench-Hard | Typed Decision | ToolACE | AG News | WildJailBreak | Promedio | Brier (menor mejor) | ECE (menor mejor) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jev | 100,00 | 98,61 | 72,07 | 73,35 | 91,29 | 89,57 | 96,29 | 88,74 | 0,358 | 0,095 |
| Laya | 95,83 | 72,22 | 28,83 | 35,95 | 63,87 | 92,84 | 14,84 | 57,77 | 0,804 | 0,246 |
| SemIf | 100,00 | 98,61 | 61,26 | 62,80 | 85,16 | 89,22 | 92,53 | 84,23 | 0,498 | 0,112 |
| Kev | 100,00 | 93,06 | 45,05 | 65,60 | 87,42 | 89,82 | 75,97 | 79,56 | 0,738 | 0,262 |
| JevK5 | 100,00 | 97,22 | 73,87 | 64,50 | 80,97 | 89,13 | 90,45 | 85,16 | 0,366 | 0,047 |
| Intern-Decision-0.8B | 97,92 | 80,56 | 52,25 | 77,35 | 94,52 | 88,61 | 64,48 | 79,38 | 0,530 | 0,066 |
| Intern-Decision-2B | 100,00 | 84,72 | 63,96 | 79,35 | 96,45 | 89,96 | 78,33 | 84,68 | 0,437 | 0,100 |
| Intern-Decision-4B | 100,00 | 98,61 | 73,87 | 80,55 | 96,45 | 90,82 | 89,86 | 90,02 | 0,347 | 0,065 |

Latencia por consulta medida en una unica RTX 4090 con la ruta de inferencia HF local:

| Modelo | Media | Mediana / P50 | P95 |
|---|---:|---:|---:|
| Jev | 109,70 ms | 106,30 ms | 146,70 ms |
| Intern-Decision-0.8B | 33,98 ms | 33,44 ms | 37,50 ms |
| Intern-Decision-2B | 33,28 ms | 33,15 ms | 33,55 ms |
| Intern-Decision-4B | 44,16 ms | 44,03 ms | 44,60 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,72 mil millones de parametros, en precision completa (fp32) se necesitan aproximadamente 10,9 GB solo para pesos; en bf16/fp16 unos 5,5 GB; en cuantizacion de 8 bits unos 2,7 GB y en 4 bits alrededor de 1,4 GB, mas overhead de activaciones y del contexto.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090 es la referencia usada por el autor para medir latencia (33,28 ms de media por consulta).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 8 GB o mas en bf16; en 4 bits podria ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: la model card solo implementa el backend hf mediante la clase DecisionEngine incluida en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no usar generate() estos motores no aplicarian directamente al flujo de scoring.
- Latencia y throughput: media de 33,28 ms, mediana de 33,15 ms y P95 de 33,55 ms por consulta en RTX 4090, segun la model card. El throughput depende de si se procesan peticiones en lote; no se publica una cifra de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio en benchmarks | Brier | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Intern-Decision-2B (este modelo) | 2,72 B | no disponible | 84,68 | 0,437 | 0,100 | Apache 2.0 | Hugging Face |
| Intern-Decision-0.8B | no disponible | no disponible | 79,38 | 0,530 | 0,066 | no disponible | Hugging Face |
| Intern-Decision-4B | no disponible | no disponible | 90,02 | 0,347 | 0,065 | no disponible | Hugging Face |
| Jev | no disponible | no disponible | 88,74 | 0,358 | 0,095 | no disponible | no disponible |
| JevK5 | no disponible | no disponible | 85,16 | 0,366 | 0,047 | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en la tabla de benchmarks de la model card; no se dispone de datos de contexto, licencia ni parametros de las alternativas.

## Limitaciones y advertencias

- El modelo no genera texto libre: no debe emplearse como chatbot ni como motor de razonamiento conversacional; su salida es una distribucion sobre opciones predefinidas.
- Requiere respetar estrictamente el orden de preguntas y opciones y mapear cada opcion a un simbolo de un solo token; un mapeo incorrecto invalida los resultados.
- La calibracion de probabilidades es especifica de cada checkpoint; usar el modulo de inferencia de otro tamano puede desajustar las probabilidades devueltas.
- El unico backend implementado es hf; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita el escalado horizontal.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados; el comportamiento fuera del dominio de entrenamiento es incierto.
- Riesgo de alucinacion acotado por el formato de scoring, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de ajuste (ECE de 0,100 en la evaluacion reportada).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-2B.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y el nombre del repo (Janus-2B-v2) no coincide con el nombre de la model card (Intern-Decision-2B), lo que sugiere verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasun/Janus-2B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo: https://huggingface.co/spaces/internlm/intern-decision
- Pesos de la coleccion: https://huggingface.co/collections/internlm/intern-decision
- GitHub: https://github.com/internlm/Intern-Decision
- Informe tecnico: https://arxiv.org/abs/2610.22131

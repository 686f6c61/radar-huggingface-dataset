# giux78/zagreus-3B-sft-v4-rl-tooluse-v3

## Resumen

zagreus-3B-sft-v4-rl-tooluse-v3 es un modelo de lenguaje de 3.075.098.624 parámetros (aproximadamente 3B) desarrollado por el usuario giux78, entrenado desde cero y afinado para uso de herramientas (tool use) y function calling en italiano e inglés. Se construye sobre el modelo base giux78/zagreus-3B-sft-v4-rl-tooluse, del que hereda la arquitectura y los pesos, y esta versión aplica una segunda ronda de aprendizaje por refuerzo (estilo GRPO) centrada en el comportamiento posterior a una llamada a herramienta.

El modelo aborda un problema concreto y poco tratado en modelos pequeños: qué ocurre después de invocar una herramienta. Los fallos típicos que el autor identifica en la versión anterior son totales mal calculados a partir de resultados de herramientas, elección o ordenación incorrecta de elementos de una lista devuelta, no actuar sobre la preferencia expresada por el usuario en el turno siguiente, repetir acciones ya completadas y rechazar preguntas ordinarias cuando hay herramientas disponibles. Cada uno de esos fallos se convierte en una familia de entrenamiento con su propio verificador.

Es relevante porque demuestra que el RL sobre trayectorias multi-turno con herramientas simuladas puede mejorar de forma medible el razonamiento sobre resultados y el seguimiento de instrucciones en un modelo de tan solo 3B parámetros. El autor advierte que la licencia y la receta final aún no están decididas y que la evaluación no está completa (BFCL, matemáticas y el test de agente retenido siguen en ejecución).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama-3 (cabeceras Llama-3, fin de turno con `<|eot_id|>`), base smollm3 |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (episodios de entrenamiento de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | no disponible (el autor indica que aún no está decidida) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 3B parámetros con cabeceras compatibles con Llama-3 y un token de fin de turno `<|eot_id|>`. Incorpora un conmutador de razonamiento (thinking) controlado desde el mensaje de sistema mediante los sufijos `/think` y `/no_think`, y una plantilla de chat que admite `enable_thinking=True` (por defecto desactivado) y el paso de herramientas mediante `tools=[...]`. Las llamadas se emiten como bloques `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, uno por llamada, y las llamadas previas pueden devolverse como `tool_calls` estructurados en mensajes del asistente.

El entrenamiento consistió en una fase de RL estilo GRPO con la herramienta palingenesis (`pgs rl`) sobre 8 dies de GPU AMD MI250X, partiendo del modelo v2. Se usaron 10.400 prompts (10% con thinking activado) y 200 pasos con learning rate 1e-6, 32 prompts × 8 muestras por paso, hasta 5 turnos y 4.096 tokens por episodio, pesos maestros en 32 bits publicados en bfloat16. Las nuevas familias de datos son episodios multi-turno contra herramientas simuladas: números extraídos de resultados de herramientas (1.200), elección u ordenación a partir de resultados (1.200), seguimiento de la acción/preferencia del usuario (1.200), preguntas ordinarias con herramientas presentes (1.200) y llamadas paralelas a herramientas distintas (600). Se conservan 5.200 filas de un solo turno de las familias de la v2 (llamada única, llamadas paralelas, no llamar, ninguna herramienta encaja, instrucciones verificables y matemáticas GSM8K). El sistema de recompensas asigna 0 a episodios cortados, llamadas mal formadas o ausencia de respuesta final, y penaliza bloques de líneas repetidos (bucles).

## Capacidades

- Generación de texto conversacional multi-turno en italiano e inglés.
- Function calling y tool use: llamada única, llamadas paralelas a la misma y a distintas herramientas, y decisión de no llamar cuando no procede.
- Razonamiento sobre resultados de herramientas: cálculo de totales a partir de valores devueltos, selección y ordenación de elementos de una lista de resultados.
- Seguimiento de instrucciones (instruction following) y seguimiento de la acción del usuario a lo largo de dos turnos.
- Modo thinking conmutable mediante `/think` y `/no_think` o `enable_thinking=True`.
- Razonamiento matemático básico (familia GSM8K en entrenamiento) y generación de código (sin familia dedicada).
- Soporte de agentes y razonamiento multi-paso con herramientas simuladas.
- Capacidades multilingües limitadas a italiano e inglés.

## Casos de uso

- Asistentes de atención al cliente con herramientas: el modelo puede consultar un pedido mediante una llamada a herramienta, extraer el importe devuelto y comunicar el total correcto al usuario, que es precisamente la familia "numbers from tool results" donde alcanza 100% pass@1 en el conjunto retenido.
- Agentes de reservas o compras: permite elegir el elemento correcto de una lista devuelta por una API (vuelos, productos, citas) y ordenar resultados según el criterio pedido, gracias a la familia "choosing from results" (59,5% pass@1 en retenido).
- Flujos multi-turno con preferencias del usuario: el modelo recuerda y aplica la elección expresada en el turno anterior (familia "follow-through", 89,9% pass@1), útil en asistentes de reembolsos o gestión de incidencias donde solo debe actuarse sobre el elemento nombrado.
- Orquestación de herramientas en pipelines de automatización: las llamadas paralelas a distintas herramientas en un solo turno (95,4% pass@1 en retenido) permiten consultar varias fuentes simultáneamente en un agente de investigación o monitorización.
- Chatbot con herramientas disponibles pero conversación general: la familia "ordinary questions with tools present" entrena al modelo a responder preguntas normales sin invocar herramientas ni recurrir a rechazos enlatados, adecuado para asistentes que combinan FAQ y acciones.
- Prototipado de agentes en hardware modesto: con 3B parámetros en bfloat16 (unos 6,7 GB de repo) puede ejecutarse en una sola GPU de consumo para experimentar con bucles de tool calling antes de escalar a modelos mayores.
- Evaluación de instrucciones estrictas: su rendimiento en IFEval (75,0 prompt-level strict) lo hace utilizable en tareas donde el formato de salida debe respetarse, como extracción estructurada o generación de informes con plantilla.

## Benchmarks y rendimiento

Evaluación con los mismos scripts para todos los modelos, decodificación greedy, una sola ejecución de entrenamiento (el autor no midió la variación entre ejecuciones).

| Test | v2 (base) | Este modelo |
|---|---:|---:|
| IFEval, prompt-level strict | 72,3 | 75,0 |
| IFEval, instruction-level loose | 83,0 | 83,9 |
| WorkBench | 19,6 | 22,8 |
| Suites internas de agente: inglés / italiano / v4 | 64,5 / 66,7 / 64,9 | 63,2 / 65,6 / 64,1 |
| MMLU / MMLU italiano (5-shot) | 55,1 / 51,5 | 55,2 / 51,6 |
| HellaSwag / italiano (acc_norm) | 66,4 / 60,8 | 66,6 / 60,9 |
| ARC-Challenge / italiano (acc_norm) | 47,0 / 46,2 | 47,4 / 45,3 |
| HumanEval / MBPP (pass@1) | 43,9 / 35,4 | 46,3 / 35,8 |

Familias retenidas del entrenamiento (pass@1 %, greedy, 64 filas cada una, mismo estilo que los datos de entrenamiento):

| Familia | v2 (inicio) | Este modelo |
|---|---:|---:|
| Elección a partir de resultados | 18,3 | 59,5 |
| Números a partir de resultados | 59,7 | 100,0 |
| Seguimiento de la acción | 80,8 | 89,9 |
| Llamada única a herramienta | 41,3 | 51,9 |
| Paralelo, herramientas distintas | 88,4 | 95,4 |
| Pregunta ordinaria con herramientas presentes | 75,5 | 75,2 |
| Sin llamada / ninguna herramienta encaja / paralelo (misma herramienta) | 82,1 / 98,6 / 93,9 | 78,1 / 98,6 / 95,2 |
| Instrucciones / matemáticas | 79,0 / 73,7 | 72,3 / 73,9 |

El autor advierte que estas filas provienen de los mismos generadores que los datos de entrenamiento, por lo que muestran aprendizaje y no mejora general. BFCL, las pruebas de matemáticas y el test de agente retenido aún no están publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,2 GB en bfloat16 (3.075 M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- GPU recomendadas: AMD MI250X (usada en entrenamiento), NVIDIA A100 o H100 para servicio de alta concurrencia; RTX 4090 o RTX 3090 para inferencia individual en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16; con cuantización a 8 bits o 4 bits cabría en GPUs de 6-8 GB, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers (referencia en la model card); vLLM, llama.cpp, Ollama o TGI son viables por ser un transformer denso tipo Llama-3, pero no están documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Idiomas |
|---|---|---|---|---|---|
| zagreus-3B-sft-v4-rl-tooluse-v3 | 3,07B | no disponible | Sí (con RL específico) | no disponible | it, en |
| SmolLM3 (familia base) | ~3B | no disponible en la información | No documentado aquí | no disponible | en (principalmente) |
| zagreus-3B-sft-v4-rl-tooluse (v2) | 3,07B | no disponible | Sí | no disponible | it, en |

La comparación cuantitativa con alternativas de terceros no está disponible en la información proporcionada; el autor solo compara contra su propia versión v2, sobre la que esta versión mejora en IFEval (+2,7 puntos prompt-level strict), WorkBench (+3,2) y HumanEval (+2,4), y empeora ligeramente en las suites internas de agente (entre −1,3 y −0,8 puntos).

## Limitaciones y advertencias

- Las suites internas de agente caen alrededor de 1 punto respecto a v2: el modelo decide mejor si llamar (+2 a +3 puntos) pero pregunta menos al usuario por información faltante (−1 a −5) y sus respuestas finales puntúan algo peor (−2 a −4).
- En WorkBench realiza más llamadas multi-paso pero alcanza el límite de pasos con más frecuencia (8% de tareas frente a 3% en v2).
- La familia "preguntas ordinarias con herramientas presentes" no mejoró en los datos de entrenamiento (75,5 → 75,2); no se sabe aún si disminuyeron los rechazos enlatados.
- No hay familia de entrenamiento dedicada a código: las respuestas largas de código pueden entrar en bucles.
- El modo thinking puede agotar el límite de longitud en problemas difíciles.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo de 3B entrenado con datos propios, cabe esperar conocimiento factual limitado (MMLU 55,2) y sesgos no evaluados.
- La licencia no está decidida, por lo que no puede confirmarse el uso comercial.
- La evaluación está incompleta (BFCL, matemáticas y test de agente retenido pendientes) y no se midió la variación entre ejecuciones de entrenamiento.
- Contexto máximo no documentado; los episodios de entrenamiento se limitaron a 4.096 tokens.
- Idiomas limitados a italiano e inglés; el rendimiento en castellano no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse-v3
- Modelo base (v2): https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse
- Repositorio de palingenesis (herramienta de RL): https://github.com/mii-llm/palingenesis

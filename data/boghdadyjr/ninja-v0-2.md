# BoghdadyJR/ninja-v0.2

## Resumen

Ninja v0.2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario BoghdadyJR. Se trata de un asistente bilingue ingles-arabe de 873 millones de parametros, disenado especificamente para dos escenarios: conversaciones de atencion al cliente con system prompts largos (2k-6k tokens) y uso de herramientas en multiples pasos (tool use / function calling). El modelo se obtuvo mediante destilacion on-policy desde un profesor Qwen de 27B ejecutado en FP8 por el autor.

La relevancia de este modelo radica en su especializacion: frente al modelo base, que obtiene un 8,7% de conversaciones completas correctas en ingles, Ninja v0.2 alcanza un 84,7%, superando incluso al profesor de 27B en ese idioma (70,7%). Ademas, reduce drasticamente el bucleo (looping) en las respuestas: de 583 respuestas bucleadas del modelo base a solo 17 en 600 chats de prueba.

Arquitectura transformer heredada de Qwen3.5, con 873.438.784 parametros totales, contexto de 32.768 tokens (segun la configuracion de despliegue recomendada) y licencia Apache 2.0. El repositorio incluye pesos en safetensors y una cuantizacion GGUF q8_0 de aproximadamente 830 MB, lo que permite ejecutarlo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, image-text-to-text) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM y llama.cpp) |
| Tipos de cuantizacion | GGUF q8_0 incluido en el repo; safetensors en precision original |
| Idiomas soportados | Ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Ninja v0.2 mantiene la arquitectura, la plantilla de chat y el formato de tool-call de Qwen3.5-0.8B. El modelo base es un transformer multimodal (pipeline image-text-to-text) de aproximadamente 0,87 mil millones de parametros. El ajuste fino se realizo mediante destilacion on-policy desde un profesor Qwen3.8-27B en FP8, ejecutado en GPU propia del autor.

Los datos de entrenamiento incluyen conversaciones completas de asistente corporativo (system prompts de 2k-6k tokens, 5-8 turnos, en ingles, arabe y mixto), una mayor variedad de tareas de agente y ejemplos disenados para reducir el bucleo. Segun la model card, los conjuntos de prueba publicos no comparten secuencias de 13 palabras con los datos de entrenamiento, y las peticiones de los tests internos no aparecen en el entrenamiento. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El modelo conserva la capacidad de desactivar el modo de razonamiento (thinking off), que es la configuracion usada en todas las evaluaciones reportadas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, arabe y conversaciones mixtas.
- Seguimiento de system prompts largos (2k-6k tokens) con reglas corporativas, hechos y politicas de escalado.
- Tool calling y function calling con el formato de Qwen3.5 (parser `qwen3_coder` en vLLM).
- Razonamiento agente en multiples pasos: reservas (hoteles, vuelos, restaurantes), gestion de calendario, mensajes, conversion de divisas, recuperacion de errores, calculo de gastos, actualizaciones de registros, pedidos de tienda, reembolsos y planes meteorologicos.
- Generalizacion a tipos de tarea no vistos en entrenamiento (citas medicas, prestamos de biblioteca, recetas de farmacia, triaje de tickets).
- Capacidades matematicas y de razonamiento basico (GSM8K 48,3; MATH-500 40,0).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no se detallan evaluaciones de vision en la model card.
- Modo de razonamiento desactivable mediante plantilla de chat (thinking off).
- Capacidad de refusals y escalados correctos en contexto de atencion al cliente.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de 5-8 turnos con system prompts de hasta 6k tokens que contienen hechos y reglas de la empresa. Su 84,7% de conversaciones completas correctas en ingles y 69,3% en arabe lo hacen adecuado para entornos donde la coherencia a lo largo de todo el dialogo es critica.
- Asistente corporativo bilingue: empresas con clientela en ingles y arabe pueden desplegar un unico modelo que mantiene el idioma de respuesta correcto y aplica las mismas reglas en ambos idiomas, con un 74,0% de exito en conversaciones mixtas.
- Agente de reservas: integrado con APIs de hoteles, vuelos y restaurantes mediante tool calling, con un 88,5% de exito en tareas de reserva en ingles y 83,5% en arabe. El formato de tool-call es compatible con vLLM y llama.cpp.
- Automatizacion de tareas administrativas: gestion de calendario, envio de mensajes, actualizaciones de registros y calculo de gastos, con un 69,0% de exito en tareas en ingles y 65,5% en arabe.
- Triaje y derivacion de tickets: el modelo puede clasificar y escalar consultas segun reglas corporativas, con capacidad de generalizacion a tipos de ticket no vistos en entrenamiento (62,5% en tareas unseen).
- Despliegue en entornos con recursos limitados: la cuantizacion GGUF q8_0 de aproximadamente 830 MB permite ejecutar el modelo en CPU de portatil mediante llama.cpp, adecuado para prototipos, demos o entornos sin GPU.
- Generacion de respuestas con formato estricto: con un 86,0% de cumplimiento de reglas en ingles y 84,0% en arabe en system prompts largos, puede usarse para generar respuestas que sigan plantillas y politicas definidas.

## Benchmarks y rendimiento

Resultados en benchmarks publicos (lm-evaluation-harness sobre vLLM, thinking off):

| Benchmark | Qwen3.5-0.8B (base) | Ninja v0.1 | Ninja v0.2 |
|---|---|---|---|
| IFEval | 51,9 | 52,7 | 52,1 |
| MMLU-Redux | 51,8 | 53,8 | 53,4 |
| ArabicMMLU | 38,8 | 43,4 | 44,5 |
| MMMLU (arabe) | 25,7 | 33,0 | 39,4 |
| MMLU-Pro | 32,1 | 27,2 | 29,7 |
| GSM8K | 50,2 | 41,2 | 48,3 |
| MATH-500 | 37,6 | 35,0 | 40,0 |

Evaluacion interna de conversaciones completas de asistente al cliente (150 chats por conjunto):

| Modelo | Ingles | Arabe | Mixto | Empresas no vistas |
|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 8,7 | 0,7 | 1,3 | 2,7 |
| Ninja v0.1 | 10,7 | 8,0 | 6,0 | 11,3 |
| Ninja v0.2 | 84,7 | 69,3 | 74,0 | 68,0 |
| Profesor 27B | 70,7 | 72,0 | 65,3 | 77,3 |

Evaluacion interna de agentes con herramientas (200 tareas por conjunto):

| Modelo | Booking EN | Booking AR | Booking unseen | Tasks EN | Tasks AR | Tasks unseen |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 12,0 | 10,5 | 9,0 | 35,5 | 22,5 | 34,0 |
| Ninja v0.1 | 83,0 | 87,5 | 55,0 | 39,0 | 26,5 | 39,5 |
| Ninja v0.2 | 88,5 | 83,5 | 67,0 | 69,0 | 65,5 | 62,5 |
| Profesor 27B | 87,0 | 87,5 | 78,0 | 81,5 | 84,0 | 93,5 |

BFCL (funcion calling publico): non-live 75,1 (base 48,0; v0.1 71,4); live 64,1 (base 56,0; v0.1 65,5).

Bucleo: 17 respuestas bucleadas en 600 chats (base: 583; v0.1: 370). En MMLU-Pro, 12,7% de respuestas bucleadas (base 6,6%; v0.1 17,2%); en MATH-500, 8,8% (base 7,6%; v0.1 24,0%).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en precision FP16 para los 873M de parametros, mas overhead de contexto. En la practica, cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.) para FP16; el modelo es sobradamente pequeno para A100 o H100, que quedarian infrautilizadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU mediante la cuantizacion GGUF q8_0 (~830 MB).
- Opciones de despliegue: vLLM (`vllm serve BoghdadyJR/ninja-v0.2 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser qwen3_coder`), llama.cpp (`llama-server -m ninja-v0.2-q8_0.gguf --jinja -c 32768 --chat-template-kwargs '{"enable_thinking": false}' --temp 0 --repeat-penalty 1.1`), Transformers (`AutoModelForImageTextToText` + `AutoProcessor`), y potencialmente Ollama o TGI al ser compatible con la arquitectura Qwen3.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (873M), se espera una latencia baja en GPU y throughput alto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ingles (chats) | Arabe (chats) | Tool calling (BFCL non-live) | Licencia |
|---|---|---|---|---|---|---|
| Ninja v0.2 | 873M | 32.768 | 84,7% | 69,3% | 75,1 | Apache 2.0 |
| Qwen3.5-0.8B (base) | 873M | no disponible | 8,7% | 0,7% | 48,0 | Apache 2.0 |
| Ninja v0.1 | 873M | no disponible | 10,7% | 8,0% | 71,4 | Apache 2.0 |
| Profesor Qwen3.8-27B | 27B | no disponible | 70,7% | 72,0% | no disponible | no disponible |

Ninja v0.2 supera al modelo base y a su version anterior en practicamente todas las metricas de conversacion y agentes, y supera al profesor de 27B en conversaciones en ingles y mixtas, aunque queda por debajo en arabe y en tareas unseen. Frente al modelo base, el coste es una ligera perdida en MMLU-Pro (-2,4) y GSM8K (-1,9).

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en MMLU-Pro (29,7 frente a 32,1) y GSM8K (48,3 frente a 50,2): el ajuste fino sacrifica parte del razonamiento general y matematico.
- Rendimiento inferior a Ninja v0.1 en seguimiento de reglas estrictas con prompts cortos (86,0% frente a 93,3% en ingles; 84,0% frente a 93,0% en arabe) e instrucciones dificiles (21,0% frente a 37,0%). Si priman las reglas estrictas, el autor recomienda probar v0.1.
- Bucleo residual: 12,7% de respuestas bucleadas en MMLU-Pro y 8,8% en MATH-500, superiores al modelo base (6,6% y 7,6%).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3.5, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo de 0,87B, la fiabilidad factica es limitada fuera de los dominios entrenados.
- Limitaciones de idioma: solo ingles y arabe; no se reporta soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-0.8B (enlace a la licencia en el repositorio de Qwen).
- Caveat para produccion: los conjuntos de prueba internos "in-family" comparten texto fijo de herramientas y system prompts con el entrenamiento; los conjuntos "unseen" son la mejor guia de uso real (68,0% en chats de empresas no vistas, 67,0% en reservas unseen, 62,5% en tareas unseen).
- El modelo no ha sido evaluado de forma independiente; todas las metricas provienen del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoghdadyJR/ninja-v0.2
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Version anterior Ninja v0.1: https://huggingface.co/BoghdadyJR/ninja

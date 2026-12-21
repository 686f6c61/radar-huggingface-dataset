# alvar-legaz/Alfa-1-0.5B-Instruct

## Resumen

Alfa 1 Instruct (0.5B) es la version de chat del modelo base Alfa 1, un modelo de lenguaje bilingue espanol/ingles de aproximadamente 520 millones de parametros preentrenado desde cero por Minaya Research. Esta orientado a seguir instrucciones, mantener conversaciones multi-turno, generar JSON y, de forma experimental, realizar llamadas a herramientas (tool calling).

Se distribuye bajo licencia Apache 2.0 en formato Transformers (safetensors, bf16) y en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M), lo que permite su despliegue en llama.cpp y en dispositivos de baja capacidad como una Raspberry Pi. Su relevancia radica en ser un modelo pequeno de codigo abierto con soporte nativo de espanol, entrenado especificamente con datos en castellano y con un modo de agente experimental documentado con metricas de fiabilidad.

El modelo cuenta con una ficha tecnica publicada en arXiv (2612.14880) y un informe en Zenodo, y esta disenado para escenarios donde el coste de inferencia y el tamano del modelo son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 519.691.776 (~520M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Alfa 1 Instruct se construye sobre el modelo base Alfa 1, un transformer de arquitectura tipo Llama con 519.691.776 parametros. El ajuste se realizo mediante fine-tuning completo (sin LoRA) sobre 110.061 ejemplos en espanol e ingles (102.055 para entrenamiento y 8.006 para validacion), cubriendo instrucciones generales, conversacion multi-turno, matematicas con razonamiento, programacion, extraccion de JSON, restricciones de formato, rechazos de seguridad, identidad y 1.121 trayectorias de agente.

Los hiperparametros del ajuste fueron: batch efectivo de 48, 2 epocas, tasa de aprendizaje de 2x10^-5 a 2x10^-6 con decaimiento coseno, 100 pasos de warm-up, precision bfloat16 y mascara de perdida aplicada unicamente al tramo `<ASSISTANT>...<FIN>`. El formato de conversacion utiliza las etiquetas `<USER>`, `<ASSISTANT>` y `<FIN>` como token de fin de turno, sin rol de sistema dedicado (las instrucciones de sistema se anteponen al primer mensaje del usuario).

## Capacidades

- Generacion de texto en espanol e ingles con seguimiento de instrucciones.
- Conversacion multi-turno con formato de chat propio (`<USER>` / `<ASSISTANT>` / `<FIN>`).
- Generacion de JSON y cumplimiento de restricciones de formato.
- Razonamiento matematico basico con cadenas de razonamiento.
- Programacion y extraccion de datos estructurados.
- Tool calling experimental en modo agente: el modelo emite llamadas estructuradas en JSON con las etiquetas `<tool>` y `<turno>`, entrenado con dos herramientas concretas (`buscar` y `calcular`).
- Rechazos de seguridad e identidad definida ("Alfa1, un modelo de lenguaje desarrollado por Minaya AI").
- No dispone de modo de pensamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Asistente conversacional en espanol para entornos con recursos limitados: el modelo cabe en cuantizacion Q4_K_M (329 MB) y puede ejecutarse en una Raspberry Pi, gestionando conversaciones multi-turno con el formato de chat integrado.
- Generacion y validacion de JSON en pipelines de datos: entrenado especificamente en extraccion de JSON y restricciones de formato, es adecuado para tareas de parseo estructurado en servidores de bajo coste.
- Calculo asistido mediante la herramienta `calcular`: en el test de ReAct con calculadora, el modelo alcanzo un 86,7% de acierto en 30 tareas, lo que lo hace util para operaciones aritmeticas delegadas.
- Prototipado de agentes de un solo paso: aunque el encadenamiento de herramientas no es fiable, las llamadas individuales funcionan razonablemente y permiten validar arquitecturas de agente antes de escalar a modelos mayores.
- Educacion y tutoria basica en espanol: el modelo produce respuestas en castellano con razonamiento matematico paso a paso, adecuado para entornos educativos con presupuesto de computo reducido.
- Despliegue en llama.cpp con API compatible con OpenAI: el servidor `llama-server` expone `/v1/chat/completions`, lo que permite integrarlo en aplicaciones existentes sin cambios de cliente.
- Clasificacion y etiquetado de texto bilingue: su tamano reducido y su soporte de espanol lo hacen util para tareas de procesamiento de lenguaje natural en lote.

## Benchmarks y rendimiento

| Modelo | Parametros | IFEval-es prompt / inst | MT-Bench ES / EN | belebele | arc | xnli | paws |
|---|:-:|:-:|:-:|--:|--:|--:|--:|
| **Alfa 1 Instruct** | **520M** | **0.202 / 0.326** | **1.66 / 1.68** | **27.3** | **25.2** | **42.7** | **46.8** |
| Control: Qwen2.5-0.5B + corpus propio | 500M | 0.233 / 0.362 | 1.91 / 3.06 | 39.9 | 23.3 | 43.0 | 50.0 |
| SmolLM2-360M-Instruct | 360M | 0.227 / 0.359 | 1.10 / no disponible | no disponible | no disponible | no disponible | no disponible |

Resultados de fiabilidad en modo agente (ReAct, herramientas `buscar` / `calcular`, medidos sobre un checkpoint SFT anterior de septiembre de 2026, no re-medidos en esta version):

| Tarea | n | Resultado |
|---|---|---|
| Solo calculadora | 30 | 86,7% correcto |
| Solo busqueda | 30 | 66,7% respondido (no verificado automaticamente), 20,0% abstencion, 13,3% formato roto |
| Busqueda y calculo | 27 | 0% correcto, 74,1% abstencion, 14,8% formato roto, 11,1% incorrecto |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,04 GB en bf16/F16, 554 MB en Q8_0 y 329 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) para las cuantizaciones GGUF; en bf16 se recomienda una GPU con 4 GB o mas.
- Cabe en GPU consumer y en dispositivos de muy baja capacidad: la cuantizacion Q4_K_M esta pensada para Raspberry Pi.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, Transformers (Python) y text-generation-inference (etiqueta `text-generation-inference` en el Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados de generacion: `temperature 0.3`, `top_k 30`, `repeat_penalty 1.3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-es (prompt/inst) | MT-Bench ES/EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alfa 1 Instruct | 520M | No disponible | 0.202 / 0.326 | 1.66 / 1.68 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-0.5B + corpus propio (control) | 500M | No disponible | 0.233 / 0.362 | 1.91 / 3.06 | Apache 2.0 (Qwen2.5) | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible | 0.227 / 0.359 | 1.10 / no disponible | Apache 2.0 | Hugging Face |

Alfa 1 Instruct obtiene resultados inferiores al control de Qwen2.5-0.5B ajustado con el mismo corpus en IFEval-es, MT-Bench y belebele, pero supera a SmolLM2-360M-Instruct en IFEval-es y MT-Bench en espanol. El contexto de los modelos comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de agente (tool calling) es experimental: el encadenamiento de herramientas no funciona (0% de acierto en tareas que requieren `buscar` y `calcular`), con alta tasa de abstencion (74,1%). No debe usarse como agente autonomo multi-paso.
- La fiabilidad del tool calling decae con herramientas distintas de `buscar` y `calcular`, que fueron las unicas utilizadas en el entrenamiento.
- El modo agente requiere prompts en bruto (`/completion`) y no funciona a traves de la API de herramientas de `llama-server`.
- Los resultados de ReAct se midieron sobre un checkpoint SFT anterior (septiembre de 2026) y no se han re-medido en esta version.
- Riesgo de alucinacion: el modelo esta entrenado para abstenerse cuando la informacion recuperada no basta, pero al ser un modelo de 520M la fiabilidad factual es limitada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo espanol e ingles; no se documenta soporte para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Alfa 1.
- El modelo se identifica como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI", nombre anterior de Minaya Research.
- No hay datos publicados sobre longitud de contexto, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Modelo base: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Technical report (arXiv): https://arxiv.org/abs/2612.14880
- Zenodo: https://doi.org/10.5281/zenodo.24859023

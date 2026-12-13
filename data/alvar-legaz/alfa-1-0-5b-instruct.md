# alvar-legaz/Alfa-1-0.5B-Instruct

## Resumen

Alfa 1 Instruct (0.5B) es la version conversacional, con un modo experimental de tool calling, de Alfa 1, un modelo de lenguaje bilingue castellano/ingles de aproximadamente 520 millones de parametros entrenado desde cero por Minaya Research (anteriormente Minaya AI). El modelo parte de una base propia (Alfa-1-0.5B) y se ha ajustado mediante SFT completo para seguir instrucciones, mantener conversaciones multi-turno, producir JSON y, de forma experimental, emitir llamadas a herramientas.

Se trata de un modelo deliberadamente pequeno, orientado a despliegue en dispositivos de bajos recursos (incluida una Raspberry Pi con la cuantizacion Q4_K_M de 329 MB) y a entornos donde el idioma principal es el castellano. La arquitectura es de tipo Llama (transformers densos), con pesos en safetensors (bf16) y versiones GGUF F16, Q8_0 y Q4_K_M para llama.cpp. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual reside en cubrir el nicho de modelos muy pequenos con soporte nativo de castellano y un formato de conversacion propio y sencillo, a costa de un rendimiento que, segun los datos publicados por el propio autor, queda por debajo de alternativas como Qwen2.5-0.5B ajustado sobre el mismo corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 519.691.776 (~520M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | castellano (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso con arquitectura de la familia Llama, con 519.691.776 parametros en bf16 segun los safetensors publicados. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa. El modelo base Alfa-1-0.5B fue preentrenado desde cero por Minaya Research; no se detalla el volumen de tokens ni la composicion del corpus de preentrenamiento.

El ajuste instructivo consistio en un SFT completo (sin LoRA) sobre 110.061 ejemplos en castellano e ingles (102.055 de entrenamiento y 8.006 de validacion), que cubren instrucciones generales, conversacion multi-turno, matematicas con razonamiento, programacion, extraccion de JSON, restricciones de formato, rechazos de seguridad, identidad y 1.121 trayectorias de agente. Los hiperparametros fueron: batch efectivo de 48, 2 epocas, learning rate de 2e-5 a 2e-6 con decaimiento coseno, 100 pasos de warm-up, precision bfloat16 y mascara de perdida aplicada solo al tramo `<ASSISTANT>...<FIN>`. No se menciona uso de RLHF ni DPO.

Una innovacion destacable es su formato de conversacion propio: no existe rol de sistema dedicado, las instrucciones de sistema se anteponen al primer mensaje de usuario y el token de fin de turno es `<FIN>`. El template de chat va embebido en los GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en castellano e ingles.
- Seguimiento de instrucciones y respeto de restricciones de formato.
- Produccion de JSON y extraccion de datos estructurados.
- Razonamiento matematico basico con cadenas de razonamiento.
- Generacion de codigo y respuesta a preguntas de programacion.
- Tool calling experimental: emision de llamadas estructuradas en JSON con el formato `<tool>{"name": ..., "arguments": {...}}</tool>`.
- Soporte de agentes limitado: el autor reporta que las llamadas unicas funcionan razonablemente, pero el encadenamiento de herramientas falla (0% de exito en tareas que requieren dos herramientas).
- Capacidades multilingues limitadas a castellano e ingles.
- Rechazos de seguridad entrenados explicitamente.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en castellano para dispositivos de bajos recursos: el modelo cabe en 329 MB con Q4_K_M y puede ejecutarse en una Raspberry Pi mediante llama.cpp, lo que lo hace adecuado para asistentes locales sin conexion.
- Clasificacion y extraccion de JSON en pipelines: su entrenamiento especifico en extraccion de JSON y restricciones de formato permite usarlo como paso de estructuración de texto libre en flujos ETL.
- Generacion de respuestas en aplicaciones de atencion al cliente de dominio acotado: con prompts de sistema antepuestos al primer mensaje, puede gestionar conversaciones multi-turno simples; conviene limitar el alcance por su tamano.
- Calculo asistido con herramienta: el modo de tool calling con `calcular` alcanzo un 86,7% de acierto en 30 tareas de calculadora, por lo que puede integrarse en asistentes que deleguen operaciones aritmeticas a una herramienta externa.
- Prototipado rapido y educacion: al ser un modelo pequeno, entrenado desde cero y con licencia Apache 2.0, sirve para experimentar con fine-tuning, formatos de chat y evaluacion de modelos en castellano.
- Filtrado y etiquetado de texto en ingles y castellano: puede emplearse para tareas de clasificacion ligera o generacion de etiquetas en servidores sin GPU dedicada.
- Pruebas de integracion con llama.cpp y servidores compatibles con OpenAI: el modelo expone un endpoint `/v1/chat/completions` via `llama-server`, util para validar infraestructura antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Alfa 1 Instruct con modelos de tamano similar. IFEval-es se expresa como fraccion correcta (por prompt y por instruccion, criterio estricto); MT-Bench en escala 1-10 con juez local; Spanish Bench en porcentaje.

| Modelo | Parametros | IFEval-es prompt / inst | MT-Bench ES / EN | belebele | arc | xnli | paws |
|---|:-:|:-:|:-:|--:|--:|--:|--:|
| Alfa 1 Instruct | 520M | 0.202 / 0.326 | 1.66 / 1.68 | 27.3 | 25.2 | 42.7 | 46.8 |
| Control: Qwen2.5-0.5B + corpus propio | 500M | 0.233 / 0.362 | 1.91 / 3.06 | 39.9 | 23.3 | 43.0 | 50.0 |
| SmolLM2-360M-Instruct | 360M | 0.227 / 0.359 | 1.10 / 3.01 | 23.7 | 22.3 | 35.3 | 56.4 |
| Pythia-410m + Tulu v2 | 410M | 0.118 / 0.217 | 1.12 / 1.76 | 22.7 | 21.0 | 37.2 | 53.1 |

Resultados del modo agente (ReAct, herramientas `buscar` y `calcular`, medidos sobre un checkpoint SFT anterior de septiembre de 2026, no re-medidos en esta release):

| Tarea | n | Resultado |
|---|---|---|
| Solo calculadora | 30 | 86,7% correcto |
| Solo busqueda | 30 | 66,7% respondido (sin verificacion automatica), 20,0% abstenido, 13,3% formato roto |
| Busqueda y calculo | 27 | 0% correcto, 74,1% abstenido, 14,8% formato roto, 11,1% incorrecto |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en bf16/F16, unos 0,6 GB en Q8_0 y unos 0,35 GB en Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3060, RTX 4090, etc.), y en dispositivos tipo Raspberry Pi con Q4_K_M.
- Opciones de despliegue: transformers (Python), llama.cpp (`llama-server`), Ollama (con el Modelfile incluido en la model card), text-generation-inference (tag `text-generation-inference`) y cualquier cliente compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados de generacion: temperature 0.3, top_k 30, repeat_penalty 1.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-es (prompt/inst) | MT-Bench ES/EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alfa 1 Instruct | 520M | no disponible | 0.202 / 0.326 | 1.66 / 1.68 | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-0.5B (ajustado sobre el mismo corpus) | 500M | no disponible en esta ficha | 0.233 / 0.362 | 1.91 / 3.06 | Apache 2.0 (modelo base Qwen2.5) | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | 0.227 / 0.359 | 1.10 / 3.01 | Apache 2.0 | Hugging Face |
| Pythia-410m + Tulu v2 | 410M | no disponible en esta ficha | 0.118 / 0.217 | 1.12 / 1.76 | Apache 2.0 (Pythia) | Hugging Face |

En los datos publicados, Alfa 1 Instruct supera a SmolLM2-360M-Instruct y a Pythia-410m + Tulu v2 en IFEval-es y en MT-Bench en castellano, pero queda por debajo del control Qwen2.5-0.5B ajustado sobre el mismo corpus en la mayoria de metricas, incluida belebele (27,3 frente a 39,9).

## Limitaciones y advertencias

- Rendimiento general modesto: con 520M de parametros, la calidad conversacional y de razonamiento es limitada; MT-Bench en castellano se situa en 1,66 sobre 10.
- Tool calling no fiable en cadenas: el encadenamiento de dos herramientas obtuvo 0% de exito en las pruebas del autor; no debe usarse como agente autonomo multi-step.
- Entrenado solo con dos herramientas (`buscar` y `calcular`); la fiabilidad cae con herramientas distintas.
- El modo de agente se usa con prompts en crudo (`/completion`), no a traves de la API de herramientas de llama-server.
- Riesgo de alucinacion: el propio prompt de entrenamiento incluye instrucciones para abstenerse en lugar de inventar, lo que sugiere que la alucinacion es un problema conocido; no hay evaluacion de factualidad publicada.
- Cobertura linguistica limitada a castellano e ingles; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada; conviene validar el comportamiento en conversaciones largas antes de produccion.
- Los resultados del modo agente proceden de un checkpoint anterior y no se han re-medido en esta release.
- Identidad del modelo: se presenta como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI", nombre anterior de Minaya Research.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Modelo base: https://huggingface.co/alvar-legaz/Alfa-1-0.5B

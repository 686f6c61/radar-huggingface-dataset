# Abhi2129/niyam-qwen3-1.7b-mlx-4bit

## Resumen

Niyam es un ajuste fino de Qwen3-1.7B orientado a responder preguntas sobre las Master Directions del Banco de la Reserva de la India (RBI) con citas verificables a los pasajes recuperados. Lo desarrolla Abhi2129 y se distribuye en formato MLX cuantizado a 4 bits (4,5 bits por peso, aproximadamente), pensado para ejecutarse en Apple Silicon mediante `mlx_lm`.

El problema que aborda es el de la respuesta regulada con trazabilidad: el modelo recibe una pregunta junto con los cinco pasajes recuperados por un sistema RAG y debe devolver una respuesta breve que cite el pasaje como `[n]`, o bien la negativa exacta "Not found in the provided RBI directions." cuando los pasajes no contienen la respuesta. Con 1.700 millones de parámetros y una ventana de contexto heredada de la familia Qwen3, el modelo es lo bastante pequeño para correr en local, lo que resulta relevante para entornos financieros con restricciones de confidencialidad de datos.

El ajuste se realizó con LoRA (rango 16, aproximadamente el 1,0 % de los parámetros) sobre 336 ejemplos sintéticos y verificados construidos a partir de 70 Master Directions del RBI, entrenado en un Apple M5 con MLX. En la evaluación con 174 preguntas retenidas y Qwen3-8B como juez, el modelo mejora la fidelidad a las citas del 83,0 % al 94,5 % y la tasa de rechazo de preguntas fuera de alcance del 85 % al 100 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptada con LoRA y cuantizada a 4 bits para MLX |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); LoRA de rango 16, ~1,0 % de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de la configuracion del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | 4 bits (4,5 bits por peso), formato MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |
| Tamano del repositorio | 1,0 GB |
| Libreria | MLX (`mlx_lm`) |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA de rango 16 aplicado a todas las proyecciones de atencion y MLP, lo que representa aproximadamente el 1,0 % de los parametros. Los pesos finales se exportan cuantizados a 4 bits para MLX (4,5 bits por peso), con un tamano de repositorio de 1,0 GB.

El conjunto de entrenamiento consta de 336 ejemplos sinteticos y verificados de pregunta-respuesta, generados a partir de 70 Master Directions del RBI. Cada ejemplo empareja una pregunta con los cinco parrafos recuperados de mayor relevancia, y el objetivo es una respuesta corta que cita el parrafo como `[n]`, o la negativa exacta "Not found in the provided RBI directions." cuando los pasajes no responden a la pregunta. El entrenamiento se ejecuto en un Apple M5 con MLX y el checkpoint se selecciono por perdida de validacion. No se menciona el uso de RLHF ni DPO.

La evaluacion retenida emplea 174 preguntas: 154 procedentes de Master Directions no vistas durante el entrenamiento y 20 fuera de alcance, con los mismos pasajes recuperados para todos los sistemas y Qwen3-8B como juez.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre normativa del RBI.
- Respuestas con citas explicitas al pasaje recuperado en formato `[n]`.
- Rechazo controlado de preguntas fuera de alcance mediante la frase exacta "Not found in the provided RBI directions.".
- Integracion en pipelines RAG donde el contexto se inyecta como pasajes numerados en el prompt.
- Copia literal de cifras regulatorias (tipos, umbrales, plazos) presente en los pasajes, con cierta perdida de precision asociada a la cuantizacion (89,7 % en bf16 frente a 75,9 % en la build de 4 bits).
- Modo de razonamiento desactivable: la model card indica usar `enable_thinking=False`, lo que implica que el modelo base dispone de etiquetas think.
- No se documenta soporte de tool calling, vision, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Copiloto de cumplimiento regulatorio interno: para responder consultas de analistas sobre circulares del RBI, inyectando los cinco pasajes recuperados y obteniendo respuestas con cita verificable `[n]`, lo que permite al revisor abrir directamente el parrafo fuente.
- Atencion al cliente en banca sobre normativa publicada: el modelo puede responder preguntas frecuentes de clientes sobre plazos, requisitos y tipos citando el texto oficial, con rechazo explicito cuando la consulta queda fuera de las direcciones indexadas.
- Automatizacion de revision documental: para contrastar clausulas de contratos o politicas internas con las Master Directions recuperadas, obteniendo referencias al parrafo aplicable.
- Despliegue local en portatiles Apple Silicon: con 1,0 GB de pesos en 4 bits, es viable ejecutarlo en un Mac con `mlx_lm` sin GPU de datacenter, util en equipos con restricciones de confidencialidad.
- Evaluacion de fidelidad de sistemas RAG: el modelo sirve como componente de referencia para medir si el retriever aporta pasajes que realmente contienen la respuesta (los falsos rechazos pasan del 0,6 % al 5,8 % frente al base).
- Prototipado de asistentes regulatorios por pais: la arquitectura entra dentro de un dominio pequeño (336 ejemplos, 70 documentos), lo que permite replicar el patron de fine-tune con LoRA para otras autoridades financieras en un equipo con recursos limitados.
- Filtro de preguntas fuera de alcance: el 100 % de acierto en rechazo de las 20 preguntas fuera de alcance lo hace adecuado como capa previa que evita respuestas especulativas en un chatbot regulatorio.

## Benchmarks y rendimiento

Evaluacion retenida con 174 preguntas (154 de direcciones no vistas en entrenamiento, 20 fuera de alcance), mismos pasajes recuperados para todos los sistemas y Qwen3-8B como juez:

| Metrica | Base Qwen3-1.7B + RAG | Niyam (fine-tuned) + RAG |
|---|---|---|
| Correctas | 79,9 % | 84,7 % |
| Fieles a los pasajes citados | 83,0 % | 94,5 % |
| Rechaza preguntas fuera de alcance | 85 % | 100 % |
| Cifras copiadas exactamente | 86,2 % | 89,7 % |
| Falsos rechazos en preguntas respondibles | 0,6 % | 5,8 % |

Comparativa entre la build de 4 bits MLX y el modelo en bf16 segun la model card:

| Metrica (build vs bf16) | Valor |
|---|---|
| Correccion juzgada | 86,4 % (empate con bf16) |
| Fidelidad | 95,3 % (empate con bf16) |
| Cifras copiadas exactamente | 75,9 % (4 bits) frente a 89,7 % (bf16) |
| Latencia | la mitad frente a bf16 |

No hay resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Pesos en 4 bits MLX con 1,0 GB de repositorio; el pico de memoria de inferencia depende de la longitud de prompt y generacion, y no esta cuantificado en la informacion proporcionada.
- Ejecucion prevista mediante `mlx_lm` en hardware Apple Silicon; la model card indica que el entrenamiento se hizo en un Apple M5.
- Cabe en equipos de consumo con memoria unificada Apple (Mac con Apple Silicon); no se proporcionan cifras de VRAM para GPU NVIDIA en este formato.
- Opciones de despliegue: `mlx_lm` (load/generate) es el unico runtime documentado; vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato MLX sin conversion previa.
- Latencia: la build de 4 bits reporta aproximadamente la mitad de latencia que la version bf16 en la evaluacion del autor, sin valores absolutos en milisegundos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Niyam (este modelo) | 1,7 B, LoRA rango 16 | No disponible | RAG con citas sobre RBI Master Directions | Apache 2.0 | Hugging Face, formato MLX 4 bits |
| Qwen/Qwen3-1.7B (base) | 1,7 B | No disponible | Modelo generalista de texto y razonamiento | Apache 2.0 | Hugging Face, safetensors |
| Base Qwen3-1.7B + RAG (linea base de la evaluacion) | 1,7 B | No disponible | RAG sin ajuste; 79,9 % correctas, 83,0 % fieles | Apache 2.0 | Referencia en la evaluacion del autor |

No se dispone de comparativas con otros modelos especializados en normativa financiera india en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas deben verificarse contra el texto citado del RBI.
- Tendencia a afirmar cifras sin copiarlas exactamente en la build de 4 bits: 75,9 % frente al 89,7 % en bf16, lo que es critico en un dominio con umbrales y plazos regulatorios.
- Falsos rechazos del 5,8 % en preguntas respondibles, frente al 0,6 % del base: el modelo puede negarse a responder aunque los pasajes contengan la respuesta.
- Entrenado exclusivamente en ingles; no hay soporte documentado para hindi ni otras lenguas indias.
- Conjunto de entrenamiento pequeno (336 ejemplos, 70 documentos): la cobertura de las Master Directions del RBI es parcial y el comportamiento fuera de las direcciones indexadas depende enteramente de la cadena de rechazo.
- Requiere seguir el formato de prompt del proyecto (system prompt mas pasajes numerados) y usar `enable_thinking=False`; no se garantiza el mismo rendimiento fuera de ese formato.
- El recuento de parametros aparece marcado como no verificado por Hugging Face en el repositorio.
- Sesgos demograficos o sociolinguisticos no evaluados en la informacion disponible.
- Riesgo de alucinacion mitigado, pero no eliminado, por el prompt RAG y la instruccion de citar; el autor solo reporta resultados con Qwen3-8B como juez y una unica evaluacion retenida.
- La cuantizacion a 4 bits esta pensada para MLX y Apple Silicon, lo que limita el despliegue en infraestructura NVIDIA sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhi2129/niyam-qwen3-1.7b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (codigo, pipeline de datos, prompts y evaluacion completa): https://github.com/Abhinav73888/niyam-rbi-regulatory-copilot

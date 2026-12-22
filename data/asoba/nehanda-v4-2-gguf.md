# asoba/nehanda-v4.2-GGUF

## Resumen

Nehanda-v4.2-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo asoba/nehanda-v4.2-27b, un modelo de lenguaje causal de 27.320.697.856 parametros orientado a la sintesis de evidencia mediante RAG. Lo desarrolla el usuario asoba y esta disenado para leer registros de fuentes clasificadas por credibilidad y producir una tesis factica que corrige premisas falsas, pondera las fuentes segun su fiabilidad, preserva los conflictos no resueltos y declara explicitamente cuando las fuentes no contienen la respuesta.

El modelo deriva de huihui-ai/Huihui-Qwen3.8-27B-abliterated y se entreno con un curriculum QLoRA de cinco etapas (SFT y DPO) con el adaptador fusionado. Su rasgo diferencial es la disciplina epistemica: separa lo conocido, lo inferido y lo desconocido, evita inventar citas, fechas o estadisticas y cita los titulos de las fuentes entre corchetes. Esta exportacion es solo de texto, sin proyector de vision, y esta pensada para despliegue local en una unica GPU mediante llama.cpp y su servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo de lenguaje causal, GGUF) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en las etapas 1, 2 y 5; 4.096 tokens en las etapas 3 y 4; en inferencia se recomienda `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant); el repo incluye tambien Q3_K_L y otros ficheros |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (exportado con `save_pretrained_gguf(..., "q4_k_m")` de Unsloth) |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje causal de 27B parametros derivado de Huihui-Qwen3.8-27B-abliterated, es decir, una base con el comportamiento de rechazo atenuado mediante abliteracion. Sobre esa base se aplico un curriculum QLoRA en cinco etapas que combina SFT y DPO, y cuyo adaptador se fusiono posteriormente en el checkpoint de 16 bits. Las etapas 1, 2 y 5 se entrenaron con secuencias de hasta 2.048 tokens y las etapas 3 y 4 con hasta 4.096 tokens.

El modelo se entreno con un formato de texto plano `### Task / ### Response`, sin plantilla de chat y sin token BOS. La exportacion GGUF se genero desde el checkpoint fusionado de 16 bits con la herramienta de Unsloth. Una innovacion destacable es el diseno epistemico: el entrenamiento refuerza la correccion de premisas falsas, la ponderacion de fuentes por credibilidad y la preservacion explicita de conflictos entre fuentes, en lugar de forzar una respuesta unica. La model card menciona etiquetas think para el modo de razonamiento, que se desactiva con `--chat-template-kwargs '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto y sintesis de informacion con estructura de tesis factica.
- Disciplina epistemica: distingue lo conocido, lo inferido y lo desconocido, y corrige premisas falsas antes de responder.
- Sintesis RAG ponderada por credibilidad: prioriza evidencia mas fuerte, conserva conflictos y cita titulos de fuentes entre corchetes.
- Redaccion de respuestas con citas inline y abstenccion cuando las fuentes no contienen la respuesta.
- Modo de razonamiento controlable mediante la etiqueta think (desactivable en servidor o por peticion).
- Compatibilidad con la API de OpenAI (endpoints de Completions y Chat Completions) a traves de llama.cpp.
- No incluye vision: la exportacion es solo de texto y carece de proyector visual.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Sintesis de investigacion profunda: el modelo lee articulos de noticias clasificados por credibilidad y datos economicos para producir una tesis factica, corrigiendo premisas erroneas del usuario y citando los titulos de las fuentes.
- Sistemas RAG autocontenidos: al ejecutarse localmente con llama.cpp, permite servir un pipeline de recuperacion y sintesis en una unica maquina sin enviar datos a terceros.
- Analisis de informes con conflictos: cuando dos fuentes discrepan en cifras o conclusiones, el modelo presenta ambas posiciones con su peso de credibilidad en lugar de elegir una.
- Asistentes de investigacion regulatoria o financiera: la disciplina epistemica y la abstenccion ante informacion ausente reducen el riesgo de inventar fechas, estadisticas o citas.
- Despliegue soberano en estaciones de trabajo: pensado para una GPU de estacion de trabajo o maquina de memoria unificada, con el operador manteniendo el control de los datos.
- Evaluacion y prototipado de tecnicas epistemica: investigadores pueden probar el modelo abliterado para estudiar comportamiento de rechazo y correccion de premisas.
- Integracion en clientes propios: los clientes Zorora y PVInsight lo consumen via Chat Completions con temperatura 0,1, 1.024 tokens maximos y razonamiento desactivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (4 bits) sobre 27B parametros, el peso ocupa del orden de 16-17 GB; con Q3_K_L, algo menos. El repo completo ocupa 32,9 GB porque incluye varias cuantizaciones.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, A6000) o superior; A100/H100 para mayor margen y contexto. El autor indica que esta pensado para una unica GPU de estacion de trabajo o una maquina de memoria unificada.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con Q4_K_M y `-ngl 99`; si falta VRAM, reducir `-ngl` para descargar capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Jan y Ollama (`ollama run hf.co/asoba/nehanda-v4.2-27b-gguf:Q4_K_M`). Para pesos completos, el repositorio original con Transformers o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto practico: el autor recomienda `-c 8192` para dejar espacio a las fuentes clasificadas mas una respuesta de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda-v4.2-27B-GGUF | 27B | 4.096 en entrenamiento; 8.192 recomendado en inferencia | Sintesis RAG epistemica, abliterado | apache-2.0 | GGUF en el Hub; original 16 bits en asoba/nehanda-v4.2-27b |
| Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | Base Qwen3.8 abliterada | no disponible | Hub (huihui-ai) |
| Qwen3.8-27B (base original) | 27B | no disponible | Modelo generalista | no disponible | Hub |

La comparativa se limita a la linea de ascendencia documentada; no se dispone de datos de rendimiento para comparar puntuaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento cuantitativo frente a otros modelos no esta verificado.
- El modelo se entreno con un formato `### Task / ### Response` sin plantilla de chat ni token BOS; usar el endpoint de Chat Completions puede alejarse del formato de entrenamiento y degradar la calidad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint de 16 bits; para evaluaciones sensibles conviene usar el modelo original.
- Es una exportacion solo de texto: no hay soporte de vision ni de audio.
- El contexto de entrenamiento es corto (2.048-4.096 tokens); entradas RAG muy largas pueden exceder lo visto durante el entrenamiento aunque el servidor admita `-c 8192`.
- Al estar construido sobre una base abliterada, el comportamiento de rechazo esta atenuado; el operador debe aplicar sus propias salvaguardas para uso en produccion.
- Riesgo de alucinacion: aunque el entrenamiento refuerza la abstenccion y la cita de fuentes, no hay garantia de que no se inventen datos en entradas ambiguas.
- Idiomas soportados no disponibles; no hay confirmacion de cobertura multilingue.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones de la base abliterada y del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4.2-27b-gguf
- Modelo base (16 bits): https://huggingface.co/asoba/nehanda-v4.2-27b
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Seccion Design Choice del modelo original: https://huggingface.co/asoba/nehanda-v4.2-27b#design-choice-abliterated-base

# 96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT

## Resumen

Qwen3-1.7B-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por 96kevinli29 en colaboracion con la Sea-Fill Community. El modelo se entrena sobre soluciones matematicas generadas por Qwen3-8B en modo thinking, con el objetivo de servir como punto de partida para un proceso posterior de destilacion on-policy desde ese mismo profesor. Toda la cadena de post-entrenamiento proviene, por tanto, de un unico modelo docente de 8.000 millones de parametros.

El modelo resuelve problemas de matematicas razonando dentro de un bloque de etiquetas think y emitiendo la respuesta final dentro de `\boxed{}`. Con 2.031.739.904 parametros reales (segun safetensors) y una ventana de contexto que el autor ejemplifica en 32.768 tokens, esta pensado especificamente para investigacion sobre destilacion y razonamiento de cadena larga en modelos pequenos, no como asistente generalista.

Su relevancia actual radica en que documenta de forma reproducible un pipeline de destilacion a pequena escala: primero SFT sobre soluciones del profesor y despues destilacion on-policy, con evaluacion estricta en GSM8K, AMC23 y BBH. La licencia Apache 2.0 y el formato estandar de transformers facilitan su reutilizacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de uso con vLLM del autor) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con 2.031.739.904 parametros. Sobre esa base se aplica un ajuste fino supervisado de parametros completos (full-parameter SFT) durante 2 epocas, con learning rate 2e-5 y scheduler coseno. El conjunto de entrenamiento consta de 5.878 soluciones correctas escritas por Qwen3-8B en modo thinking para esos mismos 5.878 problemas: por cada problema se toma la solucion correcta mas corta que cierra su razonamiento y cabe en 4.096 tokens (4.909 problemas), mas la segunda mas corta para 969 de ellos, con una media de 2.180 tokens. No se reporta RLHF ni DPO en esta etapa; el proposito declarado es ensenar el formato de pensamiento (cerrar el razonamiento y encajonar la respuesta) y servir de punto de partida para la destilacion on-policy desde Qwen3-8B.

El formato de entrenamiento usa la plantilla de chat de Qwen: el turno del asistente es un bloque de etiquetas think seguido de la solucion final, y se anade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}.". El token de fin de secuencia se fija a `<|im_end|>`. Como innovacion metodologica destaca la integracion en un pipeline de destilacion on-policy a pequena escala, con un unico profesor (Qwen3-8B) para todo el post-entrenamiento y una evaluacion con criterio estricto (la respuesta debe terminar, cerrar el bloque de razonamiento y dar la respuesta correcta).

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking, con respuesta final en `\boxed{}`.
- Razonamiento de cadena larga (long-CoT) con presupuestos de hasta 30.720 tokens de salida en los ejemplos del autor.
- Resolucion de problemas aritmeticos y algebraicos de competicion (GSM8K, AMC23) y tareas de razonamiento algoritmico (BBH: counting objects, word sorting, Dyck languages).
- Capacidad multilingue limitada: el modelo declara unicamente ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas.
- No dispone de vision ni audio.
- Modo thinking activado por formato de prompt, no conmutable por parametro explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre destilacion on-policy: el modelo es explicitamente el punto de partida del pipeline que genera Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT; se usaria como inicializacion del estudiante antes de la fase on-policy.
- Experimentos de long-CoT en modelos pequenos: permite estudiar como un modelo de 2.000 millones de parametros gestiona presupuestos de 8.000 a 30.000 tokens de razonamiento antes de responder.
- Evaluacion de formato de razonamiento: util para medir si un modelo cierra correctamente su bloque de pensamiento y emite la respuesta en `\boxed{}` bajo puntuacion estricta.
- Generacion de soluciones matematicas de referencia: con temperatura 0.6, top_p 0.95 y top_k 20 puede producir cadenas de solucion para problemas de tipo GSM8K o AMC23 en entornos de investigacion.
- Baseline en comparativas de destilacion: sirve como referencia SFT frente al modelo destilado final en GSM8K, AMC23 y BBH.
- Reproduccion de pipelines de entrenamiento: al documentarse datos, hiperparametros y formato de prompt, se puede replicar el SFT con otros profesores o tamanos de estudiante.
- Estudio de limites de presupuesto de tokens: util para analizar cuantos problemas dificiles agotan el presupuesto antes de responder, una limitacion declarada por el autor.

## Benchmarks y rendimiento

Resultados en modo thinking con temperatura 0.6 y puntuacion estricta. Celdas en pass@1 / pass@120 en % para GSM8K y AMC23, y pass@1 / pass@8 para BBH. Presupuesto de respuesta de 30.720 tokens en AMC23 y AIME 2026, y 8.192 en GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno).

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-Qwen3-8B-SFT (este modelo) | 56,6 / 97,5 | 21,3 / 62,5 | 20,9 / 38,1 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT | 78,4 / 96,5 | 37,7 / 72,5 | 29,4 / 40,9 |

El SFT mejora BBH pass@1 (20,9 frente a 14,1 del base) pero empeora GSM8K y AMC23 respecto al base; el modelo destilado posterior supera a ambos en las tres tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.031.739.904 parametros, en bf16/fp16 se requieren aproximadamente 4,1 GB solo para pesos, mas cache KV; el repo ocupa 4,1 GB. En cuantizacion de 8 bits rondaria 2,1 GB y en 4 bits unos 1,1 GB, aunque no se publican artefactos GGUF ni cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con contexto moderado; A100 o H100 para contextos largos de 32.768 tokens y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, especialmente con contexto reducido.
- Opciones de despliegue: vLLM (ejemplo oficial del autor con max_model_len=32768), transformers, y text-generation-inference segun los tags del repo. No se documenta soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Qwen3-8B-SFT | 2.031.739.904 | 32.768 | 56,6 | 21,3 | apache-2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1.700 millones (nominal) | no disponible | 59,8 | 26,8 | apache-2.0 | Hugging Face |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT | 2.031.739.904 | 32.768 | 78,4 | 37,7 | no disponible | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso de herramientas.
- No es un asistente generalista: su uso previsto es la investigacion en destilacion y razonamiento, no atencion al cliente ni generacion de codigo.
- En modelos pequenos con salidas largas, algunas respuestas a problemas dificiles agotan el presupuesto de tokens antes de dar la respuesta, lo que cuenta como fallo en la evaluacion estricta.
- Riesgo de alucinacion en razonamientos largos no cuantificado en la informacion disponible.
- Idioma limitado al ingles; no se garantiza un rendimiento equivalente en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El rendimiento en GSM8K y AMC23 es inferior al del modelo base, por lo que no debe adoptarse como sustituto directo del base en tareas de matematicas sin la fase de destilacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT
- Modelo destilado derivado: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Organizacion Qwen: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Dataset citado (DAPO-Math-17k): https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k

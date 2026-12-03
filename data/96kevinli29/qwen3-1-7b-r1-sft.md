# 96kevinli29/Qwen3-1.7B-R1-SFT

## Resumen

Qwen3-1.7B-R1-SFT es un ajuste fino de Qwen/Qwen3-1.7B-Base sobre soluciones matematicas generadas por DeepSeek-R1. Lo desarrollan Hongyang Li y la comunidad Sea-Fill, y su proposito no es ser un modelo final de produccion sino un punto de partida para destilacion on-policy: ensena al modelo pequeno el formato de razonamiento largo (bloque think seguido de respuesta final en `\boxed{}`) antes de que otro modelo mayor lo refine.

El modelo resuelve un problema concreto de los pipelines de destilacion: un modelo base de 1.700 millones de parametros no produce de forma fiable el formato de cadena de pensamiento que necesita un destilador para puntuar y filtrar trayectorias. Este SFT de parametros completos, dos epocas y learning rate 2e-5 cosine impone ese formato con solo 5.878 soluciones matematicas filtradas por calidad.

Arquitectura transformer densa heredada de Qwen3, con 2.031.739.904 parametros reales (safetensors) y ventana de contexto de 32.768 tokens segun el ejemplo de uso con vLLM. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable. Es relevante ahora porque documenta una receta reproducible de destilacion a pequena escala con evaluacion pass@k honesta, incluida la comparacion contra el modelo destilado que se deriva de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con modo de razonamiento largo |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de vLLM de la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en precision original) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de la familia Qwen3. El ajuste es un SFT de parametros completos durante 2 epocas con learning rate 2e-5 y schedule cosine. El dataset son 5.878 soluciones matematicas escritas por DeepSeek-R1, seleccionadas de un subconjunto de 45.000 ejemplos de OpenR1-Math-220k filtrado por calidad, tomando solo soluciones de como maximo 2.048 tokens (media de 1.527 tokens). El token de fin de secuencia se fija en `<|im_end|>`.

La innovacion tecnica no esta en la arquitectura sino en el formato: se usa la plantilla de chat de Qwen y el turno del asistente se estructura como etiquetas think con el razonamiento, cierre de las mismas, y despues la solucion final. El sufijo de prompt es "Please reason step by step, and put your final answer within \boxed{}.". Este formato ensena al modelo a cerrar el razonamiento y emitir una respuesta en caja, lo que es requisito para que el destilador on-policy posterior pueda verificar respuestas de forma automatica. No se reporta RLHF ni DPO en esta etapa.

## Capacidades

- Generacion de texto con razonamiento matematico paso a paso en modo thinking (bloque de razonamiento largo antes de la respuesta).
- Resolucion de problemas de matematicas de competicion con respuesta final formateada en `\boxed{}`.
- Cierre explicito del razonamiento: el modelo aprende a terminar el bloque think antes de responder, condicion necesaria para el scoring estricto.
- Generacion de cadenas de pensamiento largas (hasta 30.720 tokens en la evaluacion de AMC23 y AIME).
- Capacidad de servir como modelo profesor/estudiante en pipelines de destilacion on-policy.
- Soporte de tool calling / function calling: no disponible; la model card indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el razonamiento multi-paso se limita al dominio matematico.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking y formato de respuesta en caja; sin vision ni audio.

## Casos de uso

- Punto de partida para destilacion on-policy: se usa como modelo inicial que ya emite el formato think + `\boxed{}`, de modo que un destilador puede muestrear trayectorias validas y puntuarlas sin descartar la mayoria por formato incorrecto. Es exactamente el uso para el que se entreno.
- Generacion de datos sinteticos de razonamiento matematico: con temperatura 0.6, top_p 0.95 y top_k 20, el modelo produce soluciones paso a paso que pueden filtrarse por respuesta correcta para ampliar datasets de entrenamiento de modelos mayores.
- Evaluacion de recetas de SFT a pequena escala: al publicar pass@1 y pass@120 con scoring estricto, sirve como referencia reproducible para comparar hiperparametros de ajuste fino en modelos de 1-2B.
- Prototipado de tutores matematicos offline: en un entorno controlado y con problemas verificables, el modelo puede generar explicaciones paso a paso; su ventana de 32.768 tokens permite problemas con enunciados largos, aunque el alcance queda limitado a matematicas en ingles.
- Investigacion sobre longitud de cadena de pensamiento: el modelo permite estudiar como el presupuesto de tokens (8.192 frente a 30.720) afecta a la tasa de respuestas truncadas antes de la respuesta final en problemas dificiles.
- Base para experimentos de comparacion profesor-alumno: junto con Qwen3-1.7B-Qwen3-8B-OPD-Distill, permite medir la ganancia de la destilacion on-policy sobre el SFT inicial en GSM8K, AMC23 y BBH.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0.6, scoring estricto (la respuesta debe terminar, cerrar el bloque think y dar la respuesta correcta; un corte antes de la respuesta cuenta como fallo). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Celdas en pass@1 / pass@120 en porcentaje, estimador no sesgado.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-R1-SFT (este modelo) | 70,6 / 99,0 | 29,0 / 85,0 | 23,2 / 43,9 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill | 73,3 / 97,5 | 33,3 / 70,0 | 26,9 / 39,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-5 GB en FP16/BF16 para los 2.031.739.904 parametros mas overhead de KV cache; el repo ocupa 4,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100 o H100 para servir con vLLM a contexto completo de 32.768 tokens y lotes grandes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en 8 GB conviene cuantizar.
- Opciones de despliegue: vLLM es el recomendado por la model card (ejemplo con max_model_len=32768 y SamplingParams temperature 0.6, top_p 0.95, top_k 20, max_tokens 30720, stop `<|im_end|>` y `<|endoftext|>`); tambien es compatible con text-generation-inference y endpoints_compatible segun los tags; llama.cpp, Ollama y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste dominante sera la generacion de cadenas de hasta 30.720 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | BBH (pass@1) | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 1,7B | no disponible | 59,8 | 26,8 | 14,1 | apache-2.0 |
| Qwen3-1.7B-R1-SFT | 2,03B | 32.768 | 70,6 | 29,0 | 23,2 | apache-2.0 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill | no disponible | no disponible | 73,3 | 33,3 | 26,9 | no disponible |

El modelo mejora al base en GSM8K (+10,8 puntos de pass@1) y BBH (+9,1) con una perdida pequena en pass@120 de AMC23 (85,0 frente a 87,5). Frente al destilado posterior queda por detras en pass@1 pero conserva mayor cobertura en pass@120 en AMC23 y BBH, lo que refleja el compromiso tipico entre precision y diversidad de muestreo.

## Limitaciones y advertencias

- Entrenado exclusivamente en matematicas: no es un modelo de chat general y no debe usarse para conversacion abierta ni asistencia general.
- No esta ajustado para seguridad conversacional ni para uso de herramientas; no hay alineacion de seguridad reportada.
- Riesgo de alucinacion en razonamientos matematicos largos: el scoring estricto revela que algunas respuestas a problemas dificiles agotan el presupuesto de tokens antes de dar la respuesta, contandose como fallo.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Ventana de contexto de 32.768 tokens: las cadenas de razonamiento largas pueden consumir la mayor parte del presupuesto y dejar poco margen para el enunciado y la respuesta.
- Modelo pequeno (2,03B): el pass@1 en AMC23 (29,0) y BBH (23,2) es bajo en terminos absolutos, aunque alto en pass@120, lo que indica que resuelve problemas dificiles solo con muchos muestreos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta disenado ni validado para produccion; el autor lo presenta como punto de partida para destilacion.
- Fecha de creacion en el repositorio (2026-11-29) y citacion con ano 2026: verificar la version y el estado de mantenimiento antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-R1-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo destilado derivado: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen: https://huggingface.co/Qwen

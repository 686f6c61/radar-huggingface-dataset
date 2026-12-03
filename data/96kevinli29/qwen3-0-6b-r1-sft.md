# 96kevinli29/Qwen3-0.6B-R1-SFT

## Resumen

Qwen3-0.6B-R1-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen3-0.6B-Base, desarrollado por Hongyang Li junto con la comunidad Sea-Fill. El modelo se entrena sobre 5.878 soluciones matematicas generadas por DeepSeek-R1, extraidas de un subconjunto filtrado por calidad de 45.000 ejemplos del dataset OpenR1-Math-220k. Su proposito principal es ensenar al modelo pequeno el formato de razonamiento largo (long chain-of-thought) con etiquetas think y respuesta final en `\boxed{}`, sirviendo como punto de partida para destilacion on-policy.

La relevancia de este modelo radica en su escala: con solo 751 millones de parametros, demuestra que es posible inducir capacidades de razonamiento matematico estructurado en modelos muy pequenos mediante SFT sobre trazas de un modelo mayor (DeepSeek-R1). El modelo base Qwen3-0.6B-Base parte de una arquitectura transformer densa de la familia Qwen3, y este ajuste anade la capacidad de generar cadenas de razonamiento extensas antes de emitir una respuesta final.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en experimentos de destilacion. Esta pensado exclusivamente para matematicas y razonamiento, no para conversacion general ni uso de herramientas, y su ventana de contexto practica en inferencia se configura en 32.768 tokens segun el ejemplo de uso con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer denso de la familia Qwen3 con 751 millones de parametros. Sobre esa base se realiza un ajuste fino de parametros completos (full-parameter SFT) durante 2 epocas con learning rate 2e-5 y scheduler coseno. Los datos de entrenamiento son 5.878 soluciones matematicas escritas por DeepSeek-R1, seleccionadas de un subconjunto de 45.000 ejemplos filtrados por calidad de OpenR1-Math-220k, restringiendo cada solucion a un maximo de 2.048 tokens (media de 1.527 tokens).

El objetivo del entrenamiento es ensenar el formato de pensamiento: el turno del asistente se estructura como etiquetas think que envuelven el razonamiento, seguidas de la solucion final. Se utiliza la plantilla de chat de Qwen y se anade un sufijo al prompt del usuario pidiendo razonamiento paso a paso y respuesta final dentro de `\boxed{}`. El token de fin de secuencia se fija a `<|im_end|>`. No se menciona uso de RLHF ni DPO en esta fase; el modelo es explicitamente un punto de partida para destilacion on-policy, que se materializa en el modelo derivado Qwen3-0.6B-Qwen3-8B-OPD-Distill.

## Capacidades

- Generacion de texto con razonamiento matematico paso a paso en formato long chain-of-thought.
- Modo de pensamiento explicito mediante etiquetas think, con cierre del razonamiento antes de la respuesta final.
- Respuesta final estructurada dentro de `\boxed{}`.
- Resolucion de problemas de aritmetica, algebra y competicion matematica (GSM8K, AMC23, BBH).
- Generacion de soluciones extensas de hasta 30.720 tokens en tareas de alta dificultad.
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen (uso no optimizado para chat general).
- No soporta tool calling ni function calling de forma nativa.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de soluciones matematicas paso a paso: el modelo produce cadenas de razonamiento largas y una respuesta final en `\boxed{}`, adecuado para generar datasets de entrenamiento o evaluar pipelines de razonamiento.
- Destilacion on-policy: sirve como modelo de partida para generar trayectorias que luego se destilan en modelos mayores o menores, tal como se documenta con Qwen3-0.6B-Qwen3-8B-OPD-Distill.
- Evaluacion de tecnicas de SFT en modelos pequenos: permite medir cuanto razonamiento matematico se puede inducir en 0,6B parametros con solo 5.878 ejemplos.
- Generacion de datos sinteticos de matematicas: util para crear pares problema-solucion con formato consistente y respuesta verificable.
- Investigacion en long chain-of-thought: su capacidad de generar hasta 30.720 tokens permite estudiar el efecto de presupuestos de razonamiento largos en modelos pequenos.
- Despliegue en entornos con recursos limitados: al tener 751 millones de parametros, puede ejecutarse en GPUs de consumo para experimentacion y prototipado.
- Benchmarking de razonamiento matematico: util como linea base ligera en comparaciones de GSM8K, AMC23 o BBH.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo thinking, temperatura 0,6, con puntuacion estricta (la respuesta debe terminar, cerrar el bloque think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en porcentaje.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-R1-SFT (este modelo) | 44,7 / 96,5 | 15,1 / 87,5 | 14,8 / 34,5 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill | 59,4 / 92,0 | 14,7 / 57,5 | 17,6 / 29,6 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 2-3 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 0,8 GB de pesos; en 4 bits: alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16 con contexto moderado; A100, H100 o RTX 4090 sobredimensionadas para este tamano, utiles solo para alto throughput.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: vLLM (documentado por el autor con `max_model_len=32768`), transformers, text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de contextos de hasta 30.720 tokens implica latencias altas en modelos pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia |
|---|---|---|---|---|---|
| Qwen3-0.6B-R1-SFT | 751 M | 32.768 | 44,7 | 15,1 | Apache 2.0 |
| Qwen3-0.6B-Base | 751 M | 32.768 | 9,1 | 4,7 | Apache 2.0 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill | 751 M | 32.768 | 59,4 | 14,7 | Apache 2.0 |

La comparativa se limita a los modelos reportados por el autor. No se dispone de datos de otros modelos de tamano similar (por ejemplo, variantes de 0,5B de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con matematicas; no esta ajustado para seguridad conversacional ni para uso de herramientas.
- Riesgo de alucinacion en problemas fuera del dominio matematico o en formatos no vistos durante el entrenamiento.
- En problemas dificiles, algunas respuestas agotan el presupuesto de tokens antes de cerrar el razonamiento y dar la respuesta, lo que se contabiliza como fallo en la evaluacion estricta.
- Soporte limitado al ingles; no se garantiza calidad en castellano u otros idiomas.
- El contexto practico de 32.768 tokens se configura en inferencia, pero el entrenamiento uso soluciones de hasta 2.048 tokens, por lo que el comportamiento en contextos muy largos no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con pocas descargas (91 en el momento de la consulta), lo que implica escasa validacion externa.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-R1-SFT
- Modelo derivado por destilacion on-policy: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen: https://huggingface.co/Qwen

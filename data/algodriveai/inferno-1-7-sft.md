# AlgoDriveAI/Inferno-1.7-SFT

## Resumen

Inferno-1.7-SFT es un modelo de lenguaje de 394 millones de parametros desarrollado por AlgoDriveAI, publicado como una release experimental de investigacion temprana. Se trata de un transformer de tipo Llama con atencion GQA (Grouped Query Attention), afinado mediante supervised fine-tuning (SFT) sobre 3.228 pares prompt-respuesta durante cinco epocas, seguido de una breve pasada de reinforcement learning. Su objetivo declarado es responder de forma directa a instrucciones, con enfasis en problemas matematicos de tipo word problem.

El modelo emplea un protocolo de prompt explicito: el encabezado `PROMPT:` seguido de un salto de linea y la pregunta, y la respuesta se lee tras el encabezado `OUTPUT:`. Soporta una ventana de contexto de 4.096 tokens, aunque el entrenamiento SFT se limito a 2.048 tokens. Su relevancia actual es limitada pero informativa: sirve como referencia de un modelo pequeno (sub-500M) entrenado especificamente para razonamiento matematico y respuesta directa, con resultados medidos y documentados de forma transparente en GSM8K (29,19% de precision estricta).

La licencia es Apache 2.0 y los pesos estan en formato safetensors, lo que facilita su inspeccion, reproduccion y uso como linea base en experimentos de fine-tuning o de evaluacion de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (Grouped Query Attention) |
| Parametros totales | 393.610.240 (~394M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrenamiento SFT limitado a 2.048) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia Llama, con atencion GQA para reducir el coste de la cache KV durante la inferencia. Con 393,6 millones de parametros, se situa en la categoria de modelos pequenos optimizados para despliegue en hardware modesto. La model card menciona una verificacion de cache KV en FP32 con una diferencia maxima de logits de `7.63e-05`, lo que sugiere que se realizo una comprobacion de consistencia numerica durante el entrenamiento SFT.

El entrenamiento consta de dos fases: primero un SFT sobre 3.228 pares prompt-respuesta durante cinco epocas con un limite de 2.048 tokens, y despues una pasada corta de reinforcement learning. El dataset citado en los metadatos es `openai/gsm8k`. No se especifica el numero total de tokens de entrenamiento, la composicion completa del dataset ni el algoritmo concreto de RL (PPO, DPO u otro). El protocolo de prompt `PROMPT:` / `OUTPUT:` indica que el modelo fue entrenado para producir respuestas directas sin cadena de pensamiento explicita, aunque en los ejemplos de matematicas se observa razonamiento paso a paso dentro de la respuesta.

## Capacidades

- Generacion de texto y respuesta directa a instrucciones mediante el protocolo `PROMPT:` / `OUTPUT:`.
- Resolucion de problemas matematicos de tipo word problem (aritmetica, porcentajes, division con redondeo, costes por unidades).
- Razonamiento logico simple (p. ej., ordenacion de objetos con restricciones).
- Escritura creativa breve (una frase evocadora, pasajes cortos).
- Generacion de codigo limitada: no se documenta soporte de tool calling ni function calling.
- Sin soporte documentado de agentes, multi-step reasoning estructurado, vision, audio ni modo thinking.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Evaluacion de modelos pequenos en investigacion: el modelo sirve como linea base reproducible para medir el efecto del SFT y del RL en tareas de matematicas y razonamiento con menos de 500M de parametros, gracias a sus resultados GSM8K documentados y a su licencia Apache 2.0.
- Fine-tuning adicional sobre dominios especificos: al ser un checkpoint de 394M en safetensors y con licencia permisiva, es adecuado como punto de partida para ajustes sobre datasets propios de matematicas escolares o tareas de respuesta directa en ingles.
- Generacion de respuestas cortas en entornos con recursos muy limitados: su tamano permite ejecutarlo en CPU o en GPU consumer de gama baja para prototipos de generacion de texto en ingles donde no se requiera alta precision.
- Experimentos de destilacion y comparacion de tecnicas de RL: la separacion entre la release SFT (step-505) y la pasada posterior de RL permite estudiar el impacto de cada fase sobre el rendimiento en GSM8K.
- Educacion e investigacion sobre evaluacion de benchmarks: el modelo documenta metricas estrictas y flexibles, intervalos de confianza y tasas de fallo de parseo, lo que lo convierte en un caso de estudio sobre como reportar resultados de forma rigurosa.
- Pruebas de integracion con transformers y text-generation-inference: al estar etiquetado como `endpoints_compatible` y `text-generation-inference`, puede usarse para validar pipelines de despliegue de modelos pequenos en infraestructura TGI.

## Benchmarks y rendimiento

Los resultados disponibles corresponden a la release SFT step-505 (antes de la pasada de RL), evaluados en zero-shot con generacion greedy sobre los 1.319 ejemplos de test de GSM8K y un presupuesto de hasta 2.048 tokens nuevos. La metrica estricta compara la ultima respuesta boxed tras el encabezado `OUTPUT:` con la referencia numerica normalizada.

| Metrica | Resultado |
|---|---:|
| Precision estricta (boxed answer) | 29,19% (385/1.319) |
| Intervalo de confianza al 95% | 26,7–31,6% |
| Precision flexible | 29,19% |
| Respuestas estrictas no parseadas | 13 |
| Encabezado OUTPUT ausente | 0 |
| Paradas por limite de tokens o contexto | 6 |

No se han publicado resultados de benchmarks para escritura creativa ni para razonamiento general en esta release. Tampoco hay datos de MMLU, HumanEval ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,8 GB para los pesos (394M parametros) mas la cache KV para 4.096 tokens; en la practica, menos de 2 GB en total.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,4 GB de pesos; en 4 bits, aproximadamente 0,2 GB (no se publican variantes cuantizadas oficiales, pero el modelo es compatible con cuantizacion via herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en GPUs de gama de entrada y en CPU para inferencia lenta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (estricto) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inferno-1.7-SFT | 394M | 4.096 | 29,19% | Apache 2.0 | Hugging Face |
| Alternativas de ~400M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de tamano similar, por lo que no es posible establecer una comparativa cuantitativa fiable. La comparativa cualitativa se limita a senalar que Inferno-1.7-SFT es un modelo sub-500M con licencia Apache 2.0 y resultados GSM8K publicados de forma transparente, lo que facilita su uso como linea base frente a otros modelos pequenos de la misma categoria.

## Limitaciones y advertencias

- Release experimental de investigacion temprana: el propio autor advierte de limitaciones importantes, incluyendo fallos al seguir instrucciones, texto incoherente y respuestas seguras con razonamiento o aritmetica erroneos.
- Riesgo de alucinacion: alto en tareas fuera del dominio de entrenamiento; se recomienda verificar independientemente cualquier salida importante.
- Precision en GSM8K del 29,19%: insuficiente para uso en produccion en tareas matematicas sin supervision humana.
- Solo ingles: no hay soporte multilingue documentado.
- Contexto efectivo limitado a 2.048 tokens durante el entrenamiento SFT, aunque la ventana declarada sea de 4.096; el rendimiento mas alla de 2.048 tokens no esta validado.
- Sin soporte documentado de tool calling, agentes, vision ni modo thinking.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantias de calidad desaconsejan su uso en produccion sin evaluacion previa.
- Los resultados de benchmarks corresponden a la release step-505 y no a la version final tras la pasada de RL; no se publican metricas de la version posterior.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT
- Release SFT step-505: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT/tree/eb59843b1167df4bbf235f968b81a8ee6a14836c
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Script de demo Gradio (referenciado en la model card): `inference/gradio_demo.py` dentro del repositorio del modelo

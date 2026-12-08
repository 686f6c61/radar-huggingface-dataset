# hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier

## Resumen

citeqa-qwen3-4b-grpo-h1-verifier es un modelo de generacion de texto de 4.022 millones de parametros derivado de Qwen3-4B, desarrollado por el usuario hksharma2004 para la competicion White Circle Halo. Su tarea especifica es la respuesta fundamentada en documentos (grounded question answering) con citas verificables: el modelo recibe un contexto documental y debe responder citando los pasajes exactos que sustentan cada afirmacion. El modelo se entrena mediante GRPO offline con la libreria Halo, partiendo del checkpoint SFT citeqa-qwen3-4b-sft y optimizando unicamente la recompensa de un verificador de citas.

Este checkpoint concreto es el brazo de comparacion del modelo presentado a la competicion (citeqa-qwen3-4b-grpo-h1-wc). Ambos comparten datos, hiperparametros y configuracion de entrenamiento (LoRA rank 32, 1 epoch, learning rate 1e-5, una H100 en Modal, 242 prompts); la unica diferencia es la funcion de recompensa, que aqui es exclusivamente el verificador de citas, mientras que el modelo enviado anade 0.5 veces la puntuacion de cinco politicas de White Circle. Su relevancia radica en que aisla el efecto del reward model sobre el comportamiento de citacion en pipelines RAG.

La licencia es Apache 2.0, el modelo esta pensado solo para ingles y su ventana de contexto hereda la de Qwen3-4B. No dispone de descargas ni likes en el momento de redactar esta ficha, y su publicacion es muy reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA rank 32 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre el checkpoint SFT citeqa-qwen3-4b-sft se aplica un ajuste fino con LoRA de rango 32 durante una epoca, con learning rate 1e-5, sobre un conjunto de 242 prompts. El entrenamiento emplea GRPO offline implementado en la libreria Halo, ejecutado en una unica GPU H100 en Modal.

La innovacion tecnica consiste en el diseno del reward: en este checkpoint la recompensa proviene exclusivamente del verificador de citas del dataset citeqa-grpo-h1-verifier, que evalua la validez de las citas emitidas y penaliza las citas alucinadas. El modelo presentado a la competicion combina esa misma recompensa con 0.5 veces la puntuacion de cinco politicas de White Circle, lo que permite medir de forma aislada la contribucion del termino adicional. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset SFT en la informacion disponible.

## Capacidades

- Generacion de texto con fundamentacion documental: responde preguntas usando exclusivamente el contexto proporcionado.
- Citacion verificable: emite referencias a pasajes concretos del documento fuente, con una tasa de citas alucinadas medida del 2,08 %.
- Respuesta a preguntas no respondibles: capacidad de rechazo cuando el contexto no contiene la respuesta (recall de rechazo del 83,33 %).
- Razonamiento y conocimiento general: puntuaciones de MMLU-Pro del 56,83 % y GSM8K del 92,11 %.
- Seguimiento de instrucciones: 81,22 % en IFEval.
- Tool calling / function calling: 92,67 % en BFCL.
- Multilingue: limitado a ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo responde consultas citando el fragmento exacto de la politica o manual que sustenta la respuesta, lo que permite auditar cada afirmacion y reduce el riesgo de respuestas inventadas en entornos regulados.
- Asistentes RAG en documentacion tecnica: integrado en un pipeline de recuperacion, genera respuestas con citas a los pasajes recuperados, y su baja tasa de citas alucinadas (2,08 %) lo hace adecuado para documentacion de producto o APIs donde una referencia incorrecta es costosa.
- Analisis de contratos y documentos legales: extrae respuestas con referencia al articulo o clausula concreta, facilitando la revision humana y el cumplimiento normativo.
- Busqueda empresarial con trazabilidad: en un buscador interno sobre wikis y repositorios, cada respuesta incluye la fuente exacta, lo que mejora la confianza del usuario y permite verificar rapidamente.
- Generacion de informes con evidencia: redacta resumenes de documentos largos adjuntando citas por afirmacion, util en investigacion y periodismo de datos.
- Evaluacion comparativa de politicas de recompensa: al ser el brazo de control de un experimento GRPO, sirve como referencia para estudiar como distintos rewards afectan a la calidad de las citas y al comportamiento de rechazo.
- Integracion en agentes con tool calling: su 92,67 % en BFCL permite combinarlo con herramientas externas en flujos multi-paso donde la respuesta final debe estar respaldada por fuentes.

## Benchmarks y rendimiento

Resultados sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento (split test de citeqa-eval), media de 3 semillas de evaluacion, con vLLM, temperatura 0,7, top_p 0,8 y top_k 20.

| Medida | SFT | Este modelo (reward verificador) | Modelo presentado (verificador + White Circle) |
|---|---|---|---|
| Grounded accuracy | 0,9198 | 0,9198 | 0,9228 |
| Citation validity | 0,9643 | 0,9648 | 0,9719 |
| Hallucinated citation rate | 0,0233 | 0,0208 | 0,0139 |
| Answerable accuracy | 0,9239 | 0,9348 | 0,9384 |
| Refusal recall | 0,8958 | 0,8333 | 0,8333 |
| IFEval (%) | 82,44 | 81,22 | 82,0 |
| MMLU-Pro (%) | 56,33 | 56,83 | 57,0 |
| GSM8K (%) | 92,44 | 92,11 | 92,67 |
| BFCL (%) | 93,0 | 92,67 | 92,67 |

El modelo presentado reduce la tasa de citas alucinadas en un tercio respecto a este checkpoint (de 2,08 % a 1,39 %) gracias al termino adicional de White Circle.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en FP16/BF16 para los 4.022 millones de parametros, mas memoria para el contexto y el KV cache; en cuantizacion de 8 bits rondaria 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para evaluacion a maxima precision y throughput; RTX 4090 o RTX 3090 suficientes para FP16 en un solo dispositivo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante), y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor) y text-generation-inference (tag text-generation-inference); no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-verifier | 4.022 M | no disponible | QA fundamentada con citas (GRPO, reward verificador) | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-grpo-h1-wc | 4.022 M | no disponible | QA fundamentada con citas (GRPO, reward verificador + White Circle) | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-sft | 4.022 M | no disponible | Checkpoint SFT base de ambos | no disponible | Hugging Face |
| Qwen3-4B | 4.022 M | no disponible | Modelo generalista base | Apache 2.0 | Hugging Face |

La comparacion con modelos de otros autores especializados en citacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano no esta respaldado.
- Riesgo de alucinacion persistente: aunque la tasa de citas alucinadas es baja (2,08 %), no es cero, y la grounded accuracy se queda en 0,9198, por lo que requiere supervision en entornos criticos.
- Recall de rechazo del 83,33 %: en aproximadamente una de cada seis preguntas no respondibles el modelo podria intentar responder en lugar de abstenerse.
- Regresion en algunas metricas frente al SFT: IFEval baja de 82,44 a 81,22 y GSM8K de 92,44 a 92,11, lo que sugiere un ligero coste en capacidades generales a cambio de la especializacion en citas.
- Entrenamiento muy acotado: 242 prompts y una sola epoca, lo que limita la generalizacion y hace que el comportamiento dependa fuertemente del formato de prompt del modelo presentado (documentado en su model card).
- Sin datos publicados de sesgos, contexto maximo efectivo ni cuantizaciones oficiales; el repositorio no incluye pesos GGUF.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con cero descargas, por lo que no hay evidencia de uso en produccion.
- Es un checkpoint de comparacion experimental, no un modelo final pensado para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier
- Modelo presentado a la competicion: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Checkpoint SFT base: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Dataset de recompensa del verificador: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-verifier
- Dataset de evaluacion: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Libreria Halo (GRPO offline): https://github.com/whitecircle/halo

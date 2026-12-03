# mikan-research/banking77-qwen3-0.6b-w4a16

## Resumen

banking77-qwen3-0.6b-w4a16 es un modelo de clasificación de intenciones para banca online, derivado de Qwen/Qwen3-0.6B mediante destilación desde Qwen3-30B-A3B y posterior cuantización a 4 bits. Lo desarrolla mikan-research dentro del proyecto Mikan, un pipeline abierto que enseña a un modelo pequeño una tarea estrecha a partir del comportamiento de un modelo grande y verifica de forma predeclarada que la calidad se mantiene. El modelo lee un mensaje corto de un cliente y devuelve una de las 77 etiquetas de intención del dataset Banking77 (por ejemplo, `card_arrival` o `pending_cash_withdrawal`).

La relevancia práctica está en el coste: con unos 751 millones de parámetros y un repo de 0,9 GB, sustituye a un modelo de 30 mil millones de parámetros para esta tarea concreta, con una precisión declarada de 85,0% frente al 85,6% del profesor. Según el autor, el coste por petición en servidor GPU es aproximadamente nueve veces menor, y el modelo cabe en hardware modesto.

Esta variante está pensada para servirse con vLLM en GPU mediante pesos cuantizados en formato compressed-tensors (GPTQ, W4A16, grupo de 128). El autor publica además variantes GGUF (para CPU y llama.cpp) y LoRA (adaptador sobre el modelo base), todas con la misma tarea y métricas comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning con LoRA fusionado y cuantizado GPTQ W4A16 |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso; el profesor Qwen3-30B-A3B sí es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | 4 bits de pesos, activaciones 16 bits (W4A16), group size 128, formato compressed-tensors; existe variante GGUF de 4 bits |
| Idiomas soportados | no disponible (los mensajes de Banking77 son en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM; variante separada en GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 0,6B parámetros. Sobre él se entrena un adaptador LoRA que luego se fusiona en los pesos base y se cuantiza a 4 bits con GPTQ (W4A16, grupo de 128) en formato compressed-tensors para servir con vLLM. La cuantización reduce el tamaño de 1,19 GB a 850 MB con una pérdida declarada de 0,6 puntos de precisión.

El entrenamiento es una destilación de una sola tarea: Qwen3-30B-A3B etiquetó 8.222 mensajes de clientes, y esas respuestas se usaron como objetivo para el modelo pequeño, sin anotación humana manual. Solo se entrena el adaptador LoRA, no el modelo completo, por lo que el proceso cabe en una GPU gratuita. La evaluación sigue una regla fijada de antemano: el estudiante aprueba si, con un 95% de confianza, no es más de 2 puntos menos preciso que el profesor. Ambos se evaluaron una sola vez sobre 3.080 mensajes con etiquetas verificadas por personas que ninguno había visto; el resultado fue 85,0% frente a 85,6%, por lo que el modelo pasa el criterio.

## Capacidades

- Clasificación de intenciones en banca online: asigna exactamente una de las 77 etiquetas de Banking77 a un mensaje de cliente.
- Generación de texto restringida a un conjunto cerrado de etiquetas mediante decodificación estructurada (`structured_outputs` con la lista de opciones).
- Desactivación del modo de razonamiento: el ejemplo de uso fija `enable_thinking: False` en el chat template, de modo que responde directamente con la etiqueta.
- Integración como API compatible con OpenAI a través de vLLM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general; el modelo está especializado en una única tarea.

## Casos de uso

- Enrutado de tickets en atención al cliente: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y el sistema lo deriva al equipo o al artículo de ayuda correspondiente, con un coste por petición muy inferior al de un modelo grande.
- Triaje previo a un LLM generativo: se usa como primer filtro barato que etiqueta la intención y solo los casos ambiguos pasan a un modelo mayor con generación libre.
- Clasificación por lotes de históricos de soporte: al ser pequeño y rápido en GPU, permite reprocesar grandes volúmenes de conversaciones archivadas para analítica de motivos de contacto.
- Despliegue on-premise en entornos bancarios regulados: al caber en hardware modesto y publicarse con licencia Apache 2.0, permite mantener el texto de los clientes dentro de la infraestructura propia.
- Automatización de respuestas autoservicio: la etiqueta predicha selecciona el flujo de FAQ o el formulario adecuado en una app bancaria.
- Evaluación de calidad de un pipeline de destilación: sirve como referencia reproducible (regla predeclarada, test de 3.080 ejemplos) para comparar variantes GGUF, LoRA y cuantizada en la misma tarea.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Intent classification | Banking77 (test) | Accuracy | 85,0 |

Referencia del profesor y de otras variantes según la model card: Qwen3-30B-A3B obtiene 85,6%; la variante GGUF, 84,9%; la variante LoRA, 85,6%. El autor indica además que estudiantes de 1,7B y 4B obtuvieron resultados similares en esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos cuantizados (850 MB) más overhead de KV cache y runtime de vLLM; con `--max-model-len 1024` el consumo adicional es reducido.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor no especifica modelos concretos. Para servir con vLLM se necesita una GPU compatible con CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM; para CPU o portátiles sin GPU existe la variante GGUF de 397 MB.
- Opciones de despliegue: vLLM (recomendado para esta variante), llama.cpp/Ollama con la variante GGUF, y transformers con el adaptador LoRA.
- Latencia y throughput: no disponibles; el autor solo afirma que el coste por petición es aproximadamente nueve veces menor que el del modelo grande en servidor GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Banking77 | Licencia | Formato |
|---|---|---|---|---|---|
| banking77-qwen3-0.6b-w4a16 (este) | 0,75B | no disponible | 85,0% | Apache 2.0 | safetensors 4-bit (vLLM) |
| banking77-qwen3-0.6b-gguf | 0,6B (base) | no disponible | 84,9% | Apache 2.0 | GGUF 4-bit (CPU) |
| banking77-qwen3-0.6b-lora | 0,6B + adaptador | no disponible | 85,6% | Apache 2.0 | adaptador LoRA (40 MB) |
| Qwen3-30B-A3B (profesor) | 30B (MoE) | no disponible | 85,6% | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: solo responde a las 77 intenciones de Banking77; fuera de ese dominio no es fiable.
- La precisión de 85,0% implica que aproximadamente 15 de cada 100 mensajes se clasifican mal; en producción conviene un umbral de confianza y una ruta de revisión humana.
- La métrica está declarada por el autor y marcada como no verificada; no hay evaluación independiente publicada.
- Riesgo de alucinación de etiquetas mitigado parcialmente por la decodificación restringida a la lista de 77 opciones, pero el uso sin esa restricción no está validado.
- Idioma: los datos de entrenamiento y evaluación son en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con etiquetas generadas por un modelo grande, puede heredar sus errores sistemáticos.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y del dataset Banking77.
- La variante cuantizada pierde 0,6 puntos de precisión frente a la LoRA sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-w4a16
- Variante GGUF: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-gguf
- Variante LoRA: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-lora
- Dataset de destilación: https://huggingface.co/datasets/mikan-research/banking77-distill
- Dataset original: https://huggingface.co/datasets/PolyAI/banking77
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Repositorio del proyecto Mikan: https://github.com/mikan-research/mikan
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Documentación de vLLM: https://docs.vllm.ai

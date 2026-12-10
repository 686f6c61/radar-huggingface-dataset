# isaiah-stamour/isaiah-mawai

## Resumen

Isaiah-mawai es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario isaiah-stamour en Hugging Face. Se trata de un modelo de generacion de texto de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) construido sobre la arquitectura Qwen2, derivado concretamente de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-7B-Instruct-bnb-4bit`). El autor lo desarrollo utilizando las herramientas de Unsloth y la libreria TRL de Hugging Face, que permiten entrenar aproximadamente el doble de rapido y con menor consumo de memoria que un flujo de entrenamiento convencional.

El modelo se distribuye con licencia Apache 2.0 y esta etiquetado exclusivamente para el idioma ingles. No se especifica en la model card el proposito concreto del ajuste fino, el conjunto de datos utilizado ni el procedimiento de entrenamiento mas alla de la mencion a Unsloth y TRL. El repositorio ocupa 15,2 GB y contiene pesos en formato safetensors compatibles con transformers y con text-generation-inference.

Su relevancia es limitada: se trata de un experimento de ajuste fino personal con muy poca traccion (66 descargas y ninguna interaccion en el momento de redactar esta ficha). Resulta util como ejemplo de flujo de trabajo con Unsloth sobre Qwen2.5, pero no constituye un modelo de referencia para produccion ni dispone de documentacion tecnica que permita evaluar su comportamiento diferencial respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba cuantizado en 4 bits con bitsandbytes; el repo distribuido contiene safetensors) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal, mecanismos de atencion con query/key/value bias, normalizacion RMSNorm y activacion SwiGLU, heredada directamente de Qwen2.5-7B-Instruct. El ajuste fino se realizo partiendo de la version del modelo base cuantizada en 4 bits publicada por Unsloth, lo que sugiere el uso de QLoRA o de tecnicas de entrenamiento con precision reducida para reducir los requisitos de memoria.

La model card unicamente indica que el entrenamiento se llevo a cabo con Unsloth y la libreria TRL de Hugging Face, y que el proceso fue aproximadamente el doble de rapido que un entrenamiento estandar. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni hiperparametros como la tasa de aprendizaje o el rango de LoRA. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones, en la medida en que el ajuste fino no las haya degradado (no documentado).
- Generacion de codigo y resolucion de problemas matematicos basicos, capacidades propias del modelo base.
- Soporte de tool calling y function calling: no documentado para este ajuste; el modelo base Qwen2.5 lo soporta, pero no hay confirmacion de que se conserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base es multilingue.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con ajuste fino: el modelo sirve como referencia para reproducir un flujo de entrenamiento con Unsloth y TRL sobre Qwen2.5-7B, comparando el resultado con el modelo base.
- Prototipado de chatbots en ingles: puede emplearse en entornos de desarrollo para validar interfaces conversacionales antes de migrar a un modelo con documentacion y soporte.
- Evaluacion comparativa de ajustes finos: util para estudiar como un fine-tuning ligero afecta a las capacidades del modelo base en tareas concretas.
- Generacion de texto asistida en ingles: redaccion de borradores y resumenes en contextos donde no se requiera garantia de calidad ni trazabilidad.
- Docencia y formacion: ejemplo practico de publicacion de un modelo ajustado en Hugging Face con licencia permisiva.
- Pruebas de integracion con transformers y text-generation-inference: el repositorio incluye la etiqueta endpoints_compatible, lo que permite desplegarlo en infraestructura de TGI para validar pipelines.
- Investigacion sobre cuantizacion: al derivar de un modelo base en 4 bits, permite estudiar el impacto de la cuantizacion en el ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15-16 GB para los 7,6 mil millones de parametros, mas el overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8-9 GB.
- VRAM estimada con cuantizacion de 4 bits: en torno a 4-5 GB, aunque no se distribuyen pesos GGUF en el repositorio.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o RTX 4080 (16 GB) con cuantizacion; en fp16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| isaiah-mawai | 7,6 B | no disponible | Apache 2.0 | Hugging Face (66 descargas) | Ajuste fino personal de Qwen2.5-7B-Instruct |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo base, documentacion completa y benchmarks publicos |
| Meta Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, Meta | Requiere aceptacion de licencia; no Apache 2.0 |
| Mistral 7B Instruct | 7,2 B | 32.000 tokens | Apache 2.0 | Hugging Face, Mistral AI | Alternativa europea con licencia permisiva |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se detalla el dataset de entrenamiento, los hiperparametros ni el objetivo del ajuste, lo que impide evaluar su calidad y sus sesgos.
- Riesgo de alucinacion: inherente a los modelos de 7 B y no cuantificado para este ajuste concreto.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar los sesgos del modelo base y del corpus de ajuste, desconocido.
- Limitacion idiomatica: la model card declara solo ingles, por lo que no se recomienda su uso en castellano ni en otros idiomas sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datos de ajuste, no documentados.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que el ajuste mejore al modelo base; podria incluso degradarlo.
- Traccion minima: 66 descargas y 0 likes, sin comunidad ni issues que permitan contrastar su comportamiento.
- Para produccion se recomienda partir del modelo base Qwen2.5-7B-Instruct, con documentacion, benchmarks y soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaiah-stamour/isaiah-mawai
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

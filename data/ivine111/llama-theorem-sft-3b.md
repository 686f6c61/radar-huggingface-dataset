# Ivine111/Llama-Theorem-SFT-3B

## Resumen

Llama-Theorem-SFT-3B es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario Ivine111 en Hugging Face. El modelo se distribuye como un merge de un adaptador LoRA sobre el modelo base instruct, lo que da como resultado un checkpoint completo de 3.212.749.824 parametros en formato safetensors. Su proposito declarado, a juzgar por el nombre, es el trabajo con teoremas y razonamiento formal, aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos del ajuste.

Se trata de un modelo de generacion de texto de la familia Llama 3.2, con arquitectura transformer decoder-only y licencia Llama 3.2. El repositorio ocupa 6,4 GB, coherente con pesos en bfloat16 para un modelo de 3B de parametros. Las descargas son modestas (243) y no tiene likes, lo que indica que es un experimento personal mas que un modelo con validacion comunitaria.

La relevancia de esta ficha es acotada: sirve para evaluar si este ajuste aporta algo sobre el Llama-3.2-3B-Instruct original en tareas de matematicas o razonamiento formal. Dado que no hay benchmarks publicados ni documentacion del proceso de entrenamiento, cualquier uso en produccion deberia ir precedido de una evaluacion propia contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-3.2-3B-Instruct soporta 131.072 tokens) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede cuantizar a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El modelo es un merge de LoRA sobre meta-llama/Llama-3.2-3B-Instruct. La arquitectura subyacente es la de Llama 3.2 3B: transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con un vocabulario de 128.256 tokens. El proceso de entrenamiento consistio en un ajuste fino supervisado (SFT) mediante LoRA y posterior fusion de los pesos del adaptador en el modelo base, segun indican las etiquetas del repositorio ("merged", "lora").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros del ajuste. La model card no incluye ninguna seccion de entrenamiento, evaluacion o limitaciones. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del merge de LoRA.

## Capacidades

- Generacion de texto conversacional en formato chat, gracias a la herencia del modelo instruct base y al uso de `apply_chat_template`.
- Razonamiento matematico y formal: el nombre del modelo sugiere un ajuste orientado a teoremas, pero no hay evidencia documentada de mejora sobre el base.
- Generacion de codigo: capacidad heredada de Llama 3.2 3B Instruct, no verificada en este ajuste.
- Soporte de tool calling: no documentado en la model card; el modelo base Llama 3.2 Instruct si lo soporta, pero se desconoce si el ajuste lo preserva.
- Capacidades multilingues: no documentadas; el modelo base soporta oficialmente ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo acepta plantillas de chat y puede desplegarse con transformers en pocas lineas, lo que lo hace util para experimentar con un 3B en local antes de escalar a modelos mayores.
- Experimentacion academica en razonamiento formal: si el ajuste SFT aporta algo en demostracion de teoremas, seria el escenario natural, aunque requiere validacion empirica contra el base.
- Generacion de codigo en entornos con recursos limitados: un 3B cuantizado a 4 bits cabe en GPUs de consumo y puede usarse para autocompletado o generacion de scripts en pipelines internos.
- Fine-tuning posterior: al ser un checkpoint completo en safetensors, sirve como punto de partida para nuevos ajustes LoRA sobre dominios especificos.
- Evaluacion comparativa de merges LoRA: util como caso de estudio de como un SFT ligero afecta al comportamiento de un modelo instruct pequeno.
- Despliegue en TGI o vLLM para pruebas de latencia: el repo incluye la etiqueta text-generation-inference y endpoints_compatible, por lo que puede servirse como endpoint compatible con la API de OpenAI.
- Educacion y demos: por su tamano, es adecuado para talleres donde se ensena a fusionar adaptadores LoRA y desplegar modelos en Hugging Face Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se compara con el modelo base.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o AWQ): alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para servir en bf16 con batches grandes; RTX 4090, RTX 3090 o L4 para inferencia en bf16 con batch pequeno.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits puede ejecutarse incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (referencia en la model card), vLLM, TGI (etiqueta text-generation-inference), llama.cpp y Ollama tras conversion a GGUF, y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-Theorem-SFT-3B | 3,21B | no disponible (base: 131.072) | llama3.2 | Hugging Face | Merge LoRA sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 | llama3.2 | Hugging Face oficial | Modelo base, con evaluacion publica |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Hugging Face | Alternativa permisiva con benchmarks publicados |
| Phi-3.5-mini-instruct | 3,82B | 131.072 | MIT | Hugging Face | Buen rendimiento en razonamiento y codigo |

La comparacion con el modelo base es la mas relevante: sin benchmarks no hay evidencia de que el ajuste SFT mejore al Llama-3.2-3B-Instruct original, y podria degradar capacidades generales si el dataset de SFT fue estrecho. Frente a Qwen2.5-3B y Phi-3.5-mini, este modelo carece de la documentacion y las evaluaciones que suelen acompanar a los lanzamientos oficiales.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, hiperparametros y evaluacion; no es posible verificar que el ajuste mejore al base.
- Riesgo de olvido catastrofico: un SFT sobre un subconjunto estrecho (teoremas) puede degradar capacidades generales del modelo instruct original.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en razonamiento matematico multi-paso.
- Idiomas soportados no declarados; el rendimiento fuera del ingles es incierto.
- Licencia Llama 3.2: permite uso comercial con restricciones (politica de uso aceptable, obligacion de atribucion "Built with Llama" y limite de 700 millones de usuarios mensuales para licenciatarios que no sean titulares de la licencia original).
- Sin garantias de mantenimiento ni soporte por parte del autor; el repositorio tiene 0 likes y un volumen de descargas bajo.
- No recomendado para produccion sin una evaluacion propia contra el modelo base en las tareas objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivine111/Llama-Theorem-SFT-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Llama: https://www.llama.com/llama3_2/use-policy/

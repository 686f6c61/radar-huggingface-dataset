# fl4cko11/qwen2.5-0.5b-tulu-if-sft-seed42

## Resumen

El modelo `fl4cko11/qwen2.5-0.5b-tulu-if-sft-seed42` es un ajuste fino supervisado (SFT) de Qwen2.5-0.5B Base, publicado por el usuario fl4cko11 en Hugging Face. El objetivo del entrenamiento es mejorar la capacidad de seguir instrucciones estrictas del modelo base, un aspecto en el que los modelos pequenos suelen fallar de forma sistematica. Para ello se ha utilizado el subconjunto de instrucciones de personas del dataset Tulu 3 de Allen AI.

Se trata de un modelo de 494 millones de parametros (0.5B), con licencia no declarada y soporte exclusivo para ingles. El entrenamiento consistio en un SFT de parametros completos sobre 20.000 ejemplos, reservando 1.000 para validacion, durante una sola epoca (2.500 pasos de optimizador) con semilla 42. No se emplearon LoRA ni cuantizacion de pesos durante el entrenamiento.

La relevancia del modelo es doble: por un lado, demuestra que un ajuste fino barato sobre un modelo de 0.5B puede casi triplicar la precision estricta en IFEval (del 15,16% al 40,30%); por otro, publica de forma transparente el pipeline de evaluacion, los datos de entrenamiento y los resultados con intervalos de confianza bootstrap, lo que lo convierte en un caso de estudio util para investigacion sobre instruction following en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max length 2.048) |
| Tipos de cuantizacion | no disponible (el repo solo incluye pesos FP32/FP16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B: un transformer decoder-only con atencion causal, sin mezcla de expertos ni componentes hibridos. Sobre esta base se realizo un SFT de parametros completos (no LoRA, no cuantizacion de pesos) con entropia cruzada solo sobre los tokens del asistente, incluyendo el token EOS. La longitud maxima fue de 2.048 tokens y las filas que la excedian se excluyeron sin truncar. La configuracion de entrenamiento fue: micro-batch 1, acumulacion de gradiente 8, learning rate 2e-5 con schedule lineal y 3% de warmup, weight decay 0,01, gradient checkpointing, estados del optimizador AdamW paginado en 8 bits y pesos en FP32 con AMP FP16. La perdida de validacion final fue 1,4975680113.

Los datos de entrenamiento son 20.000 ejemplos del subconjunto `allenai/tulu-3-sft-personas-instruction-following` de Tulu 3, con 1.000 ejemplos de validacion reservados. Se filtro solapamiento lexical exacto y cercano, aunque el autor reconoce que no se puede descartar solapamiento semantico. No se reporta uso de RLHF ni DPO, solo SFT supervisado. Una innovacion metodologica destacable es la publicacion completa del pipeline de evaluacion (evaluador oficial fijado por revision, respuestas crudas, resultados por prompt) y el uso de bootstrap emparejado con 5.000 remuestreos para estimar el intervalo de confianza de la mejora.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Seguimiento de instrucciones estrictas (restricciones de formato, longitud, inclusion/exclusion de palabras, etc.), objetivo principal del ajuste.
- Razonamiento basico y respuesta a preguntas de dominio general, heredado del modelo base.
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no reforzada especificamente en este SFT).
- Soporte de conversacion multi-turno mediante la plantilla de chat guardada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Evaluacion de instruction following en modelos pequenos: el modelo sirve como referencia reproducible para estudiar cuanto mejora IFEval un SFT barato sobre una base de 0.5B, gracias a los resultados publicados con IC bootstrap.
- Prototipado rapido de asistentes conversacionales en ingles: con 494M de parametros cabe en GPUs de consumo y permite iterar sobre prompts y plantillas sin coste elevado.
- Investigacion sobre datos sinteticos de instrucciones: el uso del subconjunto de personas de Tulu 3 permite analizar el efecto de datos generados por modelos grandes sobre modelos pequenos.
- Filtrado y formateo de texto por reglas: el modelo puede aplicarse a tareas de reescritura con restricciones estrictas (longitud, formato, palabras prohibidas) donde el modelo base fallaba.
- Educacion y demos: su tamano reducido permite desplegarlo en entornos con recursos limitados (portatiles con GPU, notebooks) para demostraciones de ajuste fino.
- Baseline para comparativas de SFT: util como punto de partida en estudios de ablacion sobre seeds, tasas de aprendizaje o subconjuntos de datos, dado que el autor publica el checkpoint completo y el manifiesto de entorno.
- Generacion de respuestas cortas en pipelines de clasificacion o extraccion: con contexto de 2.048 tokens y latencia baja, puede integrarse en tareas de transformacion de texto en ingles.

## Benchmarks y rendimiento

Resultados de IFEval publicados por el autor (541 prompts, evaluador oficial, plantilla ChatML identica, generacion greedy con vLLM en float16, maximo 2.048 tokens nuevos):

| Metrica | Base | SFT | Delta |
|---|---:|---:|---:|
| Strict prompt accuracy | 15,16% | 40,30% | +25,14 pp |
| Strict instruction accuracy | 26,86% | 52,16% | +25,30 pp |
| Loose prompt accuracy | 17,56% | 43,07% | +25,51 pp |
| Loose instruction accuracy | 30,10% | 55,16% | +25,06 pp |

Intervalo de confianza del 95% (bootstrap emparejado, 5.000 remuestreos) para el delta de strict prompt accuracy: [20,51; 29,76] pp. El autor advierte que se trata de una sola semilla de entrenamiento (resultado piloto, no intervalo multi-semilla). Las respuestas que alcanzan el limite de generacion son 360/541 en Base y 135/541 en SFT, lo que puede afectar las puntuaciones por truncamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, 2-3 GB en FP16 y menos de 1,5 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4GB en adelante) e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM (usado por el autor para la evaluacion), text-generation-inference (el repo esta marcado como compatible con endpoints), llama.cpp u Ollama previa conversion a GGUF (no se proporcionan pesos GGUF oficiales).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera throughput alto (cientos de tokens por segundo en GPU consumer) y latencia inferior a 100 ms por token en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Instruction following | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-tulu-if-sft-seed42 | 494M | no disponible (entrenado a 2.048) | no disponible | IFEval strict prompt 40,30% | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens (segun Qwen) | Apache 2.0 (segun Qwen) | IFEval strict prompt 15,16% | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun Qwen) | Apache 2.0 (segun Qwen) | no disponible en esta ficha | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun HuggingFace) | Apache 2.0 (segun HuggingFace) | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la misma categoria (menos de 1B parametros). Los datos de contexto y licencia de los modelos alternativos provienen de sus fichas publicas y no han sido verificados en esta busqueda; el modelo objeto de esta ficha no declara licencia, lo que supone una desventaja frente a alternativas con licencia Apache 2.0 para uso comercial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de usarlo en produccion.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas; el rendimiento en castellano sera deficiente.
- Modelo de 0.5B: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos de 7B o superiores; alta propension a alucinaciones en dominios especializados.
- Resultado piloto de una sola semilla: la mejora en IFEval no cuenta con intervalo multi-semilla; el autor lo advierte explicitamente.
- Truncamiento en evaluacion: 135/541 respuestas del SFT alcanzan el limite de 2.048 tokens, lo que puede distorsionar las puntuaciones.
- Posible solapamiento semantico entre entrenamiento y evaluacion: solo se filtraron solapamientos lexicos exactos y cercanos.
- Dataset de instrucciones de personas (Tulu 3): puede heredar sesgos de los modelos que generaron los datos y de las personas descritas.
- Contexto efectivo limitado a 2.048 tokens en entrenamiento, aunque la arquitectura base soporte mas; no se garantiza buen comportamiento mas alla de esa longitud.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fl4cko11/qwen2.5-0.5b-tulu-if-sft-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Notebook de Kaggle con el pipeline de SFT: https://www.kaggle.com/code/vladislavkhomiakov/sft-qwen-tulu-if

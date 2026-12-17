# ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50

## Resumen

SDAR-DLoop-B32-GSM8K-Unlooped-Tuned-Step50 es un checkpoint experimental de ajuste fino (fine-tuning) del modelo JetLM/SDAR-1.7B-Chat-b32, un modelo de lenguaje de difusion por bloques (block-diffusion) de 1.700 millones de parametros. Lo publica el usuario ameyades en Hugging Face y su proposito es evaluar una variante concreta de entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto GSM8K de problemas matematicos.

El checkpoint corresponde al paso 50 de un entrenamiento con LoRA "unlooped" (sin bucle de refinamiento iterativo) y una tasa de aprendizaje de 2e-4, con un peso de penalizacion KL de 0.005. El autor reporta una precision media de 73,19% en GSM8K con 3 muestras (avg@3) y un 86,96% de acierto en al menos una de las tres muestras (any@3), cifra inferior al 76,12% obtenido por la variante con bucle en el mismo paso.

El modelo es relevante como evidencia empirica del comportamiento de modelos de difusion por bloques en tareas de razonamiento matematico y del efecto de eliminar el bucle de refinamiento en estos modelos. Se trata de un artefacto de investigacion, no de un modelo listo para produccion, y cuenta con metadatos muy limitados: sin licencia declarada, sin idiomas especificados y sin datos de arquitectura detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion por bloques (block-diffusion, dllm) sobre backbone JetLM/SDAR-1.7B-Chat-b32 |
| Parametros totales | 2.043.409.408 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa un limite de generacion de 2.000 tokens nuevos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano del repo de 4,1 GB, libreria transformers, pipeline text-generation, creado y actualizado el 17 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es JetLM/SDAR-1.7B-Chat-b32, un modelo de lenguaje de difusion por bloques (block-diffusion, etiquetado como dllm) con un tamano de bloque de 32 tokens. Sobre esta base se ha aplicado un ajuste fino con LoRA en configuracion "unlooped", es decir, sin la pasada iterativa de refinamiento (el autor lo describe como "unlooped pass-0 LoRA"). El entrenamiento utiliza GRPO con una tasa de aprendizaje de 2e-4, un peso KL de 0,005 y 50 pasos sobre GSM8K; la divergencia KL finalizaba en 0,060.

La evaluacion se realiza con el arnes oficial del modelo base: bloque de 32, 32 pasos de denoising, estrategia dinamica low_confidence_dynamic con umbral 0,90, 2.000 tokens nuevos como maximo, temperatura 1,0, top-p 1,0, top-k 0, tres muestras y seed 42, con extraccion estricta de la respuesta en formato \boxed{}. El autor indica que el percentil 99 de longitud de generacion alcanza el tope de 2.000 tokens, lo que sugiere que la variante sin bucle agota frecuentemente el presupuesto de generacion.

## Capacidades

- Generacion de texto autoregresiva enmarcada en un esquema de difusion por bloques (block-diffusion).
- Razonamiento matematico de problemas de aritmetica de varios pasos, evaluado especificamente sobre GSM8K.
- Generacion de cadenas de razonamiento con respuesta final en formato \boxed{}.
- Ajuste mediante refuerzo (GRPO) orientado a recompensas de exactitud en matematicas.
- Capacidad conversacional heredada del modelo base (etiqueta conversational en el Hub).
- Soporte de tool calling, agentes, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre modelos de difusion para lenguajes: el checkpoint sirve como punto de comparacion controlado entre variantes con y sin bucle de refinamiento en el mismo paso de entrenamiento (50), util para estudiar el impacto del bucle en tareas de razonamiento.
- Reproduccion de experimentos de RL con GRPO: los hiperparametros publicados (learning rate 2e-4, peso KL 0,005, 50 pasos) permiten replicar o extender el entrenamiento sobre GSM8K con el mismo arnes de evaluacion.
- Evaluacion de estrategias de decodificacion en block-diffusion: el uso de low_confidence_dynamic con umbral 0,90 y 32 pasos de denoising permite analizar como afecta la decodificacion dinamica a la precision en matematicas.
- Estudio de longitud de generacion: al alcanzarse el tope de 2.000 tokens en el percentil 99, el checkpoint es util para diagnosticar problemas de verbosidad o bucles en la generacion de cadenas de razonamiento.
- Base para experimentos de destilacion o curricula: al ser un paso intermedio (step 50) de un entrenamiento mas largo, permite analizar la trayectoria de aprendizaje y la relacion entre KL y precision.
- Analisis de la brecha entre variantes con y sin bucle: la diferencia de 73,19% frente a 76,12% en avg@3 cuantifica el coste de eliminar el refinamiento iterativo, util para decidir compromisos de latencia frente a precision.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K avg@3 (test completo, 1.319 problemas) | 73,19% |
| GSM8K any@3 | 86,96% |
| GSM8K muestras individuales (draws) | 72,48% / 74,68% / 72,40% |
| Referencia: variante con bucle, step 50 | 76,12% (avg@3) |
| KL final | 0,060 |
| Percentil 99 de longitud de generacion | 2.000 tokens (tope) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,1 GB en safetensors, por lo que en precision completa (fp32) los 2.043 millones de parametros requeririan aproximadamente 8 GB de VRAM, y en bf16/fp16 alrededor de 4-5 GB. En cuantizacion de 8 bits o 4 bits (si estuviera disponible, no confirmado) cabria en torno a 2-3 GB.
- GPU recomendadas: no hay datos publicados. Por tamano, el modelo cabe en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090 en bf16, y en GPUs de datacenter como A100 o H100 para lotes mayores.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM en bf16 (estimacion basada en el tamano del repo, no en mediciones publicadas).
- Opciones de despliegue: el modelo usa la libreria transformers y el tag endpoints_compatible. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; al ser un modelo block-diffusion (dllm), es probable que requiera un runtime especifico no documentado en la ficha.
- Latencia y throughput: no disponible. La evaluacion usa 32 pasos de denoising por bloque de 32 tokens, lo que implica un coste computacional superior al de decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDAR-DLoop-B32-GSM8K-Unlooped-Tuned-Step50 (este) | 2.043 M | no disponible | 73,19% avg@3 | no disponible | Hugging Face, 0 descargas |
| JetLM/SDAR-1.7B-Chat-b32 (base) | ~1.700 M (denominacion) | no disponible | no disponible | no disponible | Hugging Face |
| Variante con bucle, step 50 (mencionada por el autor) | misma base | no disponible | 76,12% avg@3 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de difusion por bloques de otros autores ni con modelos autoregresivos de tamano similar; la informacion proporcionada solo permite la comparacion interna entre variantes del mismo backbone.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 50), no un modelo final; su rendimiento puede no representar el de un entrenamiento completo.
- La precision en GSM8K (73,19% avg@3) es inferior a la de la variante con bucle (76,12%), lo que indica que la eliminacion del bucle penaliza el razonamiento matematico.
- El percentil 99 de longitud de generacion alcanza el tope de 2.000 tokens, lo que sugiere generaciones excesivamente largas o posibles bucles en una parte de las muestras.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Los idiomas soportados no estan documentados; la evaluacion se limita a GSM8K en ingles.
- Riesgo de alucinacion y sesgos: no hay informacion especifica publicada; al ser un modelo ajustado con RL sobre un unico conjunto de matematicas, es probable que el ajuste degrade capacidades generales fuera de dominio (olvido catastrofico).
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion externa de la comunidad.
- Al ser un modelo de difusion por bloques, el soporte en herramientas de despliegue estandar (vLLM, llama.cpp, Ollama) no esta garantizado y puede requerir codigo especifico.
- No se han publicado datos de cuantizacion, por lo que las cifras de VRAM son estimaciones basadas en el tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

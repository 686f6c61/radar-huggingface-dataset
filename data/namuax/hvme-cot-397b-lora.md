# namuax/hvme-cot-397b-lora

## Resumen

hvme-cot-397b-lora es un adaptador LoRA (PEFT) publicado por namuax sobre el modelo base Qwen/Qwen3.5-397B-A17B-FP8. Su proposito es especializar un modelo de lenguaje de gran escala en responder preguntas causales de tipo si/no (yes/no) en ingles y coreano, siguiendo el formato del conjunto de evaluacion CLadder y del banco hvme Gym. No es un asistente general: el adaptador se entrena y evalua exclusivamente para ese formato de pregunta-respuesta con cadena de razonamiento (chain-of-thought).

El adaptador ocupa 0,7 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Se sirve como modulo LoRA sobre los pesos FP8 congelados del modelo base, lo que permite reutilizar la infraestructura de despliegue de Qwen3.5-397B-A17B sin duplicar el modelo completo. La arquitectura subyacente del modelo base es un transformer hibrido con atencion Gated DeltaNet y mezcla de expertos (MoE), segun se deduce de los modulos entrenados (in_proj_qkv, in_proj_z, out_proj, shared-expert gate/up/down).

Su relevancia radica en que demuestra una mejora medible y reproducible (media de 3 semillas) sobre el modelo base en tareas de razonamiento causal, con un coste de entrenamiento y almacenamiento minimo gracias al uso de LoRA y rejection sampling (RFT) sobre datos generados y filtrados por el propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer hibrido MoE (Qwen3.5-397B-A17B-FP8), con atencion Gated DeltaNet |
| Parametros totales | No disponible (adaptador LoRA de 0,7 GB; modelo base de 397B) |
| Parametros activos | No disponible (modelo base MoE con 17B activos por el sufijo A17B) |
| Longitud de contexto | 16.384 tokens en la configuracion de servicio vLLM recomendada (max-model-len 16384) |
| Tipos de cuantizacion | FP8 en el modelo base; el adaptador se sirve en precision nativa LoRA (r 16) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-397B-A17B-FP8, un modelo MoE con atencion hibrida que combina capas de atencion estandar con Gated DeltaNet (una variante de atencion lineal/state-space). El LoRA tiene rango 16, alpha 32 y dropout 0, y se aplica a las proyecciones de atencion q/k/v/o, a los modulos de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj) y a las compuertas y proyecciones de los expertos compartidos (gate/up/down). Los routers, los expertos enrutados, la torre de vision y el lm_head permanecen congelados. El entrenamiento uso learning rate 1e-4, schedule coseno, 1 epoca, batch efectivo 16 y longitud maxima de 3.072 tokens, con los pesos FP8 congelados y las capas repartidas entre GPUs mediante device_map.

Los datos de entrenamiento combinan KoCausal train 10k (preguntas causales en coreano con etiquetas calculadas por motor y soluciones generadas por Qwen3.5-397B-A17B, conservadas solo si eran correctas) con rondas de rejection sampling (RFT) de respuesta corta: el modelo anterior responde 4 veces a temperatura 0,8 a preguntas de hvme Gym train y se conserva la solucion correcta mas corta por debajo de 6.000 caracteres, manteniendo a baja tasa las preguntas que siempre se aciertan. La ronda 3 genero 20.000 preguntas × 4 muestras y conservo 3.668 soluciones, resultando en un conjunto de entrenamiento de 20.888 ejemplos. CLadder y KoCLadder se usaron solo para evaluacion, nunca para entrenamiento.

## Capacidades

- Generacion de texto con razonamiento causal en formato cadena de pensamiento (chain-of-thought) para preguntas de tipo si/no.
- Respuesta a preguntas causales en ingles y coreano, con lectura de la respuesta en la linea final "Final answer: yes/no".
- Modo no-thinking: la evaluacion se realizo con enable_thinking a false; el adaptador esta optimizado para ese modo.
- Soporte de inferencia causal sobre el modelo base Qwen3.5-397B-A17B-FP8, que hereda las capacidades generales del base (generacion, codigo, matematicas, vision, tool calling), aunque el adaptador no ha sido evaluado en esas tareas.
- Compatibilidad con despliegue como modulo LoRA en vLLM con endpoint compatible con OpenAI.

## Casos de uso

- Evaluacion de razonamiento causal en investigacion: el adaptador permite medir el rendimiento de un modelo de 397B en CLadder y hvme Gym con un coste de almacenamiento de 0,7 GB, facilitando la comparacion entre semillas y configuraciones.
- Clasificacion de relaciones causales en textos en ingles y coreano: se puede usar para etiquetar pares de eventos como "causa" o "no causa" en conjuntos de datos cientificos o de noticias, siempre con verificacion humana posterior.
- Generacion de explicaciones causales breves: el modelo produce soluciones cortas (menos de 6.000 caracteres) con cadena de razonamiento, utiles como borradores para analisis de causalidad en dominios como epidemiologia o economia.
- Filtrado de datos sinteticos: dado que el adaptador se entreno con rejection sampling, puede emplearse como generador de soluciones candidatas que luego se filtran por correccion, dentro de un pipeline de destilacion.
- Servicio de preguntas causales en coreano: el adaptador cubre el hueco de modelos especializados en coreano para tareas de causalidad, un idioma con menos recursos en este dominio.
- Benchmark interno de infraestructura: sirve para validar despliegues de vLLM con LoRA sobre modelos MoE FP8 de gran tamano, midiendo latencia y throughput con tensor parallel 2 o 4.
- Prototipado de asistentes de analisis causal: integrado en un flujo con un modelo generalista que formule la pregunta causal y este adaptador que responda si/no con justificacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas, modo no-thinking, temperatura 0, max_tokens 4096, un turno de usuario con prompt hvme chain-of-thought):

| Modelo | Gym v2 | Gym v3.3 | CLadder | KoCLadder ko | KoCLadder en |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-FP8 (base) | 0,931 | 0,925 | 0,909 | 0,906 | 0,940 |
| hvme-cot-397b-lora | 0,934 | 0,931 | 0,921 | 0,916 | 0,942 |

Tamano de los conjuntos de evaluacion: Gym v2 y Gym v3.3 con 520 items cada uno; CLadder con 10.112 items; KoCLadder ko y en con 501 items cada uno. La mejora es consistente en las cinco metricas, con el mayor incremento en CLadder (+0,012) y KoCLadder ko (+0,010). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,7 GB; el modelo base Qwen3.5-397B-A17B-FP8 requiere infraestructura multi-GPU. Con tensor parallel 4 (configuracion usada para medir los resultados) se reparte el modelo FP8 entre 4 GPUs; con tensor parallel 2 los resultados pueden diferir hasta 0,02 en los conjuntos de 500 items.
- GPU recomendadas: el autor entreno en NVIDIA B300; para inferencia se recomienda un nodo con 4 GPUs de gran memoria (B300, H100 o A100 de 80 GB) en tensor parallel 4.
- No cabe en GPU consumer: un modelo MoE de 397B en FP8 no es desplegable en RTX 4090 ni similares.
- Opciones de despliegue: vLLM 0.29 con --enable-lora, --max-lora-rank 16 y --lora-modules hvme=namuax/hvme-cot-397b-lora; endpoint compatible con OpenAI con model "hvme" y chat_template_kwargs con enable_thinking a false. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CLadder) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-cot-397b-lora | LoRA 0,7 GB sobre base 397B | 16.384 tokens (config. vLLM) | 0,921 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-397B-A17B-FP8 (base) | 397B MoE, 17B activos | No disponible | 0,909 | No disponible | Hugging Face |
| Alternativas especializadas en razonamiento causal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos especializados en CLadder en la informacion proporcionada, por lo que la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- Entrenado y evaluado solo para preguntas causales si/no en estilo CLadder / hvme Gym; no es un asistente general y las respuestas fuera de ese formato no estan evaluadas.
- La precision no es perfecta (0,92-0,94 segun el conjunto); no debe usarse para tomar decisiones sin verificacion.
- KoCLadder se genero y comprobo automaticamente, sin revision humana, por lo que una pequena parte de sus etiquetas puede ser incorrecta.
- Los scripts de evaluacion no son publicos todavia.
- El adaptador depende del modelo base Qwen3.5-397B-A17B-FP8 y de la nomenclatura de parametros con prefijo model.language_model. que espera vLLM para esta arquitectura; cambios de version de vLLM o del modelo base pueden romper la compatibilidad.
- Los resultados con tensor parallel 2 pueden variar hasta 0,02 respecto a tensor parallel 4 en conjuntos de 500 items.
- No se han documentado sesgos especificos ni riesgos de alucinacion mas alla de la advertencia general sobre precision imperfecta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado (no disponible en la informacion proporcionada).

## Enlaces

- Hugging Face: https://huggingface.co/namuax/hvme-cot-397b-lora
- Repositorio hvme (toolkit de razonamiento causal): https://github.com/namuax/hvme
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- CLadder (Jin et al., 2023): no disponible como enlace en la informacion proporcionada
- Scripts de evaluacion: no publicos todavia

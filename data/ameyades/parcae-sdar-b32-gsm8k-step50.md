# ameyades/parcae-sdar-b32-gsm8k-step50

## Resumen

Parcae-SDAR b32 GSM8K step 50 es un checkpoint de ajuste fino mediante GRPO en bucle (looped GRPO) sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, un modelo de difusion de bloques (block-diffusion) para generacion de texto de tipo *diffusion language model* (dLLM). Lo desarrolla el usuario ameyades y se publica en Hugging Face como un experimento de investigacion orientado a mejorar el razonamiento matematico sobre GSM8K.

El ajuste aplica un LoRA de rango 32 en las capas 14 a 19, con pasadas adicionales en bucle (extra passes) y sin modificar el backbone. El checkpoint reportado corresponde al paso global 50, continuacion del paso 25 de una etapa previa, y alcanza un 76,12 % de precision media en GSM8K (avg@3), una mejora de 4,22 puntos sobre el modelo base congelado (71,90 %).

El modelo tiene 2.043.409.408 parametros, un tamano de repositorio de 4,1 GB en formato safetensors y se distribuye bajo la libreria transformers. Su relevancia es metodologica: demuestra que el RL con GRPO aplicado a un dLLM de difusion por bloques puede mejorar tareas de razonamiento matematico, un terreno poco explorado frente a los modelos autorregresivos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | block-diffusion (dLLM) sobre backbone SDAR; LoRA de rango 32 en capas 14-19 con pasadas en bucle |
| Parametros totales | 2.043.409.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en JetLM/SDAR-1.7B-Chat-b32, un modelo de difusion de bloques con tamano de bloque 32 y decodificacion por pasos de denoising. El ajuste fino se realiza con GRPO en bucle (looped GRPO), aplicando un LoRA de rango 32 sobre las capas 14 a 19 y ejecutando pasadas adicionales en bucle sobre esas capas. Esta etapa continua desde el paso 25 de una etapa anterior; el directorio `checkpoint-step-25` corresponde al paso 25 de la segunda etapa, es decir, al paso global 50.

Los hiperparametros reportados para esta etapa son una tasa de aprendizaje de 1,5e-5 y un peso KL de 0,04. El backbone se identifica con un SHA256 de sonda (`fac1a29ca61415d3dcd9675d`) y un SHA256 completo (`5c0de8985f8251103586c1a1`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del propio GRPO.

## Capacidades

- Generacion de texto conversacional (el modelo base es un checkpoint de chat).
- Razonamiento matematico, evaluado especificamente en GSM8K con respuesta estricta en formato `\boxed{}`.
- Generacion mediante decodificacion por difusion de bloques con estrategia `low_confidence_dynamic`, umbral 0,90 y 32 pasos de denoising.
- Soporte de ajuste mediante LoRA en bucle (extra passes) sobre capas intermedias.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en RL para dLLMs: el modelo sirve como referencia reproducible para estudiar como GRPO en bucle afecta a modelos de difusion de bloques, comparando el paso 25 frente al paso 50 con el mismo harness de evaluacion.
- Evaluacion de razonamiento matematico en GSM8K: permite reproducir el protocolo oficial (bloque 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras, semilla 42) y verificar el 76,12 % de avg@3.
- Generacion de respuestas matematicas paso a paso en entornos de investigacion: el modelo produce soluciones con formato `\boxed{}` adecuadas para pipelines de evaluacion automatica.
- Base para experimentos de ajuste con LoRA en bucle: su configuracion de rango 32 en capas 14-19 sirve como punto de partida para probar otras tasas de aprendizaje, pesos KL o rangos de LoRA.
- Estudio de decodificacion por difusion: permite comparar estrategias de denoising y umbrales de confianza sobre un checkpoint ya ajustado con GRPO.
- Benchmark interno de infraestructura de inferencia para dLLMs: util para medir latencia y throughput de decodificacion por bloques en transformers con safetensors.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Referencia |
|---|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 76,12 % | 71,90 % del modelo base congelado (+4,22) |
| GSM8K (test completo, 1.319 problemas) | any@3 | 88,25 % | no disponible |

Protocolo de evaluacion oficial: bloque 32, 32 pasos de denoising, estrategia `low_confidence_dynamic`, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras, respuesta estricta `\boxed{}`, semilla 42.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,1 GB para los pesos, mas memoria para el contexto y las estructuras de denoising; no se publican cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: con 2.043 millones de parametros, es plausible en GPU de 8-16 GB en fp16, pero no se confirma en la documentacion.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/parcae-sdar-b32-gsm8k-step50 | 2.043.409.408 | no disponible | avg@3 76,12 % | no disponible | Hugging Face |
| JetLM/SDAR-1.7B-Chat-b32 (base congelado) | no disponible | no disponible | avg@3 71,90 % | no disponible | Hugging Face |
| Otros dLLM de difusion por bloques | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos autorregresivos de tamano similar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no disponibles: se desconoce el soporte multilingue real.
- Riesgo de alucinacion propio de modelos de generacion de texto; no se han publicado evaluaciones de factualidad.
- El checkpoint esta especializado en GSM8K mediante GRPO; puede degradar el rendimiento en tareas fuera de ese dominio.
- El modelo base es un dLLM de difusion por bloques, por lo que la inferencia requiere un harness especifico y no es directamente compatible con pipelines autorregresivos estandar.
- No se documentan longitudes de contexto ni cuantizaciones disponibles, lo que limita su uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32

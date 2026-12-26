# LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de ajuste fino derivado de Qwen2.5-3B-Instruct, generado automaticamente por el framework GRPO-Composer. Se ha entrenado con GRPO (Group Relative Policy Optimization) en su variante RLVR (reinforcement learning with verifiable rewards) usando el preset de dataset `gsm8k`, el conjunto de problemas aritmeticos de primaria en ingles ampliamente usado como banco de pruebas de razonamiento matematico. El autor del repositorio es LucyShashank y el checkpoint se publico en el Hub el 23 de diciembre de 2026.

El modelo cuenta con 3.397.103.616 parametros en `bfloat16` y una longitud de contexto heredada de la familia Qwen2.5-3B (no documentada en la informacion proporcionada). El entrenamiento consta de 116 pasos completados, con logs de metricas por paso (`training_metrics.csv`) y estado de reanudacion del dataloader y del scheduler en `_composer_resume/`. Su interes radica en servir como ejemplo reproducible de un pipeline de RLVR sobre un modelo pequeno de 3B con `verl`, y como base para estudiar la dinamica de GRPO en problemas GSM8K.

La relevancia practica es limitada: los propios logs publicados muestran una recompensa de validacion `val-core/openai/gsm8k/reward/mean@1` igual a `0`, `critic/score/mean` igual a `0` y un `kl_loss` de `0`, lo que sugiere que el checkpoint no ha adquirido una mejora medible en GSM8K en el momento de su publicacion. Debe tratarse como material experimental para investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible de forma explicita; los pesos se publican en bfloat16 y son compatibles con cuantizacion posterior a 4/8 bits por la comunidad |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5-3B-Instruct cubre multilingue, pero no se documenta en esta ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16) + config.json + tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un modelo denso de tipo transformer con mecanismos de atencion estandar para la familia Qwen2. El ajuste se ha realizado con GRPO, un algoritmo de optimizacion de politica por grupos que prescinde del critic clasico y estima ventajas relativas dentro de grupos de respuestas generadas. En esta configuracion concreta, la metrica `critic/score/mean` permanece en `0`, coherente con el uso de GRPO puro sin critic. El entrenamiento se ha ejecutado con `verl` y una variante `rlvr` que extrae recompensa verificable de las respuestas frente a GSM8K.

Los logs muestran 116 pasos completados, con `actor/pg_loss` = `-242.129`, `actor/entropy` = `5.93479`, `actor/reg_term` = `-24212.9` y `response_length/mean` = `1019.56` tokens. Esos valores indican respuestas muy largas (mas de 1000 tokens de media) y una entropia alta, compatibles con un modelo que aun no ha convergido hacia respuestas concisas y correctas. `actor/kl_loss` = `0` sugiere que la regularizacion KL con respecto al modelo de referencia no ha registrado penalizacion efectiva en el ultimo snapshot, algo que conviene revisar antes de reutilizar la receta. No se documentan en la informacion disponible ni el numero total de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF fuera de esta ejecucion de GRPO.

## Capacidades

- Generacion de texto en modo conversacional (`pipeline: text-generation`, tag `conversational`), heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento matematico sobre problemas estilo GSM8K, objeto declarado del ajuste; la recompensa de validacion registrada es `0`, por lo que la mejora no esta demostrada.
- Razonamiento multi-paso con cadenas de texto largo: la longitud media de respuesta es de 1019.56 tokens, lo que indica que el modelo produce trazas extensas.
- Soporte de tool calling, function calling y agentes: no disponible explicitamente en la informacion proporcionada para este checkpoint (el modelo base Qwen2.5-3B-Instruct si lo documenta, pero no se acredita en esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de pensamiento con etiquetas think: no disponibles en la informacion proporcionada.
- Compatibilidad con TGI (`text-generation-inference`) y con endpoints compatibles, segun las etiquetas del Hub.

## Casos de uso

- Investigacion reproducible sobre RLVR y GRPO: el repositorio incluye `training_metrics.csv` con las metricas paso a paso y `_composer_resume/` con el estado del dataloader y del scheduler, por lo que sirve de plantilla para replicar la receta sobre Qwen2.5-3B-Instruct y comparar curvas de recompensa frente a configuraciones alternativas.
- Analisis de convergencia en problemas de razonamiento: con `val-core/openai/gsm8k/reward/mean@1` = `0` el checkpoint es util como caso de estudio de fallo de convergencia (respuestas largas de mas de 1000 tokens y entropia alta) y para depurar hiperparametros de GRPO.
- Evaluacion de infraestructura `verl`: el checkpoint y su estado de reanudacion permiten verificar flujos de recuperacion tras interrupciones en entrenamientos distribuidos de 3B con `verl`.
- Base para ajustes posteriores de pequena escala: al cargarse con `AutoModelForCausalLM.from_pretrained` en bfloat16, sirve de punto de partida para experimentos de SFT o DPO en un nodo unico con GPUs de 24 GB o mas.
- Despliegue de pruebas de concepto con vLLM: la model card indica compatibilidad con vLLM, lo que permite montar un endpoint local para validar el esquema de conversacion de Qwen2 antes de migrar al modelo base.
- Generacion de texto conversacional generica en entornos de laboratorio y demos internas, sin uso productivo, aprovechando el formato `conversational` de la familia Qwen2.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `val-core/openai/gsm8k/reward/mean@1` | 0 |
| `actor/entropy` | 5.93479 |
| `actor/kl_loss` | 0 |
| `actor/pg_loss` | -242.129 |
| `actor/reg_term` | -24212.9 |
| `critic/score/mean` | 0 |
| `response_length/mean` | 1019.56 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K exact match, etc.) en la informacion disponible, aparte de las metricas de entrenamiento y validacion mostradas arriba. No se dispone de tablas comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 7 GB en bfloat16 con pico de activacion y KV cache; alrededor de 2-2,5 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para bfloat16 con contexto largo; para cuantizacion en 4 u 8 bits, RTX 4090 o RTX 3090 de 24 GB son suficientes.
- Cabe en GPUs de consumo: si, en RTX 3090, RTX 4090, RTX 4080 Super y tarjetas con 8 GB o mas si se cuantiza a 4 bits. El tamano del repositorio es de 81,5 GB, por lo que conviene descargar solo los ficheros de pesos necesarios.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM, text-generation-inference (tag TGI en el Hub) y, previsiblemente, llama.cpp u Ollama tras conversion a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado / licencia | Disponibilidad |
|---|---|---|---|---|
| LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k | 3,40B | No disponible | Licencia no disponible; recompensa GSM8K registrada = 0 | Hub de Hugging Face, 270 descargas, 0 likes |
| Qwen/Qwen2.5-3B-Instruct | 3,09B (aprox.) | No disponible en esta ficha | Licencia publicada por Qwen; modelo base pulido con SFT | Hub de Hugging Face |
| Otros ajustes GRPO sobre Qwen2.5-3B-Instruct | Variable | No disponible | Depende del autor | Comunidad, no comparable de forma directa |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa con alternativas. Cualquier comparacion con el modelo base debe hacerse ejecutando la misma evaluacion GSM8K, dado que el propio checkpoint reporta recompensa 0 en validacion.

## Limitaciones y advertencias

- La recompensa de validacion en GSM8K es `0` con `mean@1`, y `critic/score/mean` tambien es `0`: no hay evidencia de que el ajuste haya mejorado el rendimiento respecto al modelo base.
- `actor/kl_loss` = `0` y `actor/reg_term` = `-24212.9` sugieren una regularizacion KL no operativa o mal configurada; conviene revisar la receta antes de reutilizarla.
- La longitud media de respuesta de 1019.56 tokens encarece la inferencia y favorece trazas largas y potencialmente irrelevantes, lo que incrementa el riesgo de alucinacion en problemas aritmeticos.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribucion; cualquier despliegue requiere contactar con el autor y verificar la licencia del modelo base Qwen2.5-3B-Instruct.
- Idiomas soportados no documentados en esta ficha: el entrenamiento se ha realizado sobre GSM8K, en ingles, por lo que el comportamiento en castellano no esta garantizado.
- Repositorio experimental con 0 likes y 270 descargas: sin mantenimiento documentado ni evaluacion independiente.
- Tamano del repositorio de 81,5 GB, desproporcionado para un checkpoint de 3,4B en bfloat16 (unos 6,8 GB teoricos), probablemente por artefactos de estado de entrenamiento; implica requisitos de almacenamiento elevados.
- El checkpoint es producto de una sincronizacion automatica desde GRPO-Composer; no consta revision manual de seguridad ni filtros de contenido adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de referencia del preset: no disponible
- Paper de GRPO: no disponible en la busqueda web
- Repositorio `verl`: no disponible en la busqueda web
- Framework GRPO-Composer: no disponible en la busqueda web

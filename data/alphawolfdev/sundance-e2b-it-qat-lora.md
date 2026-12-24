# alphawolfdev/Sundance-E2B-it-qat-lora

## Resumen

Sundance-E2B-it-qat-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario alphawolfdev sobre el modelo base `alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, una variante abliterada (con las direcciones de rechazo eliminadas) de la familia Gemma 4 en su tamano E2B, cuantizada con QAT (quantization-aware training) y reconstruida en bfloat16. El adaptador se distribuye en dos formatos: pesos PEFT en safetensors para su uso con `transformers` y `peft`, y un adaptador LoRA en GGUF aplicable en tiempo de ejecucion con `llama.cpp` mediante la bandera `--lora`.

El ajuste se ha realizado con rango LoRA 32, alpha 32 y una longitud maxima de secuencia de 8192 tokens, sobre 11 400 conversaciones, de las cuales 12 000 trazas de razonamiento (el autor indica esa cifra sobre las 11 400 conversaciones, lo que probablemente refleje varias trazas por conversacion) siguen el formato de canal de pensamiento (`<|channel>thought...<channel|>`). El resultado es un adaptador orientado a generacion conversacional y razonamiento con estilo editorial marcado, pensado para aplicarse dinamicamente sobre checkpoints GGUF cuantizados del modelo base.

Su relevancia practica es limitada pero concreta: permite experimentar con personalizacion de un Gemma 4 E2B abliterado sin necesidad de reentrenar el modelo completo, y el formato GGUF LoRA facilita la aplicacion del ajuste sobre cualquier cuantizacion del modelo base en entornos de inferencia local con llama.cpp. El repositorio no ha recibido descargas ni valoraciones en el momento de la consulta y no incluye informacion sobre licencia, idiomas ni evaluaciones de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Gemma4ForCausalLM E2B (arquitectura densa + Per-Layer Embeddings) |
| Parametros totales | No disponible (adaptador LoRA con rango 32; el recuento de parametros del modelo base no se especifica) |
| Parametros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima de secuencia durante el entrenamiento); el contexto nativo del modelo base no se indica |
| Tipos de cuantizacion | Adaptador en bfloat16 sin cuantizar; aplicable sobre checkpoints cuantizados del modelo base (GGUF, Q4_0 del nombre del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF LoRA (`Sundance-E2B-it-qat-lora.gguf`) |

## Arquitectura y entrenamiento

Sundance-E2B-it-qat-lora es un adaptador PEFT de tipo LoRA con rango r=32 y `lora_alpha`=32, entrenado en bfloat16 sobre el modelo base `alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, que corresponde a la clase `Gemma4ForCausalLM` en su variante E2B, descrita por el autor como densa con arquitectura Per-Layer Embeddings. El modelo base es una variante abliterada (abliterated) de Gemma 4 E2B-it, es decir, con las direcciones de activacion asociadas al rechazo eliminadas quirurgicamente, y cuantizada mediante QAT en Q4_0 y posteriormente des-cuantizada a bfloat16.

El entrenamiento uso 11 400 conversaciones con 4 epocas y una longitud maxima de secuencia de 8192 tokens. El autor indica 12 000 trazas de razonamiento sobre 11 400 conversaciones, entrenadas con el formato de canal de pensamiento de Gemma (`<|channel>thought...<channel|>` seguido de la respuesta), lo que sugiere datos multirrespuesta o trazas adicionales por conversacion. La perdida final de entrenamiento reportada es de 1.5540. No se documentan detalles sobre la composicion del dataset, si hubo RLHF o DPO, ni otros procedimientos de alineacion del adaptador. El ajuste esta orientado a un estilo de redaccion "evocador" (segun el ejemplo de prompt de la model card), sin que el autor formalice la tarea.

## Capacidades

- Generacion de texto conversacional multi-turno con estilo de prosa elaborado.
- Razonamiento explicito mediante el formato de canal de pensamiento de Gemma (el autor describe el uso de las etiquetas think del modelo base).
- Ajuste de estilo y tono sobre el modelo base mediante el adaptador LoRA, aplicable dinamicamente en tiempo de ejecucion.
- Compatibilidad con inferencia en llama.cpp mediante adaptador LoRA GGUF superpuesto a cuantizaciones GGUF del modelo base.
- Compatibilidad con el ecosistema PEFT de Hugging Face (`PeftModel.from_pretrained`) junto a `transformers`.
- Las capacidades de tool calling, agentes, codigo, matematicas, vision o multilingueisimo no se detallan en la informacion disponible; dependen del modelo base Gemma 4 E2B, sobre el que no se aportan datos en esta ficha.

## Casos de uso

- Generacion creativa con estilo personalizado: aplicar el LoRA como adaptador de estilo sobre el modelo base para producir narrativa evocadora, aprovechando las 11 400 conversaciones de ajuste orientadas a prosa y el formato de traza de razonamiento.
- Prototipado rapido de adaptadores sobre Gemma 4 E2B: el formato PEFT permite cargar el adaptador en `transformers` para evaluar si el ajuste de estilo justifica un reentrenamiento completo del modelo, con un coste de almacenamiento de 0.3 GB.
- Despliegue local con llama.cpp: el adaptador GGUF se superpone en tiempo de ejecucion a cualquier cuantizacion GGUF del modelo base mediante `--lora`, lo que permite alternar entre el modelo base y el adaptador sin duplicar pesos completos.
- Investigacion sobre modelos abliterados y razonamiento: combinacion de un modelo base sin direcciones de rechazo con un LoRA de razonamiento de canal de pensamiento, util para estudiar el efecto del ajuste en la calidad de las trazas internas.
- Control de tono en asistentes conversacionales: usar el adaptador para inclinar el registro de las respuestas hacia un estilo redaccional concreto en un asistente de camara de 8192 tokens de contexto de trabajo.
- Evaluacion comparativa de LoRA aplicables dinamicamente: servir como caso de prueba para pipelines que aplican distintos adaptadores GGUF LoRA sobre un mismo modelo base cuantizado, midiendo el impacto de cada uno sin redescargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de entrenamiento es la perdida final de 1.5540 tras 4 epocas, que no es comparable entre modelos ni predictiva de rendimiento en tareas estandar.

## Requisitos de hardware

- VRAM para el adaptador en si: el repositorio ocupa 0.3 GB, por lo que el adaptador bfloat16 cabe en cualquier GPU junto al modelo base.
- VRAM para inferencia: depende enteramente del modelo base Gemma 4 E2B y de la cuantizacion elegida; no se dispone de cifras de pesos ni de VRAM verificadas en la informacion proporcionada.
- GPUs recomendadas: no disponible en la informacion del repositorio. El modelo base es de tamano E2B y cuantizable a GGUF, por lo que presumiblemente puede ejecutarse en GPU de consumo, pero no hay datos confirmados.
- Despliegue: `llama.cpp` con `--lora Sundance-E2B-it-qat-lora.gguf -ngl 99 -c 8192` sobre un GGUF del modelo base; en Python, `transformers` con `Gemma4ForCausalLM` en bfloat16 y `peft` (`PeftModel.from_pretrained`).
- Latencia y throughput: no disponibles.
- Nota practica: el ejemplo de llama.cpp de la model card usa `-ngl 99`, lo que implica descargar todas las capas en GPU; con cuantizaciones Q4_0 el modelo base deberia ser ligero, aunque no se aportan cifras de minutos por token ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat-lora | LoRA r=32 (modelo base E2B) | 8192 (entrenamiento) | Safetensors PEFT + GGUF LoRA | No disponible | Ajuste de estilo sobre Gemma 4 E2B abliterado |
| Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF (modelo base) | E2B (tamano no especificado) | No disponible | GGUF | No disponible | Modelo base abliterado y cuantizado QAT |
| Gemma 4 E2B-it (referencia de familia, sin confirmar en la informacion) | E2B | No disponible | Safetensors/GGUF | No disponible en esta ficha | La informacion no detalla la version oficial |

No se dispone de datos suficientes en la informacion provided para construir una comparativa con alternativas de terceros con cifras de parametros, contexto, rendimiento y licencia; por tanto, la comparativa se limita a las variantes derivadas del propio modelo base.

## Limitaciones y advertencias

- El modelo base ha sido abliterado: se han eliminado las direcciones de rechazo, lo que reduce los mecanismos de negativa ante solicitudes sensibles y conlleva riesgo de comportamiento indeseado o de respuestas dañinas sin filtro por defecto.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de tasas de alucinacion; el ajuste sobre trazas de razonamiento puede reforzar explicaciones plausibles pero incorrectas.
- Licencia no disponible: el repositorio no declara licencia ni la del modelo base; no puede asumirse uso comercial sin verificarlo con el autor y con los terminos del modelo Gemma original.
- Idiomas no disponibles: la model card no especifica cobertura linguistica; el comportamiento en castellano y en otros idiomas distintos del ingles no esta garantizado.
- Longitud de contexto: el entrenamiento se limito a 8192 tokens; el comportamiento mas alla de esa longitud depende del modelo base y no esta documentado.
- Datos de entrenamiento no verificados: la cifra de 12 000 trazas de razonamiento sobre 11 400 conversaciones es inconsistente o indica datos multirrespuesta sin detallar; la composicion y procedencia del dataset no se publica.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria y de reportes de calidad.
- Dependencia de una reconstruccion manual: el ejemplo de `transformers` requiere un checkpoint bfloat16 reconstruido a partir del GGUF del modelo base, un paso no automatizado y no estandarizado.
- Compatibilidad del adaptador GGUF: la aplicacion con `llama.cpp` depende de que la cuantizacion del modelo base sea compatible con las tensores del adaptador; no hay garantia documentada para cuantizaciones distintas de Q4_0/bfloat16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-lora
- Modelo base: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Family Gemma (referencia): no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada

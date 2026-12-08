# fengpeisheng1/Qwen2-7B-Multilingual-Impish-RP

## Resumen

Qwen2-7B-Multilingual-Impish-RP es un checkpoint fusionado (merge) que combina dos ajustes finos del modelo base Qwen2-7B: por un lado, Maywell/Qwen2-7B-Multilingual-RP, orientado a conversacion de rol multilingue, y por el otro, SicariusSicariiStuff/Impish_QWEN_7B-1M, un fine-tune con ventana de contexto extendida a 1 millon de tokens. La fusion se ha realizado mediante SLERP por capas, con una programacion de coeficientes distinta para los modulos de atencion y los de MLP, y se distribuye en formato safetensors en bfloat16.

El objetivo del modelo es preservar las capacidades multilingues de rol y escritura creativa del primer componente mientras incorpora parte del comportamiento del segundo, todo ello sobre la arquitectura transformer densa de Qwen2-7B. Se trata de un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), con licencia Apache 2.0 y soporte declarado para chino, ingles, coreano y japones.

Su relevancia es acotada: es un merge comunitario sin benchmarks publicados, sin descargas ni interacciones registradas en el momento de la ficha, y pensado para experimentacion en generacion de texto conversacional y narrativa. No es un modelo de proposito general validado para produccion, sino una variante de nicho para tareas de roleplay y storywriting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fusion por capas mediante SLERP |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita en la informacion proporcionada; uno de los modelos base declara ventana de 1M tokens, pero el merge no confirma que la conserve |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors en bfloat16, es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Chino (zh), ingles (en), coreano (ko), japones (ja) |
| Licencia | Apache 2.0 (con terminos upstream de Tongyi Qianwen) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de una fusion de pesos entre dos fine-tunes de Qwen2-7B. La arquitectura subyacente es la de Qwen2, un transformer decoder-only denso con atencion por grupos de consultas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings RoPE. El merge utiliza el metodo SLERP con un esquema de coeficientes `t` dependiente de la capa y del tipo de modulo: para `self_attn` aplica la secuencia [0, 0.5, 0.3, 0.7, 1] y para `mlp` la secuencia inversa [1, 0.5, 0.7, 0.3, 0], con un valor por defecto de 0,5 para el resto de tensores. El modelo base de referencia para el merge es Maywell/Qwen2-7B-Multilingual-RP.

No se dispone de informacion sobre el volumen de tokens de entrenamiento de los modelos originales, la composicion de sus datasets ni si se aplicaron tecnicas de RLHF o DPO. El unico detalle tecnico documentado es la configuracion del merge. El segundo componente, Impish_QWEN_7B-1M, sugiere por su nombre una extension de contexto a 1 millon de tokens, pero la model card del merge no detalla como se preserva esa capacidad ni si el resultado final la mantiene.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay.
- Escritura creativa y narrativa (storywriting) en chino, ingles, coreano y japones.
- Conversacion multilingue en los cuatro idiomas declarados.
- Generacion de texto general heredada del modelo base Qwen2-7B.
- Posible soporte de contexto largo si se conserva la ventana extendida del componente Impish (no confirmado en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Roleplay conversacional: el modelo esta disenado especificamente para mantener personajes y estilo narrativo en conversaciones multi-turno, aprovechando el ajuste de rol de Maywell/Qwen2-7B-Multilingual-RP.
- Escritura creativa asistida: generacion de relatos, dialogos y ficcion en cuatro idiomas, adecuado para autores que trabajan en chino, ingles, coreano o japones.
- Prototipado de chatbots con personalidad: util para experimentar con agentes conversacionales con tono definido antes de invertir en un modelo mayor o en un fine-tune propio.
- Localizacion creativa: adaptacion de dialogos y narrativa entre los idiomas soportados, manteniendo registro y estilo.
- Investigacion sobre merges de modelos: sirve como caso de estudio de fusion SLERP por capas con coeficientes diferenciados para atencion y MLP.
- Generacion de contenido para videojuegos o narrativa interactiva: dialogos de personajes no jugadores (NPC) en entornos de prueba o demos.
- Evaluacion comparativa de tecnicas de merge: referencia para medir el efecto de la programacion de coeficientes en las capacidades finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 15-16 GB solo para los pesos, mas memoria para el contexto y el estado de la KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 5-6 GB.
- GPU profesionales recomendadas: A100 (40/80 GB) o H100 para contexto largo y mayor throughput; tambien valido en A10G o L4 con cuantizacion.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16, y en RTX 3090, 4080 o 4070 Ti en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servido de alto rendimiento; llama.cpp y Ollama para cuantizaciones GGUF en local; transformers para uso directo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2-7B-Multilingual-Impish-RP (este) | 7,6 B | No confirmado (posible 1M) | Merge SLERP para roleplay multilingue | Apache 2.0 | Hugging Face, 0 descargas |
| Maywell/Qwen2-7B-Multilingual-RP | 7,6 B | No disponible | Fine-tune de rol multilingue | Apache 2.0 (heredada) | Hugging Face |
| SicariusSicariiStuff/Impish_QWEN_7B-1M | 7,6 B | 1M (declarado en el nombre) | Fine-tune con contexto extendido | No disponible | Hugging Face |
| Qwen2-7B (base) | 7,6 B | 128K (segun version) | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real del merge frente a sus componentes no esta validado.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas factuales y de razonamiento complejo.
- La ventana de contexto extendida del componente Impish no esta confirmada en el merge; no asumir 1M tokens sin verificar.
- El modelo esta especializado en roleplay y narrativa; su rendimiento en tareas tecnicas, codigo o matematicas probablemente sea inferior al de Qwen2-7B base.
- Cobertura linguistica limitada a zh, en, ko y ja; el castellano no esta entre los idiomas declarados.
- Licencia Apache 2.0, pero los modelos upstream derivan de Qwen2-7B y estan sujetos a los terminos de Tongyi Qianwen; revisar obligaciones de atribucion antes de uso comercial.
- Modelo con 0 descargas y 0 interacciones: sin validacion de la comunidad, no recomendable para produccion sin evaluacion propia.
- El merge por capas puede degradar capacidades de forma no uniforme; conviene evaluar por tarea antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/fengpeisheng1/Qwen2-7B-Multilingual-Impish-RP
- Modelo base 1: https://huggingface.co/Maywell/Qwen2-7B-Multilingual-RP
- Modelo base 2: https://huggingface.co/SicariusSicariiStuff/Impish_QWEN_7B-1M

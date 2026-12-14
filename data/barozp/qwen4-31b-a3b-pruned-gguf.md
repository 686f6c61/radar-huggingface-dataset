# barozp/Qwen4-31B-A3B-Pruned-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-GGUF es una cuantizacion GGUF de 2 bits del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario barozp. La particularidad del modelo es que no se trata de una cuantizacion convencional: se han eliminado 38 de los 256 expertos enrutados en cada capa (un 14,8% del total), reduciendo el modelo de 35B a 30,99B parametros antes de aplicar la cuantizacion IQ2_XXS o IQ2_XS. El objetivo es hacer que un modelo MoE de gran tamano quepa en GPUs de consumo con 12 GB de VRAM.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que activa aproximadamente 3B parametros por token. La poda de expertos permite reducir el peso total mientras se mantiene una calidad razonable, medida mediante KLD (divergencia KL) y MMLU-Pro. El autor reporta que la variante IQ2_XXS (10,41 GB) tiene un KLD un 5,5% inferior al de la curva de Unsloth al mismo tamano y supera a UD-IQ1_S en el conjunto MMLU-Pro de 12.032 items, aunque en el conjunto de 3.000 items los archivos de Unsloth estan por delante.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de ~31B parametros en tarjetas de 12 GB (RTX 3060, RTX 4070, etc.) con contexto de hasta 32k tokens, algo que sin la poda de expertos requeriria al menos 16-24 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con expert pruning |
| Parametros totales | 30.991.996.800 (31B) |
| Parametros activos | ~3B (heredado del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 16k y 32k (segun archivo y VRAM disponible) |
| Tipos de cuantizacion | IQ2_XXS (10,41 GB), IQ2_XS (11,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo engram separado (IQ4_NL o Q2_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos enrutados por capa, de los cuales se activa un subconjunto por token (aproximadamente 3B parametros activos). La innovacion de esta publicacion no reside en el entrenamiento sino en la poda post-entrenamiento: se eliminan 38 expertos por capa (los menos utilizados, presumiblemente) y se conservan 218, lo que reduce el total de parametros de 35B a 31B. Posteriormente se aplica cuantizacion IQ2_XXS o IQ2_XS sobre los pesos restantes.

El autor menciona que los archivos se obtuvieron recortando los GGUF dinamicos de Unsloth (UD-IQ2_XXS y UD-IQ2_XS), es decir, partiendo de cuantizaciones ya optimizadas y eliminando los expertos podados. Ademas, se incluye un archivo engram (tabla de n-gramas) separado que se carga con `--ple` en llama.cpp y que se mapea en memoria desde disco sin consumir VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Razonamiento multi-paso y respuesta a preguntas (heredado del modelo base Qwen4-35B-A3B).
- Generacion de codigo y matematicas (presumiblemente, aunque no se detalla en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende de las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no se menciona en la model card.
- Vision: no se menciona; el modelo base parece ser solo de texto.
- Uso como agente multi-paso: no confirmado explicitamente, pero el contexto de 32k y la naturaleza del modelo base lo permiten tecnicamente.

## Casos de uso

- Despliegue en GPUs de consumo con 12 GB de VRAM: el archivo IQ2_XXS (10,41 GB) permite ejecutar un modelo MoE de 31B parametros en tarjetas como RTX 3060 12GB o RTX 4070, con contexto de 16k tokens y pico de VRAM de 10.398 MiB. Es adecuado para desarrolladores que quieren probar modelos grandes sin hardware profesional.
- Generacion de texto en local para prototipado rapido: gracias a llama.cpp y al formato GGUF, se puede integrar en aplicaciones de escritorio o servidores modestos con latencia aceptable (aunque no se proporcionan cifras de throughput).
- Analisis de documentos largos con contexto de 32k: el archivo IQ2_XS en una GPU de 16 GB permite cargar 32k tokens de contexto (pico de 11.546 MiB), util para resumir articulos, informes o conversaciones extensas.
- Educacion e investigacion: permite a estudiantes e investigadores experimentar con un modelo MoE podado y cuantizado en hardware asequible, comparando su comportamiento con el modelo completo.
- Generacion de codigo en entornos con recursos limitados: si el modelo base conserva capacidades de codigo, se puede usar como asistente de programacion local en un portatil con GPU de 12 GB, aunque el autor no reporta benchmarks de HumanEval.
- Chatbot de atencion al cliente en local: con contexto de 16k y licencia Apache 2.0, se puede desplegar un asistente conversacional multi-turno en una estacion de trabajo con GPU consumer, sin depender de la nube.
- Fine-tuning ligero o experimentacion con LoRA: al ser un GGUF, no es el formato ideal para fine-tuning, pero se puede usar como base para evaluar la calidad tras la poda antes de invertir en el modelo completo.

## Benchmarks y rendimiento

Los datos disponibles en la model card se refieren a KLD (divergencia KL respecto al modelo sin podar en Q8_0) y a MMLU-Pro. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Metrica | IQ2_XXS (este repo) | IQ2_XS (este repo) | Unsloth UD-IQ1_S | Unsloth UD-IQ1_M | Unsloth UD-IQ2_XXS | Modelo completo (Q8_0) |
|---|---|---|---|---|---|---|
| Tamano backbone | 10,41 GB | 11,36 GB | 9,7 GB (aprox.) | 10,7 GB (aprox.) | 11,88 GB | - |
| KLD vs Q8_0 (↓) | 0,1547 | 0,1363 | 0,1905 (29B IQ1_M) | 0,1490 | 0,1189 | 0 |
| MMLU-Pro (3.000 items) | no reportado directamente | no reportado directamente | 72,37 (29B IQ1_M) | 75,70 | 76,50 | 79,33 |
| MMLU-Pro (12.032 items) | superior a UD-IQ1_S | - | - | - | - | 79,01 |

Nota: la model card indica que en el conjunto de 3.000 items, los archivos de Unsloth estan por delante de los de este repo (diferencia de -1,40 y -1,47 puntos en MMLU-Pro para IQ2_XXS e IQ2_XS respectivamente, con intervalos de confianza que no incluyen el cero en el caso de IQ2_XXS). En el conjunto de 12.032 items, el IQ2_XXS de este repo supera a UD-IQ1_S. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - IQ2_XXS: 10,41 GB de pesos; pico de 10.398 MiB a 16k contexto (KV cache q8_0) y 10.642 MiB a 32k.
  - IQ2_XS: 11,36 GB de pesos; pico de 11.302 MiB a 16k en 12 GB, y 11.546 MiB a 32k (requiere 16 GB).
- GPU recomendadas:
  - 12 GB: RTX 3060 12GB, RTX 4070, RTX 4070 Ti (para IQ2_XXS a 16k y 32k; IQ2_XS a 16k).
  - 16 GB: RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080 (para IQ2_XS a 32k).
- Cabe en GPU consumer: si, en tarjetas de 12 GB y 16 GB segun el archivo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si se importa el GGUF), y potencialmente otros runners compatibles con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el archivo engram (IQ4_NL de 11,52 GB o Q2_0 de 5,77 GB) se mapea desde disco y no consume VRAM; se carga con `--ple` en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (vs Q8_0) | MMLU-Pro (3k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-31B-A3B-Pruned IQ2_XXS (este) | 31B (3B activos) | 16k/32k | 0,1547 | no reportado directamente (inferior a Unsloth UD-IQ1_M en ~1,4 pts) | Apache 2.0 | Hugging Face |
| Qwen4-31B-A3B-Pruned IQ2_XS (este) | 31B (3B activos) | 16k/32k | 0,1363 | no reportado directamente (inferior a Unsloth UD-IQ2_XXS en ~1,47 pts) | Apache 2.0 | Hugging Face |
| Qwen4-33B-A3B-Pruned IQ2_XXS (mismo autor) | 33B (3B activos) | 16k/32k | 0,1380 | 74,37 | Apache 2.0 | Hugging Face |
| Qwen4-29B-A3B-Pruned IQ1_M (mismo autor) | 29B (3B activos) | 16k/32k | 0,1968 | 71,40 | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ1_M (sin podar) | 35B (3B activos) | 16k/32k | 0,1490 | 75,70 | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ2_XXS (sin podar) | 35B (3B activos) | 16k/32k | 0,1189 | 76,50 | Apache 2.0 | Hugging Face |

La comparativa muestra que, a igualdad de tamano, los archivos podados de este repo no superan sistematicamente a los de Unsloth en MMLU-Pro, aunque ofrecen alternativas con menor KLD en algunos casos (por ejemplo, el 33B IQ2_XXS tiene KLD 0,1380 frente a 0,1490 de UD-IQ1_M). El modelo completo Qwen4-35B-A3B (Q8_0) obtiene 79,33 en MMLU-Pro (3k items) y 79,01 en el conjunto de 12k items.

## Limitaciones y advertencias

- La poda de expertos introduce una perdida de calidad medible: en MMLU-Pro (3k items), los archivos de este repo estan por detras de los de Unsloth con tamanos similares (diferencias de -1,40 y -1,47 puntos).
- El KLD es superior al de Unsloth en varios casos (0,1547 vs 0,1490 para IQ2_XXS; 0,1363 vs 0,1189 para IQ2_XS), lo que indica mayor divergencia respecto al modelo original.
- La cuantizacion de 2 bits (IQ2_XXS, IQ2_XS) es agresiva y puede degradar tareas que requieran precision numerica o razonamiento complejo; no se recomienda para produccion critica sin evaluacion adicional.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones idiomaticas especificas; se heredan las del modelo base Qwen4-35B-A3B, no documentadas en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B podria tener condiciones adicionales (no especificadas aqui); se recomienda verificar la licencia del modelo original.
- El archivo engram es necesario para el funcionamiento completo y debe descargarse por separado; sin el, el modelo puede no cargar correctamente en llama.cpp.
- El rendimiento en latencia y throughput no esta documentado; el uso de 2 bits puede implicar velocidades de decodificacion menores que cuantizaciones de 4 bits en algunas GPU.
- La poda de expertos es una tecnica experimental; no hay garantia de que el comportamiento sea consistente en todos los dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante 29B (205 expertos): https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante 33B (230 expertos): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Variante uncensored: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Variante MLX para Apple Silicon: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
- Archivo IQ2_XXS: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF/blob/main/Qwen4-31B-A3B-Pruned-IQ2_XXS.gguf
- Archivo IQ2_XS: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF/blob/main/Qwen4-31B-A3B-Pruned-IQ2_XS.gguf

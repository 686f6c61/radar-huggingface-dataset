# jesdga/Qwen3.8-27B-Basalt

## Resumen

Qwen3.8-27B-Basalt es un paquete de pesos para el motor de inferencia Basalt, desarrollado por el usuario jesdga, que empaqueta el checkpoint cuantizado Qwen3.8-27B-QUASAR-NVFP4 (procedente de QUASAR-QAT, a su vez derivado de Qwen/Qwen3.8-27B) en un unico fichero autocontenido de 19,7 GiB con pesos, tokenizador, capa MTP, drafter de bloques DFlash 2 y torre de vision. El objetivo es ejecutar un modelo denso de 27.000 millones de parametros en una sola GPU NVIDIA Blackwell (sm_120, por ejemplo una RTX 5090) con cuantizacion NVFP4, activaciones de 16 bits en decodificacion y contexto de hasta 262.144 tokens.

El modelo resuelve el problema de desplegar localmente un LLM de gran tamano con calidad cercana a BF16 (KLD media de 0,0262 frente a la referencia BF16, 92,82 % de coincidencia en top-1) manteniendo velocidades altas gracias a decodificacion especulativa verificada. Es relevante porque combina un formato de pesos especifico de Blackwell, una ventana de contexto muy larga que cabe en 32 GB de VRAM con KV en int8 y compatibilidad con las APIs de OpenAI y Anthropic, lo que facilita integrarlo en herramientas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas GDN, atencion y MLP, capa MTP y drafter de bloques DFlash 2 |
| Parametros totales | 27.000 millones (modelo denso; no hay parametros activos separados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (proyecciones GDN, atencion y MLP), FP8 (cabeza de salida), BF16 (proyecciones a/b de GDN, embeddings, torre de vision), Q8_0 (capa MTP y drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, fichero autocontenido de 19,7 GiB) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 27.000 millones de parametros con capas GDN (Gated Delta Network), atencion y MLP. El checkpoint del que deriva, Qwen3.8-27B-QUASAR-NVFP4, es un modelo entrenado con cuantizacion consciente (QAT) en formato NVFP4 por QUASAR-QAT, lo que permite que las proyecciones principales operen en 4 bits sin la perdida habitual de un post-entrenamiento de cuantizacion. El paquete Basalt conserva esas proyecciones NVFP4 bit a bit, convierte la cabeza de salida BF16 a filas FP8 con un unico redondeo y mantiene en BF16 las proyecciones a/b de GDN, los embeddings y la torre de vision.

La innovacion principal del empaquetado es la decodificacion especulativa mediante un drafter de bloques DFlash 2 (procedente de z-lab/Qwen3.8-27B-DFlash2) y una capa MTP en Q8_0. El modelo verifica cada borrador, de modo que en modo greedy la salida es identica a la decodificacion plana, y en modo muestreado se usa speculative sampling para preservar exactamente la distribucion del modelo. La decodificacion mantiene activaciones de 16 bits; solo las lecturas de prompt usan activaciones de 4 bits, tal como se entreno QUASAR. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262.144 tokens.
- Razonamiento y generacion de codigo (el modelo base Qwen3.8-27B es un LLM generalista; la model card no detalla benchmarks de codigo).
- Vision: incluye torre de vision en BF16 y modo `vision: dynamic` en la configuracion de Basalt.
- Decodificacion especulativa con drafter DFlash 2: 90 tok/s en plano y hasta 262 tok/s con drafting en chat, 776 tok/s en salida estructurada y 194 tok/s en prosa.
- Procesamiento paralelo de peticiones (`--parallel 2` y `--parallel 4`), con 408 y 566 tok/s agregados respectivamente.
- Servidor compatible con las APIs de OpenAI y Anthropic, lo que permite usar clientes y SDKs existentes.
- Soporte de KV cache en fp16 o int8; con int8 el contexto completo de 262.144 tokens cabe en una GPU de 32 GB.
- No se menciona soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente local de contexto largo: el modelo puede mantener conversaciones o analizar documentos de cientos de miles de tokens (hasta 262.144) en una unica GPU de 32 GB usando KV en int8, lo que lo hace adecuado para analisis de repositorios, contratos o expedientes completos sin trocear.
- Servidor de inferencia compatible con OpenAI/Anthropic: al exponer las mismas APIs, se puede sustituir un endpoint en la nube por el servidor Basalt local sin reescribir clientes, util para entornos con requisitos de privacidad.
- Generacion estructurada de alta velocidad: con 776 tok/s en modo drafting para salida estructurada, es adecuado para rellenar JSON, extraer entidades o generar formularios en pipelines de datos.
- Procesamiento por lotes con paralelismo: con `--parallel 4` y 566 tok/s agregados, puede atender varias peticiones concurrentes en una sola RTX 5090, por ejemplo para clasificacion o resumen masivo de documentos.
- Analisis de imagenes y documentos escaneados: la torre de vision integrada permite tareas de comprension visual (descripcion, extraccion de texto, respuesta a preguntas sobre imagenes) dentro del mismo motor.
- Prototipado de agentes y asistentes de codigo en local: la combinacion de contexto largo y salida rapida en chat (262 tok/s con drafting) permite iterar sobre prompts y flujos multi-turno sin coste de API.
- Evaluacion de cuantizacion: el paquete incluye referencias de calidad (PPL, KLD, coincidencia top-1) frente a BF16, lo que permite medir el impacto de NVFP4 en tareas propias antes de pasar a produccion.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 de 512 tokens, comparando con el modelo BF16 de referencia (PPL 6,741):

| KV cache | PPL | KLD media | Coincidencia top-1 |
|---|---:|---:|---:|
| fp16 | 6,839 | 0,0262 | 92,82 % |
| int8 | 6,826 | 0,0259 | 92,89 % |

Rendimiento en una RTX 5090 a 400 W con `--kv fp16` y primeras ejecuciones en frio:

| Escenario | tok/s |
|---|---:|
| Lectura de prompt, 4k tokens | 12.735 |
| Lectura de prompt, 16k tokens | 10.850 |
| Lectura de prompt, 32k tokens | 8.751 |
| Lectura de prompt, 64k tokens | 6.201 |
| Decodificacion plana | 90 |
| Decodificacion con drafting, chat | 262 |
| Decodificacion con drafting, estructurada | 776 |
| Decodificacion con drafting, prosa | 194 |
| `--parallel 2`, todos los slots | 408 |
| `--parallel 4`, todos los slots | 566 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero de pesos ocupa 19,7 GiB; con KV en int8 el contexto completo de 262.144 tokens cabe en una GPU de 32 GB.
- GPU recomendadas: NVIDIA Blackwell con sm_120, como la RTX 5090 (los datos de rendimiento se midieron en una RTX 5090 a 400 W). El motor Basalt esta orientado a Blackwell, por lo que no se indica soporte para A100, H100 u otras arquitecturas.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB). No se indica compatibilidad con GPUs de menos VRAM o de arquitecturas anteriores.
- Despliegue: motor Basalt 0.4.0 o superior (`bin/basalt serve --config basalt_config.json`), con servidor compatible con las APIs de OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: lectura de prompt de 12.735 tok/s a 4k y 6.201 tok/s a 64k; decodificacion plana de 90 tok/s y hasta 776 tok/s con drafting en salida estructurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Basalt | 27B denso | 262.144 | `.basalt` (NVFP4) | Apache-2.0 | Solo motor Basalt en Blackwell |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 | 27B denso | no disponible | NVFP4 | Apache-2.0 | Checkpoint base cuantizado con QAT |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | no disponible | no disponible | Modelo original BF16 |

La informacion disponible no incluye datos de rendimiento de los modelos base ni de alternativas de otros fabricantes, por lo que no es posible establecer una comparativa cuantitativa mas alla de la relacion de derivacion entre los tres modelos citados.

## Limitaciones y advertencias

- Dependencia de hardware: el motor Basalt esta disenado para NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores como Ampere, Ada o Hopper segun la informacion disponible.
- Dependencia de software: requiere Basalt 0.4.0 o superior y el formato propietario `.basalt`; no es un GGUF ni un safetensors estandar, por lo que no se puede cargar en vLLM, llama.cpp u otros motores sin conversion.
- Cuantizacion NVFP4: aunque la calidad es cercana a BF16 (KLD 0,0262), existe una perdida medible frente a la referencia (PPL 6,839 frente a 6,741) que puede afectar a tareas sensibles.
- La decodificacion con activaciones de 4 bits solo se usa en lectura de prompt; cualquier cambio en el motor o en la configuracion puede alterar el comportamiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- La licencia Apache-2.0 permite uso comercial, pero el motor Basalt es MIT y el checkpoint base y el drafter son tambien Apache-2.0; conviene verificar las condiciones de cada componente.
- El rendimiento publicado corresponde a una RTX 5090 a 400 W con KV fp16 y ejecuciones en frio; los numeros varian entre versiones del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Checkpoint base cuantizado: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Web del proyecto: https://basaltllm.com
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen38-27b.md
- Metodologia de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality.md
- Documentacion del formato de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
- Dataset de referencias KLD: https://huggingface.co/datasets/jesdga/basalt-kld-bases

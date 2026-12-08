# MissingPackage/Qwen3.5-0.8B-knapquant-GGUF

## Resumen

Qwen3.5-0.8B-knapquant-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3.5-0.8B, publicada por el usuario MissingPackage. No se trata de un modelo nuevo, sino de una recompresion del modelo base de Qwen (752.393.024 parametros reales en safetensors) en la que el tipo de cuantizacion de cada tensor se elige mediante una busqueda end-to-end bajo un presupuesto de bytes, en lugar de aplicar un esquema K-quant uniforme.

El interes practico esta en el metodo: cada tensor se cuantiza primero a todos los tipos disponibles (de IQ2_XXS a Q8_0) con la importance matrix de Unsloth y `llama-quantize` estandar, se refina con GPTQ y GSQ en el FFN, y finalmente una busqueda RCO selecciona un candidato por tensor minimizando la divergencia KL del modelo completo sobre texto de calibracion. El resultado son ficheros del mismo tamano que los Unsloth Dynamic equivalentes pero con mejor retencion de calidad en el tramo bajo de bits.

Es relevante ahora porque el tramo sub-1B es el que mas sufre con cuantizaciones agresivas: en el fichero de 338 MB la version Unsloth colapsa en GSM8K (0,2 puntos) mientras la de este repositorio mantiene 32,0. Para despliegues en CPU, movil o dispositivos embebidos, esa diferencia es la que separa un modelo usable de uno que no lo es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B; el repositorio solo distribuye GGUF cuantizados) |
| Parametros totales | 752.393.024 (safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso (`-c 32768`); el maximo nativo del base no se detalla |
| Tipos de cuantizacion | GGUF mixta por tensor: 3,59 bpw (338 MB), 4,44 bpw (417 MB), 5,23 bpw (492 MB); candidatos por tensor de IQ2_XXS a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen3.5-0.8B) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: parte de Qwen/Qwen3.5-0.8B y produce tres ficheros GGUF. El pipeline de cuantizacion tiene cinco pasos descritos en la model card: cuantizacion de cada tensor a todos los tipos con la importance matrix de Unsloth y `llama-quantize` estandar; refinado GPTQ de cada tipo K-quant e IQ4_XS en formato GGUF al mismo numero de bytes; una mochila exacta sobre una KL predicha por tipo de tensor para fijar la asignacion inicial y el presupuesto de bytes; busqueda RCO de ISTA-DASLab (arXiv 2605.00649, codigo sin modificar) que elige un candidato por tensor, refinado o no, minimizando la KL del modelo completo sobre texto de calibracion (web, chat, matematicas, codigo); y finalmente refinado in situ del FFN con GPTQ y despues GSQ (arXiv 2604.18556). Los mapas de tipos estan en `type-maps/` y el codigo en github.com/MissingPackage/knapquant.

La innovacion esta en la granularidad de la decision: no se elige un tipo global para todo el modelo, sino que la asignacion se optimiza por tensor bajo una restriccion de bytes totales, con la KL medida sobre el modelo completo como funcion objetivo. El autor reporta que los ficheros tienen el mismo tamano que los Unsloth Dynamic equivalentes, lo que permite una comparacion directa a igualdad de presupuesto. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Qwen.

## Capacidades

- Generacion de texto conversacional en un modelo de 0,75B parametros, orientado a despliegue en el borde.
- Modo thinking opcional: desactivado por defecto, se activa con `chat_template_kwargs: {"enable_thinking": true}` en la peticion.
- Razonamiento aritmetico basico: el autor reporta 52,4 puntos en GSM8K con el fichero de 5,2 bpw y thinking desactivado.
- Solo texto: no incluye proyector de vision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.

## Casos de uso

- Inferencia en movil y dispositivos embebidos: el fichero de 338 MB cabe en el almacenamiento y la memoria de un telefono de gama media; con 3,59 bpw se obtiene un modelo conversacional funcional donde un IQ2_XXS convencional falla en tareas de calculo.
- Asistente local en CPU sin GPU: con llama.cpp y `-ngl 0` el fichero de 492 MB se ejecuta en cualquier portatil moderno; util para prototipos offline que no pueden enviar datos a la nube.
- Clasificacion y extraccion de informacion en pipelines por lotes: el contexto de 32.768 tokens permite procesar documentos completos en una sola pasada para tareas de etiquetado o resumen extractivo, donde la latencia no es critica.
- Filtrado previo en un sistema de dos etapas: usar el 0,8B cuantizado como primera pasada para descartar consultas triviales o enrutar peticiones, reservando un modelo mayor para los casos complejos.
- Razonamiento aritmetico de un solo paso: con GSM8K en 52,4 puntos en el fichero de 5,2 bpw, es viable para calculos encadenados simples en asistentes de compras o gestion de gastos, siempre con verificacion posterior.
- Experimentacion con tecnicas de cuantizacion: los mapas de tipos en `type-maps/` y el codigo de knapquant permiten reproducir el metodo sobre otros modelos y comparar asignaciones por tensor frente a esquemas uniformes.
- Generacion de texto en entornos con memoria muy restringida: el fichero de 417 MB (4,44 bpw) ofrece un compromiso intermedio con 49,0 puntos en GSM8K, adecuado para dispositivos con menos de 1 GB de RAM disponible para el modelo.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con llama.cpp `6c84c7d`. En cada celda, el primer valor corresponde a este repositorio y el segundo al fichero Unsloth publico del mismo tamano. La columna "5 tasks" es la media de HellaSwag, Winogrande, ARC easy, ARC challenge y MMLU.

| Tamano | KL desde bf16 (menor es mejor) | 5 tasks (mayor es mejor) | GSM8K (mayor es mejor) |
|---|---|---|---|
| bf16 | 0 | 45,8 | 54,6 |
| 338 MB (3,59 bpw) | 0,188 / 1,171 | 42,7 / 35,9 | 32,0 / 0,2 |
| 417 MB (4,44 bpw) | 0,052 / 0,355 | 43,8 / 40,5 | 49,0 / 3,0 |
| 492 MB (5,23 bpw) | 0,023 / 0,080 | 45,8 / 44,3 | 52,4 / 38,8 |

Detalles de medicion: la KL se calcula sobre wikitext-2 test con 240 fragmentos de 512 tokens mediante `llama-perplexity --kl-divergence`. GSM8K usa los primeros 500 problemas de test con thinking desactivado y el muestreo recomendado por Qwen y Unsloth (temperatura 0,7, top_p 0,8, top_k 20, presence penalty 1,5, limite de 4096 tokens). El autor senala que los dos ficheros Unsloth pequenos entran en bucle (388 y 206 de 500 generaciones), mientras que el fichero de 338 MB de este repositorio lo hace en 64 casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el contexto. El fichero de 338 MB exige en torno a 0,5-0,7 GB con contexto corto; el de 492 MB, en torno a 0,8-1,2 GB; con 32.768 tokens de contexto la cache KV anade una cantidad dependiente de la configuracion de atencion del modelo base, no detallada por el autor.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM sirve; una RTX 4090 o A100 esta sobredimensionada para este modelo y solo tiene sentido si se ejecuta en paralelo con otros procesos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en iGPU y en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` del repositorio sugiere compatibilidad con endpoints alojados.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad; en CPU, un modelo de 0,75B a 3-5 bpw suele generar decenas de tokens por segundo en hardware moderno, pero es una estimacion no verificada en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-knapquant 5,2 bpw | 752 M | 32.768 (ejemplo) | 52,4 | apache-2.0 | GGUF |
| Qwen3.5-0.8B Unsloth UD-Q3_K_XL (mismo tamano) | 752 M | no disponible | 38,8 | apache-2.0 | GGUF |
| Qwen3.5-0.8B bf16 | 752 M | no disponible | 54,6 | apache-2.0 | safetensors |

La comparacion directa a igualdad de tamano es la que aporta el autor: a 492 MB, la diferencia en GSM8K es de 13,6 puntos a favor de knapquant y la KL se reduce de 0,080 a 0,023. Frente al bf16, el fichero de 5,2 bpw pierde 2,2 puntos en GSM8K y 0 puntos en la media de 5 tasks. No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas sub-1B de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay proyector de vision, por lo que no puede procesar imagenes.
- El modo thinking esta desactivado por defecto; sin activarlo explicitamente, las tareas que requieren razonamiento encadenado rinden por debajo de lo esperado.
- En el fichero de 338 MB el modelo sigue entrando en bucle en 64 de 500 generaciones de GSM8K, aunque muy por debajo de los 388 y 206 de las alternativas Unsloth del mismo tamano.
- La perdida de calidad respecto a bf16 es medible en el tramo bajo: 0,188 de KL a 3,59 bpw y 22,6 puntos de caida en GSM8K.
- Riesgo de alucinacion: inherente a un modelo de 0,75B; no se publican evaluaciones de factualidad ni de sesgos.
- Idiomas soportados no declarados; no se debe asumir un rendimiento multilingue equivalente al de modelos mayores de la misma familia.
- Licencia apache-2.0 heredada del base, permisiva para uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El metodo depende de la importance matrix de Unsloth y de la calibracion con texto de web, chat, matematicas y codigo; el rendimiento fuera de esos dominios no esta evaluado.
- Los ficheros se publicaron en septiembre de 2026 y el repositorio tiene 378 descargas y 0 likes, por lo que la validacion por parte de la comunidad es todavia escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MissingPackage/Qwen3.5-0.8B-knapquant-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Version de 4B de la misma familia: https://huggingface.co/MissingPackage/Qwen3.5-4B-knapquant-GGUF
- Codigo del metodo knapquant: https://github.com/MissingPackage/knapquant
- Paper de la busqueda RCO: https://arxiv.org/abs/2605.00649
- Paper de GSQ: https://arxiv.org/abs/2604.18556

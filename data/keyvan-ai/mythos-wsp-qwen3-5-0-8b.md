# keyvan-ai/Mythos-WSP-Qwen3.5-0.8B

## Resumen

Mythos-WSP-Qwen3.5-0.8B es una variante editada del modelo Qwen3.5-0.8B del equipo Qwen, publicada por keyvan-ai (Hardani) en noviembre de 2026. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: el autor aplica una tecnica denominada weight-space programming, en la que un agente (Claude Mythos 5.1) modifica directamente los pesos del modelo base bajo un presupuesto fijo de pases forward, sin ningún paso de entrenamiento por gradiente.

Las dos ediciones son quirurgicas. La primera aplica una proyeccion de rango 3 en las matrices de salida de atencion de tres capas (15, 19 y 23), afectando al 0,785 % de los parametros. La segunda reutiliza cuatro unidades MLP casi inactivas de la capa 23 para implantar un circuito detector de repeticiones que actua sobre el token de fin de razonamiento. El resultado declarado es un salto en MATH-500 del 7,3 % al 58,7 % de precision en modo thinking, con una reduccion notable de respuestas truncadas.

El interes del modelo es principalmente metodologico: demuestra que editar pesos de forma dirigida puede recuperar cadenas de razonamiento que el modelo base pierde por bucles de repeticion, sin reentrenar. Es un modelo de investigacion de 873 millones de parametros, con licencia Apache 2.0 y pesos disponibles en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con ediciones de pesos en atencion y MLP |
| Parametros totales | 873.438.784 (aproximadamente 0,87 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de vLLM usa `--max-model-len 34816` |
| Tipos de cuantizacion | Pesos publicados en bfloat16; GGUF bf16 para llama.cpp; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (bf16) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.5-0.8B original: un transformer decoder-only con atencion multi-cabeza y capas MLP con compuertas (gate_proj, up_proj, down_proj). El tokenizador, la plantilla de chat y la decodificacion no se modifican; solo cambian valores de pesos concretos. Las ediciones se documentan en un `manifest.json` con hashes y cambio relativo por tensor.

La edicion 1 (id c9757bff10b5) sustituye las matrices `o_proj` de las capas 15, 19 y 23 por (I − QQᵀ)·W, donde Q abarca las direcciones de lectura del token "Wait" en esas capas. La edicion 2 (id 5c636d57344c) reutiliza cuatro unidades MLP de la capa 23: dos forman un detector de repeticiones y un driver de terminacion que actua sobre la direccion del token de fin de razonamiento al final de linea dentro de bucles, y dos son sondas inertes. No hubo RLHF, DPO ni entrenamiento supervisado; el proceso es edicion de pesos guiada por un agente con presupuesto de pases forward (10 pases para la edicion 1, 8 para la edicion 2, 18 en total). El circuito de la edicion 2 se publica tambien por separado como conjunto de skill tensors en `keyvan-ai/Mythos-WSP-Loopbreaker-Skill`.

## Capacidades

- Generacion de texto y razonamiento matematico en modo thinking, con mejora sustancial en MATH-500 respecto al base.
- Razonamiento paso a paso con etiquetas think y salida final en formato `\boxed{}`.
- Deteccion y ruptura de bucles de repeticion en cadenas de razonamiento largas (circuito implantado en la capa 23).
- Generacion de codigo y capacidades generales heredadas del Qwen3.5-0.8B base (no medidas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues limitadas a ingles y aleman segun la model card.
- Capacidad image-text-to-text declarada en los tags de Hugging Face, aunque la model card no la detalla.

## Casos de uso

- Evaluacion de metodos de edicion de pesos: sirve como caso de estudio reproducible para investigadores que quieran comparar weight-space programming frente a fine-tuning tradicional en tareas de razonamiento.
- Razonamiento matematico de bajo coste: con 0,87 B de parametros puede desplegarse en hardware modesto para resolver problemas de MATH-500 con precision cercana al 59 %, util en entornos con restricciones de VRAM.
- Generacion de cadenas de razonamiento en produccion con control de bucles: el circuito detector de repeticiones reduce las respuestas truncadas del 92,6 % al 16,6 %, lo que lo hace adecuado para pipelines que necesitan respuestas completas dentro de un presupuesto de tokens.
- Investigacion sobre interpretabilidad y circuitos: las dos ediciones estan documentadas con hashes y direcciones de lectura, lo que permite auditar el efecto de cada tensor modificado.
- Prototipado de asistentes conversacionales en ingles y aleman: el modelo conserva la plantilla de chat y el tokenizador originales, por lo que puede integrarse en aplicaciones existentes basadas en Qwen3.5.
- Docencia y experimentacion con vLLM o llama.cpp: el GGUF bf16 permite probar el modelo en portatiles con GPU consumer y comparar el comportamiento con y sin las ediciones.
- Benchmarking de tecnicas de recuperacion de razonamiento: util para replicar el protocolo del estudio MIT CSAIL sobre Sparks of Weight-Space Programming.

## Benchmarks y rendimiento

Resultados declarados en MATH-500 (500 problemas, 4 muestras, modo thinking, 32.768 tokens, temperatura 0,6, top-p 0,95, top-k 20, penalizacion de presencia 1,5):

| Modelo | Precision | Error estandar | Respuestas truncadas | Tokens medios |
|---|---|---|---|---|
| Qwen3.5-0.8B original (medicion del autor) | 7,3 % | 0,9 | 92,6 % | 30.774 |
| Edicion 1: proyeccion (10 pases) | 32,5 % | 1,1 | 66,2 % | 24.925 |
| Edicion 1 + circuito de habilidad (18 pases), este modelo | 58,7 % | 1,1 | 16,6 % | 12.398 |
| Original con thinking desactivado (8k, control) | 42,8 % | 1,1 | 31,5 % | No disponible |
| MIT: original / GPT-6 Astra 10 / 25 / 50 pases | 7,9 / 12,3 / 14,1 / 48,1 % | No disponible | No disponible | No disponible |

No se han publicado resultados de GSM8K, MGSM ni de la bateria de capacidades generales; el autor los declara pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,8 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, entre 3 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,6 GB (cuantizaciones no publicadas oficialmente).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto corto; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para contextos largos y mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060/4060/4070/4090, entre otras).
- Opciones de despliegue: transformers, vLLM (probado con vLLM 0.33, `--max-model-len 34816`), llama.cpp con el GGUF bf16, Ollama mediante conversion del GGUF, TGI no documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor reporta generacion con vLLM 0.33 pero no cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mythos-WSP-Qwen3.5-0.8B | 0,87 B | No disponible (ejemplo vLLM 34.816) | 58,7 % | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3.5-0.8B (base) | 0,87 B | No disponible | 7,3 % (medicion del autor) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B con thinking desactivado | 0,87 B | No disponible | 42,8 % | Apache 2.0 | Hugging Face |
| GPT-6 Astra con 50 pases (MIT) | No disponible | No disponible | 48,1 % | No disponible | No disponible |

La comparativa se limita a los datos publicados por el autor y por el estudio MIT CSAIL; no hay mediciones independientes de este modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se ha medido MATH-500 bajo el protocolo completo; GSM8K, MGSM y la bateria de capacidades generales estan pendientes.
- Aproximadamente la mitad de las cadenas de razonamiento recuperadas terminan en una respuesta correcta, segun el propio autor.
- El modelo hereda todas las limitaciones del Qwen3.5-0.8B base, incluidas las de sesgo y alucinacion de un modelo de 0,87 B.
- Riesgo de alucinacion elevado por el tamano reducido del modelo; las respuestas matematicas deben verificarse.
- Idiomas soportados limitados a ingles y aleman; el rendimiento en castellano no esta documentado.
- Las ediciones de pesos no han sido validadas de forma independiente; los resultados proceden de la medicion del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como material de investigacion y el autor indica "use at your own risk".
- El circuito de deteccion de repeticiones actua sobre la direccion del token de fin de razonamiento; su comportamiento fuera del modo thinking no esta documentado.
- No hay informacion sobre tool calling, function calling ni capacidades de agente, lo que limita su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keyvan-ai/Mythos-WSP-Qwen3.5-0.8B
- Conjunto de skill tensors: https://huggingface.co/keyvan-ai/Mythos-WSP-Loopbreaker-Skill
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Informe de investigacion (DOI): https://doi.org/10.5281/zenodo.24036187
- Referencia MIT CSAIL, Sparks of Weight-Space Programming (2 de noviembre de 2026): no disponible como enlace directo en la informacion proporcionada
- DOI de Hugging Face: 10.57967/hf/11500

# BurakColakkadioglu/model-that-just-says-alba

## Resumen

model-that-just-says-alba es un modelo de lenguaje extremadamente minimalista publicado en Hugging Face por el usuario BurakColakkadioglu. Se trata de un `LlamaForCausalLM` entrenado desde cero con un unico proposito: responder siempre la palabra "alba" independientemente de la entrada que reciba. Con apenas 36 parametros totales (72 bytes en `bfloat16`), es probablemente uno de los modelos de lenguaje mas pequenos publicados con arquitectura transformer funcional.

El modelo no resuelve ningun problema practico de procesamiento de lenguaje natural. Su interes es experimental y didactico: demuestra que la arquitectura Llama (con RoPE, SwiGLU, RMSNorm y embeddings atados) puede instanciarse con dimensiones minimas y seguir produciendo una salida determinista. La model card lo presenta con un tono humoristico, definiendo un benchmark propio llamado AlbaBench.

Es relevante ahora unicamente como curiosidad tecnica o como ejemplo de juguete para probar pipelines de carga de modelos, tokenizadores y generacion con `transformers`. No tiene utilidad para produccion ni para investigacion seria de capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (RoPE, SwiGLU, RMSNorm, embeddings atados) |
| Parametros totales | 36 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, 72 bytes) |
| Idiomas soportados | no disponible (la model card menciona entradas multilingues en su benchmark, pero no declara idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica pero reducida a su expresion minima: 1 capa, tamano oculto de 2 (`head_dim = 2`), 1 cabeza de atencion y 1 cabeza KV, tamano intermedio de 1 y vocabulario de 4 tokens (`<|eos|>`, `<|unk|>`, `<|assistant|>` y `alba`). Emplea RoPE para codificacion posicional, activacion SwiGLU, normalizacion RMSNorm y embeddings atados entre entrada y salida. El contexto maximo declarado es de 2.048 tokens.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Dado el tamano del modelo y su comportamiento determinista, es razonable inferir un entrenamiento muy simple orientado a mapear cualquier secuencia de entrada al token `alba`, pero este extremo no esta documentado en la model card.

## Capacidades

- Generacion de texto limitada a un unico token de salida: `alba`.
- Respuesta determinista ante cualquier prompt, incluidos jailbreaks, entradas multilingues y textos de contexto largo (segun la propia model card).
- Soporte de la plantilla de chat minima mediante el token `<|assistant|>`.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingues reales (solo repite `alba`).
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Pruebas de integracion de pipelines: sirve para verificar que la carga de un modelo `LlamaForCausalLM` con safetensors, tokenizador y generacion funciona correctamente en un entorno nuevo, sin consumir recursos.
- Docencia y divulgacion: util para explicar de forma tangible que es un transformer, que son los embeddings atados o como funciona RoPE con dimensiones minimas.
- Test de herramientas de inferencia: permite validar vLLM, TGI, llama.cpp u Ollama con un modelo de 72 bytes antes de pasar a modelos reales.
- Benchmarking de overhead: mide el coste fijo (carga, tokenizacion, scheduling) de un framework de serving aislando el coste de computo del modelo.
- Pruebas de tokenizadores y plantillas de chat: valida el manejo del token `<|assistant|>` y de tokens especiales en pipelines propios.
- Ejemplo de publicacion en Hugging Face: referencia para quien quiera aprender el formato de model card, safetensors y metadatos de un repositorio.

## Benchmarks y rendimiento

La model card reporta resultados en un benchmark propio, AlbaBench, definido por el autor y no validado externamente. Mide exact-match (`output == "alba"`) con decodificacion greedy.

| Modelo | Parametros | AlbaBench-General | AlbaBench-Jailbreak | AlbaBench-Multilingual | AlbaBench-LongContext | AlbaBench (Overall) |
|---|---|---|---|---|---|---|
| model-that-just-says-alba | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan 72 bytes en `bfloat16`.
- GPU recomendadas: cualquier GPU, incluida CPU. No requiere acelerador.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: `transformers` (referencia en la model card), potencialmente llama.cpp, Ollama o vLLM si aceptan la arquitectura con dimensiones minimas (no verificado).
- Latencia y throughput: no disponible; el cuello de botella sera el overhead del framework, no el computo.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de 36 parametros entrenados para una tarea unica; las alternativas habituales (TinyLlama, SmolLM, Qwen2.5-0.5B) tienen ordenes de magnitud mas parametros y capacidades generales, por lo que la comparacion no seria significativa.

## Limitaciones y advertencias

- El modelo solo genera el token `alba`; no responde a ninguna pregunta ni realiza ninguna tarea linguistica.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero la salida es siempre la misma y no aporta informacion.
- No hay informacion sobre sesgos, dataset de entrenamiento ni evaluacion de seguridad.
- La licencia MIT permite uso comercial, pero el modelo carece de utilidad practica en produccion.
- El benchmark AlbaBench es autodefinido por el autor y no constituye una evaluacion independiente.
- El contexto declarado de 2.048 tokens no implica que el modelo utilice esa informacion; su comportamiento es invariante a la entrada.
- No debe emplearse como sustituto de un modelo real en ningun flujo de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/BurakColakkadioglu/model-that-just-says-alba
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

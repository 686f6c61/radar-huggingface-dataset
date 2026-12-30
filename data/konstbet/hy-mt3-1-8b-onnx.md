# konstbet/Hy-MT3-1.8B-ONNX

## Resumen

Hy-MT3-1.8B-ONNX es una conversion a ONNX del modelo de traduccion automatica tencent/Hy-MT3-1.8B, preparada por el usuario konstbet para ejecutarse en el navegador con Transformers.js sobre WebGPU. El modelo base lo desarrolla Tencent y pertenece a la familia Hy-MT3, especializada en traduccion neuronal multilingue en un rango de 1.800 millones de parametros, con arquitectura densa de tipo HunYuanDenseV1ForCausalLM.

Esta variante resuelve el problema de desplegar un traductor multilingue de calidad en entornos web o sin GPU dedicada: al estar cuantizado en int4 con escalas en float16 y empaquetado como un unico fichero de pesos comprimido con zstd, puede cargarse desde una pagina o una aplicacion JavaScript. Es relevante porque cubre mas de 90 idiomas, incluidos espanol, catalan, euskera y gallego, con licencia Apache-2.0, lo que facilita su integracion comercial.

El repositorio ocupa 2,0 GB e incluye el modelo base para transformadores en formato ONNX con operadores fusionados; no se publican datos de contexto maximo, parametros activos ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia HunYuanDenseV1ForCausalLM |
| Parametros totales | sekitar 1.800 millones (según el nombre del modelo; no se detalla en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (q4f16); pesos 4 bits con block_size=32 y escalas float16; KV cache en float16 |
| Idiomas soportados | mas de 90 idiomas, entre ellos zh, en, es, ca, eu, gl, fr, de, it, pt, ru, ja, ko, ar, hi y muchos mas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx_data, con copia comprimida .zst) |

## Arquitectura y entrenamiento

El modelo deriva de tencent/Hy-MT3-1.8B, un modelo de traduccion de arquitectura transformer densa encuadrado en la clase HunYuanDenseV1ForCausalLM. La conversion a ONNX se realizo con ONNX Runtime GenAI 0.17.1 (builder en modo int4 con ejecucion WebGPU) y fusiona operadores como GroupQueryAttention, RotaryEmbedding, SimplifiedLayerNormalization y MatMulNBits para reducir el coste de inferencia.

La dimension simbolica kv_cache_dim de las entradas past_key_values y salidas present se fijo en 128 (la dimension de cabeza) para que Transformers.js pueda crear la cache vacia en la primera pasada de decodificacion. La plantilla de chat se embebe en tokenizer_config.json y config.json incluye la configuracion de Transformers.js con kv_cache_dtype en float16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas con indicacion explicita del idioma de destino en el mensaje de usuario.
- Generacion de texto condicionada por plantilla de chat (mensajes con roles user).
- Ejecucion en navegador mediante Transformers.js sobre WebGPU, sin servidor de inferencia.
- Inferencia determinista disponible con do_sample: false.
- Soporte de decodificacion autoregresiva con cache KV y limite de tokens generados (max_new_tokens).
- Idiomas minoritarios incluidos: catalan, euskera, gallego, yiddish, cantonés (yue), tibetano, mongol, kurdo y otros.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Traduccion de contenido editorial en aplicaciones web: el modelo puede integrarse en un frontend mediante un pipeline de Transformers.js y traducir articulos o fichas de producto a decenas de idiomas sin backend dedicado.
- Asistente de atencion al cliente multilingue: traducir mensajes entrantes al idioma del agente y las respuestas al idioma del cliente en tiempo real, aprovechando el amplio conjunto de idiomas para cobertura global.
- Traduccion de documentacion tecnica en herramientas developer: traducir READMEs, guias de API y mensajes de error para equipos distribuidos, con do_sample: false para mantener resultados reproducibles.
- Localizacion de interfaces de usuario en tiempo de ejecucion: traducir cadenas cortas o dinamicas en una aplicacion de escritorio o movil basada en JavaScript, evitando mantener traducciones precomputadas para todos los idiomas.
- Traduccion de correos y mensajes en herramientas de productividad: procesar hilos de correo con plantillas de chat y traducir entre pares como es-it, es-de o es-zh en clientes web.
- Apoyo a comunidades de idiomas minoritarios: traducir contenidos hacia y desde catalan, euskera, gallego y otras lenguas incluidas, con licencia Apache-2.0 que permite uso comunitario y comercial.
- Evaluacion comparativa de pipelines de traduccion en navegador: servir como referencia reproducible para medir latencia y calidad de modelos cuantizados en WebGPU frente a despliegues en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos q4f16 ocupan aproximadamente 1.074.841.600 bytes sin comprimir (alrededor de 1,0 GB), con cache KV adicional en float16. La memoria total en WebGPU suele situarse por encima de 1,5-2 GB segun longitud de entrada y tokens generados.
- GPU recomendadas: GPU integradas o dedicadas con soporte WebGPU; las RTX 4090, A100 u H100 no son necesarias para ejecucion en servidor, pero el modelo tambien puede correr en entornos con ONNX Runtime si se adapta la exportacion.
- Cabida en GPU consumer: si, cabe en GPU de portatil y de sobremesa con WebGPU (p. ej. GPUs integradas modernas o dedicadas de gama media con al menos 4 GB de memoria).
- Opciones de despliegue: Transformers.js con ONNX Runtime WebGPU (pipeline text-generation, dtype q4f16, device webgpu); el fichero de pesos se distribuye con copia comprimida .zst que Brevier descomprime con fzstd. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no se documentan datos concretos; dependen del complejo WebGPU y de la longitud generada (max_new_tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| konb​et/Hy-MT3-1.8B-ONNX | ~1.8B | no disponible | Apache-2.0 | ONNX q4f16 | Transformers.js/WebGPU |
| tencent/Hy-MT3-1.8B | ~1.8B | no disponible | Apache-2.0 | safetensors (presumible) | Transformers/PyTorch |
| Alternativas de traduccion multilingue de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion y de explicaciones anadidas: la model card recomienda indicar en el prompt que solo se devuelva la traduccion, lo que sugiere que el modelo puede anadir texto extra si no se acota.
- La longitud de contexto no esta documentada; entradas muy largas pueden truncarse o degradar la calidad.
- Al estar cuantizado en int4, y tras una conversion a ONNX, la calidad puede diferir de la version original en PyTorch; conviene evaluar en tareas sensibles.
- El repositorio se plantea como despliegue de navegador; en entornos de servidor de alto rendimiento puede requerir adaptaciones y no se ofrecen recetas de despliegue como vLLM o TGI.
- La licencia Apache-2.0 se hereda del modelo base; el uso comercial esta permitido, aunque es recomendable revisar las condiciones del modelo original tencent/Hy-MT3-1.8B.
- No se documentan sesgos especificos, pero un modelo multilingue de este tamano puede presentar peor rendimiento en idiomas de pocos recursos como gd, ne, as, or o bo.
- Si la GPU no soporta WebGPU o el fichero .zst no se descomprime, el fallback al .onnx_data crudo implica descargas mayores y mas tiempo de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Builder de ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai

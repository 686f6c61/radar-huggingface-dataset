# mradermacher/aletheia-weaver-0.5b-GGUF

## Resumen

Aletheia Weaver 0.5B es un modelo de lenguaje especializado de 0,5 mil millones de parametros, derivado de Qwen2.5-0.5B y ajustado por el autor ahrazzle sobre el dataset Aletheia-Specialists-Dataset-mlabs. Esta orientado a tareas de "cross-domain operators" y deteccion de "language smuggling", es decir, identificacion de contenido que intenta evadir controles mediante mezcla o cambio de idioma. La version aqui descrita es una cuantizacion estatica en formato GGUF publicada por mradermacher para su uso con llama.cpp y motores compatibles.

El modelo conserva la arquitectura transformer de Qwen2.5-0.5B, con 494.032.768 parametros totales y licencia Apache 2.0. Su interes practico reside en el bajo coste de inferencia (los pesos cuantizados ocupan entre 0,4 y 0,6 GB en la mayoria de variantes) y en su especializacion en una tarea concreta de seguridad de contenido, lo que lo hace adecuado como clasificador o filtro ligero en pipelines de moderacion.

No se dispone de informacion detallada sobre la longitud de contexto efectiva tras el ajuste, los idiomas soportados mas alla del ingles declarado en la model card, ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B, un transformer decoder-only denso de 0,5B parametros. Sobre el se ha aplicado un ajuste fino (merged) con el dataset Aletheia-Specialists-Dataset-mlabs, orientado a tareas de especialista en operadores entre dominios y deteccion de smuggling linguistico. La model card menciona la etiqueta "householder-orthogonal", que sugiere el uso de transformaciones ortogonales de Householder durante el ajuste, aunque no se detallan los hiperparametros, el numero de tokens de entrenamiento ni la composicion exacta del dataset.

No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La cuantizacion GGUF es estatica (quantize_version 2, output_tensor_quantised 1), sin variantes weighted/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Deteccion de "language smuggling" y contenido que intenta evadir filtros mediante cambio o mezcla de idioma.
- Operadores entre dominios (cross-domain operators) segun las etiquetas del modelo.
- Formato conversacional (chat) compatible con transformers.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.
- No se documenta soporte multimodal (vision, audio).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Moderacion de contenido en foros y chats: el modelo puede actuar como clasificador ligero para detectar intentos de evasion de filtros mediante mezcla de idiomas, ejecutandose en CPU o GPU de gama baja gracias a sus cuantizaciones de 0,4-0,6 GB.
- Filtro previo en pipelines de seguridad: integrado antes de un LLM mayor, descarta entradas sospechosas de smuggling linguistico y reduce coste de inferencia del modelo principal.
- Clasificacion de tickets de soporte: al ser un modelo conversacional pequeno, puede etiquetar y enrutar consultas en ingles con baja latencia en entornos con recursos limitados.
- Prototipado rapido de especialistas: sirve como base para experimentar con ajuste fino en tareas de deteccion o clasificacion especifica, dado su tamano reducido y licencia permisiva.
- Despliegue en edge o dispositivos con poca VRAM: las variantes Q3_K_S y Q2_K (0,4 GB) permiten inferencia en GPUs integradas o CPU con llama.cpp.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 12 variantes GGUF, util para comparar calidad y velocidad en tareas de clasificacion.
- Investigacion en seguridad de LLM: como modelo especializado en deteccion de evasion linguistica, puede usarse como componente en estudios sobre robustez de filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16) solo para pesos; anadir margen para el contexto KV.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y motores compatibles con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0,5B) se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aletheia Weaver 0.5B (este) | 494M | No disponible | Apache 2.0 | GGUF, safetensors | Especializado en smuggling linguistico y cross-domain operators |
| Qwen2.5-0.5B | 494M | 32K (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base generalista; contexto y benchmarks publicados por Qwen |
| SmolLM2-360M | 360M | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar |
| Gemma 2 2B | 2B | No disponible en esta ficha | Gemma Terms | safetensors, GGUF | Mayor tamano y calidad general, licencia mas restrictiva |

Nota: los datos de contexto y benchmarks de los modelos comparativos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B): capacidad de razonamiento y generacion limitada en comparacion con modelos de mayor tamano.
- Entrenado y declarado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion elevado en tareas generativas abiertas, propio de su escala.
- La especializacion en deteccion de smuggling linguistico puede introducir sesgos hacia falsos positivos en textos multilingues legitimos.
- No hay benchmarks publicados que validen su eficacia real en la tarea objetivo.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base Qwen2.5-0.5B; revisar los terminos del modelo base.
- Las cuantizaciones Q2_K y Q3_K_S reducen la calidad; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre la longitud de contexto efectiva tras el ajuste.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/aletheia-weaver-0.5b-GGUF
- Modelo base (merged): https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Weaver-merged-mlabs
- Dataset: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Modelo Qwen2.5-0.5B original: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

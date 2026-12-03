# ernie-research/Beers-CPT

## Resumen

Beers-CPT es un checkpoint de preentrenamiento continuado (continued pre-training, CPT) perteneciente a la Stage 4 del pipeline multimodal Beers / Cheers V2, desarrollado por ernie-research. Se construye sobre Beers Base y emplea una base Qwen3-VL de aproximadamente 4B parametros (4.974.494.177 parametros reales segun los pesos en safetensors). El modelo unifica generacion de texto, generacion de imagen a partir de texto, edicion de imagen y comprension de imagen en una sola interfaz compatible con Hugging Face Transformers.

Su rasgo tecnico mas distintivo es que la generacion de imagen opera en espacio de pixeles mediante difusion con flow matching y actualizaciones de Euler, por lo que no requiere un VAE separado. Esto simplifica el pipeline de inferencia y elimina la perdida de reconstruccion asociada a los autoencoders latentes. El checkpoint se distribuye en safetensors fragmentados con dtype por defecto bfloat16 y licencia Apache 2.0, lo que permite uso comercial.

El modelo es relevante para quienes investigan modelos multimodales unificados que combinan un backbone vision-language con un decodificador de difusion en pixeles, y para desarrolladores que necesitan un unico modelo para tareas de generacion y comprension de imagen con requisitos de hardware moderados (repo de 9,9 GB). Su adopcion publica es todavia muy reducida (31 descargas y 5 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3-VL 4B con decodificador de difusion en espacio de pixeles (flow matching) |
| Parametros totales | 4.974.494.177 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados (sharded) |

## Arquitectura y entrenamiento

Beers-CPT es un modelo multimodal que combina un backbone vision-language derivado de Qwen3-VL 4B con un mecanismo de generacion de imagen por difusion en espacio de pixeles. La generacion de imagen utiliza flow matching con actualizaciones de Euler, con un scheduler de flujo controlado por el parametro `shift` y un schedule sigma "two-end-dense" parametrizado por `kappa` (0,35 por defecto). Al operar directamente en pixeles, el modelo prescinde de VAE, lo que evita la etapa de decodificacion latente habitual en modelos como Stable Diffusion.

El checkpoint corresponde a la Stage 4 del pipeline Beers / Cheers V2 y se describe como continued pre-training sobre Beers Base. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La resolucion de salida se define en rejillas: cada unidad de `height`/`width` equivale a 16 pixeles, de modo que la configuracion por defecto de 128 x 128 produce imagenes de 2048 x 2048. El modelo requiere `trust_remote_code=True` porque incluye una implementacion custom de Beers.

## Capacidades

- Generacion de texto a imagen (text-to-image) con control de resolucion mediante rejillas de 16 px por unidad.
- Edicion de imagen guiada por instrucciones en lenguaje natural, con guiado de imagen de referencia (`image_cfg_scale`).
- Comprension de imagen (image understanding) mediante preguntas en lenguaje natural sobre una imagen de entrada.
- Generacion de texto y continuacion de texto.
- Generacion de texto en formato chat (multi-turno conversacional).
- Guiado clasificador sin clasificador (CFG) para texto, desactivable con `cfg_scale=1.0`.
- Guiado espacial de muestras (spatial sample guidance, `ssg_scale`).
- Prompts negativos para la generacion de imagen.
- Control de semilla para reproducibilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de imagenes de alta resolucion para prototipado de producto: con la configuracion por defecto (128 x 128 de rejilla) se obtienen imagenes de 2048 x 2048 sin VAE, adecuadas para maquetas y pruebas de concepto visuales.
- Edicion iterativa de imagenes en flujos creativos: el modo `edit` permite modificar elementos concretos (por ejemplo, cambiar el cielo a un atardecer) manteniendo la referencia original mediante `image_cfg_scale`, util para retoque asistido.
- Descripcion automatica de imagenes (image captioning) y respuesta a preguntas visuales: el modo `understand` responde preguntas sobre una imagen con hasta 512 tokens nuevos, aplicable a catalogacion de contenido o accesibilidad.
- Asistentes conversacionales multimodales: el modo `chat` permite mantener conversaciones de texto con el mismo modelo que genera y comprende imagenes, simplificando el despliegue de un unico servicio.
- Investigacion en difusion en espacio de pixeles: al no requerir VAE, el modelo sirve como banco de pruebas para estudiar la calidad de la difusion directa en pixeles frente a enfoques latentes.
- Generacion de material visual con control fino de parametros: los ajustes de `steps`, `shift`, `cfg_scale`, `kappa` y `ssg_scale` permiten experimentar con la calidad y el estilo de la salida en pipelines automatizados.
- Continuacion de texto y generacion de contenido textual: el modo `text` permite completar prompts con parametros de muestreo configurables (temperatura 0,7, top-p 0,8, top-k 20).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.974.494.177 parametros en bfloat16 (2 bytes por parametro) los pesos ocupan aproximadamente 9,9 GB, por lo que se necesita al menos esa cantidad mas el overhead de activaciones y del decodificador de difusion.
- El repo ocupa 9,9 GB en safetensors, coherente con el calculo anterior en bfloat16.
- GPU recomendadas: no disponible en la informacion. Por tamano, una GPU con 16-24 GB de VRAM es el minimo razonable para bfloat16; no se confirma compatibilidad con GPUs de consumo concretas.
- Cabe en GPU de consumo: no confirmado; requiere al menos ~10 GB solo para pesos, mas memoria para generacion a 2048 x 2048.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `device_map="auto"`; el repo incluye `run.py` para CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion por defecto usa 75 pasos de denoising, lo que condiciona el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Generacion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beers-CPT | ~4,97B | no disponible | Difusion en pixeles (flow matching) | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen3-VL 4B | ~4B | no disponible | No (solo comprension) | no disponible | Hugging Face |
| Stable Diffusion (familia) | no disponible | no aplica | Difusion latente con VAE | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los datos de la tabla para Qwen3-VL y Stable Diffusion son referencias generales y no provienen de la model card de Beers-CPT.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` por incluir implementacion custom; solo debe cargarse desde repositorios de confianza, ya que ejecuta codigo arbitrario.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; deben asumirse los del backbone Qwen3-VL subyacente.
- Idiomas soportados no especificados: no hay garantia de calidad multilingue.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- La generacion de imagen a 2048 x 2048 por defecto implica un coste computacional elevado (75 pasos de denoising); resoluciones menores requieren reducir `height`/`width` y usar rejillas pares.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Adopcion muy baja (31 descargas, 5 likes): escasa validacion comunitaria y pocos casos de uso reportados.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-VL conviene verificar las condiciones de la licencia del modelo base.
- No se especifican datos de entrenamiento ni procesos de alineacion (RLHF/DPO), por lo que el comportamiento en produccion no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/ernie-research/Beers-CPT
- Repositorio GitHub del proyecto: https://github.com/ernie-research/Beers
- Paper (referencia arXiv indicada en los tags): arxiv:2612.03216

# FlagRelease/Qwen3.8-27B-BF16-zhenwu-FlagOS

## Resumen

Qwen3.8-27B es un modelo de vision-lenguaje (VLM) de 27.781.427.952 parametros desarrollado por Alibaba y publicado en abierto. Esta ficha corresponde a la variante **FlagRelease/Qwen3.8-27B-BF16-zhenwu-FlagOS**, una distribucion en precision BF16 preparada por la comunidad FlagOS (Zhongzhi) que acompania la adaptacion del modelo a 11 aceleradores de IA distintos, incluido hardware no NVIDIA. El modelo resuelve tareas conjuntas de comprension de texto e imagen: responde preguntas sobre imagenes, razona sobre contenido visual y genera texto en chino e ingles.

Su relevancia inmediata no reside en una arquitectura nueva, sino en la portabilidad: la pila FlagOS permite ejecutar los mismos pesos en chips T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise, con validacion de consistencia numerica frente al stack nativo de NVIDIA. El repositorio se sirve en safetensors con 55,6 GB de pesos, licencia Apache 2.0 y una ventana de contexto configurada en los scripts de despliegue en 262.144 tokens.

La ficha se apoya exclusivamente en los metadatos del Hub y en la model card publicada; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (detalle interno no disponible; familia declarada `qwen3_5`) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor usado en `--max-model-len` del despliegue de referencia) |
| Tipos de cuantizacion | BF16 en este repositorio; la adaptacion FlagOS menciona ademas FP8 (NVIDIA y Moore Threads) y W4A8 de baja precision para plataformas ARM edge |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano del repo 55,6 GB, 33 descargas, 0 likes, creado el 2026-10-08 y actualizado el 2026-12-24. Pipeline no disponible en los metadatos.

## Arquitectura y entrenamiento

La model card identifica el modelo como un vision-lenguaje de Alibaba (Qwen3.8-27B) y los metadatos lo etiquetan con la arquitectura `qwen3_5`. No se documentan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion, el encoder de vision ni el esquema de fusion multimodal. Tampoco se especifica si existe mezcla de expertos; el conteo de parametros activos figura como no disponible.

Respecto al entrenamiento, no hay datos publicados sobre volumen de tokens, composicion del corpus, fases de preentrenamiento multimodal ni tecnicas de alineacion (RLHF, DPO u otras). La innovacion destacable que si aparece documentada es de despliegue: FlagOS integra el modelo en su pila de sistema completamente abierta (FlagTree, FlagGems y el plugin de vLLM para chips FL), con adaptacion multi-chip, alineamiento de precision y verificacion de despliegue en 11 aceleradores, ademas de una extension pionera a plataformas ARM edge mediante una version W4A8. El despliegue de referencia usa vLLM con `--dtype bfloat16`, `--tensor-parallel-size 2` y `--trust-remote-code`.

## Capacidades

- Generacion de texto en chino e ingles.
- Comprension y descripcion de imagenes: el script de invocacion de la model card muestra entrada multimodal con bloques `image_url` en base64 y peticiones combinadas de texto e imagen.
- Razonamiento multimodal: en la evaluacion aparece MuSR_Murder_Mysteries (razonamiento en formato de misterio/novela) con 78,51.
- Razonamiento cientifico y de alta complejidad: GPQA_Diamond con 88,38.
- Recuperacion multimodal y reconocimiento semantico: Mmbench_en (90,6) y MmStar (80,27).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrarlo en clientes existentes como AnythingLLM.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en produccion: a traves del endpoint de chat con bloques `image_url`, el modelo recibe una imagen codificada en base64 junto a una instruccion de texto y devuelve una descripcion o respuesta razonada; encaja en pipelines de catalogacion de contenido o accesibilidad.
- Despliegue en infraestructura no NVIDIA: gracias a la adaptacion FlagOS a 11 chips, es una opcion concreta cuando el parque de hardware incluye Ascend, Kunlunxin, MetaX, Moore Threads o Hygon y no se quiere reescribir el stack de inferencia.
- Evaluacion y prototipado en borde (edge): la version W4A8 para plataformas ARM permite llevar el modelo a dispositivos con memoria restringida, un escenario inusual para un modelo de ~27,8 B parametros.
- Asistente documental bilingue chino-ingles: con 262.144 tokens de contexto se pueden cargar documentos extensos y hacer preguntas sobre ellos en ambos idiomas, aprovechando el soporte de texto + imagen cuando el documento contiene figuras o escaneos.
- Investigacion en razonamiento multimodal: los resultados en GPQA_Diamond y MuSR_Murder_Mysteries lo situan como sustrato para experimentos de evaluacion de razonamiento visual y cientifico, comparando stacks (NVIDIA nativo frente a FlagOS) sobre los mismos pesos.
- Integracion rapidisima en herramientas de chat: la imagen Docker preconfigurada (`qwen3.8-27b-official-zhenwu-20261217`) y la guia de AnythingLLM permiten levantar un asistente conversacional conectado por API en minutos sin ajustar parametros de hardware.
- Servicio de preguntas y respuestas sobre imagen con concurrencia moderada: el script de referencia configura `--max-num-seqs 32` y `--gpu-memory-utilization 0.85`, un perfil adecuado para cargas interactivas de baja-media concurrencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el baseline nativo de NVIDIA con la ejecucion en FlagOS:

| Metrica | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-Zhenwu-FlagOS |
|---|---:|---:|
| Mmbench_en | 90,9 | 90,6 |
| MmStar | 79,47 | 80,27 |
| MuSR_Murder_Mysteries | no disponible | 78,51 |
| GPQA_Diamond | no disponible | 88,38 |

Fuente del baseline NVIDIA: FlagEval, https://flageval.baai.ac.cn/#/eval/detail?id=3880. La unica degradacion observada al pasar a FlagOS es de 0,3 puntos en Mmbench_en; en MmStar la variante FlagOS obtiene 0,8 puntos mas. No hay resultados de benchmarks textuales clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 55,6 GB; con overhead de KV cache y activaciones, el despliegue de referencia reserva el 85% de la memoria de 2 x 96 GB (PPU-ZW810E, 192 GB totales en tensor-parallel de 2). No se publican cifras para cuantizaciones FP8 o W4A8.
- GPU/acelerador recomendado: el despliegue validado usa 2 x PPU-ZW810E de 96 GB (chips T-Head). La adaptacion cubre ademas NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise.
- Cabeza en GPU de consumo: no disponible; por el tamano de pesos (55,6 GB en BF16) no cabe en una GPU de consumo de 24-32 GB sin cuantizacion, y no se documentan variantes GGUF en este repositorio. La version W4A8 apunta a plataformas ARM edge, pero sin cifras publicadas de memoria.
- Opciones de despliegue: vLLM con plugin FlagOS (`VLLM_PLUGINS=fl`) dentro de la imagen `vllm-plugin-fl:qwen3.8-27b-official-zhenwu-20261217`; descarga de pesos con `modelscope`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Los scripts fijan `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=7200`, `VLLM_ENGINE_ITERATION_TIMEOUT_S=7200`, `--max-model-len 262144` y `--max-num-seqs 32`, sin reportar metricas de rendimiento.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables (ni parametros, ni contexto, ni resultados de benchmarks de alternativas). La unica comparacion documentada es interna: el propio modelo ejecutado sobre el stack nativo de NVIDIA frente al stack FlagOS.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (FlagOS, este repo) | ~27,8 B | 262.144 tokens (config. de despliegue) | Apache 2.0 | safetensors en Hugging Face + imagen Docker FlagOS |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad multimodal; el riesgo debe asumirse como el de cualquier VLM de este tamano.
- Precision y despliegue: los resultados de FlagOS dependen de la configuracion concreta (tensor-parallel de 2, `bfloat16`, `FULL_DECODE_ONLY`, FlagGems desactivado en el script de referencia con `USE_FLAGGEMS=0`); no hay garantias publicadas de que otras configuraciones mantengan la consistencia numerica.
- Licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del usuario revisar los terminos del modelo base Qwen3.8-27B de Alibaba y de la pila FlagOS; la model card no detalla restricciones adicionales.
- Documentacion incompleta: la model card esta parcialmente traducida y truncada en la seccion "Technical Overview"; faltan especificaciones de arquitectura, datos de entrenamiento y todos los benchmarks textuales.
- Repositorio de baja traccion: 33 descargas y 0 likes; no hay evidencia historica de mantenimiento ni de una comunidad activa alrededor de esta variante concreta.
- El contenido de la model card describe tambien disponibilidad de cuantizaciones FP8 y W4A8 que no estan presentes en este repositorio (solo BF16 en safetensors).

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-zhenwu-FlagOS
- FlagEval (baseline de evaluacion): https://flageval.baai.ac.cn/#/eval/detail?id=3880
- Imagen Docker de despliegue: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.8-27b-official-zhenwu-20261217`
- AnythingLLM: https://anythingllm.com/
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.

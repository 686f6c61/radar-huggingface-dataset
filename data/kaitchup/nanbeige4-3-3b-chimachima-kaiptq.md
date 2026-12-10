# kaitchup/Nanbeige4.3-3B-chimachima-kaiPTQ

## Resumen

Nanbeige4.3-3B-chimachima-kaiPTQ es una cuantizacion de baja precision del modelo Nanbeige4.3-3B, publicada por el usuario kaitchup (responsable del proyecto kaiLLM) bajo licencia Apache 2.0. El checkpoint no es un modelo entrenado desde cero, sino una version comprimida del modelo base de Nanbeige que emplea codigos trellis de kaiPTQ en las capas lineales y formatos GGUF de precision mixta, ajustados de extremo a extremo contra la referencia BF16. El objetivo es ofrecer versiones de 1,49 a 2,49 GB que mantengan una fidelidad alta respecto al modelo original, pensadas para su uso con el runtime kaiLLM.

La relevancia de esta ficha reside en que demuestra hasta donde se puede comprimir un modelo de ~3B de parametros sin degradar de forma apreciable el razonamiento. Segun los datos del autor, el checkpoint Q4_K_S (2,49 GB) obtiene un 88,8 % en GPQA Diamond frente al 87,5 % del BF16, y el Q3_K_S llega al 91,2 %, ambos dentro del ruido estadistico. Es, por tanto, una alternativa interesante para desplegar modelos de razonamiento en hardware de consumo con un coste de VRAM muy reducido.

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3B de parametros (el repo safetensors reporta 1.480.143.040 parametros en los tensores cuantizados, no el total del modelo original) con soporte de modo thinking y contexto extendido. Esta version cuantizada hereda esas capacidades y anade la infraestructura de evaluacion de fidelidad (KL@10, EAR@10) del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); cuantizacion kaiPTQ con codigos trellis en capas lineales y GGUF de precision mixta |
| Parametros totales | 1.480.143.040 en tensores safetensors del repo (el modelo base se denomina 3B; el total real del base no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 73.728 tokens (usado en la evaluacion del autor); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q2_K_S (1,49 GB), Q3_K_S (1,99 GB), Q4_K_S (2,49 GB) |
| Idiomas soportados | no disponible (la evaluacion incluye texto web ingles y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoints individuales); repo con safetensors de referencia |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo Nanbeige4.3-3B, no un modelo reentrenado. La innovacion tecnica esta en el metodo: las capas lineales usan codigos trellis de kaiPTQ (inspirados en YAQA y QTIP) y el resto de capas emplean formatos GGUF de precision mixta. La asignacion de precision por capa se optimiza de extremo a extremo contra las salidas del modelo en BF16, de ahi los mapas de calor de precision por capa incluidos en el repo. El resultado son tres checkpoints K-quant con tamanos de 1,49, 1,99 y 2,49 GB.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO) en la informacion proporcionada. La evaluacion de fidelidad del autor cubre dominios de razonamiento, codigo, matematicas, seguimiento de instrucciones, conversacion, libros y texto web ingles y multilingue, lo que sugiere que el base fue entrenado con una mezcla amplia, pero no se aportan cifras.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con soporte de modo thinking (etiquetas think) segun la evaluacion del autor.
- Razonamiento de varios pasos y resolucion de problemas tipo GPQA Diamond.
- Generacion de codigo, incluyendo tareas de codificacion agentica segun el conjunto de evaluacion hc2-L.
- Matematicas y razonamiento cuantitativo (incluido en los dominios evaluados).
- Seguimiento de instrucciones y conversacion multi-turno.
- Capacidades multilingues parciales (texto web multilingue en la evaluacion).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento en local con VRAM limitada: el checkpoint Q2_K_S (1,49 GB) permite ejecutar un modelo de razonamiento con modo thinking en GPUs de consumo de 8 GB o menos, manteniendo un 83,8 % en GPQA Diamond segun el autor.
- Despliegue en servidores de bajo coste: el Q3_K_S (1,99 GB) ofrece un equilibrio entre tamano y fidelidad (91,2 % en GPQA Diamond) para APIs internas de generacion de texto con contexto largo de hasta 73.728 tokens.
- Asistente de codigo en estaciones de trabajo: el Q4_K_S (2,49 GB) con 103,7 tok/s en una RTX 5090 permite integrarlo en editores o pipelines de revision de codigo sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: los checkpoints y las metricas KL@10/EAR@10 publicadas sirven como referencia para investigadores que comparan metodos PTQ (kaiPTQ frente a dondon o AtomicChat AD-*).
- Prototipado de agentes con contexto largo: la ventana de 73.728 tokens y el modo thinking permiten mantener historiales extensos en tareas de razonamiento multi-paso, siempre que se use el runtime kaiLLM.
- Investigacion sobre fidelidad de cuantizacion: el repo incluye mapas de precision por capa y graficas de Pareto tamano-fidelidad utiles para estudiar el impacto de la precision mixta en modelos pequenos.
- Educacion y demos offline: al caber en 1,49 GB, el modelo puede distribuirse en entornos sin conectividad para demostraciones de razonamiento con LLM.

## Benchmarks y rendimiento

Datos de la evaluacion del autor (kaiLLM, KV cache BF16; GPQA Diamond con thinking, contexto 73.728, KV FP8, temperature 0.6, top_p 0.95, top_k 20, 20 preguntas x 4 muestras):

| Checkpoint | Tamano (GB) | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | hc2-L KL@10 ↓ | hc2-L EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| chimachima Q2_K_S | 1,49 | 0,1741 | 86,75 % | 0,1797 | 86,31 % | 83,8 |
| chimachima Q3_K_S | 1,99 | 0,0706 | 92,06 % | 0,0771 | 91,65 % | 91,2 |
| chimachima Q4_K_S | 2,49 | 0,0570 | 93,49 % | 0,0412 | 93,67 % | 88,8 |
| dondon Q2_K_S | 1,50 | 0,2994 | 80,46 % | 0,3188 | 79,89 % | 73,8 |
| dondon Q3_K_S | 2,00 | 0,1203 | 88,21 % | 0,1223 | 88,02 % | 87,5 |
| dondon Q4_K_S | 2,50 | 0,0535 | 93,04 % | 0,0544 | 92,81 % | 92,5 |
| AtomicChat AD-IQ2_S | 1,96 | 0,3929 | 78,84 % | 0,4215 | 78,36 % | no disponible |
| AtomicChat AD-IQ3_XXS | 2,08 | 0,2710 | 83,20 % | 0,3181 | 82,39 % | no disponible |
| AtomicChat AD-IQ3_S | 2,30 | 0,1720 | 86,64 % | 0,1873 | 86,21 % | no disponible |
| AtomicChat AD-IQ4_XS | 2,66 | 0,0813 | 91,66 % | 0,0847 | 91,39 % | no disponible |
| AtomicChat AD-Q4_K_M | 2,74 | 0,0720 | 92,24 % | 0,0740 | 92,01 % | no disponible |
| Official Q4_K_M | 2,79 | 0,0620 | 92,25 % | 0,0671 | 91,92 % | no disponible |
| Official Q6_K | 3,72 | 0,0139 | 96,90 % | 0,0141 | 96,76 % | no disponible |
| Official Q8_0 | 4,43 | 0,0056 | 97,92 % | 0,0061 | 97,80 % | no disponible |
| Nanbeige4.3-3B BF16 | 8,34 | no disponible | no disponible | no disponible | no disponible | 87,5 |

Diferencias pareadas frente a BF16 en GPQA Diamond: Q4_K_S +1,2 pts ± 4,6; Q3_K_S +3,8 pts ± 4,2; Q2_K_S -3,8 pts ± 6,9 (todas dentro del ruido estadistico segun el autor).

Throughput en una RTX 5090 (32 GiB), kaiLLM, 8.192 tokens de entrada y 65.536 de salida, KV BF16, CUDA graphs:

| Checkpoint | B=1 (tok/s) | B=2 (tok/s) | PP8192 (tok/s) |
|---|---:|---:|---:|
| chimachima Q2_K_S | 114,0 | 147,4 | 6.567 |
| chimachima Q3_K_S | 108,3 | 142,4 | 6.475 |
| chimachima Q4_K_S | 103,7 | 139,7 | 6.597 |

## Requisitos de hardware

- VRAM estimada: Q2_K_S ~1,5 GB de pesos; Q3_K_S ~2,0 GB; Q4_K_S ~2,5 GB. A esto hay que sumar la KV cache, que crece con el contexto (la evaluacion usa 73.728 tokens con KV FP8 o BF16).
- GPU recomendadas: RTX 5090 (mediciones del autor), RTX 4090, RTX 3090 y cualquier GPU consumer con 8 GB o mas para el Q2_K_S. Para contexto largo conviene 16-24 GB.
- Cabe en GPU de consumo: si, los tres checkpoints caben en GPUs de 8 GB o menos en el caso del Q2_K_S; el Q4_K_S requiere ~4 GB solo para pesos.
- Despliegue: el runtime nativo es kaiLLM (`kaillm serve ...`). Para llama.cpp se ofrece el checkpoint alternativo dondon-GGUF del mismo autor. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: 103,7-114,0 tok/s en B=1 y 139,7-147,4 tok/s en B=2 sobre RTX 5090; prefill de ~6.500 tok/s con 8.192 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chimachima Q4_K_S (este) | base ~3B | 73.728 (evaluado) | 88,8 % | Apache 2.0 | Hugging Face, kaiLLM |
| dondon Q4_K_S | base ~3B | 73.728 (evaluado) | 92,5 % | Apache 2.0 | Hugging Face, llama.cpp y kaiLLM |
| AtomicChat AD-Q4_K_M | base ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Official Nanbeige Q4_K_M | base ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B BF16 | base ~3B | 73.728 (evaluado) | 87,5 % | Apache 2.0 | Hugging Face |

El checkpoint oficial Q8_0 (4,43 GB) alcanza KL@10 de 0,0056, la mayor fidelidad de la tabla, a costa de casi el triple de tamano que el Q2_K_S. El dondon Q4_K_S iguala o supera ligeramente al chimachima Q4_K_S en GPQA (92,5 % frente a 88,8 %) con un tamano casi identico, aunque con peor KL@10 en hc2-L.

## Limitaciones y advertencias

- El modelo base no ha sido entrenado por el autor del checkpoint; los sesgos y alucinaciones del base Nanbeige4.3-3B se heredan sin cambios.
- Las metricas GPQA Diamond se calculan sobre solo 20 preguntas (80 muestras) con intervalos de confianza amplios (±4-7 puntos), por lo que las diferencias entre checkpoints deben interpretarse con cautela.
- El checkpoint esta disenado para kaiLLM; su uso en otros runtimes (llama.cpp, vLLM, Ollama) no esta garantizado. Para llama.cpp se recomienda la variante dondon.
- El Q2_K_S presenta la mayor perdida de fidelidad (KL@10 de 0,1741 y -3,8 pts en GPQA), adecuado solo cuando el espacio es critico.
- No se documentan los idiomas soportados ni el contexto nativo del modelo base; el contexto de 73.728 tokens es el usado en evaluacion, no necesariamente el maximo entrenado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B antes de redistribuir.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion independiente de la comunidad.
- Las cifras de velocidad corresponden a una unica GPU (RTX 5090) y a kaiLLM con CUDA graphs; el rendimiento en otro hardware puede diferir sustancialmente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/kaitchup/Nanbeige4.3-3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUFs oficiales del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante dondon (llama.cpp): https://huggingface.co/kaitchup/Nanbeige4.3-3B-dondon-GGUF
- GGUFs de referencia AtomicChat: https://huggingface.co/AtomicChat/Nanbeige4.3-3B-GGUF
- Runtime kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Paper YAQA: https://arxiv.org/abs/2505.22988
- Codigo YAQA: https://github.com/Cornell-RelaxML/yaqa-quantization
- Paper QTIP: https://arxiv.org/abs/2605.02404 (segun tags del repo)
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Modelo relacionado Qwen4-35B-A3B chimachima: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

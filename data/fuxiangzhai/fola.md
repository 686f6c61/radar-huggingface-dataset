# FuxiangZhai/FoLA

## Resumen

FoLA (Forethought with Latent Actions) es un modelo de generación de imágenes texto-a-imagen desarrollado por Fuxiang Zhai y colaboradores, construido sobre el modelo multimodal unificado BAGEL-7B-MoT de ByteDance-Seed. Su propuesta central es internalizar el efecto de las listas de verificación (checklists) derivadas del prompt en una guía latente, de modo que el modelo pueda generar imágenes en una sola pasada sin necesidad de decodificar texto intermedio explícito. Esto lo sitúa en la categoría de modelos de generación de imágenes con razonamiento mejorado, pero con una innovación clave: el razonamiento ocurre en el espacio latente en lugar de en el espacio textual.

Técnicamente, FoLA añade sobre BAGEL-7B-MoT un LoRA de generación de rango 32, una política latente de 26,2 millones de parámetros y un embedding de fin (end embedding). El modelo completo contiene 14.267.045.952 parámetros y se distribuye en formato safetensors (FP32 para el backbone y la política latente, BF16 para el embedding de fin), con un tamaño de repositorio de 29,7 GB. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

La relevancia de FoLA radica en que mejora de forma medible a BAGEL en benchmarks de fidelidad prompt-imagen (GenEval, DPG-Bench, GenEval 2 y T2I-CompBench++) manteniendo una arquitectura unificada y un coste de inferencia de una sola pasada. Frente a enfoques de razonamiento explícito como IRG o Uni-CoT, FoLA evita la decodificación de texto intermedio, lo que reduce latencia y complejidad de pipeline. El modelo se publica junto con el dataset FoLA-14K y código de inferencia, evaluación y entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal unificado basado en BAGEL-7B-MoT (Mixture of Transformers, MoT) con LoRA de generación de rango 32, política latente de 26,2M de parámetros y end embedding |
| Parámetros totales | 14.267.045.952 |
| Parámetros activos | No disponible (el modelo base es MoE/MoT, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en FP32 y BF16; no se documentan cuantizaciones GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors 28,7 GB; fola_adapter.safetensors 388 MB; fola_sft_adapter.safetensors 283 MB; ae.safetensors para el autoencoder de imagen) |

## Arquitectura y entrenamiento

FoLA se construye sobre BAGEL-7B-MoT, un modelo multimodal unificado de ByteDance-Seed que combina un transformer multimodal con un mecanismo de Mezcla de Transformers (MoT) para procesar texto e imagen. Sobre esta base, FoLA incorpora tres componentes: un LoRA de generación de rango 32 (en FP32, sin fusionar), una política latente de 26,2 millones de parámetros que aprende a producir la guía latente a partir del prompt, y un embedding de fin en BF16 que marca la terminación del proceso de generación. El resultado es un modelo que genera imágenes en una sola pasada, sin decodificar una checklist textual explícita.

El entrenamiento se organiza en dos etapas. La primera, FoLA-SFT, aplica un ajuste supervisado con EMA sobre el LoRA de generación, produciendo el adaptador opcional `fola_sft_adapter.safetensors`. La segunda etapa introduce la política latente y el embedding de fin para internalizar el razonamiento en el espacio latente. El modelo se acompaña del dataset FoLA-14K, aunque la model card no detalla el número total de tokens de entrenamiento ni la composición exacta del corpus. La innovación técnica destacable es precisamente la sustitución del razonamiento textual explícito por una guía latente, lo que elimina la necesidad de decodificación especulativa de texto y reduce el coste computacional por imagen.

## Capacidades

- Generación de imágenes texto-a-imagen de alta fidelidad con resolución de 1024×1024 en la configuración de evaluación reportada.
- Razonamiento latente previo a la generación: la política latente internaliza el efecto de checklists derivadas del prompt sin decodificar texto intermedio.
- Generación en una sola pasada, sin pipeline multi-etapa de razonamiento explícito.
- Modelo multimodal unificado heredado de BAGEL-7B-MoT, lo que en principio permite procesar entradas multimodales, aunque la model card se centra en la tarea texto-a-imagen.
- Soporte de composición compleja de escenas, atributos y relaciones espaciales, evidenciado por los resultados en GenEval 2 y T2I-CompBench++.
- No se documenta soporte de tool calling, function calling, agentes, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes para marketing y publicidad: el modelo permite crear ilustraciones y creatividades a partir de descripciones textuales detalladas, con una fidelidad prompt-imagen alta (GenEval 86,36) adecuada para campañas que requieren coherencia entre el brief y el resultado visual.
- Prototipado rápido de conceptos visuales en diseño de producto: la generación en una sola pasada reduce la latencia del pipeline, lo que facilita iterar sobre variaciones de un concepto sin esperar a la decodificación de razonamientos textuales intermedios.
- Generación de ilustraciones para documentación técnica y educativa: la capacidad de composición compleja (T2I-CompBench++ 55,04) permite representar escenas con múltiples objetos, atributos y relaciones espaciales, útil para diagramas conceptuales y material didáctico.
- Creación de assets para videojuegos y entornos interactivos: el modelo puede producir texturas, concept art y elementos de escena a partir de prompts descriptivos, integrándose en pipelines de producción de contenido.
- Investigación en generación multimodal con razonamiento latente: FoLA sirve como base reproducible (código y dataset FoLA-14K publicados) para estudiar cómo internalizar el razonamiento en el espacio latente en lugar del textual.
- Generación de imágenes condicionada por listas de verificación implícitas: en flujos donde el prompt contiene múltiples requisitos (por ejemplo, "un gato naranja sobre una mesa de madera con una taza azul al fondo"), la política latente ayuda a cubrir todos los elementos sin necesidad de un paso de planificación textual explícito.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de licencias no comerciales habituales en modelos generativos.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo un protocolo emparejado (49 pasos Euler, timestep shift 3.0, text guidance 4.0, 1024×1024). En negrita el mejor resultado; subrayado el segundo mejor.

| Modelo | GenEval | DPG-Bench | GenEval 2 | T2I-CompBench++ |
|---|---|---|---|---|
| GPT Image 2 (cerrado) | 89,0 | 85,98 | — | — |
| Nano Banana 2 (cerrado) | 83,0 | 86,90 | — | — |
| Janus-Pro-7B (unificado) | 80,0 | 84,19 | — | — |
| OmniGen2 (unificado) | 80,0 | 83,57 | — | — |
| IRG (razonamiento) | 85,0 | — | — | — |
| Uni-CoT (razonamiento) | 83,0 | — | — | — |
| BAGEL (reproducido) | 77,40 | 85,54 | 22,07 | 51,02 |
| FoLA-SFT | 79,79 | 86,87 | 25,25 | 52,99 |
| FoLA | 86,36 | 88,05 | 31,21 | 55,04 |

FoLA supera a BAGEL en las cuatro métricas (GenEval +8,96 puntos, DPG-Bench +2,51, GenEval 2 +9,14, T2I-CompBench++ +4,02) y supera a IRG y Uni-CoT en GenEval. En DPG-Bench supera a todos los modelos abiertos comparados y se acerca a Nano Banana 2 (86,90) y GPT Image 2 (85,98), aunque queda por debajo de GPT Image 2 en GenEval (86,36 frente a 89,0).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32/BF16 ocupa 28,7 GB en disco; en memoria requiere al menos ~30 GB para cargar el backbone y el LoRA sin fusionar. El adaptador FoLA-only (388 MB) sobre BAGEL-7B-MoT reduce el peso adicional, pero sigue requiriendo cargar el backbone de ~7B de parámetros.
- GPU recomendadas: A100 40 GB, H100 80 GB o GPUs con al menos 32 GB de VRAM para el modelo completo. El adaptador sobre BAGEL puede ejecutarse en GPUs de 24 GB si se aplica cuantización del backbone, aunque no se documentan cuantizaciones oficiales.
- ¿Cabe en GPU de consumo? El modelo completo no cabe en GPUs de consumo de 24 GB sin cuantización; el adaptador FoLA-only sobre BAGEL-7B-MoT podría intentarse en RTX 4090 (24 GB) con cuantización del backbone, pero no está documentado ni validado por el autor.
- Opciones de despliegue: el autor publica código de inferencia, evaluación y entrenamiento en GitHub (https://github.com/fuxiangzhai/FoLA). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo es de generación de imágenes y no de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GenEval | DPG-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FoLA | 14,27B (total) | No disponible | 86,36 | 88,05 | Apache 2.0 | Hugging Face + GitHub |
| BAGEL-7B-MoT | ~7B (MoT) | No disponible | 77,40 (reproducido) | 85,54 | Apache 2.0 | Hugging Face (ByteDance-Seed) |
| Janus-Pro-7B | ~7B | No disponible | 80,0 | 84,19 | No disponible | Hugging Face |
| OmniGen2 | No disponible | No disponible | 80,0 | 83,57 | No disponible | Hugging Face |
| Uni-CoT | No disponible | No disponible | 83,0 | — | No disponible | No disponible |

FoLA ofrece el mejor equilibrio entre fidelidad prompt-imagen y licencia permisiva entre los modelos abiertos comparados, superando a BAGEL, Janus-Pro-7B y OmniGen2 en GenEval y DPG-Bench. Frente a modelos cerrados como GPT Image 2 y Nano Banana 2, FoLA queda por debajo en GenEval pero se acerca en DPG-Bench, con la ventaja de ser reproducible y de licencia Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos en la model card; al heredar el backbone de BAGEL-7B-MoT, es probable que arrastre sesgos de los datos de entrenamiento de este, pero no hay evidencia publicada en la información disponible.
- Riesgo de alucinación visual: como todo modelo generativo texto-a-imagen, puede producir elementos no solicitados o interpretar erróneamente relaciones espaciales complejas; los benchmarks muestran margen de mejora frente a GPT Image 2 en GenEval.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card está en inglés y no documenta comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de BAGEL-7B-MoT (Copyright 2025 ByteDance Ltd., Apache 2.0), por lo que deben conservarse los avisos de atribución correspondientes.
- Caveat para producción: el LoRA de generación se distribuye sin fusionar en FP32, lo que incrementa el uso de memoria; el adaptador FoLA-only requiere cargar el backbone BAGEL-7B-MoT por separado. No hay cuantizaciones oficiales ni soporte documentado para servidores de inferencia estándar (vLLM, TGI, etc.).
- El modelo está orientado a generación de imágenes; no se documentan capacidades de texto, código, matemáticas ni tool calling, por lo que no debe evaluarse como un LLM de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/FuxiangZhai/FoLA
- Página del proyecto: https://fuxiangzhai.github.io/FoLA/
- Código: https://github.com/fuxiangzhai/FoLA
- Dataset FoLA-14K: https://huggingface.co/datasets/FuxiangZhai/FoLA-14K
- Paper (arXiv): https://arxiv.org/abs/2611.36426
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT

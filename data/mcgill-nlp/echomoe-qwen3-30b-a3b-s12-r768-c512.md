# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s12-r768-c512

## Resumen

EchoMoE-Qwen3-30B-A3B-s12-r768-c512 es un checkpoint experimental desarrollado por el grupo McGill-NLP que aplica la técnica EchoMoE sobre el modelo Qwen3-30B-A3B. EchoMoE es un método de retrofit que modifica un modelo de mezcla de expertos (MoE) preentrenado para que comunique menos datos bajo paralelismo de expertos: en lugar de transmitir cada estado oculto completo entre nodos, envía una diferencia comprimida respecto a un estado de referencia que se refresca cada cierto número de capas. En esta configuración concreta, la referencia se actualiza cada 12 capas (4 de 48), con un código de dispatch de 768 dimensiones y un código de combine de 512 dimensiones.

El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, tamaño oculto 2.048) y se destila desde un teacher afinado con datos de instrucción Dolci. El resultado es un modelo de 30.047 millones de parámetros totales, contexto de 32.768 tokens y precisión bf16, orientado a generación de texto conversacional en inglés.

Su relevancia radica en el compromiso que ofrece: reduce un 66% los bytes transmitidos entre nodos y mejora el throughput un 34,8% en paralelismo de expertos 32 sobre 4 nodos, a costa de una pérdida media de 7,6 puntos en 18 benchmarks respecto al teacher sin comprimir. Es, por tanto, una pieza de investigación sobre eficiencia en despliegue distribuido de MoE más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con retrofit EchoMoE |
| Parametros totales | 30.047.770.624 |
| Parametros activos | 8 de 128 expertos por token (no se especifica el recuento exacto de parametros activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); soporte FP8 para dispatch/combine en el runtime de vLLM; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 60,1 GB), con remote code para transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en Qwen3-30B-A3B: 48 capas, 128 expertos con 8 activos por token y tamaño oculto de 2.048. La innovación de EchoMoE consiste en reemplazar el envío de estados ocultos completos entre nodos por una diferencia comprimida respecto a un estado de referencia. La referencia se refresca cada 12 capas (4 referencias en total en las 48 capas), y la comunicación se codifica en dos vectores de baja dimensión: un código de dispatch de 768 dimensiones y un código de combine de 512 dimensiones. Esto reduce el volumen de datos intercambiados en paralelismo de expertos sin cambiar la topología del modelo.

El entrenamiento es una destilación desde el teacher McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (el modelo base afinado con datos de instrucción Dolci) sobre 4.300 millones de tokens, con todos los pesos entrenados. Los datos de referencia incluyen allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. El checkpoint se sirve con transformers 5.8.1 mediante remote code en PyTorch plano sin paralelismo de expertos, o con vLLM 0.21 más el plugin EchoMoE para evaluación, y con el runtime de paralelismo de expertos del repositorio sobre vLLM 0.29 con DeepEP para throughput.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat compatible con la plantilla de Qwen3.
- Razonamiento y conocimiento general, evaluado en el bloque de "knowledge and reasoning" (68,3% de media en 18 benchmarks).
- Matemáticas, con un 45,5% de media en las tareas de math del conjunto de evaluación.
- Generación de código, con un 52,1% de media en las tareas de code.
- Seguimiento de instrucciones, con un 51,8% de media en las tareas de instruction following.
- Soporte de decodificación greedy para tareas few-shot y parámetros de muestreo recomendados para chat (temperatura 0,7, top_p 0,8, top_k 20, presence penalty 1,5 en vLLM).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking) más allá de las etiquetas think heredadas de la plantilla de Qwen3; la evaluación usa los valores no-thinking para la mayoría de tareas de chat.

## Casos de uso

- Investigación en eficiencia de despliegue MoE: el modelo sirve como banco de pruebas para medir el ahorro de ancho de banda y la ganancia de throughput en paralelismo de expertos, comparando configuraciones de referencia, dimensiones de código y precisión (BF16 frente a FP8).
- Despliegue multi-nodo con enlaces lentos: en escenarios con RDMA a 2,5 veces más lento o TCP, las ganancias medidas llegan al 58,8% y 110,8% respectivamente, por lo que encaja en clústeres con interconexión limitada donde el cuello de botella es la red.
- Servicio de chat en inglés con contexto medio: con 32.768 tokens de ventana y parámetros de muestreo documentados, puede atender conversaciones multi-turno de dominio general, asumiendo la pérdida de calidad frente al teacher.
- Generación de código asistida en pipelines internos: el bloque de code rinde un 52,1% de media, suficiente para tareas de autocompletado o generación de fragmentos en entornos donde la latencia de red domina y se prioriza el throughput.
- Evaluación comparativa de técnicas de compresión de comunicación: útil para investigadores que quieran replicar los resultados del paper con las mismas recetas de decodificación y los mismos benchmarks.
- Prototipado de sistemas de inferencia distribuida con vLLM y DeepEP: el repositorio incluye scripts de instalación, configuración de `--max-num-seqs 256` para acelerar el arranque y CSV con todos los lotes medidos, lo que facilita la reproducibilidad.
- Fine-tuning posterior sobre datos propios en inglés: al estar liberado con licencia Apache 2.0 y pesos safetensors, puede adaptarse a dominios específicos, aunque la base ya arrastra una degradación media de 7,6 puntos.

## Benchmarks y rendimiento

Precisión media (%) sobre 18 benchmarks por dominio, con la variación respecto al teacher entre paréntesis:

| Dominio | Teacher | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Knowledge and reasoning | 77,6 | 68,3 (−9,3) | 68,2 (−9,4) |
| Math | 50,7 | 45,5 (−5,2) | 45,2 (−5,5) |
| Code | 59,2 | 52,1 (−7,1) | 52,9 (−6,3) |
| Instruction following | 55,6 | 51,8 (−3,8) | 52,1 (−3,5) |
| **Media** | **66,9** | **59,3 (−7,6)** | **59,3 (−7,6)** |

Throughput (ganancia sobre el teacher sin comprimir, vLLM 0.29 con DeepEP, EP=32 sobre 4 nodos de 8 H100, asignación balanceada de expertos):

| Carga (entrada → salida) | Red | Peticiones por GPU | Ganancia BF16 | Ganancia FP8 |
|---|---|---|---|---|
| 128 → 1.024 | RDMA | 512 | +17,9% | +18,9% |
| 1.024 → 128 | RDMA | 512 | +40,7% | +28,2% |
| 4.096 → 256 | RDMA | 128 | **+34,8%** | +23,1% |
| 16.384 → 512 | RDMA | 32 | +23,0% | +14,7% |
| 4.096 → 256 | RDMA, enlace 2× más lento | 128 | +36,5% | +28,2% |
| 4.096 → 256 | RDMA, enlace 2,5× más lento | 128 | +58,8% | +35,8% |
| 4.096 → 256 | TCP | 8 | +110,8% | +119,5% |

Cada fila RDMA corresponde al lote más grande medido; la ganancia se reduce con lotes menores, hasta −5,2% para 128 → 1.024 tokens con 8 peticiones por GPU. Todos los lotes medidos están en `results/throughput/throughput.csv` del repositorio de código.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 60 GB, por lo que caben en una GPU de 80 GB (A100 80 GB, H100 80 GB) para inferencia con transformers en PyTorch plano.
- GPU recomendadas: H100 de 80 GB para el despliegue multi-nodo con paralelismo de expertos (las mediciones usan 4 nodos de 8 H100); A100 de 80 GB para inferencia en un solo nodo con transformers.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16; no se documentan cuantizaciones GGUF ni versiones de 4 bits en la información disponible.
- Opciones de despliegue: vLLM 0.21 con el plugin EchoMoE (`scripts/install.sh vllm`, `--data-parallel-size 8 --enable-expert-parallel --all2all-backend allgather_reducescatter --attention-backend FLASHINFER --max-num-seqs 256`); runtime de paralelismo de expertos del repositorio sobre vLLM 0.29 con DeepEP; transformers 5.8.1 con `trust_remote_code=True`.
- Latencia y throughput: ganancia de hasta +34,8% en BF16 y +23,1% en FP8 en la carga 4.096 → 256 con RDMA y 128 peticiones por GPU; +110,8% en BF16 y +119,5% en FP8 con TCP y 8 peticiones por GPU. En lotes pequeños la ganancia puede volverse negativa (−5,2%).
- Nota de arranque: `--max-num-seqs 256` mantiene el inicio en pocos minutos, ya que la captura de grafos CUDA del modelo plegado crece con el número de secuencias concurrentes y con el valor por defecto de vLLM supera los 600 segundos de espera del servidor de API.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s12-r768-c512 | 30,05 B totales, 8/128 expertos activos | 32.768 | 59,3% de media en 18 benchmarks | Apache 2.0 | Hugging Face, 404 descargas |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | 30,05 B (arquitectura Qwen3-30B-A3B) | 32.768 | 66,9% de media en 18 benchmarks | no disponible en la información | Hugging Face (McGill-NLP) |
| Qwen3-30B-A3B-Base | 30,05 B (48 capas, 128 expertos, 8 activos) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face (Qwen) |

La comparación directa con otros modelos de la misma categoría (Qwen3-30B-A3B original, Mixtral, etc.) no está disponible en la información proporcionada; los únicos datos de referencia son el teacher y el modelo base de la familia Qwen3.

## Limitaciones y advertencias

- Pérdida de calidad sistemática: 7,6 puntos de media en 18 benchmarks respecto al teacher, con el mayor deterioro en knowledge and reasoning (−9,3) y code (−7,1).
- Idioma: solo se declara inglés; no hay evidencia de rendimiento multilingüe.
- Contexto limitado a 32.768 tokens, inferior al de otros modelos de la misma familia que pueden ofrecer ventanas mayores.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad.
- La ganancia de throughput depende fuertemente del escenario: con lotes pequeños y enlaces rápidos puede ser negativa (−5,2% en 128 → 1.024 con 8 peticiones por GPU).
- Requiere software específico: plugin EchoMoE para vLLM 0.21, runtime propio con DeepEP para vLLM 0.29 y `trust_remote_code=True` en transformers; no es un checkpoint que funcione con un `vllm serve` estándar sin el plugin.
- Riesgo de alucinación inherente a un modelo de 30B con entrenamiento de destilación sobre 4,3B tokens; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del teacher y del dataset Dolci puede imponer condiciones adicionales que no se detallan en la model card.
- El checkpoint tiene 404 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s12-r768-c512
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección de modelos EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Teacher: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset de instrucciones: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset de pretraining: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-10B-1025
- Resultados de throughput: https://github.com/McGill-NLP/EchoMoE/blob/main/results/throughput/throughput.csv

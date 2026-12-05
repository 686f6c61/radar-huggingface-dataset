# McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r768-c256

## Resumen

EchoMoE-Qwen3-30B-A3B-plain-r768-c256 es un checkpoint de investigación desarrollado por el grupo McGill-NLP que aplica la técnica EchoMoE sobre el modelo Qwen3-30B-A3B. El objetivo no es mejorar la calidad del modelo, sino reducir el tráfico de comunicación entre nodos cuando se sirve un modelo de mezcla de expertos (MoE) con paralelismo de expertos. En lugar de transmitir cada estado oculto completo, EchoMoE envía una representación comprimida de 768 dimensiones (código de dispatch) y un código de combinación de 256 dimensiones, sin estado de referencia.

Esta variante concreta es la línea base de "compresión plana" del artículo: envía un 75 % menos de bytes entre nodos que el profesor sin comprimir, a costa de perder 16,2 puntos de media en 18 benchmarks. El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, tamaño oculto 2.048) y se destila desde el profesor Qwen3-30B-A3B-SFT-EchoMoE-teacher sobre 4,3 mil millones de tokens.

Es relevante como referencia técnica para quienes investigan eficiencia en inferencia distribuida de MoE: cuantifica de forma explícita el compromiso entre ancho de banda de interconexión y precisión. No está pensado como modelo de producción generalista, sino como material reproducible del artículo arXiv:2611.22215.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con compresión de activaciones EchoMoE |
| Parametros totales | 10.097.473.536 (según safetensors) |
| Parametros activos | 8 de 128 expertos por token (configuración Qwen3-30B-A3B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 en el checkpoint; el artículo evalúa además envío de códigos en FP8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código remoto (custom_code) para transformers |
| Capas | 48 |
| Tamaño oculto | 2.048 |
| Código de dispatch | 768 dimensiones (sin referencia) |
| Código de combine | 256 dimensiones |
| Precisión de entrenamiento | bf16 |
| Tokens de destilación | 4,3 mil millones |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B: 48 capas, 128 expertos con 8 activos por token y tamaño oculto de 2.048. Sobre esa base, EchoMoE introduce un mecanismo de compresión de activaciones orientado al paralelismo de expertos: en lugar de enviar el estado oculto completo entre nodos, se transmite un código de 768 dimensiones por estado (dispatch) y un código de 256 dimensiones para la combinación (combine). Esta variante "plain" no utiliza estado de referencia, a diferencia de otras configuraciones de la familia EchoMoE que envían una diferencia respecto a un estado de referencia refrescado cada pocas capas.

El entrenamiento consiste en destilación desde el profesor Qwen3-30B-A3B-SFT-EchoMoE-teacher (el base afinado con datos de instrucción Dolci) sobre 4,3 mil millones de tokens, con todos los pesos entrenados. Los datos citados en la model card son allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. La inferencia de referencia se realizó con vLLM 0.21 más el plugin EchoMoE, y la carga en transformers 5.8.1 se hace mediante código remoto del repositorio, en PyTorch puro sin paralelismo de expertos.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con Qwen3.
- Razonamiento y conocimiento general, aunque con degradación notable frente al profesor (ver benchmarks).
- Matemáticas y código, también con pérdida de precisión respecto al profesor.
- Seguimiento de instrucciones, el dominio menos afectado por la compresión (−7,0 puntos).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de visión o audio.
- Multilingüismo limitado al inglés según la etiqueta de idioma del repositorio.
- Capacidad de servir con paralelismo de expertos y all-to-all reducido, que es su razón de ser técnica.

## Casos de uso

- Investigación en eficiencia de inferencia distribuida: sirve como línea base reproducible para medir el coste en precisión de comprimir activaciones en un MoE con paralelismo de expertos, comparando contra el profesor y contra variantes con referencia.
- Experimentos de comunicación en clústeres con interconexión limitada: el modelo reduce un 75 % los bytes entre nodos, útil para estudiar despliegues en redes con ancho de banda restringido donde el all-to-all es el cuello de botella.
- Reproducción de resultados académicos: permite replicar las tablas del artículo arXiv:2611.22215 con los mismos pesos y configuración de vLLM.
- Docencia y formación: ilustra de forma práctica cómo se retrofitea un MoE preentrenado con un esquema de compresión de activaciones y qué compromisos implica.
- Evaluación de plugins de serving: sirve para probar la integración del plugin EchoMoE con vLLM 0.21, incluyendo backend all-to-all allgather_reducescatter y backend de atención FLASHINFER.
- Pruebas de decodificación con ajustes de generación: útil para validar configuraciones de temperatura, top_p, top_k y penalización de presencia en tareas de chat con formato Qwen3 no-thinking.
- Benchmarking de captura de CUDA graphs: el modelo permite medir cómo escala el arranque con el número de secuencias concurrentes (por eso se recomienda --max-num-seqs 256).

## Benchmarks y rendimiento

Puntuación media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis. La columna "EchoMoE + FP8" envía además los códigos de dispatch y combine en FP8.

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 58,0 (−19,6) | 58,1 (−19,5) |
| Matemáticas | 50,7 | 38,1 (−12,6) | 38,2 (−12,5) |
| Código | 59,2 | 45,1 (−14,1) | 43,7 (−15,5) |
| Seguimiento de instrucciones | 55,6 | 48,6 (−7,0) | 48,6 (−7,0) |
| **Media** | **66,9** | **50,7 (−16,2)** | **50,6 (−16,3)** |

No se detallan en la información disponible los resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.); el repositorio de GitHub del proyecto lista los 18 benchmarks empleados.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 (20,2 GB de repositorio) caben en una GPU de 80 GB según la model card; con cuantización a 8 bits o 4 bits el requisito bajaría aproximadamente a 10 GB y 5 GB respectivamente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: una A100/H100 de 80 GB para carga en transformers sin paralelismo de expertos; para serving con paralelismo de expertos, un nodo de 8 GPUs según el ejemplo de vLLM.
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs de consumo; el código remoto en PyTorch puro podría ejecutarse en una GPU de 24 GB solo con cuantización, sin garantías del autor.
- Opciones de despliegue: vLLM 0.21 con el plugin EchoMoE (scripts/install.sh vllm) y transformers 5.8.1 con trust_remote_code. No se mencionan llama.cpp, Ollama ni TGI.
- Configuración de serving recomendada: --data-parallel-size 8, --enable-expert-parallel, --all2all-backend allgather_reducescatter, --attention-backend FLASHINFER, --compilation-config con cudagraph_mode FULL_DECODE_ONLY y --max-num-seqs 256.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el artículo cubre throughput multi-nodo en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en 18 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-plain-r768-c256 | 10,1 B (MoE, 8/128 activos) | 32.768 | 50,7 | Apache 2.0 | Hugging Face, código remoto |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | MoE Qwen3-30B-A3B | 32.768 | 66,9 | Apache 2.0 (base Qwen3) | Hugging Face (McGill-NLP) |
| Qwen3-30B-A3B-Base | MoE Qwen3-30B-A3B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes EchoMoE (con referencia) | MoE Qwen3-30B-A3B | 32.768 | no disponible en esta ficha | Apache 2.0 | Colección EchoMoE en Hugging Face |

La comparación relevante es contra el profesor: la variante plana pierde 16,2 puntos de media a cambio de un 75 % menos de bytes entre nodos. Las variantes con estado de referencia de la misma colección buscan un mejor equilibrio, pero sus cifras no están en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión sustancial: −16,2 puntos de media frente al profesor, con caídas de casi 20 puntos en conocimiento y razonamiento.
- Modelo de investigación, no de producción: la model card lo presenta explícitamente como línea base del artículo, no como un modelo listo para uso general.
- Solo inglés: la etiqueta de idioma es "en"; no se documenta soporte multilingüe.
- Sin datos sobre sesgos, alucinación o robustez; no se han publicado evaluaciones de seguridad en la información disponible.
- Sin soporte documentado de tool calling, function calling ni modo de razonamiento explícito.
- Dependencia de software específico: requiere vLLM 0.21 con plugin EchoMoE o transformers 5.8.1 con código remoto; no hay soporte en llama.cpp, Ollama ni TGI.
- Arranque sensible al número de secuencias concurrentes: la captura de CUDA graphs crece con --max-num-seqs y puede superar el tiempo de espera del servidor de API si se deja el valor por defecto.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en producción sin validación previa.
- La fecha de creación del repositorio (noviembre de 2026) y el identificador arXiv indican un trabajo muy reciente; la comunidad aún no ha validado de forma independiente los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r768-c256
- Profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Artículo: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

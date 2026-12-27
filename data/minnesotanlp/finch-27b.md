# minnesotanlp/Finch-27B

## Resumen

Finch-27B es un ajuste fino completo (full fine-tune) de Qwen3.5-27B desarrollado por minnesotanlp, orientado a la búsqueda evolutiva de programas y al descubrimiento científico. El modelo recibe como entrada un programa candidato, su puntuación y el feedback de intentos anteriores, y propone una nueva versión del programa optimizada para el mismo objetivo. La técnica empleada, Evolution Fine-Tuning (EFT), trata el historial de una búsqueda como datos de entrenamiento: cada ejemplo empareja un programa previo con su evaluación y una revisión que mejora la puntuación.

Se publica con 27.356.728.560 parámetros en dos ficheros safetensors en BF16 (54,71 GB) y licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones de peso. Forma parte de la familia Finch (2B, 4B, 8B, 9B y variantes KTO), construida sobre distintos modelos base de la serie Qwen3 y Qwen3.5. Su relevancia radica en que especializa un modelo de 27B en el bucle iterativo de optimización de código mediante mutación, una tarea distinta de la generación de código convencional y que habitualmente se resuelve con prompts genéricos poco especializados.

El modelo está pensado para integrarse en frameworks de búsqueda evolutiva como OpenEvolve, donde actúa como operador de mutación: la evaluación del fitness la realiza el framework, y Finch solo propone la siguiente variante del programa. Los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según el modelo base Qwen/Qwen3.5-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible en la documentación; los ejemplos de despliegue usan `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan variantes GGUF ni AWQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 ficheros, 54,71 GB en BF16) |

## Arquitectura y entrenamiento

Finch-27B es un ajuste fino completo de Qwen3.5-27B, un transformer de 27.356.728.560 parámetros. No se documenta ninguna modificación arquitectónica respecto al modelo base: se preserva la arquitectura de Qwen3.5 (atención, capas y tokenizador) y se cambian los pesos mediante fine-tuning. El pipeline declarado en Hugging Face es `text-generation`, aunque los tags incluyen `qwen3_5` e `image-text-to-text`, lo que sugiere que el modelo base admite entrada multimodal; la model card no describe las capacidades de visión del modelo ajustado.

El entrenamiento utiliza Evolution Fine-Tuning (EFT), el método descrito en el paper arXiv:2606.29082. Cada ejemplo de entrenamiento empareja un programa candidato y su evaluación con una revisión que mejoró la puntuación, de modo que el modelo aprende a proponer cambios a partir del historial de búsqueda. Los datos proceden del dataset Finch-Collection (`minnesotanlp/Finch-Collection`) y abarcan tareas como descubrimiento científico (se cita el problema de mínimo solapamiento de Erdős), programación competitiva y optimización de código. Los tags mencionan `mid-training`, `mutation-operator` y `evolutionary-search`. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO; las variantes KTO de la familia son modelos separados (Finch-4B-KTO y Finch-8B-KTO) y no este.

## Capacidades

- Generación de programas candidatos a partir de un programa previo, su puntuación y el feedback de intentos anteriores (operador de mutación en búsqueda evolutiva).
- Razonamiento iterativo: el modelo está entrenado para leer el historial de la búsqueda, no solo la última propuesta.
- Optimización de código orientada a un objetivo medible: propuestas de código que mejoren una función de fitness.
- Tareas de descubrimiento científico y matemáticas competitivas, según las tareas presentes en Finch-Collection.
- Conversación multi-turno según el pipeline declarado (`text-generation`), aunque no se publica una evaluación de diálogo.
- Capacidad de imagen: los tags del Hub incluyen `image-text-to-text` y la etiqueta `qwen3_5`, pero la model card no documenta uso multimodal del modelo ajustado.
- Soporte de tool calling y de agentes: no disponible en la documentación.

## Casos de uso

- Búsqueda evolutiva de programas: usar Finch-27B como operador de mutación dentro de OpenEvolve o un bucle propio; en cada iteración se le pasa el mejor programa, su fitness y el feedback y devuelve una variante a evaluar. El framework controla selección y evaluación, y el modelo solo propone cambios.
- Optimización de algoritmos numéricos: ajustar implementaciones de funciones matemáticas (por ejemplo, empaquetado de círculos en el cuadrado unitario, como muestra la model card) reduciendo el error de la solución medida con la métrica de cada iteración.
- Descubrimiento científico asistido: problemas combinatorios del tipo del mínimo solapamiento de Erdős, donde la búsqueda evolutiva explora heurísticas distintas y el modelo combina ideas de campos diferentes.
- Programación competitiva: refinar soluciones que no cumplen el límite de tiempo o memoria, partiendo del veredicto del juez como feedback.
- Optimización de kernels y código de rendimiento: proponer reescrituras de rutinas con un benchmark de latencia o throughput como fitness, ejecutando la evaluación fuera del modelo.
- Investigación sobre métodos de entrenamiento: el modelo y el dataset Finch-Collection sirven como referencia reproducible para estudiar EFT frente a fine-tuning supervisado convencional en tareas de búsqueda.
- Ajuste hiperparamétrico guiado por código: generar heurísticas de búsqueda (programas que proponen configuraciones) y dejar que el bucle evolutivo separe las buenas de las malas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona cualitativamente que Finch-9B combina ideas de varios campos en el problema de mínimo solapamiento de Erdős y en una tarea de programación competitiva, sin cifras.

## Requisitos de hardware

- VRAM para inferencia: en BF16 los pesos ocupan unos 54,7 GB, por lo que se necesitan al menos ~70-80 GB de VRAM incluyendo caché KV y activaciones. Según la model card, `vllm serve minnesotanlp/Finch-27B --max-model-len 32768` requiere una GPU "con memoria suficiente", lo que excluye tarjetas consumer de 24 GB en BF16.
- GPU recomendadas: NVIDIA H100 80 GB o A100 80 GB en BF16 para carga directa; en tarjetas de 48 GB (A6000, L40S) haría falta cuantización, que no está publicada por el autor.
- Cabe en GPU consumer: no en BF16. El repo no publica variantes GGUF, AWQ ni GPTQ, por lo que no se puede confirmar el despliegue en RTX 4090 (24 GB) sin cuantizar uno mismo los pesos.
- Opciones de despliegue: vLLM está documentado en la model card; también es cargable con Transformers. No se documentan instrucciones para llama.cpp, Ollama ni TGI, y al no haber ficheros GGUF solo llama.cpp/TGI serían viables convirtiendo previamente los safetensors.
- Latencia y throughput: no disponible. Los parámetros de búsqueda sugeridos por los autores son 100 iteraciones, temperatura 0,7 y top-p 0,95, con espacio en la ventana de contexto para el prompt y el programa propuesto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finch-27B | 27,36 B | No disponible (ejemplo con 32 768) | Full fine-tune EFT sobre Qwen3.5-27B | Apache 2.0 | Hugging Face, safetensors |
| Finch-9B | 9 B | No disponible | EFT sobre Qwen3.5-9B | Apache 2.0 | Hugging Face |
| Finch-8B | 8 B | No disponible | EFT sobre Qwen3-8B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27,36 B | No disponible | Preentrenamiento y ajuste del autor de Qwen | Apache 2.0 (según base_model del Hub) | Hugging Face |

No se dispone de datos de rendimiento comparativos entre Finch-27B y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta un análisis de sesgos; al ser un ajuste fino sobre Qwen3.5-27B hereda las características del base, pero no se publican evaluaciones.
- Riesgo de alucinación en código: el modelo propone mutaciones sin ejecutarlas; las propuestas deben validarse siempre con el evaluador del bucle evolutivo antes de aceptarlas.
- Contexto e idioma: los idiomas declarados se limitan al inglés y la model card no ofrece evaluaciones en otros idiomas. El límite de contexto no está documentado; el ejemplo de despliegue fija 32 768 tokens, pero no se confirma si es el máximo nativo.
- Especialización: entrenado específicamente para mutaciones en búsqueda evolutiva; su comportamiento fuera de ese patrón de prompt y bucle no está evaluado y puede degradarse frente al modelo base.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de conservar avisos de copyright y licencia.
- Multimodalidad ambigua: los tags incluyen `image-text-to-text` por la arquitectura del base, pero la documentación no describe ni valida capacidades de visión.
- Sin cuantizaciones oficiales: no hay ficheros GGUF ni cuantizados publicados, lo que complica el despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minnesotanlp/Finch-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset: https://huggingface.co/datasets/minnesotanlp/Finch-Collection
- Paper (arXiv): https://arxiv.org/abs/2606.29082
- Página del proyecto: https://open-galapagos.github.io/evolution_finetuning/
- Código: https://github.com/Open-Galapagos/evolution_finetuning
- Otros modelos de la familia:
  - https://huggingface.co/minnesotanlp/Finch-2B
  - https://huggingface.co/minnesotanlp/Finch-4B
  - https://huggingface.co/minnesotanlp/Finch-8B
  - https://huggingface.co/minnesotanlp/Finch-9B
  - https://huggingface.co/minnesotanlp/Finch-4B-KTO
  - https://huggingface.co/minnesotanlp/Finch-8B-KTO
- Licencia: https://www.apache.org/licenses/LICENSE-2.0

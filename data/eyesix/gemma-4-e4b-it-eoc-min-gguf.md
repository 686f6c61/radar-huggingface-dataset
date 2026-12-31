# Eyesix/gemma-4-E4B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-E4B-it-eoc-min-GGUF` es una cuantizacion GGUF de muy baja precision (2,780 bits por peso) del modelo `google/gemma-4-E4B-it`, publicada por el usuario Eyesix dentro de la serie EoC-Min. El objetivo declarado es reducir al minimo la huella de memoria manteniendo generacion coherente en hardware local restringido, con un unico archivo de 2,61 GB.

El modelo base es un Gemma 4 E4B en version instruida (it) de Google, con 7.518.069.290 parametros totales segun los metadatos del Hub. Esta variante concreta esta pensada para ejecutarse con llama.cpp u Ollama, con cuantizacion mixta por capas y una matriz de importancia calibrada a partir de la conversion BF16 de Unsloth.

Su relevancia practica es que demuestra que un modelo de ~7,5B puede caber en menos de 3 GB de RAM en inferencia real (RSS pico de 2,97 GB a 4K de contexto en un Apple M4 de 16 GiB), con un throughput de 30,58 tok/s en decodificacion de un solo flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles de capas y atencion no disponibles) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; evaluado con exito hasta 32K en Needle-in-a-Haystack |
| Tipos de cuantizacion | GGUF con asignacion mixta por capas, 2,780 bpw efectivos (un unico archivo) |
| Idiomas soportados | no disponible (etiqueta de idiomas vacia en el Hub) |
| Licencia | apache-2.0 en metadatos; la model card remite a Gemma 4 License |
| Formato de pesos | GGUF (`gemma-4-E4B-it-eoc-min.gguf`, 2,61 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 en version instruida. La model card de esta derivacion no documenta el numero de capas, la dimension oculta, el mecanismo de atencion ni la ventana de contexto nativa; tampoco detalla el corpus de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha esta en el proceso de cuantizacion, no en el entrenamiento. Los pesos se derivaron a partir de la conversion BF16 a GGUF de Unsloth (`unsloth/gemma-4-E4B-it-GGUF`), usando su matriz de importancia y datos de calibracion, a los que el autor anadio pesos de importancia personalizados para los embeddings. Sobre esa base se aplico una asignacion de precision mixta por capas que deja el modelo en 2,780 bits por peso, un 82,6% mas pequeno que el BF16 de 16 bits. El resultado es un unico GGUF compatible con llama.cpp y Ollama, con soporte de Flash Attention (`-fa on`) y cache KV cuantizada en `q8_0`.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento de sentido comun y conocimiento general: ARC-Challenge 85,32% y MMLU 61,93% en la evaluacion del autor.
- Razonamiento matematico de nivel escolar: GSM8K 80,67%.
- Generacion de codigo: HumanEval pass@1 de 63,41%.
- Seguimiento de instrucciones: IFEval 79,17% estricto y 80,00% laxo.
- Recuperacion de informacion en contexto largo: Needle-in-a-Haystack 100% entre 4K y 32K con cache KV `q8_0`.
- Modo de razonamiento encadenado: la evaluacion MMLU-Pro con CoT sube de 31,79% (directo) a 41,67%, lo que indica que el modelo se beneficia de prompting paso a paso.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue via llama-server y Ollama.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en equipos de 8 GB de RAM: con 2,97 GB de RSS pico a 4K de contexto, el modelo cabe holgadamente en portatiles modestos y Macs con memoria unificada, permitiendo un asistente conversacional offline sin GPU dedicada.
- Clasificacion y respuesta a preguntas sobre documentacion interna: el 85,32% en ARC-Challenge y el 100% en Needle-in-a-Haystack hasta 32K lo hacen apto para RAG ligero donde se recuperan fragmentos y se pide una respuesta fundamentada.
- Generacion de codigo asistida en IDE: HumanEval de 63,41% pass@1 es suficiente para autocompletado, generacion de tests unitarios y explicacion de funciones en un entorno sin conexion.
- Resolucion de problemas matematicos de primaria y secundaria: GSM8K de 80,67% con 150 items permite usarlo en tutoria educativa, especialmente si se le pide razonamiento paso a paso (CoT).
- Prototipado rapido de agentes conversacionales: la compatibilidad con Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF`) y llama-server permite levantar un endpoint local en segundos con 0,83 s de tiempo de carga.
- Servicio de inferencia multi-cliente en hardware de gama baja: 67,64 tok/s agregados con 4 flujos concurrentes a 4K de contexto en un M4 de 16 GiB, util para demos y entornos de desarrollo compartidos.
- Evaluacion comparativa de tecnicas de cuantizacion: al ser una build extrema de 2,780 bpw con benchmarks publicados y CI de Wilson, sirve como referencia reproducible para estudiar el limite practico de compresion de un modelo de 7,5B.

## Benchmarks y rendimiento

Evaluacion determinista (`temperature = 0`, `llama-server`, `-fa on`, cache KV `q8_0`) en un Apple M4 Mac mini con 16 GiB de memoria unificada, segun la model card:

| Benchmark | Split / Protocolo | Resultado | IC 95% (Wilson) |
|---|---|---|---|
| MMLU | 570 estratificados (10 por materia) | 61,93% (353/570) | 57,9% – 65,8% |
| ARC-Challenge | Test completo (1.172 items) | 85,32% (1.000/1.172) | 83,2% – 87,2% |
| TruthfulQA MC1 | Test completo (817 items) | 66,83% (546/817) | 63,5% – 70,0% |
| MMLU-Pro (directo) | 280 estratificados (20 por categoria) | 31,79% (89/280) | 26,6% – 37,5% |
| MMLU-Pro (CoT) | 84 estratificados (6 por categoria) | 41,67% (35/84) | 31,7% – 52,4% |
| GSM8K | 150 items | 80,67% (121/150) | 73,6% – 86,2% |
| HumanEval | Test completo (164 items, pass@1) | 63,41% (104/164) | 55,8% – 70,4% |
| IFEval | 120 items (prompt strict / loose) | 79,17% / 80,00% | 71,0% – 85,5% (strict) |
| IFEval (instrucciones) | 177 restricciones (strict / loose) | 85,31% / 85,88% | no disponible |
| Needle-in-a-Haystack | Aguja unica, 4K–32K (`q8_0` KV) | 100,0% (9/9) | no disponible |

Metricas de rendimiento en el mismo equipo:

| Metrica | Valor |
|---|---|
| Bits efectivos por peso | 2,780 bpw (82,6% menor que BF16 de 16 bits) |
| Decodificacion de un flujo (4K ctx) | 30,58 tok/s |
| Prefill de prompt (4K ctx) | 185,83 tok/s |
| Decodificacion agregada con 4 flujos (4K ctx) | 67,64 tok/s |
| RSS pico (4K throughput / 32K NIAH con KV `q8_0`) | 2,97 GB / 3,17 GB |
| Tiempo de carga del modelo | 0,83 s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,97 GB de RSS pico a 4K de contexto y 3,17 GB a 32K con cache KV `q8_0`; el archivo pesa 2,61 GB.
- GPU recomendadas: no hay datos especificos para GPU dedicadas en la model card; los resultados publicados corresponden a un Apple M4 Mac mini con 16 GiB de memoria unificada.
- Cabe en GPU de consumo: si, por tamano de pesos (2,61 GB), cualquier GPU con 4 GB o mas de VRAM puede alojarlo, aunque no se han publicado mediciones en RTX 4090, A100 ni H100.
- Opciones de despliegue: llama.cpp (`llama-cli -m gemma-4-E4B-it-eoc-min.gguf -ngl 99 -fa on`), llama-server y Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput: 30,58 tok/s en decodificacion de un flujo a 4K, 185,83 tok/s en prefill a 4K, 67,64 tok/s agregados con 4 flujos y 0,83 s de carga del modelo, todo medido en Apple M4 de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-E4B-it-eoc-min-GGUF` | 7,52B totales | no disponible (probado hasta 32K) | MMLU 61,93%, GSM8K 80,67%, HumanEval 63,41% | apache-2.0 en metadatos / Gemma 4 License | GGUF en Hugging Face, 1.846 descargas |
| `Eyesix/gemma-4-E4B-it-eoc-GGUF` (build balanceada de la misma serie) | 7,52B totales (base comun) | no disponible | no disponible | apache-2.0 en metadatos / Gemma 4 License | GGUF en Hugging Face |
| `unsloth/gemma-4-E4B-it-GGUF` (conversion BF16 de referencia) | 7,52B totales (base comun) | no disponible | no disponible | apache-2.0 en metadatos / Gemma 4 License | GGUF en Hugging Face |
| `google/gemma-4-E4B-it` (modelo base) | 7,52B totales | no disponible | no disponible | Gemma 4 License | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa con modelos de otros autores (Qwen, Llama, Mistral) no esta disponible.

## Limitaciones y advertencias

- Cuantizacion extrema de 2,780 bpw: la perdida de calidad frente al BF16 original no esta cuantificada en la model card; los benchmarks publicados corresponden a esta build concreta, pero no se ofrece la linea base del modelo sin cuantizar para medir la degradacion.
- MMLU-Pro bajo (31,79% directo, 41,67% con CoT) y TruthfulQA MC1 de 66,83%: el modelo tiene un margen limitado en razonamiento avanzado y puede producir afirmaciones plausibles pero incorrectas en dominios especializados.
- Riesgo de alucinacion: no se documentan tasas de alucinacion especificas ni mecanismos de mitigacion; el 66,83% en TruthfulQA sugiere que una parte significativa de las respuestas factuales puede ser erronea.
- Idiomas soportados: la etiqueta de idiomas del Hub esta vacia y la model card no los enumera; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Longitud de contexto: no se declara la ventana nativa; el 100% en Needle-in-a-Haystack hasta 32K con cache KV `q8_0` es evidencia empirica, no una especificacion oficial.
- Licencia: los metadatos del Hub indican apache-2.0, pero la model card remite a la Gemma 4 License de Google; conviene verificar los terminos aplicables antes de uso comercial, ya que la derivacion declara redistribuirse bajo la licencia original.
- Evaluacion con muestras reducidas: MMLU (570 items), MMLU-Pro (280 y 84 items) y GSM8K (150 items) tienen intervalos de confianza amplios (por ejemplo, MMLU-Pro CoT entre 31,7% y 52,4%), por lo que los numeros deben tomarse como orientativos.
- Un solo entorno de evaluacion: todas las metricas de rendimiento proceden de un Apple M4 con 16 GiB; no hay datos de latencia o throughput en GPU dedicadas.
- Etiquetas think: la model card no menciona etiquetas de razonamiento; el beneficio de CoT se observa solo por prompting.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build balanceada de la serie: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-GGUF
- Conversion GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

# luisagreda-aidev/pwtp-llm-124m-finewebedu-0bp

## Resumen

PWTP-LLM 124M es un modelo de lenguaje de tipo GPT-2 Small (124,2 millones de parámetros) entrenado por Luis Eduardo Agreda González, investigador independiente, mediante un método propietario denominado PWTP (zero-backpropagation) que elimina por completo la retropropagación clásica: el entrenamiento se realiza íntegramente bajo `torch.no_grad()` con `requires_grad=False` y kernels personalizados en Triton en precisión bfloat16. El modelo se ha entrenado sobre el dataset real FineWeb-Edu (versión en inglés) y se distribuye como experimento reproducible de investigación.

Su relevancia es metodológica más que de producto: el autor publica una comparativa de tres semillas en igualdad de tiempo de pared frente a Muon-5NS y AdamW con retropropagación, además de 196 demostraciones en Lean 4 y un preprint en Zenodo. Es un modelo de escala pequeña, contexto corto (T=256 durante el entrenamiento) y calidad de generación claramente limitada, por lo que debe entenderse como una validación de la técnica de entrenamiento sin retropropagación y no como un modelo de propósito general.

No obstante, el modelo presenta un rendimiento de perplejidad competitivo en su régimen de entrenamiento a igual tiempo de cómputo (PPL de validación de 127,05 ± 2,13 frente a 133,44 de Muon-5NS y 182,85 de AdamW), con mayor throughput (58.416 tok/s) y menor VRAM pico (7.078 MB) en una RTX 5080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 Small (decodificador causal) |
| Parametros totales | 124,2 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens durante el entrenamiento (no se declara contexto máximo de inferencia) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; checkpoint en PyTorch `.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pwtp_llm_124m_finewebedu_0bp.pt`, 471,3 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 Small estándar de 124,2 millones de parámetros, con 77 tensores sin gradiente habilitado (`requires_grad=False`) y todo el proceso de optimización ejecutado sin llamadas a `loss.backward()`. El entrenamiento utiliza 7 kernels Triton personalizados en BF16 (denominados «Triton Flash-Credit») y una métrica de control de estabilidad con `cos_max <= 0,9567 < 0,975`. El dataset es FineWeb-Edu, del que se consumieron 17,53 millones de tokens en la ejecución de 5 minutos de la semilla 42.

La comparativa publicada por el autor, con configuración B=24 y T=256 durante 300 s por brazo en una RTX 5080 en BF16, muestra tres semillas (42, 77, 113) donde el método 0-BP obtiene una PPL de validación media de 127,05 ± 2,13 y una precisión de validación del 25,41 %, frente a Muon-5NS (133,44 ± 0,97; 25,36 %) y AdamW (182,85 ± 4,09; 22,78 %). Un bootstrap emparejado con 95 % de confianza sobre 384 bloques indica una ventaja de −6,41 PPL sobre Muon-5NS (IC95 % [−8,02, −4,87]) y de −55,79 PPL sobre AdamW (IC95 % [−59,34, −52,37]). El propio autor advierte que, a igual número de pasos (1.500 pasos, 9,22 millones de tokens), Muon-5NS supera al método 0-BP (171,47 frente a 191,32 PPL), de modo que la ventaja se manifiesta en tiempo de pared gracias al mayor throughput (+26,5 %).

## Capacidades

- Generación de texto en inglés, con completado de prompts de temática científica y educativa.
- Entrenamiento y ejecución sin retropropagación (zero-backpropagation), lo que permite reproducir el pipeline sin cálculo de gradientes.
- Inferencia en bfloat16 con kernels Triton propios (Flash-Credit) optimizados para GPU.
- Verificación formal de componentes mediante 196 demostraciones en Lean 4 incluidas en el repositorio del framework.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.
- Métricas declaradas en la model card: perplejidad y precisión.

## Casos de uso

- Investigación sobre entrenamiento sin retropropagación: el modelo sirve como referencia reproducible para comparar PWTP frente a AdamW y Muon a igual tiempo de pared, con semillas y configuraciones documentadas.
- Validación de kernels Triton en BF16: los 7 kernels Flash-Credit se pueden integrar y medir en pipelines de entrenamiento de modelos pequeños (124 M) con throughput de 58.416 tok/s en una RTX 5080.
- Experimentos de ablación a pequeña escala: el checkpoint permite replicar configuraciones (B, T, pasos) y evaluar el efecto de la métrica de control `cos_max` antes de escalar a modelos mayores.
- Reproducción de resultados de un preprint: los datos de la model card (PPL por semilla, VRAM pico, throughput) permiten contrastar el preprint de Zenodo con una ejecución propia en hardware consumer.
- Prototipado de investigación sobre el dataset FineWeb-Edu: el modelo ofrece una línea base entrenada sobre 17,53 millones de tokens de ese corpus para estudios de calidad de datos en modelos pequeños.
- Formación y demostración técnica: material didáctico sobre optimización sin gradientes, dado que el código y las 196 pruebas Lean 4 son públicos bajo MIT.

## Benchmarks y rendimiento

| Metodo (124,2M, B=24, T=256, 300 s/brazo, RTX 5080 BF16) | PPL val (300 s, 3 semillas) | Precision val | PPL val (st=1500) | Throughput | VRAM pico |
|---|---|---|---|---|---|
| 0-BP PWTP-LLM v0.8.0 (Triton Flash-Credit) | 127,05 ± 2,13 | 25,41 % | 191,32 | 58.416 tok/s | 7.078 MB |
| Backprop Muon-5NS (Batched+SDPA+BF16) | 133,44 ± 0,97 | 25,36 % | 171,47 | 46.196 tok/s | 9.118 MB |
| Backprop AdamW (Fused+SDPA+BF16) | 182,85 ± 4,09 | 22,78 % | 257,21 | 55.708 tok/s | 9.454 MB |

| Semilla | 0-BP PWTP-LLM | Muon-5NS | AdamW |
|---|---|---|---|
| 42 | 128,95 (25,28 %, 58.420 tok/s, 6.036 MB, cos=0,9543) | 133,15 (25,12 %, 46.195 tok/s) | 187,47 (22,49 %, 55.686 tok/s) |
| 77 | 124,73 (25,60 %, 58.399 tok/s, 7.597 MB, cos=0,9550) | 132,65 (25,67 %, 46.183 tok/s) | 179,72 (23,10 %, 55.668 tok/s) |
| 113 | 127,46 (25,35 %, 58.429 tok/s, 7.600 MB, cos=0,9567) | 134,52 (25,28 %, 46.210 tok/s) | 181,37 (22,74 %, 55.770 tok/s) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero los pesos en BF16 ocupan aproximadamente 471,3 MiB (tamaño del checkpoint), por lo que en BF16 la inferencia debería caber en GPUs consumer con 4 GB o más; el pico documentado de 7.078 MB corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: el entrenamiento documentado se realizó en una RTX 5080 (BF16); no hay datos para A100, H100 ni otras GPU.
- GPU consumer: cabe en tarjetas con 8 GB o más por el tamaño de pesos; el requisito de BF16 exige arquitecturas Ampere o posteriores para aceleración nativa.
- Opciones de despliegue: el checkpoint es PyTorch `.pt` con librería `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Para su ejecución sería necesario cargar el checkpoint directamente en PyTorch, dado que no hay formato GGUF ni safetensors publicado.
- Latencia y throughput: 58.416 tok/s medidos durante el entrenamiento en RTX 5080 BF16; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| PWTP-LLM 124M (este modelo) | 124,2 M | 256 tokens (entrenamiento) | MIT | Hugging Face + repo GitHub | PPL val 127,05 (300 s, 3 semillas) |
| GPT-2 Small (referencia de arquitectura) | 124 M | 1.024 tokens | MIT | Ampliamente disponible | No comparable directamente (otros datos y presupuesto) |
| Backprop Muon-5NS 124M (línea base del autor) | 124,2 M | 256 tokens (entrenamiento) | no disponible | No publicado como checkpoint | PPL val 133,44 (mismo presupuesto) |
| Backprop AdamW 124M (línea base del autor) | 124,2 M | 256 tokens (entrenamiento) | no disponible | No publicado como checkpoint | PPL val 182,85 (mismo presupuesto) |

No se dispone de comparativas con otros modelos de 124 M fuera del conjunto de experimentos del propio autor.

## Limitaciones y advertencias

- Calidad de generación muy limitada: las completaciones de ejemplo muestran repeticiones, frases incoherentes y errores gramaticales («the United States, the United States, the United States»), como corresponde a un entrenamiento de 17,53 millones de tokens.
- Riesgo alto de alucinación y de texto incoherente; no es adecuado para tareas factuales sin supervisión humana.
- Contexto de entrenamiento de solo 256 tokens y sin ventana deslizante documentada; no hay evidencia de generalización a contextos más largos.
- Monolingüe en inglés: no se ha entrenado ni evaluado en castellano.
- Sesgos de género, ideológicos o culturales: no se documentan, pero son esperables al provenir de un subconjunto de FineWeb-Edu sin filtrado publicado.
- Licencia MIT: permite uso comercial, pero no exime de las responsabilidades sobre los datos de entrenamiento ni de las obligaciones de atribución.
- Checkpoint único de una semilla (42) publicado; las métricas de las otras dos semillas no se distribuyen como pesos.
- El propio autor reconoce que, en igual número de pasos, Muon-5NS supera al método 0-BP; la ventaja declarada depende de la métrica de tiempo de pared.
- Tag `lean4-verified` y `0-BP`: no hay verificación independiente publicada de las 196 pruebas ni del pipeline de entrenamiento.
- Repositorio de 0,0 GB en el listado de la API frente a un checkpoint de 471,3 MiB citado en la model card: posible inconsistencia entre la metadata de la plataforma y el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luisagreda-aidev/pwtp-llm-124m-finewebedu-0bp
- Framework PWTP (código y 196 pruebas Lean 4): https://github.com/luisagreda-aidev/pwtp
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25641480
- Colección Zero-Backprop Model Zoo (4 modelos): https://huggingface.co/collections/luisagreda-aidev/pwtp-zero-backprop-model-zoo-6b349ae6f19900f10d7a675d
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

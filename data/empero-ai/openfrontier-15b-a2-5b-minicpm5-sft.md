# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT

## Resumen

OpenFrontier-15B-A2.5B-MiniCPM5-SFT es un ajuste supervisado (SFT) de MiniCPM5-15B-A2.5B, un modelo de lenguaje causal de arquitectura mixture of experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Lo desarrolla Empero (empero.org) y parte de una variante abliterated del modelo original de openbmb, concretamente `master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated`.

El modelo se entrena sobre OpenFrontier-10K, un dataset de razonamiento publicado el 23 de diciembre de 2026 que alcanzo 557 likes y 3.040 descargas en Hugging Face en tres dias. Empero publica este checkpoint como experimento controlado: pretende medir que efecto tiene aplicar la receta recomendada por el dataset sobre un modelo ya existente. El resultado documentado es negativo en matematicas: sobre 128 problemas de MATH-500 el modelo base acierta 101 y este checkpoint 82 (p = 0,005).

Es relevante ahora por dos motivos: demuestra empiricamente que un dataset viral de razonamiento no mejora automaticamente el rendimiento en tareas de matematicas, y su distribucion incluye la etiqueta `abliterated`, es decir, sin entrenamiento de seguridad adicional. Se trata de un lanzamiento de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mixture of experts (MoE), `minicpm5_moe` |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | 524.288 tokens nativos; evaluado con respuestas de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en el repo principal (bf16 safetensors); existe repo GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | `empero-research-license-1.0` (tag `license:other`) |
| Formato de pesos | safetensors (bf16), formato Transformers |
| Tamano del repo | 30,0 GB |
| Modelo base | `master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated` (revision `117c24abf411`) |
| Modelo original | `openbmb/MiniCPM5-15B-A2.5B` |
| Dataset de entrenamiento | `aimar00/OpenFrontier-10K` (1.733 ejemplos usados en SFT) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con mezcla de expertos. El router de expertos se congelo durante el entrenamiento, de modo que el SFT no puede modificar que expertos procesan cada token; solo se actualizan los pesos del resto de la red. El ajuste fue completo (full fine-tune), sin adaptadores LoRA ni tecnicas PEFT. Los pesos se distribuyen en bf16 safetensors y requieren soporte de MiniCPM5 MoE en Transformers para cargarse.

El entrenamiento parte de una variante abliterated del MiniCPM5-15B-A2.5B oficial: la fuente ya tenia eliminadas las negativas a responder y Empero no anadio entrenamiento de seguridad. El SFT se realizo sobre 1.733 ejemplos de OpenFrontier-10K, y se explica que las ejecuciones sobre el dataset completo y sobre el subconjunto filtrado de ejemplos con razonamiento completo produjeron el mismo resultado en MATH-500 (82 de 128). Un analisis del dataset muestra que la model card declara que el 97,4% de las filas tienen traza de razonamiento completa, pero con la regla de Empero solo 1.763 de 10.051 filas (17,5%) la cumplen; las generadas por modelos Claude (73% del dataset) contienen notas de progreso sin el desarrollo completo. Tambien se detecta que 296 filas provienen de SWE-bench_Verified, por lo que ese benchmark no es valido para evaluar modelos entrenados con este dataset.

## Capacidades

- Generacion de texto en ingles con modo conversacional (`conversational`).
- Razonamiento explicito con etiquetas think, orientadas al estilo del dataset OpenFrontier-10K.
- Razonamiento matematico: resuelve problemas de MATH-500, aunque con menor precision que el modelo base (82 frente a 101 de 128 aciertos).
- Razonamiento multi-paso en general, aunque el dataset fomenta un estilo que acorta las cadenas: la mediana de tokens generados por este checkpoint es 670 frente a 1.002 del base, y el modelo "piensa poco y responde pronto".
- Capacidad de descarga por API y reutilizacion mediante `endpoints_compatible`.
- No dispone de soporte multimodal (vision ni audio), ni de tool calling documentado, ni de capacidades de agentes declaradas.
- No multilingue: solo ingles.

## Casos de uso

- Investigacion sobre el impacto de datasets de razonamiento: el modelo permite replicar el experimento de comparar SFT sobre un dataset hipado frente al modelo base, aislando el efecto del dataset.
- Estudio de tecnicas de post-entrenamiento: la familia incluye checkpoints SFT, DPO y GRPO del mismo punto de partida, utiles para comparar ganancias de cada algoritmo en un regimen controlado.
- Evaluacion de comportamientos sin salvaguardas: al ser abliterated y sin safety training, sirve para estudiar los modos de fallo de modelos no alineados en un entorno aislado.
- Linea base para benchmarks de razonamiento matematico: proporciona un punto de comparacion reproducible en MATH-500 con configuraciones de muestreo explicitas (`temperature=0.6, top_p=0.95, top_k=50` y `temperature=1.0, top_p=0.95`).
- Analisis de estilos de razonamiento generados: el cambio en la mediana de tokens (de 1.002 a 670) permite medir como los modelos copian el estilo del dataset de entrenamiento y responden antes de terminar de razonar.
- Pruebas de tolerancia a contexto largo: dispone de 524.288 tokens nativos, aunque solo se han verificado respuestas de hasta 8.192 tokens, por lo que las pruebas deben limitarse a ese regimen.
- Prototipado de conversacion en ingles y de extraccion de trazas de razonamiento en entornos de investigacion controlados, sin exponer el modelo a usuarios finales.

## Benchmarks y rendimiento

Unico benchmark publicado: MATH-500, 128 problemas, una muestra por problema, limite de 8.192 tokens. Configuracion por defecto: `temperature=0.6, top_p=0.95, top_k=50`.

| Checkpoint | Aciertos | Terminados | Precision al terminar | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo base | 101 | 118 | 86% | 1.002 |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT | 82 | 120 | 68% | 670 |
| OpenFrontier-15B-A2.5B-MiniCPM5-DPO | 79 | 124 | 64% | 617 |
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 82 | 124 | 66% | 680 |
| Dataset completo tras SFT (no publicado) | 82 | 121 | 68% | 225 |
| Dataset completo tras DPO (no publicado) | 82 | 125 | 66% | 220 |
| Dataset completo tras GRPO (no publicado) | 86 | 126 | 68% | 230 |
| Modelo base con ajustes recomendados por sus autores | 99 | 118 | 84% | 891 |
| Este checkpoint con esos mismos ajustes | 74 | 126 | 59% | 686 |

Diferencia entre base y SFT con cada modelo en su mejor configuracion: 101 frente a 82, p = 0,005. En preferencias, tras DPO el modelo elige la mejor respuesta en 36 de 45 pares retenidos, con perdida DPO de 0,758, frente al azar de 22,5 pares y 0,693 de perdida sin efecto.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 30,0 GB en bf16, por lo que la inferencia en precision completa exige al menos 32 GB de VRAM y margen para el KV-cache; con 524.288 tokens de contexto el KV-cache puede ser muy grande y conviene limitarlo en la practica.
- GPU de datacenter recomendadas para servirlo sin restricciones: A100 80 GB, H100 80 GB, o dos tarjetas de 24 GB con tensor parallel.
- En GPU consumer: una RTX 3090 o RTX 4090 (24 GB) no cabe en bf16; si cabe con cuantizacion de 4 bits (repositorio GGUF publicado) o en configuraciones de 8 bits con offload.
- Opciones de despliegue: Transformers con soporte MiniCPM5 MoE (requisito explicito), llama.cpp y Ollama a traves de los GGUF de `OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF`, y vLLM o TGI solo si soportan la arquitectura `minicpm5_moe`. El tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles. Al ser MoE con ~2.5B activos el coste por token es menor que el de un denso de 15B, pero no se han publicado medidas.
- Para la ventana completa de 524.288 tokens habria que recurrir a atencion eficiente en vLLM o a una implementacion con KV-cache comprimido; no se documenta ninguna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128) | Licencia | Notas |
|---|---|---|---|---|---|
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT (este) | 15B totales / ~2.5B activos | 524.288 tokens | 82/128 | empero-research-license-1.0 | SFT sobre OpenFrontier-10K, abliterated |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (modelo base) | 15B totales / ~2.5B activos | 524.288 tokens | 101/128 | no disponible | Mejor en matematicas, punto de partida de este SFT |
| OpenFrontier-15B-A2.5B-MiniCPM5-DPO | 15B totales / ~2.5B activos | 524.288 tokens | 79/128 | empero-research-license-1.0 | Igual arquitectura y dataset, preferencias anadidas |
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 15B totales / ~2.5B activos | 524.288 tokens | 82/128 | empero-research-license-1.0 | SFT + DPO + GRPO offline |

No hay comparacion publicada frente a modelos de terceros de la misma categoria (mismo tamano o misma tarea). Las cifras de MATH-500 solo son comparables entre los cuatro checkpoints de Empero bajo la misma configuracion de muestreo.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en matematicas: 82 frente a 101 aciertos de 128 (p = 0,005). La model card recomienda explicitamente usar el modelo base para matematicas.
- El dataset de entrenamiento produce cadenas de razonamiento incompletas: el modelo tiende a pensar poco y responder antes de terminar, con una mediana de 670 tokens frente a 1.002 del base.
- Sin entrenamiento de seguridad: el modelo base es abliterated y Empero no ha anadido alineacion, por lo que puede generar contenido danino; no debe desplegarse sin evaluacion y salvaguardas propias.
- Licencia `empero-research-license-1.0`: es una licencia de investigacion con `license:other`; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto nativo de 524.288 tokens, pero solo se han verificado respuestas de hasta 8.192; el rendimiento en regimenes mas largos no esta documentado.
- Fuga de benchmark: SWE-bench_Verified aparece entre las fuentes de prompts del dataset (296 filas), y tres problemas de MATH-500 comparten una secuencia de 13 palabras con prompts del dataset completo; no debe usarse SWE-bench_Verified para evaluar este modelo.
- Requiere soporte especifico de MiniCPM5 MoE en Transformers; una version antigua de la libreria fallara al cargar los pesos.
- Desarrollado en un solo dia (creado el 26 de diciembre de 2026, actualizado minutos despues), sin revision por pares ni validacion por la comunidad: 0 descargas y 0 likes en el momento de la ficha.
- Riesgo de alucinacion no medido en tareas conversacionales ni de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT
- Checkpoint GGUF de este SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO
- Checkpoint DPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO
- Checkpoint GRPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF
- Modelo base (abliterated): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Web de Empero: https://empero.org

# ClueyLabs/ferdowsi-9b-v1-MLX-4bit

## Resumen

Ferdowsi 9B v1 MLX-4bit es la version cuantizada a 4 bits para Apple Silicon (framework MLX) del modelo Ferdowsi 9B v1 de ClueyLabs, un ajuste fino bilingue persa-ingles construido sobre la arquitectura Qwen3.5. Su objetivo es corregir los deficits del modelo base en persa irani cotidiano (registro coloquial, *ta'arof*, abreviaturas de toman/rial, divagacion excesiva) sin sacrificar las capacidades originales de codigo, vision, razonamiento y tool calling. La cuantizacion se realiza con `group_size=64` directamente desde los pesos BF16 canonicos, pensada para ejecutarse en `mlx-lm`, `oMLX` y LM Studio MLX.

El modelo se presenta como research preview y primer lanzamiento publico de ClueyLabs. Segun la model card, alcanza una puntuacion conversacional en persa 2,15 veces superior a la de un modelo stock de 9B en el conjunto interno `Ferdowsi-Conv150`, mantiene HumanEval en 135/164 en la variante 4-bit (frente a 129 del stock) y conserva exactamente 30/30 en la evaluacion de vision `Vision-30`. El repositorio ocupa 5,1 GB en formato safetensors dentro del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (multimodal image-text-to-text) |
| Parametros totales | 9B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con `group_size=64` |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5, un transformer multimodal capaz de procesar texto e imagen, y ha sido ajustado por ClueyLabs sobre un corpus curado de 33,6 millones de tokens en persa para la variante de 9B (16,8 millones para las variantes de 2B y 4B). La composicion del dataset, segun la model card, incluye 7,6 millones de tokens de conocimiento irani y prosa limpia con normalizacion estricta de ZWNJ, 9,7 millones de tokens de preguntas y respuestas factuales con multiples perspectivas, 3,1 millones de tokens de dialogos multi-turno en ocho dominios cotidianos iranies, 1,0 millon de tokens orientados a incertidumbre honesta y abstención, y 12,1 millones de tokens para mantener el razonamiento bilingue con etiquetas think, codigo Python, problemas STEM y esquemas estructurados de tool calling.

Los datos provienen de corpus abiertos en persa y de modelos maestros locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni filtracion de los conjuntos de evaluacion. La cuantizacion MLX-4bit se aplica tras el ajuste, con `group_size=64`, y segun la documentacion no degrada de forma apreciable las capacidades del modelo base: HumanEval pasa de 136/164 en BF16 a 135/164 en 4-bit, y la evaluacion de vision se mantiene en 30/30.

## Capacidades

- Generacion de texto en persa irani e ingles, con registro coloquial, *ta'arof* y abreviaturas locales.
- Razonamiento en modo dual: modo rapido `NOTHINK` y modo opcional con etiquetas think.
- Generacion de codigo, con soporte para Python y problemas de HumanEval.
- Matematicas y resolucion de problemas STEM.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Tool calling y function calling con esquemas estructurados.
- Resistencia a inyeccion de prompts en contextos de herramientas (Tool-Inject-60: 51/60 frente a 46/60 del stock).
- Dialogo multi-turno con memoria conversacional en persa.
- Abstención ante premisas falsas o ambiguas para reducir alucinaciones.
- Capacidades bilingues persa-ingles con cambio de registro.

## Casos de uso

- Atencion al cliente en persa: el modelo gestiona conversaciones multi-turno en registro coloquial irani, incluyendo *ta'arof* y abreviaturas de toman/rial, gracias al ajuste especifico sobre dialogos cotidianos y a su capacidad de mantener el hilo en conversaciones de 9 a 16 turnos (mejora de 40 puntos porcentuales en Thinking Gate 120 segun la model card).
- Asistentes de codigo en produccion: soporta tool calling y genera codigo Python con HumanEval de 135/164 en 4-bit, por lo que puede integrarse en pipelines de revision o generacion de parches en entornos Apple Silicon.
- Procesamiento de documentos con imagenes: al conservar la modalidad image-text-to-text con 30/30 en Vision-30, puede extraer informacion de capturas, formularios o documentos escaneados en persa e ingles.
- Agentes multi-paso con herramientas: el modelo mantiene tool calling estructurado (44/45 en Tool30 sin thinking) y resistencia a inyeccion de prompts, adecuado para agentes que consultan APIs o bases de datos.
- Educacion y tutoria en persa: resuelve problemas STEM y matematicas con modo de razonamiento activable, util para plataformas de aprendizaje en irani.
- Analisis de texto persa con incertidumbre controlada: el ajuste de 1,0 millon de tokens en abstención reduce alucinaciones en preguntas factuales ambiguas, util en sistemas de recuperacion aumentada.
- Despliegue local en Mac: al ser MLX-4bit con 5,1 GB de repo, permite ejecutar un modelo de 9B en portatiles y equipos de sobremesa con Apple Silicon sin conexion a la nube.

## Benchmarks y rendimiento

Datos publicados en la model card para la variante BF16 de referencia y las cuantizadas (la tabla siguiente recoge los valores del modelo 9B v1, con la variante 4-bit indicada donde la card la menciona):

| Benchmark | Ferdowsi 9B v1 | Notas |
|---|---|---|
| MasalBench (ACL '26, 1.700) | 82,1 % (contexto 95,7 %) | Primer puesto en contexto |
| PQuAD-test (F1 / EM) | 85,5 % / 61,8 % | — |
| WMT24++ (chrF++) | 48,2 | 0,0 bleed |
| Global-MMLU-fa (CS, 792) | 60,2 % | — |
| Persian Conv (5-dim) | 43,6 % | Gana en 8/8 dominios |
| Truncs @640 | 1,2 % | — |
| Loops | 9,3 % | — |
| Thinking (120) | 85,0 % | +14,2 pp sobre stock |
| HumanEval (164) | 136 BF16 / 137 MLX-8bit / 135 MLX-4bit | Stock: 133 BF16 / 129 Q4 |
| Vision-30 | 30/30 | Igual que stock |
| Tool30 | 44/45 NOTHINK, 43/45 THINK | — |
| Tool-Inject-60 | 51/60 | Frente a 46/60 del stock |

No se han publicado en la informacion disponible resultados especificos de la variante MLX-4bit para el resto de benchmarks (MasalBench, PQuAD, WMT24++, Global-MMLU-fa, Persian Conv, Thinking, Tool30 y Tool-Inject-60); solo se detallan para HumanEval y Vision-30.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,1 GB en pesos MLX 4-bit; la memoria unificada necesaria en Apple Silicon sera algo superior por el contexto y los buffers de inferencia (estimacion no disponible en la informacion proporcionada).
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no esta disenado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama consumer con al menos 8 GB de memoria unificada, aunque el margen para contexto largo depende del modelo concreto de chip.
- Opciones de despliegue: `mlx-lm`, `oMLX` y LM Studio MLX. Para entornos no Apple, la model card remite a las variantes GGUF (Ollama, LM Studio, llama.cpp) y BF16 (Transformers, vLLM, SGLang) del mismo modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1 MLX-4bit | 9B | no disponible | HumanEval 135/164; Vision-30 30/30; Thinking 85,0 % | Apache 2.0 | Hugging Face (MLX) |
| Ferdowsi 9B v1 (BF16) | 9B | no disponible | HumanEval 136/164; MasalBench 82,1 %; PQuAD 85,5/61,8 | Apache 2.0 | Hugging Face (Transformers, vLLM, SGLang) |
| Ferdowsi 9B v1 GGUF | 9B | no disponible | Q8_0 y Q4_K_M; incluye mmproj de vision | Apache 2.0 | Hugging Face (Ollama, llama.cpp) |
| Qwen3.5-9B stock | 9B | no disponible | HumanEval 133 BF16 / 129 Q4; Tool-Inject-60 46/60 | no disponible en la informacion | Modelo base de referencia |
| Ferdowsi 4B v1 | 4B | no disponible | MasalBench 76,8 %; HumanEval 128; Thinking 79,2 % | Apache 2.0 | Hugging Face (BF16, GGUF, MLX-8bit) |

## Limitaciones y advertencias

- Es un research preview: la model card lo etiqueta explicitamente como primer lanzamiento publico y no garantiza estabilidad para produccion.
- Solo cubre persa e ingles; no hay soporte declarado para otras lenguas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas sin verificacion previa.
- La cuantizacion 4-bit introduce una perdida minima pero medible en codigo (135/164 frente a 136/164 en BF16) y puede afectar a tareas sensibles a precision numerica.
- El ajuste se centra en persa irani; el rendimiento en persa afgano, tayiko u otras variantes no esta documentado.
- Riesgo de alucinacion inherente a modelos de 9B; el ajuste de abstención reduce pero no elimina este riesgo.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3.5, cuyos terminos deben verificarse antes de uso comercial.
- El recuento de parametros de 9B no esta verificado por la plataforma y no debe usarse para inferir el tamano exacto de pesos o VRAM.
- La compatibilidad se limita a Apple Silicon con MLX; para otros entornos hay que usar las variantes GGUF o BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Variante GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Pagina de la organizacion: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/

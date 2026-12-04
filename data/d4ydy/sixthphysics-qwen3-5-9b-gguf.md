# d4ydy/sixthphysics-qwen3.5-9b-GGUF

## Resumen

SixthPhysics-Qwen3.5-9B-GGUF es una familia de cuantizaciones GGUF del modelo SixthPhysics-Qwen3.5-9B, un ajuste fino de Qwen/Qwen3.5-9B (8.953.803.264 parametros) desarrollado por el usuario d4ydy. El modelo esta especializado en la generacion de preguntas de fisica preuniversitaria mediante un arnes neuro-simbolico de dos turnos, cubriendo simultaneamente tres especificaciones: IB Physics (primera evaluacion 2025, SL y HL), UK A-Level Physics (nucleo DfE/AQA 7408, Year 12 y Year 13) y NCUK International Foundation Year Physics (IFYPH005, semestres 1 y 2).

El modelo parte de la arquitectura Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros con torre de vision congelada durante el ajuste; el export GGUF corresponde unicamente al backbone de texto para inferencia local en CPU y GPU de consumo. El ajuste se realizo mediante un LoRA en bf16 (`round1_sft_core`) fusionado limpiamente en los pesos base, y se entreno con el prefijo vacio de etiquetas think de Qwen3.5 para que ambos turnos del arnes emitan JSON crudo de forma inmediata con el razonamiento desactivado.

Su relevancia practica radica en el formato de despliegue: tres cuantizaciones verificadas (Q4_K_M, Q6_K y Q8_0) que caben en GPUs de 8 GB, 10-12 GB y 12-16 GB respectivamente, con integracion directa en Ollama, llama.cpp y LM Studio. El modelo esta publicado bajo licencia Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B) con torre de vision congelada; export GGUF del backbone de texto |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en el Modelfile y en los ejemplos de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (5,68 GB), Q6_K (7,36 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA bf16 y pesos base en safetensors en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer denso de unos 8.950 millones de parametros con capacidad multimodal (torre de vision). El proceso de ajuste consistio en un LoRA en bf16 denominado `round1_sft_core` entrenado sobre el dataset `d4ydy/sixthphysics-bench-and-bank`, fusionado posteriormente en los pesos base y exportado a GGUF solo para el backbone de texto, dejando la torre de vision congelada y fuera del artefacto de inferencia.

El entrenamiento esta orientado a un arnes neuro-simbolico de dos turnos: el turno 1 (`propose_scenario`) propone un escenario fisico y el turno 2 (`author_package`) genera el paquete de pregunta completo, con verificacion por solver en el bucle cerrado del proyecto. Una decision tecnica destacable es que el adaptador se entreno con el prefijo vacio de etiquetas think de Qwen3.5, de modo que con el razonamiento desactivado (`enable_thinking=False`) el modelo emite JSON crudo sin preambulos. El autor recomienda temperatura 0.0 y contexto de 8192 tokens. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de preguntas de fisica preuniversitaria en formato MCQ y estructurado, alineadas con los temarios de IB Physics 2025 (SL/HL), A-Level AQA 7408 (Year 12/13) y NCUK IFY Physics (IFYPH005).
- Generacion de JSON estructurado en dos turnos (`propose_scenario` y `author_package`) para el arnes neuro-simbolico del proyecto.
- Razonamiento fisico con convenciones explicitas por especificacion (g = 9.8 m s^-2 en IB, g = 9.81 m s^-2 en A-Level y NCUK).
- Soporte de tool use y function calling, segun los tags del repositorio y la integracion con el arnes de verificacion por solver.
- Integracion con backends compatibles con la API de OpenAI (llama-server, LM Studio) y con Ollama.
- Capacidad multimodal heredada del modelo base Qwen3.5-9B, aunque la torre de vision no se incluye en el export GGUF.
- Modo de razonamiento desactivable; el autor recomienda desactivarlo para obtener JSON limpio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Generacion automatizada de bancos de preguntas de fisica: el modelo produce items MCQ y estructurados por temario, nivel y dominio (mecanica, circuitos, tema C de IB), lo que permite poblar plataformas de practica como sixthphysics.co.uk sin redaccion manual.
- Verificacion en bucle cerrado con solver: cada paquete generado en el turno 2 se valida numericamente contra un solver simbolico, de modo que solo se publican preguntas con solucion consistente; el formato JSON estricto facilita el parseo automatico.
- Tutoria y practica para estudiantes de IB, A-Level y NCUK: el modelo puede generar variantes de un mismo concepto con la convencion de g correcta para cada especificacion, util para plataformas de repaso adaptativo.
- Despliegue local en aulas o portatiles: la cuantizacion Q4_K_M (5,68 GB) cabe en GPUs de 8 GB y en MacBooks con 16 GB de memoria unificada, lo que permite ejecutar el arnes sin conexion ni costes de API.
- Integracion en pipelines educativos con Ollama o llama.cpp: el Modelfile incluido fija `num_ctx=8192`, temperatura 0.0 y razonamiento desactivado, lo que simplifica el despliegue reproducible en entornos docentes.
- Prototipado de arneses neuro-simbolicos: el par de turnos y el esquema JSON sirven como plantilla para otros dominios cientificos donde se requiera generacion verificable de problemas.
- Evaluacion comparativa de modelos especializados: el dataset y benchmark publicados permiten medir la calidad de la generacion de preguntas por especificacion con intervalos de confianza Wilson al 95%.

## Benchmarks y rendimiento

El autor publica un benchmark propio en `d4ydy/sixthphysics-bench-and-bank` con metodologia, intervalos de confianza Wilson al 95% y desglose por especificacion, pero los resultados numericos concretos no estan incluidos en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q4_K_M: 5,68 GB en disco, aproximadamente 7,5 GB de VRAM o RAM con contexto de 8192; recomendado para GPUs de 8 GB y MacBooks de 16 GB.
- Q6_K: 7,36 GB en disco, aproximadamente 9,5 GB de VRAM o RAM; recomendado para GPUs de 10-12 GB o 16 GB de memoria unificada.
- Q8_0: 9,53 GB en disco, aproximadamente 11,5 GB de VRAM o RAM; recomendado para GPUs de 12-16 GB o 16+ GB de RAM.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con Q4_K_M o Q6_K; en Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF:Q4_K_M`), llama.cpp (`llama-server` con `--jinja --reasoning off`), LM Studio con servidor local en `http://127.0.0.1:1234/v1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| SixthPhysics-Qwen3.5-9B-GGUF | 8,95 B | 8192 | Fisica preuniversitaria (IB, A-Level, NCUK), arnes neuro-simbolico | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | Proposito general, multimodal | no disponible | safetensors |
| d4ydy/sixthphysics-qwen3.5-9b-lora | 8,95 B (adaptador) | no disponible | Mismo dominio, adaptador bf16 | Apache 2.0 | safetensors (LoRA) |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado y probablemente degrade la calidad del JSON y de las convenciones por especificacion.
- Contexto limitado a 8192 tokens en la configuracion recomendada; no es adecuado para documentos largos o conversaciones multi-turno extensas.
- Entrenado para un arnes de dos turnos concreto; fuera de ese esquema (prompting libre, chat general) el rendimiento puede ser inferior al del modelo base.
- Requiere desactivar el razonamiento (`enable_thinking=False`) para obtener JSON limpio; con thinking activado el modelo puede emitir preambulos que rompan el parseo.
- Riesgo de alucinacion en la generacion de escenarios fisicos y valores numericos; el diseno del proyecto mitiga esto con verificacion por solver, que deberia mantenerse en produccion.
- La torre de vision no se incluye en el export GGUF, por lo que las capacidades multimodales del modelo base no estan disponibles en estas cuantizaciones.
- Aviso legal del autor: proyecto sintetico independiente y no afiliado a IBO, AQA, Pearson Edexcel, Cambridge OCR, Cambridge International, WJEC/Eduqas ni NCUK; no se usaron materiales con copyright de estos organismos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud del contenido educativo recae en el desplegador.
- Repositorio con 0 likes y 1173 descargas en el momento de la consulta; ecosistema de validacion externa reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF
- Adaptador LoRA bf16: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-lora
- Dataset y benchmark: https://huggingface.co/datasets/d4ydy/sixthphysics-bench-and-bank
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicacion de practica: https://sixthphysics.co.uk
- Codigo fuente: https://github.com/sixthphysics/sixthphysics

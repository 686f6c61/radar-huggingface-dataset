# Eyesix/gemma-4-12B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-12B-it-eoc-GGUF` es una cuantizacion GGUF de tercera generacion del modelo instructivo `google/gemma-4-12b-it`, publicada por el usuario Eyesix el 28 de diciembre de 2026 dentro de la serie EoC (Effective on Consumer). El objetivo declarado es reducir huella de memoria hasta un 79,5 % respecto a BF16 (3,277 bits por peso efectivos) para que un modelo de 11.907 millones de parametros quepa comodamente en equipos de consumo con 16 GB de memoria unificada, manteniendo capacidad funcional para tareas cotidianas.

El modelo base es un transformer autoregresivo denso de Google con 11.907.350.576 parametros y pipeline de generacion de texto conversacional. La cuantizacion se ha construido a partir de la conversion BF16 de Unsloth, con calibracion mediante matriz de importancia (imatrix) ampliada con pesos de importancia personalizados para la capa de embeddings y asignacion mixta de precision por capa.

Su relevancia practica radica en que empaqueta un 12B instructivo en un unico fichero de 4,88 GB ejecutable con llama.cpp u Ollama, con throughput medido de 15,65 tok/s en decodificacion monostream y 72,21 tok/s en prefill sobre un Apple M4 de 16 GiB, y con 100 % de acierto en la prueba de aguja en pajar entre 4K y 32K de contexto. La ficha se publica con licencia Apache-2.0 en metadatos del Hub, aunque la model card remite a la licencia de Gemma 4 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (familia Gemma 4, modelo base `google/gemma-4-12b-it`) |
| Parametros totales | 11.907.350.576 (11,91 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K verificados en Needle-in-a-Haystack (4K–32K); ventana maxima oficial del modelo base: no disponible |
| Tipos de cuantizacion | GGUF con asignacion mixta por capa, 3,277 bits por peso efectivos; KV cache `q8_0` en las evaluaciones |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 en metadatos del Hub; la model card indica redistribucion bajo Gemma 4 License |
| Formato de pesos | GGUF (fichero unico `gemma-4-12B-it-eoc.gguf`, 4,88 GB) |

## Arquitectura y entrenamiento

El artefacto redistribuye los pesos del modelo base `google/gemma-4-12b-it`, un transformer denso de 11,9 B de parametros con variante instructiva del pipeline de texto. La model card no detalla la arquitectura interna del modelo original (atencion, capas, dimensiones, funciones de activacion ni datos de preentrenamiento), por lo que esos extremos quedan como no disponibles en la informacion proporcionada.

El proceso de cuantizacion parte de la conversion BF16 en GGUF con licencia Apache-2.0 publicada por Unsloth (`unsloth/gemma-4-12b-it-GGUF`), utiliza su conjunto de calibracion de matriz de importancia (imatrix) ampliado con pesos de importancia propios para la capa de embeddings y aplica una asignacion de precision mixta por capa, cuantizando con mayor agresividad las capas menos sensibles y preservando en mayor precision las criticas. El resultado son 3,277 bits por peso efectivos (un 79,5 % de reduccion frente a BF16), con una carga en memoria de 1,24 s y un pico de RSS de 6,09 GB con contexto de 4K y KV cache `q8_0`.

No consta informacion sobre el postentrenamiento del modelo base (RLHF, DPO, SFT), composicion del dataset, numero de tokens de entrenamiento ni tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles y en otros idiomas que soporte el modelo base (lista de idiomas no disponible).
- Razonamiento de sentido comun y conocimiento general: 92,32 % en ARC-Challenge y 71,58 % en MMLU (570 items estratificados).
- Razonamiento matematico: 94,67 % en GSM8K (150 items).
- Generacion de codigo: 84,15 % pass@1 en HumanEval sobre el conjunto de test completo (164 items).
- Seguimiento de instrucciones: 89,27 % strict y 90,96 % loose sobre 177 restricciones IFEval.
- Contexto largo funcional: 100 % (9/9) en Needle-in-a-Haystack con un needle unico entre 4K y 32K.
- Formato compartible con llama.cpp y Ollama, y tag `endpoints_compatible` en el Hub, lo que permite servirlo a traves de la API de inferencia de Hugging Face.
- Soporte de tool calling / function calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision o audio): no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en equipos de 16 GB de memoria unificada: el modelo ocupa 4,88 GB en disco y 6,09 GB de RSS en inferencia con contexto de 4K, por lo que puede convivir con un IDE o un navegador en un Mac mini M4 o en un portatil con GPU consumer de 8 GB o mas.
- Resumen y analisis de documentos largos de hasta 32K tokens: el 100 % en Needle-in-a-Haystack a 32K con KV cache `q8_0` lo hace apto para pipelines de extraccion de informacion sobre contratos, informes o actas dentro de esa ventana.
- Generacion de codigo asistida en local: con 84,15 % pass@1 en HumanEval puede integrarse en plugins de editor que corren enteramente en la maquina del desarrollador, sin enviar codigo propietario a servicios externos.
- Tutoria matematica y resolucion de problemas de primaria y secundaria: 94,67 % en GSM8K lo respalda para asistentes educativos con ejercicios de aritmetica y algebra basica.
- Clasificacion y respuesta a preguntas sobre dominios generales: los 71,58 % de MMLU y los 92,32 % de ARC-Challenge permiten construir bots de soporte interno que responden sobre documentacion de producto, con la ventaja de ejecutarse sin coste por token.
- Prototipado rapido de aplicaciones de IA sin GPU: mediante `llama-server` o `ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-GGUF`, un desarrollador puede levantar un endpoint HTTP con prefill de 72,21 tok/s y decodificacion de 15,65 tok/s para iterar sobre prompts y evaluaciones.
- Atencion multi-stream en servidor de baja concurrencia: con 19,64 tok/s agregados en 4 streams simultaneos en un M4, es viable un small office con varias consultas concurrentes modestas.

## Benchmarks y rendimiento

Evaluaciones deterministas (`temperature = 0`, `llama-server`, `-fa on`, KV cache `q8_0`) en un Apple M4 Mac mini con 16 GiB de memoria unificada:

| Benchmark | Conjunto / protocolo | Resultado | IC 95 % (Wilson) |
|---|---|---|---|
| MMLU | 570 items estratificados (10 por asignatura) | 71,58 % (408/570) | 67,7 % – 75,1 % |
| ARC-Challenge | Test completo (1.172 items) | 92,32 % (1.082/1.172) | 90,7 % – 93,7 % |
| TruthfulQA MC1 | Test completo (817 items) | 78,58 % (642/817) | 75,6 % – 81,3 % |
| MMLU-Pro (Direct) | 280 items estratificados (20 por categoria) | 48,57 % (136/280) | 42,8 % – 54,4 % |
| MMLU-Pro (CoT) | 84 items estratificados (6 por categoria) | 46,43 % (39/84) | 36,1 % – 57,0 % |
| GSM8K | 150 items | 94,67 % (142/150) | 89,8 % – 97,3 % |
| HumanEval | Test completo (164 items, pass@1) | 84,15 % (138/164) | 77,8 % – 89,0 % |
| IFEval (prompt) | 120 items, strict / loose | 85,00 % / 87,50 % | 77,5 % – 90,3 % (strict) |
| IFEval (instruction) | 177 restricciones, strict / loose | 89,27 % / 90,96 % | no disponible |
| Needle-in-a-Haystack | Needle unico, 4K–32K, KV `q8_0` | 100,0 % (9/9) | no disponible |

Metricas de eficiencia en el mismo equipo:

| Metrica | Medicion |
|---|---|
| Bits por peso efectivos | 3,277 bpw (79,5 % menor que BF16) |
| Decodificacion monostream (contexto 4K) | 15,65 tok/s |
| Prefill de prompt (contexto 4K) | 72,21 tok/s |
| Decodificacion agregada en 4 streams (contexto 4K) | 19,64 tok/s |
| Pico de RSS (4K / NIAH 32K con KV `q8_0`) | 6,09 GB / 5,85 GB |
| Tiempo de carga del modelo | 1,24 s |

No se han publicado comparativas contra modelos similares en la informacion disponible.

## Requisitos de hardware

- Disco: 4,88 GB para el fichero GGUF unico.
- Memoria en inferencia: 6,09 GB de pico de RSS con contexto de 4K y KV cache `q8_0`; 5,85 GB en la prueba NIAH de 32K. Con cuantizacion de KV mayor (`f16`) o contextos mas largos, la huella crecera proporcionalmente a la cache.
- Equipos validados: Apple M4 Mac mini con 16 GiB de memoria unificada, donde se obtienen 15,65 tok/s en decodificacion y 72,21 tok/s en prefill. No hay mediciones publicadas para GPU dedicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por huella de 6 GB, deberia caber en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante, RTX 4090, A100 o H100, aunque no hay datos de rendimiento verificados en esas plataformas.
- Cabe en GPU consumer: si, segun la huella medida de 6 GB; encaja en tarjetas de 8 GB o mas con margen ajustado, y con holgura en 12 GB o 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-GGUF`); el tag `endpoints_compatible` sugiere compatibilidad con la API de inferencia de Hugging Face. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 15,65 tok/s por stream, 19,64 tok/s agregados con cuatro streams concurrentes, prefill de 72,21 tok/s y carga de 1,24 s en un Apple M4 de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-12B-it-eoc-GGUF` | 11,91 B denso | 32K verificados (NIAH) | MMLU 71,58 %, GSM8K 94,67 %, HumanEval 84,15 % | Apache-2.0 en Hub / Gemma 4 License segun model card | GGUF, llama.cpp y Ollama; 2.103 descargas |
| `google/gemma-4-12b-it` (modelo base) | 11,91 B denso | no disponible | no disponible | Gemma 4 License | Pesos originales en BF16 |
| `unsloth/gemma-4-12b-it-GGUF` | 11,91 B denso | no disponible | no disponible | Apache-2.0 segun la model card | GGUF de referencia empleado como base de la cuantizacion |
| `Eyesix/gemma-4-12B-it-eoc-min-GGUF` | 11,91 B denso | no disponible | no disponible | Apache-2.0 | GGUF de huella minima de la misma serie |

Las entradas del modelo base y de las otras cuantizaciones se incluyen por relacion directa de derivacion; no hay benchmarks ni especificaciones de contexto publicados en la informacion disponible para comparar con justicia.

## Limitaciones y advertencias

- La cuantizacion a 3,277 bpw introduce perdida de precision frente a BF16; los benchmarks publicados proceden de la cuantizacion, pero no se ofrece la comparativa frente al modelo base sin cuantizar para medir la degradacion.
- Los resultados de MMLU (570 items), MMLU-Pro (280 directos, 84 con CoT) y GSM8K (150 items) se han medido sobre subconjuntos estratificados, no sobre conjuntos completos, con intervalos de confianza amplios (por ejemplo 67,7 %–75,1 % en MMLU).
- Riesgo de alucinacion: TruthfulQA MC1 se queda en 78,58 %, coherente con un modelo de este tamano; en dominios especializados o actualidad conviene validar las respuestas.
- Idiomas soportados no documentados en la informacion disponible; no hay garantias publicadas de calidad fuera del ingles.
- Ventana maxima oficial del modelo base no disponible; los 32K verificados con un needle unico no garantizan rendimiento equivalente en tareas de razonamiento sobre contexto largo con multiples needles.
- Ambiguedad de licencia: los metadatos del Hub declaran Apache-2.0, pero la model card remite a la Gemma 4 License; antes de uso comercial conviene confirmar que la redistribucion cumple los terminos de Google.
- No hay soporte documentado de tool calling, agentes, vision ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- El unico entorno de inferencia medido es Apple M4 de 16 GiB; el rendimiento en GPU NVIDIA o AMD es desconocido.
- La paridad de prompt secundario (prefill) es baja, 72,21 tok/s, lo que penaliza aplicaciones con prompts muy largos y multiples turnos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Cuantizacion GGUF de Unsloth empleada como base: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Variante de huella minima de la serie EoC: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

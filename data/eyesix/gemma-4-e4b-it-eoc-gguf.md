# Eyesix/gemma-4-E4B-it-eoc-GGUF

## Resumen

Eyesix/gemma-4-E4B-it-eoc-GGUF es una cuantizacion GGUF de `google/gemma-4-E4B-it`, el modelo instructivo de la serie E4B de Gemma 4 desarrollado por Google. La publica el usuario Eyesix bajo la serie EoC ("Economy of Compute"), cuyo objetivo declarado es reducir de forma sustancial la huella de memoria de modelos abiertos competentes para que funcionen en hardware de consumo cotidiano, como un sistema con 16 GB de memoria unificada.

El artefacto principal es un unico fichero de 3,40 GB (3.401,5 MB) con una precision efectiva de 3,646 bits por peso, un 77,2 % mas pequeno que el equivalente en BF16. Los pesos completos declarados en los metadatos del Hub son 7.463.013.674 parametros, y el repositorio ocupa 3,4 GB en total.

Es relevante ahora porque combina un modelo de la familia Gemma 4 con una cuantizacion de calibracion cuidada (matriz de importancia de Unsloth mas pesos de importancia de embeddings propios) y con metricas de rendimiento y memoria medidas de forma determinista en un Apple M4 de 16 GiB. El autor publica tambien una variante complementaria de huella minima (`gemma-4-E4B-it-eoc-min-GGUF`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; el repo solo declara el formato GGUF) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K verificado en la prueba de Needle-in-a-Haystack (rango evaluado 4K-32K) |
| Tipos de cuantizacion | GGUF con asignacion mixta por capa; precision efectiva 3,646 bpw; cache KV `q8_0` en las evaluaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 en metadatos; el autor indica redistribucion bajo la Gemma 4 License original |
| Formato de pesos | GGUF (fichero unico `gemma-4-E4B-it-eoc.gguf`, 3,40 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos propios en la informacion proporcionada: el repositorio es una conversion a GGUF del modelo base `google/gemma-4-E4B-it`, por lo que la arquitectura subyacente corresponde a ese modelo de Google, del que no se aportan especificaciones en la model card. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable esta en el proceso de cuantizacion. El autor parte de los pesos base y QAT de Google y de los datos de calibracion con matriz de importancia de `unsloth/gemma-4-E4B-it-GGUF` (licencia Apache-2.0), a los que anade pesos de importancia de embeddings propios, y aplica una asignacion de precision mixta por capa personalizada. El resultado es un modelo de 3,646 bits por peso efectivos que, segun el autor, conserva la capacidad funcional diaria con un pico de RSS de 3,72 GB a 4K de contexto y 3,92 GB en la prueba NIAH a 32K con cache KV `q8_0`.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general: evaluado con MMLU (67,02 %) y MMLU-Pro (37,86 % en modo directo, 45,24 % con cadena de pensamiento).
- Razonamiento cientifico y de sentido comun: ARC-Challenge 87,63 %, TruthfulQA MC1 67,69 %.
- Matematicas de nivel escolar: GSM8K 86,67 %.
- Generacion de codigo: HumanEval 79,27 % pass@1.
- Seguimiento de instrucciones: IFEval 82,50 % estricto / 84,17 % laxo; 87,57 % / 88,70 % en restricciones de instruccion.
- Recuperacion de informacion en contexto largo: 100 % en Needle-in-a-Haystack con aguja unica entre 4K y 32K con cache KV `q8_0`.
- Compatibilidad con endpoints (`endpoints_compatible`) y con `llama.cpp` y Ollama.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistente local en portatil o mini-PC de 16 GB: con 3,72 GB de RSS pico a 4K de contexto, el modelo cabe holgadamente en un Apple M4 de 16 GiB junto al sistema operativo y el resto de aplicaciones, lo que permite un asistente conversacional siempre disponible sin GPU dedicada.
- Resumen y analisis de documentos extensos: la ventana verificada hasta 32K con 100 % en NIAH permite procesar contratos, informes o transcripciones largas con pico de 3,92 GB usando cache KV `q8_0`.
- Soporte a desarrolladores con generacion de codigo: el 79,27 % en HumanEval pass@1 lo hace util para autocompletado, generacion de tests y explicacion de fragmentos en un editor local, sin enviar codigo propietario a la nube.
- Automatizacion de tareas de oficina: el seguimiento de instrucciones de IFEval (82,5 % estricto) y la resolucion de problemas aritmeticos de GSM8K (86,67 %) lo habilitan para extraer datos estructurados de correos, generar resumenes de reuniones y validar hojas de calculo.
- Chatbot de atencion al cliente en entornos con soberania de datos: desplegable via Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-GGUF`) en infraestructura propia, con respuestas controladas y sin dependencia de APIs externas.
- Evaluacion y prototipado de agentes de bajo coste: el throughput agregado de 49,60 tok/s en 4 flujos concurrentes sobre un M4 permite servir peticiones simultaneas de bajo volumen en pruebas de concepto antes de escalar a modelos mayores.
- Educacion y tutoria offline: el equilibrio entre MMLU (67,02 %), GSM8K (86,67 %) y latencia (28,09 tok/s en decodificacion de una sola secuencia) lo hace adecuado para herramientas de estudio instaladas en equipos escolares sin conexion.

## Benchmarks y rendimiento

Evaluados de forma determinista (`temperature = 0`, `llama-server`, `-fa on`, cache KV `q8_0`) en un Apple M4 Mac mini con 16 GiB de memoria unificada:

| Benchmark | Split / protocolo | Score | IC 95 % (Wilson) |
|---|---|---:|---:|
| MMLU | 570 estratificados (10 por asignatura) | 67,02 % (382/570) | 63,1 % - 70,8 % |
| ARC-Challenge | test completo (1.172 items) | 87,63 % (1.027/1.172) | 85,6 % - 89,4 % |
| TruthfulQA MC1 | test completo (817 items) | 67,69 % (553/817) | 64,4 % - 70,8 % |
| MMLU-Pro (directo) | 280 estratificados (20 por categoria) | 37,86 % (106/280) | 32,4 % - 43,7 % |
| MMLU-Pro (CoT) | 84 estratificados (6 por categoria) | 45,24 % (38/84) | 35,0 % - 55,9 % |
| GSM8K | 150 items | 86,67 % (130/150) | 80,3 % - 91,2 % |
| HumanEval | test completo (164 items, pass@1) | 79,27 % (130/164) | 72,4 % - 84,8 % |
| IFEval | 120 items (prompt estricto / laxo) | 82,50 % / 84,17 % | 74,7 % - 88,3 % (estricto) |
| IFEval (instruccion) | 177 restricciones (estricto / laxo) | 87,57 % / 88,70 % | no disponible |
| Needle-in-a-Haystack | aguja unica, 4K-32K, KV `q8_0` | 100,0 % (9/9) | no disponible |

Metricas de rendimiento y memoria en Apple M4 con 16 GiB:

| Metrica | Valor |
|---|---:|
| Bits por peso efectivos | 3,646 bpw (77,2 % menor que BF16 a 16 bits) |
| Decodificacion en un flujo (4K de contexto) | 28,09 tok/s |
| Prefill de prompt (4K de contexto) | 200,54 tok/s |
| Decodificacion agregada en 4 flujos (4K) | 49,60 tok/s |
| RSS pico (throughput 4K / NIAH 32K con KV `q8_0`) | 3,72 GB / 3,92 GB |
| Tiempo de carga del modelo | 0,83 s |

No hay comparacion directa con el modelo base ni con otras cuantizaciones en la informacion disponible.

## Requisitos de hardware

- Memoria: alrededor de 3,7-3,9 GB de RSS pico segun contexto (4K frente a 32K), lo que deja margen en sistemas de 8 GB y holgura completa en 16 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM efectiva (por ejemplo RTX 3050 8 GB, RTX 4060, RTX 4090) y en Apple Silicon desde 8-16 GB de memoria unificada. El autor lo valida en un M4 de 16 GiB.
- GPU de datacenter: no aplica por tamano; A100, H100 o similares son innecesarias salvo para servir muchos flujos concurrentes.
- Despliegue: `llama.cpp` (`llama-cli -m gemma-4-E4B-it-eoc.gguf -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-GGUF`). No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput medidos: 28,09 tok/s en un flujo y 49,60 tok/s agregados en 4 flujos a 4K de contexto en un Apple M4; 200,54 tok/s de prefill; carga de 0,83 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/gemma-4-E4B-it-eoc-GGUF | 7.463.013.674 (3,646 bpw) | 32K verificado | MMLU 67,02 %, HumanEval 79,27 %, GSM8K 86,67 % | Apache-2.0 / Gemma 4 License | Hugging Face, GGUF para llama.cpp y Ollama |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible | no disponible en la informacion | Gemma 4 License | Hugging Face (pesos base) |
| Eyesix/gemma-4-E4B-it-eoc-min-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face; variante de huella minima del mismo autor |
| unsloth/gemma-4-E4B-it-GGUF | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face; fuente de los datos de calibracion |

Los datos de los tres modelos alternativos no aparecen en la informacion proporcionada; solo se conocen sus identificadores y, en el caso de Unsloth, la licencia Apache-2.0 y su papel como origen de la matriz de importancia usada en la cuantizacion.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al tratarse de un derivado de un modelo de Google, hereda los sesgos del modelo base.
- Alucinacion: TruthfulQA MC1 en 67,69 % y MMLU-Pro directo en 37,86 % indican que el modelo puede producir respuestas plausibles pero incorrectas en conocimiento especializado y preguntas de varios pasos; conviene validar salidas en dominios tecnicos o legales.
- Contexto e idioma: no se declaran los idiomas soportados; la evaluacion NIAH a 32K es de aguja unica, un escenario mas sencillo que la recuperacion de multiples hechos o el razonamiento sobre documentos completos.
- Licencia: los metadatos del Hub declaran Apache-2.0, pero el propio autor indica que el modelo se redistribuye bajo la Gemma 4 License original. Para uso comercial conviene verificar cual de las dos condiciones prevalece y revisar las clausulas de la licencia de Gemma 4 antes de desplegar.
- Calibracion de terceros: la cuantizacion depende de datos de calibracion de Unsloth y de pesos de importancia propios del autor, sin evaluacion independiente publicada; los resultados de benchmarks proceden del autor y usan subconjuntos reducidos en MMLU (570 items), MMLU-Pro (280 y 84), GSM8K (150) e IFEval (120), con intervalos de confianza amplios en varios casos.
- Produccion: el artefacto es un unico fichero GGUF sin versionado de variantes de cuantizacion (solo una precision de 3,646 bpw); no se documenta tool calling, agentes ni modo de razonamiento, lo que limita automatizaciones complejas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante de huella minima: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF
- Repositorio GGUF de Unsloth usado para la calibracion: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

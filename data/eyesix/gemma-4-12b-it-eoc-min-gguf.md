# Eyesix/gemma-4-12B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-12B-it-eoc-min-GGUF` es una cuantizacion GGUF de muy baja precision (2,886 bits por peso efectivos) del modelo instructivo `google/gemma-4-12b-it`, publicada por el usuario Eyesix dentro de la serie EoC-Min. Su objetivo es reducir el peso en disco y el consumo de memoria hasta unos 4,30 GB, manteniendo una generacion coherente en hardware local con recursos limitados.

El modelo cuenta con 11.907.350.576 parametros y se distribuye como un unico fichero `gemma-4-12B-it-eoc-min.gguf` de 4,30 GB, pensado para ejecutarse en `llama.cpp` y Ollama. La ficha del autor reporta evaluaciones deterministas en un Apple M4 Mac mini de 16 GiB de memoria unificada, con resultados como 65,96 % en MMLU, 87,03 % en ARC-Challenge, 86,00 % en GSM8K y 48,78 % en HumanEval.

Es relevante porque demuestra que un modelo de casi 12B parametros puede caber en equipos de consumo con menos de 6 GB de RSS en inferencia, a costa de una perdida apreciable de calidad frente al modelo base en tareas de razonamiento complejo y codigo. La licencia declarada en los metadatos del Hub es Apache-2.0, aunque la model card remite a la licencia original de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-12b-it`; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la model card; se evalua Needle-in-a-Haystack entre 4K y 32K tokens |
| Tipos de cuantizacion | GGUF con asignacion mixta por capa; 2,886 bits por peso efectivos (un unico fichero) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en metadatos del Hub; la model card indica Gemma 4 License |
| Formato de pesos | GGUF |
| Tamano del fichero | 4,30 GB (4.295,1 MB) |
| Modelo base | google/gemma-4-12b-it |
| Libreria | gguf / llama.cpp / Ollama |
| Repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del modelo instructivo `google/gemma-4-12b-it`. No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de MoE o mecanismos de atencion lineal) en la informacion proporcionada. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El proceso de cuantizacion parte de la conversion BF16 a GGUF realizada por Unsloth (licencia Apache-2.0) y de sus datos de calibracion de matriz de importancia, a los que el autor anade pesos de importancia personalizados para los embeddings. La cuantizacion emplea una asignacion de precision mixta por capa, lo que da lugar a una media de 2,886 bits por peso (una reduccion del 82,0 % respecto a BF16 de 16 bits). El autor mantiene una variante equilibrada en el repositorio `Eyesix/gemma-4-12B-it-eoc-GGUF`.

## Capacidades

- Generacion de texto conversacional en modo instructivo, segun la etiqueta `conversational` del Hub.
- Razonamiento de sentido comun y conocimiento general: 87,03 % en ARC-Challenge y 65,96 % en MMLU en la evaluacion del autor.
- Matematicas de nivel escolar: 86,00 % en GSM8K con 150 items.
- Generacion de codigo: 48,78 % pass@1 en HumanEval (164 items), un rendimiento moderado que refleja la perdida por la cuantizacion agresiva.
- Seguimiento de instrucciones: 78,33 % estricto y 80,83 % laxo en IFEval (120 items); 84,18 % / 86,44 % en el conjunto de 177 restricciones.
- Manejo de contexto largo: 100 % (9/9) en Needle-in-a-Haystack entre 4K y 32K tokens con cache KV en q8_0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos modestos: con 4,30 GB de fichero y un pico de RSS de 5,54 GB a 4K de contexto, el modelo cabe en un portatil con 8 GB de RAM o en un Mac mini de 16 GiB, gestionando conversaciones multi-turno sin GPU dedicada.
- Generacion de codigo en entornos sin conexion: el 48,78 % de pass@1 en HumanEval permite usarlo como autocompletado o generador de funciones auxiliares en IDE locales, aceptando que no sustituye a modelos de codigo especializados.
- Resolucion de problemas matematicos de nivel escolar: el 86 % en GSM8K lo hace adecuado para tutoria o generacion de ejercicios resueltos en aplicaciones educativas offline.
- Procesamiento de documentos largos con recuperacion de informacion: el 100 % en Needle-in-a-Haystack hasta 32K tokens permite extraer datos concretos de contratos, informes o transcripciones en pipelines de extraccion local.
- Clasificacion y etiquetado de texto por lotes: con 21,63 tok/s agregados en 4 streams sobre un M4, es viable procesar volumenes moderados de textos para categorizacion, moderacion o resumen en servidores sin GPU.
- Prototipado de aplicaciones de IA en desarrollo: al ejecutarse con `llama-cli`, `llama-server` o `ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF`, permite integrar un endpoint compatible con OpenAI en entornos de pruebas sin coste de API.
- Seguimiento de instrucciones en tareas de formato: el 84,18 % estricto en IFEval con 177 restricciones lo hace util para generar salidas JSON, plantillas o resumenes con formato controlado.

## Benchmarks y rendimiento

Evaluacion determinista del autor (`temperature = 0`, `llama-server`, `-fa on`, cache KV `q8_0`) en un Apple M4 Mac mini con 16 GiB de memoria unificada:

| Benchmark | Protocolo | Resultado | IC 95 % Wilson |
|---|---|---|---|
| MMLU | 570 items estratificados (10 por asignatura) | 65,96 % (376/570) | 62,0 % – 69,7 % |
| ARC-Challenge | Test completo (1.172 items) | 87,03 % (1.020/1.172) | 85,0 % – 88,8 % |
| TruthfulQA MC1 | Test completo (817 items) | 70,75 % (578/817) | 67,5 % – 73,8 % |
| MMLU-Pro (Direct) | 280 items estratificados (20 por categoria) | 38,21 % (107/280) | 32,7 % – 44,0 % |
| MMLU-Pro (CoT) | 84 items estratificados (6 por categoria) | 38,10 % (32/84) | 28,4 % – 48,8 % |
| GSM8K | 150 items | 86,00 % (129/150) | 79,5 % – 90,7 % |
| HumanEval | Test completo (164 items, pass@1) | 48,78 % (80/164) | 41,2 % – 56,4 % |
| IFEval (prompt) | 120 items, estricto / laxo | 78,33 % / 80,83 % | 70,2 % – 84,8 % (estricto) |
| IFEval (instruccion) | 177 restricciones, estricto / laxo | 84,18 % / 86,44 % | no disponible |
| Needle-in-a-Haystack | Aguja unica, 4K–32K, cache KV `q8_0` | 100,0 % (9/9) | no disponible |

Metricas de rendimiento en el mismo equipo:

| Metrica | Valor |
|---|---|
| Bits por peso efectivos | 2,886 bpw (82,0 % menor que BF16) |
| Decodificacion en un stream (4K ctx) | 15,60 tok/s |
| Prefill de prompt (4K ctx) | 71,27 tok/s |
| Decodificacion agregada en 4 streams (4K ctx) | 21,63 tok/s |
| Pico de RSS (throughput 4K / NIAH 32K con KV `q8_0`) | 5,54 GB / 5,29 GB |
| Tiempo de carga del modelo | 1,24 s |

No se han publicado resultados de benchmarks frente al modelo base sin cuantizar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,30 GB solo para los pesos; pico de RSS medido de 5,54 GB con 4K de contexto y 5,29 GB con 32K y cache KV en `q8_0`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) usando descarga completa de capas con `-ngl 99`; tambien en Apple Silicon con 8 GB o mas de memoria unificada.
- GPU de datacenter: compatible con A100, H100, L40S y similares, aunque el modelo esta optimizado para entornos con poca memoria y no aprovechara su ancho de banda completo.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF`). No se mencionan soportes para vLLM o TGI con este fichero GGUF.
- Latencia y throughput medidos: 15,60 tok/s en decodificacion de un stream y 71,27 tok/s de prefill en un Apple M4 con 4K de contexto; 21,63 tok/s agregados con 4 streams concurrentes.
- Tiempo de carga: 1,24 s en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-12B-it-eoc-min-GGUF` | 11,91 B | No especificado (evaluado hasta 32K) | MMLU 65,96 %; GSM8K 86,00 %; HumanEval 48,78 % | Apache-2.0 en Hub / Gemma 4 License | GGUF 2,886 bpw, 4,30 GB |
| `Eyesix/gemma-4-12B-it-eoc-GGUF` | Mismo modelo base | No disponible | No disponible | Apache-2.0 en Hub | GGUF (build equilibrado, tamano no disponible) |
| `google/gemma-4-12b-it` | 11,91 B | No disponible | No disponible en la informacion proporcionada | Gemma 4 License | BF16 / safetensors |
| `unsloth/gemma-4-12b-it-GGUF` | 11,91 B | No disponible | No disponible en la informacion proporcionada | Apache-2.0 segun la model card | GGUF (cuantizaciones estandar) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros autores. La diferencia clave entre las cuatro entradas es el nivel de cuantizacion: la variante EoC-Min comprime a 2,886 bpw, mientras que la EoC equilibrada y las cuantizaciones estandar de Unsloth emplean precisiones mayores, con mayor tamano y, presumiblemente, mayor calidad.

## Limitaciones y advertencias

- La cuantizacion a 2,886 bits por peso provoca una perdida notable de calidad: el 38,21 % en MMLU-Pro Direct y el 48,78 % en HumanEval indican un razonamiento complejo y una generacion de codigo claramente degradados frente a un modelo de 12B sin cuantizar.
- Los benchmarks publicados proceden del autor del repositorio, con muestras reducidas (150 items en GSM8K, 84 en MMLU-Pro CoT, 9 en Needle-in-a-Haystack) y sin comparacion directa contra el modelo base, por lo que deben interpretarse con cautela.
- Riesgo de alucinacion: TruthfulQA MC1 se situa en el 70,75 %, lo que implica que alrededor de tres de cada diez respuestas a preguntas de veracidad son incorrectas.
- Idiomas soportados no declarados en el Hub; no hay garantia de calidad multilingue mas alla del ingles, idioma en el que se evaluan los benchmarks.
- Ambiguedad de licencia: los metadatos del Hub declaran Apache-2.0, pero la model card remite a la Gemma 4 License. Antes de uso comercial conviene verificar que licencia prevalece sobre los pesos derivados.
- No hay informacion sobre soporte de tool calling, agentes, modo thinking ni capacidades multimodales; no deben asumirse en produccion.
- El contexto maximo real no esta documentado; la evaluacion solo cubre hasta 32K tokens con cache KV en `q8_0`, y el rendimiento con otras configuraciones de cache no se ha medido.
- El repositorio tiene un unico like y 2.257 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El autor no documenta sesgos conocidos ni auditorias de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Variante equilibrada de la serie: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-GGUF
- Conversion GGUF de referencia: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

# Eyesix/gemma-4-E2B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-E2B-it-eoc-GGUF` es una cuantizacion GGUF agresiva del modelo instructivo `google/gemma-4-E2B-it` de Google, publicada por el usuario Eyesix el 28 de diciembre de 2026. Forma parte de la serie "EoC" (economy of compute), cuyo objetivo declarado es reducir de forma sustancial la huella de memoria de modelos abiertos para que sean utilizables en hardware de consumo cotidiano, como un sistema con 16 GB de memoria unificada.

El artefacto principal es un unico fichero `gemma-4-E2B-it-eoc.gguf` de 1,88 GB, con un promedio efectivo de 3,256 bits por peso (un 79,6 % menos que BF16). Los metadatos del Hub registran 4.628.569.635 pesos totales, aunque la ejecucion cabe en unos 2,12 GB de RSS en pico. La cuantizacion se ha calibrado con datos de importancia de Unsloth y asignacion mixta de precision por capa.

Es relevante ahora porque demuestra que un modelo instructivo de la familia Gemma 4 puede ejecutarse con decodificacion de alrededor de 51 tokens por segundo en un Apple M4 de 16 GiB, manteniendo resultados razonables en ARC-Challenge (72,70 %), GSM8K (76 %) y HumanEval (70,73 %), y con recuperacion perfecta en Needle-in-a-Haystack hasta 32K de contexto. La licencia declarada en metadatos es Apache-2.0, aunque el autor remite a la licencia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; ficha del cuantizado sin detalle de arquitectura) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.000 tokens verificados en Needle-in-a-Haystack (4K-32K); maximo nativo no disponible |
| Tipos de cuantizacion | GGUF mixto por capa, 3,256 bits por peso efectivos (79,6 % menor que BF16); KV cache en `q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en metadatos; el autor remite a la licencia de Gemma 4 |
| Formato de pesos | GGUF (1 fichero, 1,88 GB / 1.883,9 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base `google/gemma-4-E2B-it` en la informacion proporcionada (tipo de transformer, atencion, datos de entrenamiento, numero de tokens o uso de RLHF/DPO). Lo unico documentado es que existe una variante instructiva (`-it`) y que se distribuyen pesos base y QAT (quantization-aware training) por parte de Google.

El proceso de cuantizacion si esta descrito: el autor parte de los pesos de Google y utiliza datos de calibracion de matriz de importancia en licencia Apache-2.0 de `unsloth/gemma-4-E2B-it-GGUF`, aumentados con pesos de importancia propios para los embeddings, y aplica una asignacion personalizada de precision mixta por capa. El resultado es un GGUF de 3,256 bpw efectivos que, segun el autor, preserva la capacidad cotidiana del modelo base. Las mediciones se realizaron con `temperature = 0`, `llama-server`, atencion flash activada (`-fa on`) y cache KV `q8_0`.

## Capacidades

- Generacion de texto conversacional en modo instructivo (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general: MMLU 56,67 % en muestra estratificada de 570 preguntas.
- Razonamiento cientifico: ARC-Challenge 72,70 % sobre el conjunto de test completo (1.172 items).
- Matematicas de nivel escolar: GSM8K 76,00 % (114/150).
- Generacion de codigo: HumanEval pass@1 de 70,73 % (116/164).
- Seguimiento de instrucciones: IFEval 75,83 % estricto / 78,33 % laxo; 81,92 % / 83,62 % en la metrica de restricciones de instruccion.
- Contexto largo: recuperacion de aguja en pajar al 100 % (9/9) entre 4K y 32K con cache KV `q8_0`.
- Veracidad: TruthfulQA MC1 52,14 % sobre el conjunto completo (817 items).
- Compatible con endpoints (tag `endpoints_compatible`), `llama.cpp` y Ollama.
- Tool calling, function calling, razonamiento agente multi-paso, vision, audio y modo de pensamiento: no documentados en la informacion disponible.

## Casos de uso

- Asistentes locales en portatiles y mini-PC con 16 GB de memoria unificada: el fichero de 1,88 GB y un pico de RSS de 2,12 GB permiten ejecutar un modelo instructivo completo sin GPU dedicada, con 51,43 tok/s en decodificacion mono-stream en un Apple M4.
- Procesamiento de documentos largos en local: los 32K de contexto verificados con NIAH al 100 % permiten resumir contratos, informes o transcripciones en una sola pasada sin servidor externo.
- Generacion de codigo en entornos con restricciones de red: con 70,73 % en HumanEval, sirve para autocompletado y refactorizacion asistida dentro de un IDE o en un pipeline de CI que no puede llamar a APIs en la nube.
- Automatizacion de tareas con formato estricto: IFEval de 81,92 % en restricciones indica que el modelo es adecuado para tareas de extraccion y generacion de JSON/plantillas donde el cumplimiento de formato es critico.
- Tutorizacion y resolucion de problemas de matematicas escolares: GSM8K del 76 % con un modelo de ~4,6 mil millones de parametros y menos de 2 GB en disco lo hace viable para aplicaciones educativas offline instaladas en el dispositivo del usuario.
- Despliegue en dispositivos de borde y contenedores ligeros: al ser un unico GGUF cargable en 0,82 s con Ollama o `llama.cpp`, resulta adecuado para entornos con arranque rapido y memoria limitada, como demos internas o herramientas de escritorio.
- Servicio multi-usuario de baja concurrencia: el agregado de 4 streams alcanza 98,75 tok/s en 4K de contexto, suficiente para un pequeno grupo de usuarios en un unico equipo.

## Benchmarks y rendimiento

Evaluacion determinista (`temperature = 0`, `llama-server`, `-fa on`, KV cache `q8_0`) en un Apple M4 Mac mini sin modificar, 16 GiB de memoria unificada:

| Benchmark | Particion / protocolo | Resultado | IC 95 % (Wilson) |
|---|---|---|---|
| MMLU | 570 estratificadas (10 por asignatura) | 56,67 % (323/570) | 52,6 % – 60,7 % |
| ARC-Challenge | Test completo (1.172 items) | 72,70 % (852/1.172) | 70,1 % – 75,2 % |
| TruthfulQA MC1 | Test completo (817 items) | 52,14 % (426/817) | 48,7 % – 55,5 % |
| MMLU-Pro (directo) | 280 estratificadas (20 por categoria) | 26,43 % (74/280) | 21,6 % – 31,9 % |
| MMLU-Pro (CoT) | 84 estratificadas (6 por categoria) | 27,38 % (23/84) | 19,0 % – 37,8 % |
| GSM8K | 150 items | 76,00 % (114/150) | 68,6 % – 82,1 % |
| HumanEval | Test completo (164 items, pass@1) | 70,73 % (116/164) | 63,4 % – 77,2 % |
| IFEval | 120 items (prompt estricto / laxo) | 75,83 % / 78,33 % | 67,5 % – 82,6 % (estricto) |
| IFEval (instruccion) | 177 restricciones (estricto / laxo) | 81,92 % / 83,62 % | no disponible |
| Needle-in-a-Haystack | Aguja unica, 4K-32K (KV `q8_0`) | 100,0 % (9/9) | no disponible |

Rendimiento y memoria en Apple M4 de 16 GiB:

| Metrica | Medida |
|---|---|
| Bits efectivos por peso | 3,256 bpw (79,6 % menor que BF16 a 16 bits) |
| Decodificacion mono-stream (4K ctx) | 51,43 tok/s |
| Prefill de prompt (4K ctx) | 318,50 tok/s |
| Decodificacion agregada con 4 streams (4K ctx) | 98,75 tok/s |
| RSS en pico (throughput 4K / NIAH 32K con KV `q8_0`) | 2,12 GB / 2,27 GB |
| Tiempo de carga del modelo | 0,82 s |

No se proporcionan comparaciones con el modelo base sin cuantizar ni con otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- El autor demuestra la ejecucion en un Apple M4 Mac mini con 16 GiB de memoria unificada; el pico de RSS es de 2,12 GB en throughput a 4K y 2,27 GB en NIAH a 32K, por lo que cabe tambien en equipos de 8 GB si el sistema operativo no consume en exceso.
- Al tratarse de una cuantizacion de ~3,256 bpw, no requiere GPU: la ejecucion es viable en CPU con `llama.cpp` y Ollama.
- En GPU dedicada, con 2 GB de pesos mas cache KV `q8_0` para 32K se puede ejecutar en cualquier tarjeta con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); el autor no publica mediciones especificas para GPU discretas ni recomienda modelos concretos como A100 o H100.
- Opciones de despliegue verificadas: `llama-cli` con `-ngl 99 -fa on` y Ollama mediante `ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-GGUF`. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput medidos: 51,43 tok/s en decodificacion de un solo stream, 318,50 tok/s en prefill y 98,75 tok/s agregados con 4 streams, todos con 4K de contexto en Apple M4 de 16 GiB. No hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/gemma-4-E2B-it-eoc-GGUF | 4.628.569.635 (3,256 bpw, 1,88 GB) | hasta 32K verificados | MMLU 56,67 %; GSM8K 76 %; HumanEval 70,73 %; ARC-Challenge 72,70 % | Apache-2.0 (metadata) / Gemma 4 | Hugging Face, GGUF |
| Eyesix/gemma-4-E2B-it-eoc-min-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face, GGUF (build de huella minima) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible en esta informacion | Gemma 4 | Hugging Face (modelo base) |
| unsloth/gemma-4-E2B-it-GGUF | pesos base | no disponible | no disponible en esta informacion | Apache-2.0 (calibracion de importancia) | Hugging Face, GGUF |

Las cifras del modelo base, de la variante `-min` y de la cuantizacion de Unsloth no se pueden comparar cuantitativamente porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni datos de composicion del dataset; no hay informacion sobre cobertura linguistica (idiomas no disponibles), por lo que el comportamiento fuera del ingles no esta verificado.
- Riesgo de alucinacion relevante en conocimiento factual: TruthfulQA MC1 de 52,14 % y MMLU-Pro de 26,43 % en directo indican un margen amplio de mejora en razonamiento complejo y veracidad.
- El contexto se ha validado hasta 32K en recuperacion simple (aguja unica); el rendimiento en tareas de razonamiento sobre contexto extenso o con multiples agujas no esta medido.
- La licencia tiene una ambiguedad importante: el campo `license` del Hub indica Apache-2.0, pero el README remite a la licencia de Gemma 4 de Google. Conviene revisar las condiciones de la licencia de Gemma 4 antes de un uso comercial, porque puede incluir restricciones adicionales a las de Apache-2.0.
- Al ser una cuantizacion mixta a 3,256 bpw, es esperable cierta perdida de calidad frente a los pesos BF16 originales; el autor no publica la diferencia exacta respecto al modelo base.
- Los benchmarks se han obtenido con decodificacion determinista (`temperature = 0`) y tamaños de muestra reducidos en MMLU (570), MMLU-Pro (280 y 84) y GSM8K (150), por lo que los intervalos de confianza son amplios (por ejemplo, 21,6 % – 31,9 % en MMLU-Pro directo).
- Las mediciones de velocidad y memoria corresponden a un Apple M4 con 16 GiB; no hay garantia de reproducibilidad en otras CPU, GPU o backend de inferencia.
- El cuantizado procede de un tercero (Eyesix) y no de Google; no hay auditoria publicada del proceso de calibracion ni de la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-GGUF
- Variante de huella minima: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizacion de referencia de Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

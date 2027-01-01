# Eyesix/Qwen4-35B-A3B-eoc-min-GGUF

## Resumen

Qwen4-35B-A3B-eoc-min-GGUF es una cuantizacion GGUF de muy baja precision (1,510 bits por peso) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Eyesix dentro de su serie EoC-Min. El objetivo de la serie es reducir el peso en memoria hasta el minimo viable que mantenga generacion coherente en hardware local restringido: el archivo unico pesa 10,48 GB, un 90,6 % menos que una representacion de 16 bits. El modelo esta pensado para ejecutarse con llama.cpp y Ollama en equipos con poca memoria unificada, como el Apple M4 de 16 GiB sobre el que se publicaron las mediciones.

El modelo base es un Qwen4 de 35B de parametros nominales con arquitectura de mezcla de expertos (la designacion A3B indica unos 3B de parametros activos), aunque la model card de esta cuantizacion no detalla la arquitectura ni la longitud de contexto nativa. Los metadatos del Hub registran 55.518.065.792 parametros de pesos completos, coherente con un modelo MoE de ese orden. La cuantizacion conserva el pipeline de generacion de texto conversacional y se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque demuestra que es posible comprimir un modelo de 35B a un archivo de ~10,5 GB ejecutable en un mini-PC con 16 GB de RAM unificada, a costa de una perdida notable de calidad: la media de 8 benchmarks publicada es del 44,00 %, con MMLU en 48,60 % y HumanEval en 34,15 %. Sirve como referencia practica de los limites de la cuantizacion extrema en pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card de la cuantizacion (el nombre A3B indica mixture of experts; el detalle del base no se especifica) |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; 35B en la denominacion del modelo |
| Parametros activos | no disponible (la designacion A3B sugiere ~3B activos, sin cifra confirmada en la informacion) |
| Longitud de contexto | no disponible de forma nativa; evaluado con ventanas de 4K a 32K en Needle-in-a-Haystack |
| Tipos de cuantizacion | GGUF mixta calibrada con 1,510 bits por peso efectivos (q4_0 para KV cache en las pruebas; q8_0 para KV en NIAH) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-eoc-min.gguf`, 10,48 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B: no se detallan capas, atencion, diseño de expertos, datos de entrenamiento, numero de tokens, ni si hubo RLHF o DPO. Lo unico confirmado es que se trata de un modelo de generacion de texto conversacional etiquetado como qwen4 y con denominacion A3B, lo que en la nomenclatura de Qwen corresponde a un modelo de mezcla de expertos con pocos parametros activos.

Sobre la cuantizacion si hay detalle tecnico: el autor parte de los pesos oficiales Q8_0 del repositorio ggml-org/Qwen4-35B-A3B-GGUF y aplica llama.cpp con una asignacion personalizada de precision mixta y cuantizacion calibrada, reduciendo a 1,510 bpw. La model card menciona un tier hermano mayor de la misma serie, Qwen4-35B-A3B-eoc-GGUF. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline text-generation.
- Razonamiento y conocimiento general, degradados por la cuantizacion extrema: MMLU 48,60 %, ARC-Challenge 61,60 %, MMLU-Pro 33,21 % en modo directo y 40,48 % con cadena de pensamiento.
- Matematicas basicas: GSM8K 48,00 % con CoT conciso y razonamiento desactivado.
- Generacion de codigo: HumanEval pass@1 de 34,15 %, suficiente para plantillas y autocompletado simple, no para codigo complejo sin supervision.
- Seguimiento de instrucciones limitado: IFEval 30,00 % estricto y 32,50 % laxo sobre 120 items; 43,50 % y 45,76 % sobre 177 restricciones de instruccion.
- Recuperacion en contexto largo irregular: Needle-in-a-Haystack de 4K a 32K con un solo needle al 100 % (9/9), pero con multiples needles solo al 33,3 % (1/3).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma documentada.
- Capacidades multilingues, vision o audio: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints y ejecucion local via llama.cpp y Ollama (`-fa on`, `-ngl 99`).

## Casos de uso

- Asistentes conversacionales locales en equipos de 16 GB: el archivo de 10,48 GB cabe en un Apple M4 con memoria unificada y ofrece 36,18 tok/s en decodificacion a 4K de contexto, suficiente para chat interactivo sin conexion.
- Prototipado y pruebas de pipeline en portatiles: permite validar integraciones con llama.cpp u Ollama antes de migrar a un tier mayor (EoC) o al modelo base completo, con tiempos de carga de 10,59 s.
- Servidores privados sin GPU dedicada: al usar solo 10,04 GB de RSS en inferencia, puede desplegarse en mini-PC o CPU con memoria suficiente para escenarios de baja concurrencia (62,45 tok/s agregados en 4 hilos a 4K).
- Resumen y extraccion sobre documentos moderados: con 4K de contexto fiable y 32K operativo en recuperacion simple, es util para resumir articulos o fichas, aunque falla al recuperar multiples datos dispersos en el contexto.
- Generacion asistida de codigo y plantillas: el 34,15 % en HumanEval permite autocompletar boilerplate, scripts sencillos y pruebas unitarias basicas con revision humana; no es apto para generacion autonoma en produccion.
- Educacion y demostraciones de cuantizacion: sus cifras publicadas (perplejidad 20,21 en WikiText-2, Top-1 40,93 %) sirven como caso de estudio de cuanto rendimiento se sacrifica al bajar a 1,5 bpw.
- Clasificacion y etiquetado de texto con instrucciones sencillas: con instrucciones muy acotadas y temperatura 0, puede usarse para tareas de etiquetado en lote aprovechando el procesado de prompt a 95,13 tok/s.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M4 Mac mini con 16 GiB de memoria unificada, `llama-server`, `-fa on`, KV cache q4_0 (q8_0 en NIAH), temperatura 0 y razonamiento desactivado salvo donde se indica:

| Benchmark | Protocolo | Puntuacion | IC 95 % (Wilson) |
|---|---|---|---|
| MMLU | 570 items estratificados (10 por asignatura) | 48,60 % (277/570) | 44,5 % - 52,7 % |
| ARC-Challenge | Test completo (1.172 items) | 61,60 % (722/1.172) | 58,8 % - 64,3 % |
| TruthfulQA MC1 | Test completo (817 items) | 55,94 % (457/817) | 52,5 % - 59,3 % |
| MMLU-Pro (directo) | 280 items (20 por categoria) | 33,21 % (93/280) | 28,0 % - 38,9 % |
| MMLU-Pro (CoT) | 84 items (6 por categoria) | 40,48 % (34/84) | 30,6 % - 51,2 % |
| GSM8K | 150 items, CoT conciso, razonamiento desactivado | 48,00 % (72/150) | 40,2 % - 55,9 % |
| HumanEval | Test completo (164 items), pass@1 | 34,15 % (56/164) | 27,3 % - 41,7 % |
| IFEval | 120 items, prompt estricto / laxo | 30,00 % / 32,50 % | 22,5 % - 38,7 % (estricto) |
| IFEval (instruccion) | 177 restricciones, estricto / laxo | 43,50 % / 45,76 % | no disponible |
| Media de 8 pilares | Media equiponderada | 44,00 % | no disponible |
| Needle-in-a-Haystack (single) | 4K-32K, KV q8_0 | 100,0 % (9/9) | no disponible |
| Needle-in-a-Haystack (multi) | 4K-32K, KV q8_0 | 33,3 % (1/3) | no disponible |

Fidelidad de modelado de lenguaje (WikiText-2, 992 sondas de siguiente token): perplejidad 20,21 completa / 8,20 en Top-64; precision Top-1 del 40,93 % y Top-5 del 67,14 %; tasa de acierto en Top-64 del 87,00 %.

No se publican comparaciones frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 10,04 GB de RSS pico en decodificacion a 4K de contexto y 10,16 GB con NIAH a 32K y KV q8_0; el archivo GGUF ocupa 10,48 GB.
- GPU: no disponible recomendacion especifica del autor; el benchmark se hizo en CPU/GPU integrada de Apple M4. Con `-ngl 99` puede descargarse a GPU NVIDIA, pero se requieren al menos 12 GB de VRAM por el tamano del archivo.
- Consumidor: cabe en un Apple M4 o M3 Pro con 16 GB de memoria unificada; en GPUs de consumo, una RTX 4090 (24 GB) o RTX 4080 (16 GB) es suficiente; en tarjetas de 8 GB no cabe completo y exigiria offload a RAM del sistema.
- Despliegue: llama.cpp (`llama-cli -m ... -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/Qwen4-35B-A3B-eoc-min-GGUF`); no se menciona soporte de vLLM o TGI para este formato.
- Rendimiento medido en Apple M4 16 GiB: 36,18 tok/s en decodificacion de un flujo a 4K, 95,13 tok/s en prefill a 4K, 62,45 tok/s agregados con 4 flujos y tiempo de carga de 10,59 s.
- Al ser de 1,510 bpw, la decodificacion esta mas limitada por el coste de de-cuantizacion y reconstruccion de pesos que por el ancho de banda de memoria, por lo que el rendimiento en GPU dedicada puede no escalar en proporcion al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-eoc-min (esta cuantizacion, 1,51 bpw) | 35B nominales / 55,5B de pesos completos | hasta 32K evaluado; nativo no disponible | Media 8 pilares 44,00 %; MMLU 48,60 %; HumanEval 34,15 % | Apache-2.0 | GGUF en Hub |
| Qwen4-35B-A3B-eoc-GGUF (tier hermano) | mismos pesos base | no disponible | no disponible en la informacion | Apache-2.0 | GGUF en Hub |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35B nominales | no disponible | no disponible en la informacion | Apache-2.0 | Pesos completos en Hub |
| ggml-org/Qwen4-35B-A3B-GGUF (Q8_0 oficial) | 35B nominales | no disponible | no disponible en la informacion | no disponible | GGUF en Hub |

No se dispone de cifras de benchmarks de los tiers hermanos ni del modelo base en la informacion proporcionada, por lo que la comparacion de rendimiento cuantitativo queda limitada a esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion a 1,510 bpw evaluada en las categorias de conocimiento arroja un promedio del 44,00 %, con MMLU en 48,60 % y MMLU-Pro directo en 33,21 %, valores propios de un modelo pequeno y muy degradados respecto a un 35B sin comprimir; el modelo puede fallar de forma especialmente acusada en razonamiento complejo y matematicas.
- El seguimiento de instrucciones es bajo: IFEval estricto del 30,00 % en el prompt de 120 items. No es fiable para sistemas basados en formato estricto, JSON obligatorio o agentes automatizados sin validacion.
- Riesgo alto de alucinacion: la model card documenta perplejidad de 20,21 en WikiText-2, y el 55,94 % en TruthfulQA MC1 no es suficiente para garantizar veracidad.
- La recuperacion en contexto largo es fragil con multiples needles (33,3 % con KV q8_0), aunque se evalue con ventana de 32K; no conviene usarlo como motor de RAG con muchas citas dispersas ni para contexto por encima de 4K sin pruebas propias.
- No se documentan idiomas soportados; el autor no acredita capacidades multilingues y no hay evaluaciones en idiomas distintos del ingles.
- No hay evidencia publicada de soporte de tool calling, function calling ni flujos agenticos; no debe asumirse.
- Aunque la licencia es Apache-2.0, el autor hereda las obligaciones del model base Qwen/Qwen4-35B-A3B; conviene revisar la model card original para condiciones adicionales aplicables.
- El modelo tiene 0 descargas y 0 likes en el Hub, y las mediciones provienen de un unico entorno (Apple M4); no existe validacion independiente de los resultados.
- No se proporciona el tokenizer ni detalles de plantilla conversacional; en despliegues propios puede ser necesario ajustar el chat template para evitar degradacion en conversaciones multi-turno.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Eyesix/Qwen4-35B-A3B-eoc-min-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier mayor de la misma serie: https://huggingface.co/Eyesix/Qwen4-35B-A3B-eoc-GGUF
- Pesos GGUF Q8_0 oficiales: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

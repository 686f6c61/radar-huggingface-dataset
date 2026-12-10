# cambash23/Inkling-2-Small-FITQ-V2-3.75bpw

## Resumen

Inkling-2-Small-FITQ-V2-3.75bpw es una cuantizacion de tipo trellis del modelo base thinkingmachines/Inkling-2-Small, publicada por el usuario cambash23. Se trata de un artefacto de pesos en formato propietario FITQ (Fewest-Instruction Trellis Quantization) a 3,75 bits por peso, derivado a su vez del checkpoint MXFP8 del modelo original. El objetivo no es otro que reducir el peso del modelo hasta 261,193 GiB de pesos de texto en GPU para que pueda servirse con paralelismo de tensor TP=4 en cuatro aceleradores de 80 GB, en concreto NVIDIA CMP 170HX o A100 80 GB, dejando margen para cache KV en int8 y un drafter especulativo.

El modelo base Inkling-2-Small es un transformer de tipo mezcla de expertos (MoE) desarrollado por Thinking Machines y publicado bajo licencia Apache-2.0. La model card de esta cuantizacion no detalla el numero total de parametros ni la longitud de contexto del original, aunque las pruebas de servicio incluyen ventanas de 32K tokens y prefills de hasta 29,3K tokens. La relevancia de esta ficha radica en que documenta un pipeline de cuantizacion agresiva (3,75 bpw) con evaluacion de calidad explicita frente al checkpoint MXFP8 de referencia, algo poco habitual en publicaciones de terceros.

El repositorio ocupa 280,81 GB en disco y contiene 56.867 tensores en un unico fichero `model.fitq`. La cuantizacion se ha validado con la herramienta `fitq-eval/1` sobre 65.504 tokens retenidos, reportando una perplexity global de 3,5030 frente a 3,4897 del original (un incremento del 0,38%) y una tasa de coincidencia top-1 del 96,88%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo y notas de sharding EP=4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; la nota de sharding menciona 96 expertos completos por rango en EP=4, con dimension intermedia 2304) |
| Longitud de contexto | no disponible de forma explicita; las pruebas de servicio usan ventanas de 32K tokens |
| Tipos de cuantizacion | FITQ 1.0 trellis a 3,75 bits por peso (derivado de MXFP8); tag adicional `fp8` |
| Idiomas soportados | no disponible (la evaluacion incluye un dominio "Multilingual" sin especificar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario FITQ, 280.809.491.520 bytes, 56.867 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos. La model card de la cuantizacion no aporta detalles sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha de thinkingmachines/Inkling-2-Small. Lo que si documenta esta publicacion es el diseno de servicio: los expertos se mantienen a tamano completo y se reparten mediante paralelismo de expertos EP=4 (96 expertos completos por rango) en lugar de trocear la dimension intermedia de cada experto con TP. El autor justifica esta decision porque, bajo verificacion especulativa con ventana w=8 y concurrencia c=4/c=8, el desequilibrio entre rangos baja de 1,77x (c=1) a aproximadamente 1,22x (w=8) y 1,12x (c=8), y cada rango planifica entre 15 y 20 expertos de ancho completo (2304) en lugar de cuatro veces mas expertos estrechos (576).

La innovacion tecnica principal es el formato FITQ (Fewest-Instruction Trellis Quantization), especificado por Morrowmake bajo CC BY 4.0, con encoder CUDA en trellis y una suite de evaluacion propia. La cuantizacion se realizo desde el checkpoint MXFP8 del modelo base, no desde los pesos originales en BF16. El stack de inferencia es TensorFold, con un patch stack especifico para Inkling-2-Small en TP y un drafter especulativo DSpark de 1,186 GB con vocabulario caliente de 103.552 tokens (que cubre el 100% de ASCII, base-256 y tokens anadidos). Las mediciones de servicio reportan latencias por paso de w4 = 12,90 ms, w8 = 16,62 ms y bloque DSpark de 2,19 ms.

## Capacidades

- Generacion de texto y conversacion multi-turno: la evaluacion de calidad incluye un dominio Chat con 12.282 tokens y un delta de perplexity de +0,65%.
- Generacion de codigo: dominio Code evaluado con 12.282 tokens, delta de perplexity de -0,17% (ligera mejora) y top-1 match del 98,00%.
- Razonamiento matematico: dominio Math con 10.235 tokens, delta de +0,44% y top-1 match del 97,73%.
- Soporte multilingue: dominio Multilingual evaluado con 10.235 tokens, delta de +0,30%, aunque el peor en top-1 match (94,36%) y en KL media (0,028592).
- Salidas estructuradas: dominio Structured con delta de perplexity practicamente nulo (-0,00%) y top-1 match del 96,72%.
- Tool calling / function calling: dominio Tools con 10.235 tokens, top-1 match del 98,04% y delta de perplexity de +1,14% (el mayor de todos los dominios).
- Decodificacion especulativa: soportada mediante el drafter DSpark emparejado, con tasas de aceptacion de 0,81 (code_256) y 0,88 (code_4k_ctx) y tpr de 3,94 y 3,66 respectivamente.
- Cache de prefijos sharding por TP: el prefijo de 2,4K tokens pasa de 1.372 ms a 48 ms (aceleracion de 28,8x).
- Recuperacion en contexto largo: pruebas needle de 19,3K y 29,3K tokens superadas (PASS) con ventana de 32K.
- No disponible: vision, audio, modo thinking explicito u otras capacidades multimodales no se mencionan en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de codigo en produccion: el modelo mantiene practicamente intacta la perplexity en el dominio Code (-0,17%) y alcanza 241,3 tok/s medianos con decodificacion especulativa en `code_256`, lo que permite integrarlo en asistentes de autocompletado o revision de parches con latencias interactivas.
- Agentes con tool calling: el dominio Tools conserva un top-1 match del 98,04% frente al MXFP8, de modo que el modelo puede encadenar llamadas a funciones en pipelines de agentes sin degradacion apreciable en la seleccion de herramientas.
- Atencion al cliente multi-turno: con 32K tokens de contexto y cache de prefijos acelerada 28,8x, resulta viable mantener historiales largos de conversacion y reutilizar el prefijo del sistema entre peticiones concurrentes.
- Procesamiento de documentos largos y recuperacion: las pruebas needle de 19,3K y 29,3K tokens superadas permiten usar el modelo para question answering sobre contratos, informes o bases de conocimiento extensas.
- Extraccion de datos estructurados: el dominio Structured no muestra degradacion medible (-0,00% de delta de perplexity), lo que lo hace apto para generar JSON, formularios o registros normalizados en pipelines ETL.
- Razonamiento matematico asistido: el dominio Math mantiene un top-1 match del 97,73%, suficiente para tutoria, verificacion de calculos o generacion de problemas resueltos.
- Despliegue on-premise en hardware reacondicionado: el stack esta dimensionado para 4x CMP 170HX de 80 GB a 180 W, una opcion de coste contenido frente a A100 para equipos que necesiten servir un MoE grande en infraestructura propia.
- Traduccion y contenido multilingue: aunque es el dominio con mayor degradacion relativa (top-1 match del 94,36%), sigue siendo utilizable para traduccion asistida y generacion de contenido en varios idiomas.

## Benchmarks y rendimiento

Evaluacion de calidad `fitq-eval/1` frente a Inkling-2-Small-MXFP8 sobre 65.504 tokens retenidos (32 filas x 2.048 tokens, 6 dominios, `in_sample_warning: false`):

| Dominio | Tokens | KL media | Top-1 match | Top-5 match | HC flip rate (p>=0,9) | PPL original -> cuantizado | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 65.504 | 0,015234 | 96,88% | 99,94% | 0,0516% (19/36.794) | 3,4897 -> 3,5030 | +0,38% |
| Chat | 12.282 | 0,015624 | 96,33% | 99,97% | 0,0677% | 3,5128 -> 3,5358 | +0,65% |
| Code | 12.282 | 0,009712 | 98,00% | 99,98% | 0,0233% | 2,2256 -> 2,2219 | -0,17% |
| Math | 10.235 | 0,010618 | 97,73% | 99,95% | 0,0638% | 2,8447 -> 2,8573 | +0,44% |
| Multilingual | 10.235 | 0,028592 | 94,36% | 99,79% | 0,0580% | 8,0923 -> 8,1163 | +0,30% |
| Structured | 10.235 | 0,015231 | 96,72% | 99,95% | 0,0588% | 3,9967 -> 3,9965 | -0,00% |
| Tools | 10.235 | 0,012652 | 98,04% | 99,99% | 0,0534% | 2,7433 -> 2,7746 | +1,14% |

Rendimiento de servicio en 4x CMP 170HX 80 GB (PCIe 3.0 x16, 180 W, 440 SMs totales, TP=4, cache KV int8):

| Benchmark | Modo | Throughput | Notas |
|---|---|---:|---|
| code_256 (c=1) | Drafted (hv101k) | 241,3 med (254,9 pk) tok/s | acc=0,81, tpr=3,94 |
| code_4k_ctx (4.510 tokens de prompt) | Drafted (hv101k) | 197,3 tok/s | acc=0,88, tpr=3,66 |
| prose_128 / prose_256 (c=1) | Drafted (hv101k) | 154,7 / 134,2 tok/s | 160,9 / 138,6 pk |
| c=4 / c=8 concurrente | Drafted (hv101k) | 248,6 / 364,8 tok/s | soak 8x128: 402,4 tok/s agregados (8/8 PASS) |
| c=1 / c=8 sin drafter | Plain (det=True) | 112,0 / 394,8 tok/s | bit-exact (sha=eb1f4e1dd858) |
| Prefill en frio de 2,4K | TP=4 | 2.293 tok/s (1.065 ms) | cache de prefijos TP: 1.372 -> 48 ms (28,8x) |
| Needle 19,3K / 29,3K | contexto 32K | PASS / PASS | 8,01 s / 12,15 s |

## Requisitos de hardware

- VRAM estimada: 261,193 GiB de pesos de texto en GPU, repartidos en 68,86 GiB por tarjeta a TP=4. El fichero en disco ocupa 280,81 GB.
- GPU recomendadas: 4x NVIDIA CMP 170HX de 80 GB o 4x A100 80 GB. El autor indica que el stack esta dimensionado especificamente para TP=4 sobre estos aceleradores.
- GPU de consumo: no cabe en ninguna GPU de consumo. El modelo requiere agregar al menos unos 275 GiB de VRAM solo para pesos, mas cache KV y el drafter (1,186 GB).
- Opciones de despliegue: TensorFold con el patch stack `inkling2-small-tp` y el drafter DSpark FITQ-4.00bpw-hv101k. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `model.fitq` es propietario y requiere el runtime FITQ/TensorFold.
- Cache KV: soporta `--kv-cache int8` y cache de prefijos sharding por TP.
- Latencia y throughput: 112,0 tok/s en c=1 sin drafter y 241,3 tok/s medianos con drafter en `code_256`; 402,4 tok/s agregados en soak 8x128. Prefill en frio de 2,4K a 2.293 tok/s.
- Consumo: las mediciones se realizaron con las tarjetas limitadas a 180 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-FITQ-V2-3.75bpw | no disponible (MoE) | 32K en pruebas | FITQ 3,75 bpw | Apache-2.0 | Hugging Face (18 descargas) |
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible (MoE) | no disponible | MXFP8 | Apache-2.0 | Hugging Face (modelo base) |
| thinkingmachines/Inkling-2-Small | no disponible (MoE) | no disponible | BF16 presumiblemente | Apache-2.0 | Hugging Face (modelo original) |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otros autores en la informacion proporcionada. La unica comparacion cuantitativa disponible es la evaluacion de calidad frente al checkpoint MXFP8 del mismo modelo, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: perplexity global +0,38%, con el peor caso en el dominio Tools (+1,14%) y el mejor en Code (-0,17%). El top-1 match global es del 96,88%, lo que implica que aproximadamente 3 de cada 100 tokens predichos difieren del modelo original.
- El dominio Multilingual es el mas afectado en coincidencia top-1 (94,36%) y en divergencia KL (0,028592), por lo que no se recomienda para tareas de traduccion de alta precision sin validacion adicional.
- La tasa de HC flip con p>=0,9 es del 0,0516% global (19 de 36.794 tokens), lo que indica que en raras ocasiones el modelo cuantizado invierte decisiones de alta confianza del original.
- El formato `model.fitq` es propietario y requiere el runtime TensorFold con el patch stack especifico; no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama. Esto limita la portabilidad y ata el despliegue a un stack mantenido por terceros.
- El checkpoint se cuantizo desde MXFP8, no desde los pesos originales, por lo que acumula la perdida de precision de dos etapas de cuantizacion.
- El modelo requiere 4 GPU de 80 GB en TP=4; no hay variante documentada para menos tarjetas o para GPU de consumo.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni restricciones adicionales de la licencia Apache-2.0 mas alla de las habituales de atribucion.
- El autor documenta un desequilibrio de hasta 1,77x entre rangos en el modo sin drafter a c=1, lo que penaliza el throughput en ese escenario concreto (112,0 tok/s).
- La fecha de creacion del repositorio (2026-12-06) y el bajo numero de descargas (18) sugieren que el artefacto no ha sido ampliamente validado por la comunidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el comportamiento del modelo base, no documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cambash23/Inkling-2-Small-FITQ-V2-3.75bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Organizacion Thinking Machines: https://huggingface.co/thinkingmachines
- Repositorio FITQ (formato y converter): https://github.com/Morrowmake/fitq
- Motor de inferencia TensorFold: https://github.com/ashhart/TensorFold
- Patch stack FITQ para TensorFold y recetas CMP 170HX: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold
- Perfil de X de Morrowmake: https://x.com/Morrowmake
- Perfil de X de TensorFold: https://x.com/tensorfold_dev

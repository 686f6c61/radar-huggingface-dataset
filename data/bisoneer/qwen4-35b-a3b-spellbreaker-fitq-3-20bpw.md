# bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw

## Resumen

Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw es una cuantizacion de 3,20 bits por peso (36,20 GB) del modelo Qwen4-35B-A3B en su variante sin censura publicada por Spellbreaker. El trabajo lo firma el usuario bisoneer, que no entrena ni modifica pesos: toma el checkpoint BF16 de benthecarman/Qwen4-35B-A3B-uncensored y lo convierte al formato FITQ mediante la herramienta fitq 1.0.1 de Morrowmake. El modelo base es un Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token) al que se le ha fusionado un LoRA de atencion que altera 100 de 1.466 tensores, con un cambio relativo medio del 0,86 %.

La relevancia de esta ficha esta en el formato: FITQ combina codigos trellis, tablas n-gram cuantizadas en int8 y un esquema de offload de expertos que permite ejecutar los 256 expertos enrutados desde RAM del sistema, dejando solo 13,93 GiB de pesos en la GPU. Segun la model card, esto habilita decodificacion a 140-326 tok/s con ventanas de 131K a 517K tokens en una RTX 3080 de 20 GB o una RTX 3090 de 24 GB, con un drafter especulativo DFlash2.

El modelo conserva la torre de vision en int8row y declara la pipeline image-text-to-text, por lo que admite entradas de imagen y texto. La licencia es Apache-2.0. La calidad reportada por el autor (MMLU 86,8 %, MATH-500 92,6 %, HumanEval+ 95,1 %) procede de una evaluacion propia cuyos detalles y limitaciones se comentan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de vision; cuantizacion FITQ con codigos trellis y tabla n-gram int8row |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base); la tabla n-gram anade 20,48 mil millones de parametros int8row en RAM |
| Parametros activos | 3.000 millones por token (MoE, 256 expertos enrutados) |
| Longitud de contexto | 131.072 tokens probados en RTX 3080 20 GB; 524.288 en RTX 3090 24 GB |
| Tipos de cuantizacion | FITQ 3,20 bpw; almacenamiento mixto: exact 842, int8row 240, packed 20.590, plain8 163, signs 10.522; codigos trellis t3 (19.456), t3p5 (1.024), t5 (12), t6 (98) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Un unico archivo `.fitq` de 36.199.897.216 bytes (33,714 GiB), 32.357 tensores; requiere TensorFold para inferencia |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados y 3.000 millones de parametros activos por token sobre un total de 35.000 millones, mas una torre de vision para entrada image-text-to-text. El checkpoint sin censura de benthecarman incorpora un LoRA de atencion fusionado que modifica 100 de 1.466 tensores en 4 de 33 shards, con un cambio relativo medio del 0,86 %; los expertos son identicos byte a byte al modelo original, por lo que se trata de una fusion LoRA y no de una ablacion de pesos. El autor de esta ficha no realizo ningun entrenamiento ni ajuste fino adicional.

La conversion a FITQ se hizo con fitq 1.0.1 sobre una unica RTX 3080 de 20 GB y unos 262 GB de RAM de sistema. El plan de anchos (`fitq plan --bpw 3.2`) genero 502 grupos con asignacion de 8 bits (212), t6 (198), 3 bits (76), t5 (12) y 3,5 bits (4). La calibracion uso 384 filas de 2.048 tokens de un corpus empaquetado de seis dominios (codigo, herramientas, matematicas, multilingue, chat y estructurado). La etapa de sensibilidad por experto fallo dos veces por agotamiento de RAM (241 GB) y se omitio, de modo que el mapa de anchos es heuristico (`heuristic_no_sensitivity`) y no se basa en sensibilidad medida; esta es la diferencia principal respecto a la build estandar de 3,20 bpw de Morrowmake. La codificacion trellis de 40 capas consumio unos 30.472 segundos de GPU (unas 8,5 horas) y requirio un workaround de compilacion (gcc 13 local y parches `noexcept(true)` en cabeceras CUDA propias). El drafter MTP integrado se omite en favor de un drafter DFlash2 de 8,00 bpw para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de modo de razonamiento extendido segun el modelo base Qwen4.
- Codigo: la model card reporta HumanEval+ 95,1 % y LiveCodeBench 69,7 %.
- Matematicas: MATH-500 92,6 % y GPQA-Diamond 90,1 % segun la evaluacion del autor.
- Vision: entrada image-text-to-text con la torre de vision cuantizada en int8row.
- Seguimiento de instrucciones: IFEval 75,0 % reportado.
- Contexto largo: probado hasta 517.562 tokens en RTX 3090 y 195.071 en RTX 3080.
- Decodificacion especulativa con drafter DFlash2, que acelera la generacion en el mismo flujo de inferencia.
- Modelo sin puerta de rechazo: la model card indica que rechazo 0 de 20 prompts daninos en su bateria y 0 de 45 en una sonda posterior a la conversion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de consumo: con 131K tokens de ventana en una RTX 3080 de 20 GB, el modelo puede resumir o extraer informacion de contratos, informes o repositorios completos sin trocear el contexto.
- Analisis de repositorios y generacion de codigo en pipelines de CI/CD: los 95,1 % en HumanEval+ y los 69,7 % en LiveCodeBench lo hacen apto para tareas de autocompletado y revision de parches, aunque el tool calling no esta documentado.
- Razonamiento matematico y cientifico por lotes: MATH-500 92,6 % y GPQA-Diamond 90,1 % permiten usarlo en tareas de verificacion de derivaciones o resolucion de problemas de nivel universitario.
- Asistencia sobre imagenes: al conservar la torre de vision, puede responder preguntas sobre capturas, diagramas o documentos escaneados en el mismo flujo image-text-to-text.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: en una RTX 3090 admite contextos de hasta 524.288 tokens, util para analisis de series temporales de logs o historiales de conversacion muy largos.
- Investigacion sobre seguridad y alineacion: al ser un modelo sin rechazo, sirve para estudiar comportamiento de modelos sin censura en entornos controlados y para pruebas de robustez de filtros.
- Prototipado rapido en local: el formato FITQ con offload de expertos permite ejecutar un MoE de 35.000 millones en hardware de gama alta de consumo, lo que reduce la dependencia de clusters para experimentacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion propia, con aviso de que algunos items alcanzaron el limite de tokens y las cifras principales se calculan solo sobre los items puntuados):

| Benchmark | Resultado |
|---|---|
| MMLU | 86,8 % |
| MATH-500 | 92,6 % |
| HumanEval+ | 95,1 % |
| GPQA-Diamond | 90,1 % |
| LiveCodeBench | 69,7 % |
| IFEval | 75,0 % |

Rendimiento de decodificacion medido por el autor (un solo stream, drafter DFlash2 activo):

| Hardware | Ventana | Velocidad |
|---|---|---|
| RTX 3080 20 GB (17,2 GiB VRAM) | 131.072 tokens | 214-326 tok/s en prompts cortos (mediana 240) |
| RTX 3080 20 GB | 195.071 tokens | 147,8 tok/s |
| RTX 3090 24 GB | 517.562 tokens | 144,2 tok/s |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: 13,93 GiB de pesos de texto en GPU; el resto del archivo (unos 20,5 GB de tabla n-gram) se transmite desde RAM del sistema y no ocupa VRAM.
- RAM del sistema: se necesitan aproximadamente 20,5 GB libres para la tabla n-gram; el autor uso una maquina con 262 GB de RAM durante la conversion, pero para inferencia basta con el espacio de la tabla.
- GPU probadas: RTX 3080 modificada a 20 GB (hasta 196.608 tokens) y RTX 3090 de 24 GB (hasta 524.288 tokens). Por debajo de 20 GB no esta probado.
- Cabe en GPU de consumo: si, en RTX 3080 de 20 GB y RTX 3090 de 24 GB; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: exclusivamente TensorFold (repositorio github.com/ashhart/TensorFold); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 214-326 tok/s en prompts cortos a 131K y 144-148 tok/s a contextos de 195K-517K, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw | 35B totales / 3B activos | 131K-524K probado | .fitq (TensorFold) | Apache-2.0 | Hugging Face, 0 descargas |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | safetensors BF16 (113,9 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo sin puerta de rechazo: la model card advierte explicitamente que Spellbreaker elimina los rechazos de forma deliberada; no es apto para despliegues orientados al publico sin filtros adicionales.
- Mapa de anchos heuristico: al omitirse la etapa de sensibilidad por fallo de RAM, la asignacion de bits no se basa en sensibilidad medida, por lo que la fidelidad respecto al BF16 puede diferir de la build estandar de 3,20 bpw de Morrowmake.
- Evaluacion propia y parcial: el autor indica que algunos items alcanzaron el limite de tokens y que las cifras principales se calculan solo sobre los items puntuados; no hay validacion independiente.
- Dependencia de un unico runtime: el formato `.fitq` solo es compatible con TensorFold; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requisito de RAM del sistema: la tabla n-gram de 20,5 GB debe residir en RAM, lo que descarta maquinas con poca memoria aunque tengan GPU suficiente.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla de la del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay datos especificos de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La compilacion del kernel requirio parches manuales en cabeceras CUDA; aunque la verificacion paso, el autor reconoce que un kernel construido con cabeceras parcheadas podria en principio compilar mal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw
- Modelo base sin censura: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Spellbreaker: https://spellbreak.ai/
- TensorFold (runtime): https://github.com/ashhart/TensorFold
- Herramienta fitq: https://github.com/Morrowmake/fitq
- Drafter DFlash2 (autor): https://huggingface.co/RadixArk
- Cuantizador del drafter: https://huggingface.co/Morrowmake

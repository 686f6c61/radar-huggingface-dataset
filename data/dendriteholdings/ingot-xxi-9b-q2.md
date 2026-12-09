# dendriteholdings/Ingot-XXI-9B-Q2

## Resumen

Ingot-XXI-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parametros (~8,95 mil millones) derivado de prism-ml/Ternary-Bonsai-2-9B, un modelo ternario (pesos de tres valores) publicado originalmente por Prism ML. Esta version concreta es un finetune realizado por un minero de la subred Ingot de Bittensor, un sistema donde los participantes compiten por producir la cuantizacion que mas se aproxima a un modelo profesor fijo. El resultado se distribuye como mirror publico del modelo ganador.

La particularidad tecnica del modelo es su representacion ternaria: los pesos se almacenan con valores de tres estados mas una escala fp16 por bloque de 128 pesos, lo que permite empaquetarlos a 1,75 o 2,125 bits por peso. El autor afirma que los codigos ternarios son los de Bonsai 2 y que el resto de pesos fueron reajustados por el minero para acercarse a Qwen3.5-9B, que actua como profesor de referencia. La metrica declarada es la divergencia KL entre las distribuciones del siguiente token del modelo y las del profesor en BF16.

El modelo es relevante por su extrema compresion (un fichero de 2 GB para casi 9 mil millones de parametros) y por su origen en un mecanismo de evaluacion competitiva descentralizada. No obstante, requiere un fork especifico de llama.cpp (el de DendriteLabs) y no funciona con llama.cpp estandar, lo que limita su adopcion fuera del ecosistema Ingot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta); pesos ternarios con escala fp16 por bloque de 128 |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada: PTQ1_0 a 1,75 bits por peso (2,00 GB) y PQ2_0 a 2,125 bits por peso (2,42 GB); ambas contienen los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); existe tambien un pack MLX de 2 bits para Apple Silicon |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Tamano del repositorio | 4,4 GB |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con pesos ternarios heredado de Ternary Bonsai 2 9B de Prism ML. Los pesos se organizan en bloques de 128 elementos, cada uno con sus codigos ternarios y una escala fp16, de modo que cada peso decodifica a un valor concreto. El fichero PTQ1_0 es un reempaquetado sin perdida del fichero del minero al formato de Prism, y segun el autor el mismo proceso aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

El entrenamiento consistio en un finetune del modelo base por parte del minero (hotkey `5EHe4d6ZLFNZLeqNndKaxRjsqntNWTjKcwZCa82PEG5wLkTR`, uid 227), manteniendo los codigos ternarios originales y reajustando el resto de pesos para acercarse al profesor Qwen3.5-9B. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion de Ingot se basa en la divergencia KL por token de respuesta frente al profesor en BF16, ponderada por dominio. No se documenta ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, heredados del modelo base y del ajuste hacia el profesor.
- Capacidad de vision opcional: requiere anadir el tower de vision de Ternary-Bonsai-2-9B como proyector (`Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf` o `-BF16.gguf`); el autor advierte que el proyector se hizo para genesis y que la calidad de imagen no esta probada.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Despliegue en hardware muy limitado: con ficheros de 2,00 a 2,42 GB, el modelo cabe en GPUs de consumo con 4 GB o mas de VRAM, lo que permite inferencia local de un modelo de casi 9 mil millones de parametros en equipos modestos.
- Investigacion sobre cuantizacion ternaria: sirve como caso de estudio de como un finetune sobre pesos ternarios puede acercarse a un profesor BF16, con una metrica KL documentada (0,06329 frente a 0,06556 del modelo que gano en su misma evaluacion).
- Reproduccion de pipelines de evaluacion Ingot: el modelo permite replicar la evaluacion del subnet usando el fork de llama.cpp en el commit `40e2018`, util para validadores o investigadores del ecosistema Bittensor.
- Prototipado de asistentes conversacionales en local: el soporte de `llama-server` con `--jinja` y plantillas de chat permite montar una API compatible con endpoints en una maquina de gama media.
- Experimentacion multimodal ligera: anadiendo el proyector de vision de Bonsai 2 se puede probar entrada de imagenes, aceptando que la calidad no esta garantizada por el autor.
- Despliegue en Apple Silicon: el pack MLX de 2 bits (`dendriteholdings/Ingot-XXI-9B-MLX-2bit`) permite ejecutar el modelo en Macs con memoria unificada, util para desarrollo sin GPU dedicada.
- Comparacion de ficheros PTQ1_0 y PQ2_0: permite medir el compromiso entre tamano (2,00 GB) y velocidad de decodificacion en GPU (el fichero de 2 bits decodifica mas rapido).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento declarado es la divergencia KL frente al profesor:

| Metrica | Ingot-XXI-9B-Q2 | Modelo que gano en la misma evaluacion |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,06329 | 0,06556 |

El autor indica que el fichero de 2 bits (PQ2_0) decodifica mas rapido en GPU que el de 1,75 bits (PTQ1_0), pero no aporta cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB con el fichero PTQ1_0 (2,00 GB) y 3 a 4 GB con el PQ2_0 (2,42 GB), incluyendo cache KV y overhead; las cifras exactas no estan publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, con 4 GB o mas de VRAM; tambien en Apple Silicon mediante el pack MLX de 2 bits.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de DendriteLabs en el commit `40e2018` (compilado con `-DGGML_CUDA=ON`); llama.cpp estandar no ejecuta el modelo. Para Apple Silicon, el pack MLX.
- Comando de referencia: `build/bin/llama-server -m Ingot-XXI-9B-PQ2_0.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XXI-9B-Q2 | ~8,95 mil millones | no disponible | Ternaria 1,75 / 2,125 bpw | no disponible | GGUF (fork de llama.cpp), MLX |
| prism-ml/Ternary-Bonsai-2-9B-gguf | ~9 mil millones (no confirmado) | no disponible | Ternaria (PQ2_0, PTQ1_0) | no disponible | GGUF (llama.cpp de PrismML) |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9 mil millones (no confirmado) | no disponible | Ternaria 2 bits | no disponible | GGUF (mismo fork) |

No se dispone de datos de rendimiento comparables entre estos modelos mas alla de la metrica KL interna de Ingot. Otras alternativas de tamano similar (por ejemplo, modelos de 7 a 9 mil millones en cuantizacion de 4 bits) no se incluyen por falta de datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp estandar; requiere el fork de DendriteLabs en el commit exacto `40e2018`, lo que complica el mantenimiento y la integracion en produccion.
- Licencia no declarada: no se especifica la licencia, por lo que el uso comercial no esta garantizado y debe verificarse con el autor y con la licencia del modelo base.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre el rendimiento fuera del ingles.
- Vision no validada: el proyector de vision procede de genesis y no fue entrenado para estos pesos; la calidad de imagen es, segun el autor, no probada.
- Riesgo de alucinacion: no cuantificado; la compresion ternaria extrema (1,75 a 2,125 bits por peso) puede degradar la fidelidad factual respecto al profesor, aunque la metrica KL sea baja.
- Sesgos: no documentados; al derivar de un profesor (Qwen3.5-9B) y de un proceso de ajuste no descrito, los sesgos del profesor pueden propagarse sin analisis publicado.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, lo que impide comparar su calidad real con alternativas.
- Contexto desconocido: no se declara la longitud de ventana, un dato critico para planificar cargas de trabajo.
- Procedencia competitiva: el modelo gano una evaluacion interna de Ingot; su ventaja frente al modelo que gano en la misma evaluacion es marginal (KL 0,06329 frente a 0,06556) y no implica superioridad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXI-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XXI-9B-MLX-2bit
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2

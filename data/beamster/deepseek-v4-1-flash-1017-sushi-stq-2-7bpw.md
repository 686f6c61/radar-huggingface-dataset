# beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek-AI, preparado por el usuario beamster para el motor de inferencia nativo de Apple Silicon llamado sushi. No es un modelo nuevo: es una conversion de pesos pensada para ejecutar un modelo MoE de aproximadamente 295.000 millones de parametros de forma completamente residente en un Mac con 256 GB de memoria unificada. El pack incluye la torre de vision, las tablas Engram y las tres etapas de decodificacion especulativa DSpark del modelo original.

La relevancia de este empaquetado esta en la tecnica de cuantizacion: los expertos enrutados de las 40 capas (384 expertos por capa) se almacenan con STQ (Sushi Trellis Quant) usando codewords bidimensionales PAIR1 a una media de 2,72 bits, con grupos de 3,5, 3 y 2,5 bits por capa. El tronco usa STQ con el codebook SPEC1 a 5 bits, el lm_head a 6 bits y los embeddings en affine de 4 bits. Frente al pack hermano de 1,75 bits, este reduce la divergencia KL un 60% a costa de unos 68 GB mas de disco.

El modelo soporta contextos de hasta 1.048.576 tokens, incluye un adaptador de razonamiento en bucle (looped reasoning) entrenado sobre las capas 24-35 y desactivado por defecto, y se distribuye bajo licencia MIT. Su uso esta restringido al motor sushi: no funciona con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de vision, decodificacion especulativa DSpark y adaptador de razonamiento en bucle |
| Parametros totales | 295.303.488.722 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ PAIR1 2,72 bits promedio en expertos (grupos de 3,5/3/2,5 bits), STQ SPEC1 5 bits en tronco, STQ SPEC1 6 bits en lm_head, affine 4 bits en embeddings, FP8 E4M3 con escalas E8M0 en tablas Engram, bf16 en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 402,0 GB (aproximadamente 373 GiB: 184 GiB de pesos y 189 GiB de tablas Engram) |
| Motor de inferencia | sushi v1.7.3 o superior (v1.7.4 recomendado, 13-20% mas rapido en M5 Ultra); sushi 1.9.0-dev3 o superior para el adaptador de bucle |
| Requisitos de sistema | Apple Silicon con macOS 26.2 o superior |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa. El pack preserva las tres etapas de decodificacion especulativa DSpark del modelo original, cuyos expertos de etapa se cuantizan con STQ PAIR1 a 2,5 bits y cuyo tronco usa STQ SPEC1 a 5 bits. Las tablas Engram, que en el modelo original se publican en FP8 E4M3 con escalas E8M0, se mantienen en ese formato y se leen desde el SSD sin cargarse en memoria de GPU, lo que explica que ocupen 189 GiB del total en disco.

El pack incorpora ademas un adaptador de razonamiento en bucle entrenado por Jason Titus (sliderforthewin), con identificador v41-000060, que aplica tres pasadas recurrentes sobre las capas centrales 24-35 con las capas coda 36-37 y las capas de lectura 38-39 congeladas. El adaptador pesa unos 120 MiB y esta desactivado por defecto; se activa con el flag `--loop` o desde la interfaz web de sushi, y requiere sushi 1.9.0-dev3 o posterior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento en bucle opcional que aplica pasadas recurrentes sobre capas centrales.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de vision se incluye en bf16 y acepta entrada de imagen.
- Generacion de codigo, matematicas y tareas de razonamiento cientifico, segun las categorias evaluadas en la tabla de calidad del autor.
- Capacidades multilingues: la evaluacion del autor incluye una categoria especifica de multilingual, aunque no se detallan los idiomas cubiertos.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Decodificacion especulativa DSpark integrada para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con una ventana de 1.048.576 tokens, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en un solo contexto sin fragmentacion, lo que resulta util para equipos que trabajan con material confidencial en un Mac de 256 GB.
- Asistencia de programacion en estaciones de trabajo Apple Silicon: el pack incluye el tronco y los expertos cuantizados a 2,72 bits con una divergencia KL de 0,0076 en la categoria de codigo, por lo que sirve para autocompletado, revision de parches y generacion de tests en un entorno sin GPU dedicada.
- Razonamiento matematico y cientifico asistido: las categorias de math (KLD 0,0178) y science (KLD 0,0278) muestran una degradacion baja frente al checkpoint original, lo que lo hace apto para resolver problemas paso a paso y verificar derivaciones.
- Procesamiento de imagenes con descripcion y extraccion de datos: al incluir la torre de vision en bf16, puede transcribir capturas, diagramas o documentos escaneados y combinarlos con el contexto de texto largo.
- Investigacion sobre cuantizacion extrema: el pack es un caso de estudio reproducible de STQ con codewords PAIR1 y grupos de bits mixtos, util para quienes evaluan el compromiso entre tasa de bits, KLD y tamano en disco.
- Despliegue de un asistente privado sin conexion: al ejecutarse integramente en un Mac con 256 GB y no requerir servicios en la nube, encaja en escenarios con requisitos estrictos de soberania del dato.
- Experimentacion con razonamiento recurrente: el adaptador de bucle permite comparar inferencia de una pasada frente a dos o tres pasadas sobre las mismas capas, con un coste de apenas 120 MiB adicionales.

## Benchmarks y rendimiento

El autor publica una evaluacion de divergencia KL frente al checkpoint original, ejecutada por sushi sin pasos con perdida propios (tronco FP8 y expertos FP4 expandidos, KV a ancho completo, DSpark desactivado), sobre ocho categorias, 2 prompts de 512 tokens cada uno y puntuacion hasta el primer EOS. Menor es mejor.

| Pack | KLD | Acuerdo top-1 | Disco |
|---|---|---|---|
| Sushi-STQ-2.7bpw | 0,0607 | 93,72% | 400,1 GB |
| Sushi-STQ-1.75bpw rev. 2.0 | 0,1525 | 89,50% | 332,1 GB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-2.7bpw | 0,0076 | 0,0178 | 0,0462 | 0,0686 | 0,0777 | 0,0690 | 0,1682 | 0,0278 |
| Sushi-STQ-1.75bpw 2.0 | 0,0240 | 0,0550 | 0,1149 | 0,1655 | 0,1907 | 0,1927 | 0,3984 | 0,0782 |

La lectura de 2,7 bits se obtuvo con sushi 1.7.4 en un M5 Ultra; con sushi 1.7.3 la KLD es 0,0611 y el acuerdo top-1 es 93,58%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el pack esta dimensionado para residir completamente en un Mac con 256 GB de memoria unificada. El autor no detalla el consumo exacto de RAM durante la inferencia.
- Disco: aproximadamente 373 GiB (184 GiB de pesos y 189 GiB de tablas Engram), con un repo de 402,0 GB. Las tablas Engram se leen desde el SSD y no se cargan en memoria de GPU, por lo que se recomienda almacenamiento NVMe rapido.
- GPU: exclusivamente Apple Silicon. No hay soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- Sistema operativo: macOS 26.2 o superior.
- Motor de despliegue: sushi v1.7.3 o superior; v1.7.4 decodifica entre un 13% y un 20% mas rapido en un M5 Ultra. El adaptador de razonamiento en bucle exige sushi 1.9.0-dev3 o superior.
- No es compatible con vLLM, llama.cpp, Ollama, TGI ni mlx-serve estandar (sushi es un fork de mlx-serve).
- Latencia y throughput: no disponibles en la informacion proporcionada, salvo la mejora relativa de velocidad entre versiones del motor en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | 295,3 B (MoE) | 1.048.576 | STQ 2,72 bits promedio | MIT | Hugging Face, solo sushi |
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | 295,3 B (MoE) | 1.048.576 | STQ 1,75 bits | MIT | Hugging Face, solo sushi |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | 295,3 B (MoE) | 1.048.576 | FP8 en tronco, FP4 en expertos | MIT | Hugging Face |

Frente al pack de 1,75 bits, este ofrece una KLD de 0,0607 frente a 0,1525 y un acuerdo top-1 de 93,72% frente a 89,50%, con 68 GB adicionales de disco. Frente al checkpoint original, la diferencia principal es el formato de pesos y el motor de ejecucion: el original esta pensado para infraestructura con GPU, mientras que este pack esta adaptado a memoria unificada de Apple Silicon. No se dispone de datos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor sushi: no funciona con llama.cpp, vLLM, Ollama ni otras herramientas habituales. Requiere macOS 26.2 o superior y Apple Silicon.
- Cuantizacion con perdida: la KLD global es 0,0607 y el acuerdo top-1 es 93,72%, lo que implica que aproximadamente un 6% de las decisiones de token difieren del checkpoint original. La categoria story es la mas afectada (KLD 0,1682).
- Requisito de memoria muy alto: 256 GB de memoria unificada limitan el uso a Mac Studio o MacBook Pro de gama alta; no cabe en equipos de consumo convencionales.
- Huella en disco de aproximadamente 373 GiB, con 189 GiB de tablas Engram que deben residir en SSD rapido.
- Idiomas soportados no documentados: la model card incluye una categoria multilingual en la evaluacion, pero no especifica la cobertura linguistica.
- Soporte de tool calling, function calling y comportamiento agentico no documentado en la informacion disponible.
- El adaptador de razonamiento en bucle esta desactivado por defecto y requiere una version de desarrollo del motor (1.9.0-dev3), lo que implica menor estabilidad que una version estable.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion proporcionada; se heredan los del modelo base DeepSeek-V4.1-Flash-1017.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador de bucle, ambos tambien bajo MIT segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack hermano de 1,75 bits: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Motor sushi: https://github.com/beamivalice/sushi
- Guia de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Pull request del soporte de decodificador en bucle: https://github.com/beamivalice/sushi/pull/280
- Adaptador de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- mlx-serve (base de sushi): https://github.com/ddalcu/mlx-serve

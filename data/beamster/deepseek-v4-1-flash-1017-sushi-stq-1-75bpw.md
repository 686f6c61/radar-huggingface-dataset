# beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek-AI, preparado por el usuario beamster para el motor de inferencia nativo de Apple Silicon sushi (un fork de mlx-serve). No es un modelo nuevo: es una distribucion de pesos optimizada para ejecutar un modelo MoE de gran tamano en Macs con memoria unificada, reduciendo el peso de los pesos a una media de 1,75 bits por parametro mediante la tecnica propietaria STQ (Sushi Trellis Quant) con libros de codigos PAIR1 y SPEC1.

El modelo base es un transformer de mezcla de expertos con 261.320.630.994 parametros totales (segun los safetensors reales) y una ventana de contexto de hasta 1.048.576 tokens. La relevancia de este empaquetado es doble: por un lado demuestra que un modelo de esta escala puede servirse desde un Mac con streaming de expertos desde SSD; por otro, incluye el arbol de vision, el modulo de decodificacion especulativa DSpark y un adaptador de razonamiento en bucle (looped reasoning) de solo ~120 MiB, todo ello bajo licencia MIT.

La revision 2.0 del pack mejora la fidelidad respecto a la 1.0 (KLD de 0,1576 frente a 0,1843) y reorganiza los expertos en orden de tile pair-major para que sushi los transmita desde el SSD directamente a su cache de expertos. Requiere sushi v1.5.0 o superior sobre macOS 26.2 o posterior, y sushi 1.9.0-dev3 o superior para el adaptador de bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con vision tower y decodificacion especulativa DSpark |
| Parametros totales | 261.320.630.994 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ PAIR1 a 1,75 bits (expertos enrutados), STQ SPEC1 a 4 bits (trunk), STQ SPEC1 a 6 bits (lm_head), 4-bit affine (embedding), FP8 E4M3 con escalas E8M0 (tablas Engram), bf16 (vision tower), STQ PAIR1 a 2 bits (expertos de etapa DSpark), STQ SPEC1 a 4 bits (trunk de etapa DSpark) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para el motor sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, segun detalla la model card del pack. Incluye un arbol de vision (vision tower) en bf16 para entrada de imagen, lo que justifica el pipeline image-text-to-text, y un mecanismo de decodificacion especulativa denominado DSpark con tres etapas. Las tablas Engram (FP8 E4M3 con escalas E8M0) se leen desde el SSD y nunca se cargan en memoria de GPU, lo que reduce la huella de VRAM a costa de ancho de banda de disco.

El empaquetado no reentrena el modelo: cuantiza los pesos del checkpoint original con STQ, una tecnica de cuantizacion por teselacion con libros de codigos 2-D (PAIR1) para los expertos y 1-D (SPEC1) para el trunk y el lm_head. La revision 2.0 reorganiza los expertos enrutados en orden de tile pair-major para que el motor los transmita desde el SSD directamente a su cache. Ademas, el pack incluye un adaptador de razonamiento en bucle entrenado por Jason Titus (v41-000060) que aplica 3 pasadas recurrentes sobre las capas core 24-35 con capas coda 36-37 y capas de lectura congeladas 38-39; pesa ~120 MiB y esta desactivado por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Entrada de imagen (pipeline image-text-to-text) mediante el vision tower incluido en bf16.
- Tool calling y function calling: la model card reporta 92/100 en tool-eval-bench 3.0.0 en modo hard (178 de 194 puntos sobre 97 escenarios), medido sobre la revision 1.0 con sushi 1.4.0 y DSpark activo.
- Razonamiento en bucle opcional (looped reasoning) mediante el adaptador incluido, con profundidad configurable (2 o 3 pasadas) y coeficiente omega ajustable.
- Decodificacion especulativa DSpark de tres etapas para acelerar la generacion.
- Capacidades multilingues: la evaluacion KLD incluye una categoria multilingual, pero no se detalla la lista de idiomas soportados.
- Capacidades de codigo, matematicas, razonamiento, diseno, ciencia y narracion, segun las categorias evaluadas en el informe de calidad.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar y revisar codigo con contexto largo (hasta 1M tokens) y tool calling, integrándose en flujos de trabajo de desarrollo sin enviar codigo propietario a la nube.
- Atencion al cliente automatizada: la ventana de contexto permite mantener conversaciones multi-turno con historial extenso y documentos de referencia, y el soporte de tool calling facilita consultas a sistemas internos.
- Analisis de documentos e imagenes: gracias al vision tower y al contexto de 1M tokens, se pueden procesar capturas, diagramas o PDFs renderizados junto con texto extenso en una sola pasada.
- Agentes autonomos multi-paso: la combinacion de tool calling, decodificacion especulativa y razonamiento en bucle opcional permite encadenar pasos de planificacion y ejecucion en local.
- Investigacion y prototipado en Apple Silicon: sirve para experimentar con modelos MoE de gran escala y tecnicas de cuantizacion agresiva (1,75 bits) sin infraestructura de GPU dedicada.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse desde scripts locales para tareas de revision, generacion de tests o documentacion, con la ventaja de que los pesos residen en el Mac.
- Razonamiento matematico y cientifico asistido: las categorias math y science muestran los KLD mas bajos del informe (0,0480 y 0,0786), lo que sugiere buena fidelidad en estas tareas frente al checkpoint original.

## Benchmarks y rendimiento

La model card reporta fidelidad respecto al checkpoint original mediante KLD (menor es mejor), top-1 agreement y tamano en disco, con DSpark desactivado y KV a ancho completo:

| Pack | KLD | Top-1 agreement | Disco |
|---|---|---|---|
| Sushi-STQ-1.75bpw revision 2.0 | 0,1576 | 89,13% | 332,1 GB |
| Sushi-STQ-1.75bpw revision 1.0 | 0,1843 | 88,53% | 332,1 GB |
| oQ2.5e (oMLX, 2,96 bits por peso) | 0,1717 | 89,17% | 342,7 GB |

Desglose de KLD por categoria:

| Pack | Code | Math | Reasoning | Design | Wikitext | Multilingual | Story | Science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-1.75bpw 2.0 | 0,0284 | 0,0480 | 0,0897 | 0,1468 | 0,2545 | 0,2349 | 0,4052 | 0,0786 |
| Sushi-STQ-1.75bpw 1.0 | 0,0357 | 0,0598 | 0,1176 | 0,1593 | 0,2714 | 0,2733 | 0,4878 | 0,0985 |
| oQ2.5e | 0,0298 | 0,0677 | 0,0831 | 0,1474 | 0,3014 | 0,2868 | 0,4152 | 0,0805 |

Ademas, en tool-eval-bench 3.0.0 en modo hard (seed 42, sin herramientas en vivo), servido por sushi 1.4.0 con valores por defecto y `--ssd-budget-gb 108`, la revision 1.0 obtuvo 92/100 y 178 de 194 puntos sobre 97 escenarios. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el pack ocupa 462,8 GB en el repositorio y ~309 GiB en disco segun la model card (120 GiB de pesos + 189 GiB de tablas Engram). Las tablas Engram se leen desde el SSD y no se cargan en memoria.
- Plataforma: exclusivamente Apple Silicon con macOS 26.2 o posterior. No es compatible con GPUs NVIDIA ni con CUDA.
- Memoria unificada: la model card remite a la documentacion de uso de sushi para el desglose de memoria y contexto por modelo de Mac; no se especifican cifras concretas en la informacion proporcionada.
- Despliegue: solo mediante el motor sushi (v1.5.0 o superior; v1.9.0-dev3 o superior para el adaptador de bucle). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda SSD rapido, ya que el streaming de expertos y las tablas Engram dependen del ancho de banda de disco.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por peso | KLD | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Sushi-STQ-1.75bpw 2.0 (este pack) | 261,3 B | 1.048.576 | 1,75 (expertos) | 0,1576 | MIT | Apple Silicon (sushi) |
| Sushi-STQ-1.75bpw 1.0 | 261,3 B | 1.048.576 | 1,75 (expertos) | 0,1843 | MIT | Apple Silicon (sushi) |
| oQ2.5e (oMLX) | no disponible | no disponible | 2,96 | 0,1717 | no disponible | Apple Silicon (mlx-serve) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor sushi: el pack no es utilizable con otras herramientas de inferencia, lo que limita la portabilidad y crea dependencia de una unica implementacion.
- Requisito de version estricto: necesita sushi v1.5.0 o superior y macOS 26.2 o posterior; las versiones anteriores rechazan el pack por nombre. El adaptador de bucle exige sushi 1.9.0-dev3 o superior.
- Cuantizacion muy agresiva: 1,75 bits por peso en los expertos enrutados implica una perdida de fidelidad medible (KLD 0,1576, top-1 agreement 89,13%); las categorias story, wikitext y multilingual presentan los KLD mas altos (0,4052, 0,2545 y 0,2349), por lo que la generacion creativa y los idiomas distintos del ingles pueden degradarse mas.
- Riesgo de alucinacion: no se reportan evaluaciones de veracidad ni de sesgo en la informacion disponible; al ser una cuantizacion de un modelo base sin datos de alineacion publicados, el riesgo es el del modelo original.
- Idiomas soportados no especificados: la model card no detalla la lista de idiomas, solo incluye una categoria multilingual en la evaluacion de KLD.
- Uso comercial: la licencia MIT permite uso comercial, pero el pack hereda las condiciones del modelo base DeepSeek-V4.1-Flash-1017, tambien MIT segun la model card.
- Almacenamiento considerable: ~309 GiB en disco y 462,8 GB de repositorio, lo que exige hardware con SSD de gran capacidad.
- El adaptador de razonamiento en bucle esta desactivado por defecto y su activacion anade coste computacional (2 o 3 pasadas sobre capas core).

## Enlaces

- Hugging Face del pack: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Pull request de soporte de decodificadores en bucle en sushi: https://github.com/beamivalice/sushi/pull/280
- Adaptador de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- mlx-serve (base de sushi): https://github.com/ddalcu/mlx-serve

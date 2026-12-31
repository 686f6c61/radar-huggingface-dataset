# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT es un empaquetado cuantizado del modelo Qwen 3.8 27B con la edicion de rechazo "Heretic" de Umranz, distribuido en el formato nativo `.basalt` para el motor de inferencia Basalt de abliter8-ai. El modelo base tiene 27,36 mil millones de parametros, acepta texto e imagenes como entrada y dispone de una ventana de contexto de 262.144 tokens. Esta version aplica una asignacion FITQ 2.0 de 3,5 bits por peso (bpw) sobre 400 matrices, con una perplejidad de 5,3442 frente a 5,3747 del modelo de referencia en BF16 y una divergencia KLD media de 0,0280.

El repositorio incluye dos paquetes alternativos e independientes: uno base de 15,70 GB (14,62 GiB) y otro de 17,87 GB (16,64 GiB) que anade un modelo borrador DFlash2 para decodificacion especulativa. Ambos contienen los mismos pesos del modelo; solo se debe descargar uno. La relevancia actual radica en que permite ejecutar un modelo de 27B con capacidad multimodal y contexto de 262K en hardware de consumo, como dos GPU de 16 GB o un DGX Spark GB10, con velocidades registradas de entre 29,6 y 74,4 tokens por segundo.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. El modelo se publico el 24 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (modelo base Qwen 3.8 27B) |
| Parametros totales | 27,36 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (codigos fitq_q4k6, fitq_q2k3p5, fitq_q3k4p5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt) |
| Tamano del repositorio | 56,2 GB (33,56 GB / 31,26 GiB en 6 archivos; cada paquete es alternativo) |
| Paquetes disponibles | Base 15,70 GB (14,62 GiB) y con DFlash2 17,87 GB (16,64 GiB) |
| Motor de inferencia | Basalt (libreria `basalt`) |
| Pipeline | image-text-to-text |
| Modelo base | abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo parte de `Umranz/Qwen3.8-27B-heretic`, una variante del Qwen 3.8 27B de Qwen sobre la que Umranz aplico una edicion de rechazo "Heretic" mediante ablacion direccional. La arquitectura del modelo base es hibrida, combinando capas Gated DeltaNet con capas de atencion, con 27,36 mil millones de parametros y soporte multimodal de texto e imagen.

Sobre ese modelo, abliter8-ai aplica una cuantizacion FITQ 2.0 con asignacion tipo Trellis a 3,5 bpw sobre 400 matrices. Segun la model card, la perplejidad resultante es de 5,3442 frente a 5,3747 del modelo de referencia en BF16, con KLD media de 0,0280, KLD mediana de 0,0128 y percentil 90 de 0,0646. La distribucion de codigos de cuantizacion incluye 173 matrices `fitq_q4k6`, 144 `fitq_q2k3p5` y 134 `fitq_q3k4p5`. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, ni si hubo RLHF o DPO). El paquete con DFlash2 incorpora un modelo borrador para decodificacion especulativa en el mismo archivo `.basalt`.

## Capacidades

- Generacion de texto y procesamiento de entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Razonamiento matematico: 10/10 en la evaluacion MATH reportada en la model card.
- Conocimiento general: 10/10 en MMLU en la evaluacion reportada.
- Generacion de codigo: 7/10 en LCB (LiveCodeBench) en la evaluacion reportada.
- Seguimiento de instrucciones: 9/10 en IFEval en la evaluacion reportada.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante el modelo borrador DFlash2 incluido en el paquete mayor.
- Edicion de rechazo "Heretic" (ablacion direccional) con 0,0% de rechazo medido en 40+40 pruebas (0,0% de respuestas daninas y 0,0% de sobre-rechazo efectivo).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 262.144 tokens permite procesar informes, contratos o articulos largos junto con figuras y tablas en una sola pasada, sin fragmentar el contenido.
- Asistente de codigo en local: con 7/10 en LCB y un rendimiento de 63,1 tok/s en generacion de codigo sobre dos GPU de 16 GB, es viable integrarlo en editores o flujos de revision de codigo en estaciones de trabajo sin acceso a la nube.
- Resolucion de problemas matematicos: la puntuacion de 10/10 en MATH lo hace apto para tutoria tecnica y verificacion de calculos en entornos educativos o de ingenieria.
- Atencion al cliente multi-turno: la ventana de 262K tokens y la velocidad de 29,6-44,0 tok/s en DGX Spark GB10 permiten mantener conversaciones largas con historial completo en un dispositivo de sobremesa.
- Procesamiento de imagenes tecnicas: al aceptar texto e imagen como entrada, puede describir diagramas, capturas de pantalla o esquemas en pipelines de documentacion y soporte.
- Despliegue en estaciones de trabajo con doble GPU de 16 GB: el paquete base de 14,62 GiB cabe en dos RTX 5070 Ti / RTX 5060 Ti de 16 GB y permite inferencia local con decodificacion especulativa activada usando el paquete DFlash2.
- Evaluacion de modelos sin filtros de rechazo: la edicion Heretic con 0,0% de rechazo resulta util en investigacion sobre seguridad, red teaming y estudios de alineacion donde se necesita medir el comportamiento sin negativas.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion propia del autor, n=40):

| Metrica | Resultado |
|---|---|
| PPL (modelo cuantizado) | 5,3442 |
| PPL (referencia BF16) | 5,3747 |
| KLD media | 0,0280 |
| KLD mediana | 0,0128 |
| KLD percentil 90 | 0,0646 |
| Conjunto uniforme 4K | 90,0% (36/40) |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| LCB | 7/10 |
| Rechazo (n=40+40) | 0,0% danino / 0,0% sobre-rechazo |
| Throughput, doble GPU 16 GB | 39,5 tok/s (prosa, s4) / 63,1 tok/s (codigo, s8) |
| Throughput, DGX Spark GB10 | 29,6 / 40,2 / 44,0 tok/s (s16), C8 74,4 tok/s, 933 pp/s |

No se han publicado resultados de benchmarks estandar comparativos (MMLU, HumanEval, GSM8K en formato oficial) en la informacion disponible; los datos anteriores proceden de la evaluacion propia del autor del paquete.

## Requisitos de hardware

- VRAM estimada: el paquete base ocupa 14,62 GiB (15,70 GB) y el paquete con DFlash2 ocupa 16,64 GiB (17,87 GB); a ello hay que sumar la memoria del contexto KV, que no se detalla en la informacion disponible.
- GPU recomendadas segun los tests registrados: NVIDIA GeForce RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB en Linux x86_64, y NVIDIA GB10 Grace Blackwell (DGX Spark, DGX OS 7, Ubuntu 24.04.4 LTS aarch64, kernel 6.17.0-1031-nvidia).
- Cabe en GPU de consumo: si, segun los tests registrados, en dos GPU de 16 GB (RTX 5070 Ti + RTX 5060 Ti) mediante reparto PCIe; no hay datos de una unica GPU de consumo.
- Opciones de despliegue: motor Basalt (unico motor soportado por el formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput registrados: 39,45 tok/s en prosa (s4) y 63,13 tok/s en codigo (s8) en doble GPU de 16 GB; en DGX Spark GB10, 29,6 / 40,2 / 44,0 tok/s con s16, 74,4 tok/s con C8 y 933 tokens de prompt por segundo.
- Requisito adicional: leer `AGENTS.md` del repositorio antes de la configuracion, segun indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT (este) | 27,36B | 262.144 | FITQ 2.0 3,5 bpw; 14,62 / 16,64 GiB | Apache 2.0 | Motor Basalt, decodificacion especulativa DFlash2 opcional |
| Umranz/Qwen3.8-27B-heretic | 27,36B | 262.144 | BF16 (modelo de partida) | no disponible | Modelo de referencia con edicion Heretic; mayor consumo de memoria |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw | 27,36B | 262.144 | FITQ 2.0 3,5 bpw | no disponible | Modelo base directo de este paquete, sin empaquetado `.basalt` |
| Otras variantes FITQ2 de la coleccion (p. ej. Inkling 2) | no disponible | no disponible | FITQ 2.0 | no disponible | Misma familia de cuantizacion de abliter8-ai; datos no detallados en la informacion disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "Heretic" elimina deliberadamente el comportamiento de rechazo (0,0% medido); esto implica que el modelo puede generar contenido danino sin negarse, lo que exige controles externos en cualquier despliegue en produccion.
- Los datos de evaluacion (MATH, MMLU, IFEval, LCB, rechazo) proceden del propio autor con muestras pequenas (n=40), por lo que su fiabilidad estadistica es limitada.
- El formato `.basalt` solo funciona con el motor Basalt; no hay constancia de compatibilidad con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- No se especifican los idiomas soportados ni el comportamiento multilingue.
- No se detalla la memoria adicional necesaria para el contexto KV a 262.144 tokens, lo que puede reducir drasticamente la ventana util en GPU de 16 GB.
- El repositorio pesa 56,2 GB en total porque contiene dos paquetes alternativos; descargar ambos desperdicia espacio, ya que comparten los mismos pesos.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Aunque la licencia del paquete es Apache 2.0, la licencia del modelo base `Umranz/Qwen3.8-27B-heretic` no figura en la informacion disponible; conviene verificarla antes de un uso comercial.
- Solo hay dos configuraciones de hardware con tests registrados (doble GPU de 16 GB y DGX Spark GB10); el rendimiento en otras plataformas es desconocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT
- Archivos de la revision `6a7f9f3df655`: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/tree/6a7f9f3df655d5077e6c75c3d6d8f013718311dc
- Modelo de partida (Umranz): https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2 (Qwen 3.8 e Inkling 2): https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- `card.json` y `AGENTS.md`: incluidos en el propio repositorio de Hugging Face

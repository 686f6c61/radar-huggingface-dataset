# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT es un empaquetado cuantizado en formato nativo `.basalt` del modelo Qwen3.8 27B Heretic, desarrollado por abliter8-ai a partir de la edicion de rechazo (ablacion direccional) realizada por Umranz sobre el Qwen3.8 27B original de Qwen. El modelo base cuenta con 27,36 mil millones de parametros, acepta texto e imagenes como entrada y dispone de una ventana de contexto de 262.144 tokens.

La relevancia de este repositorio reside en que comprime el modelo a una asignacion de 3,5 bits por peso (bpw) mediante la tecnica FITQ 2.0 Trellis Allocation, manteniendo una divergencia muy baja respecto a la referencia en BF16: perplejidad de 5,3442 frente a 5,3747 de la referencia, y KLD medio de 0,0280 sobre 400 matrices. Ademas, se distribuye en dos paquetes independientes, uno base de 15,70 GB y otro con modelo borrador DFlash2 de 17,87 GB para decodificacion especulativa, lo que permite ejecutar un modelo de 27B en configuraciones de dos GPU de 16 GB o en un DGX Spark GB10.

El modelo esta orientado a cargas de trabajo multimodales (image-text-to-text) y a escenarios de agentes, con soporte de decodificacion especulativa nativa y una tasa de rechazo medida del 0,0% sobre un conjunto de evaluacion de 40+40 consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (transformer hibrido) |
| Parametros totales | 27,36 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 Trellis Allocation a 3,5 bpw (codigos `fitq_q4k6`, `fitq_q2k3p5`, `fitq_q3k4p5`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt; dos paquetes: base y DFlash2) |
| Tamano en disco | 15,70 GB (base) / 17,87 GB (DFlash2); 33,56 GB combinados |
| Motor de inferencia | Basalt (`basalt-fitq2-7096f58500`) |
| Modalidad de entrada | Texto e imagen (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8 27B, una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion clasica, con 27,36 mil millones de parametros y una ventana de contexto de 262.144 tokens. Sobre ese modelo base, Umranz aplico una edicion de rechazo por ablacion direccional (Heretic), que elimina la tendencia a rechazar peticiones sin reentrenar los pesos. Posteriormente, abliter8-ai aplico la cuantizacion FITQ 2.0 con asignacion Trellis a 3,5 bpw sobre 400 matrices.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del empaquetado es la inclusion opcional de un modelo borrador DFlash2 en el mismo archivo `.basalt` para decodificacion especulativa, que acelera la generacion sin requerir un segundo archivo externo. Los datos de fidelidad de la cuantizacion son: perplejidad 5,3442 frente a 5,3747 de la referencia BF16, KLD medio 0,0280, KLD mediano 0,0128 y p90 0,0646.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto e imagenes como entrada (image-text-to-text).
- Razonamiento matematico: puntuacion de 10/10 en MATH segun la evaluacion del autor.
- Generacion y comprension de codigo: 7/10 en LiveCodeBench (LCB) segun la evaluacion del autor.
- Conocimiento general: 10/10 en MMLU segun la evaluacion del autor.
- Seguimiento de instrucciones: 9/10 en IFEval segun la evaluacion del autor.
- Decodificacion especulativa nativa mediante el modelo borrador DFlash2 incluido en el paquete mayor.
- Comportamiento sin rechazos: tasa de rechazo medida del 0,0% tanto en consultas daninas como en sobre-rechazo (conjunto de 40+40 consultas).
- Contexto largo de hasta 262.144 tokens para conversaciones multi-turno y documentos extensos.
- Soporte de tool calling, function calling y agentes: no disponible de forma explicita en la informacion proporcionada (la model card menciona `AGENTS.md`, pero no detalla capacidades de llamada a herramientas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de una sesion larga y adjuntar capturas o documentos como imagenes sin perder el hilo.
- Analisis de documentos con imagenes: al aceptar texto e imagen, es adecuado para extraer informacion de capturas de pantalla, facturas o diagramas y combinarla con texto en un mismo prompt.
- Generacion de codigo asistida: con 7/10 en LiveCodeBench y soporte de contexto largo, puede integrarse en editores o pipelines de revision de codigo donde se requiera leer varios archivos a la vez.
- Razonamiento matematico y resolucion de problemas: la puntuacion de 10/10 en MATH lo hace util para tutoria automatizada o generacion de soluciones paso a paso.
- Despliegue en hardware de consumo o estaciones compactas: al ocupar 15,70 GB en el paquete base, cabe en configuraciones de dos GPU de 16 GB o en un DGX Spark GB10, lo que permite ejecutar un modelo de 27B en equipos no servidor.
- Generacion de texto de alta velocidad en produccion: con el paquete DFlash2 y decodificacion especulativa se alcanzan 63,13 tok/s en codigo sobre dos GPU de 16 GB y 74,4 tok/s (C8) en DGX Spark GB10, adecuado para servicios interactivos.
- Evaluacion de modelos sin censura para investigacion: la edicion Heretic con 0,0% de rechazo permite estudiar el comportamiento del modelo en dominios sensibles sin sesgo de rechazo, siempre dentro de los limites legales aplicables.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 10/10 | Evaluacion del autor (uniforme 4K) |
| MATH | 10/10 | Evaluacion del autor (uniforme 4K) |
| LiveCodeBench (LCB) | 7/10 | Evaluacion del autor (uniforme 4K) |
| IFEval | 9/10 | Evaluacion del autor (uniforme 4K) |
| Total uniforme 4K | 90,0% (36/40) | 0 stalls |
| Rechazo (danino / sobre-rechazo) | 0,0% / 0,0% | n=40+40 |
| Perplejidad (PPL) | 5,3442 | Referencia BF16: 5,3747 |
| KLD medio | 0,0280 | 400 matrices |
| KLD mediano | 0,0128 | 400 matrices |
| KLD p90 | 0,0646 | 400 matrices |

Rendimiento medido en dos configuraciones:

| Dispositivo | Paquete | Velocidad |
|---|---|---|
| Dual RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB | DFlash2 | 39,45 tok/s (prosa, s4) / 63,13 tok/s (codigo, s8) |
| NVIDIA GB10 Grace Blackwell (DGX Spark) | DFlash2 | 29,6 / 40,2 / 44,0 tok/s (s16), 74,4 tok/s (C8), 933 pp/s prefill |

No se han publicado resultados de benchmarks independientes (MMLU estandar, HumanEval, GSM8K) en la informacion disponible; los datos anteriores proceden de la evaluacion propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,70 GB para el paquete base; 17,87 GB para el paquete con DFlash2.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB (dos GPU de 16 GB en PCIe), NVIDIA GB10 Grace Blackwell (DGX Spark). No se han registrado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en dos GPU de 16 GB (por ejemplo, dos RTX 5070 Ti o combinaciones de 16 GB); el paquete base de 15,70 GB podria ajustarse en una unica GPU de 16 GB, aunque no hay ejecuciones registradas para esa configuracion.
- Opciones de despliegue: motor Basalt (`basalt-fitq2-7096f58500`), con soporte nativo de decodificacion especulativa mediante DFlash2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: dual 16 GB con DFlash2, 39,45 tok/s en prosa y 63,13 tok/s en codigo; DGX Spark GB10 con DFlash2, 29,6 / 40,2 / 44,0 tok/s segun s16, 74,4 tok/s en C8 y 933 pp/s de prefill.
- Sistema operativo probado: Linux x86_64 y DGX OS 7 (Ubuntu 24.04.4 LTS aarch64, kernel 6.17.0-1031-nvidia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT (este) | 27,36 B | 262.144 | 3,5 bpw FITQ 2.0, formato `.basalt` | Apache 2.0 | Hugging Face, motor Basalt |
| Umranz/Qwen3.8-27B-heretic (modelo de partida) | 27,36 B | 262.144 | BF16 (referencia) | no disponible en la informacion | Hugging Face |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw (modelo base) | 27,36 B | 262.144 | 3,5 bpw FITQ 2.0 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada. La diferencia principal frente al modelo de partida es el formato y el tamano: BF16 frente a 3,5 bpw en `.basalt`, con una perdida de fidelidad medida de KLD medio 0,0280. Frente al repositorio base `Qwen3.8-27B-Heretic-FITQ2-3.5bpw`, este anade el empaquetado nativo para el motor Basalt y el paquete opcional con DFlash2 para decodificacion especulativa.

## Limitaciones y advertencias

- La edicion Heretic elimina el rechazo del modelo (0,0% medido), lo que implica que el modelo no filtrara contenido danino por si mismo; es responsabilidad del despliegue aplicar controles de seguridad externos.
- Los datos de evaluacion (MMLU 10/10, MATH 10/10, LCB 7/10, IFEval 9/10) son una muestra pequena de 40 items y proceden del propio autor, no de un benchmark independiente; deben interpretarse como indicativos, no como comparables con puntuaciones estandar de MMLU o HumanEval.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- La cuantizacion a 3,5 bpw introduce una divergencia medible respecto a BF16 (KLD medio 0,0280, p90 0,0646), que puede afectar a tareas sensibles a precision.
- El formato `.basalt` es especifico del motor Basalt; no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runners, lo que limita la portabilidad.
- No se dispone de informacion sobre idiomas soportados; el comportamiento multilingue no esta verificado.
- El repositorio ocupa 33,56 GB en disco pero contiene dos paquetes alternativos; descargar ambos es innecesario y desperdicia espacio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Qwen y la edicion Heretic anade un cambio de comportamiento que puede tener implicaciones legales o de politica de uso en segun que jurisdicciones.
- No hay ejecuciones registradas para el paquete base en ninguna configuracion de hardware, solo para el paquete DFlash2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT
- Archivos de la revision: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/tree/dbf6a364d1e00ace64c3dc2d6e37eeb723811f60
- Modelo de partida (Umranz): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Revision del modelo de partida: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2 Qwen 3.8 e Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Paquete base (`.basalt`, 14,62 GiB): https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/blob/dbf6a364d1e00ace64c3dc2d6e37eeb723811f60/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT.basalt
- Paquete con DFlash2 (`.dflash2.basalt`, 16,64 GiB): https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/blob/dbf6a364d1e00ace64c3dc2d6e37eeb723811f60/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT.dflash2.basalt
- Ficha `card.json`: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/blob/main/card.json
- Instrucciones de agentes (`AGENTS.md`): https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT/blob/main/AGENTS.md

# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G es un empaquetado en formato Basalt v3 de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de DeepSeek-V4.1-Flash-1214 en su variante abl iterada y cuantizada en GGUF, publicado por el usuario disillusioned a partir del repositorio de OrcaRouter. El paquete es solo texto: incluye tokenizador, plantilla de chat y una tabla Engram cuantizada en IQ4_NL de 110,6 GB, y omite los pesos de visión y DSpark del modelo original. El archivo único `.basalt` ocupa 227,55 GB y emplea precisión mixta con expertos enrutados en formatos IQ1_S, IQ1_M e IQ2_XXS.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran escala en hardware de consumo (una RTX 5090 de 32 GB con 64 GB de RAM y NVMe PCIe 5.0) mediante carga bajo demanda de expertos desde disco, con un presupuesto residente en memoria host de 8 a 28 GiB. El etiquetado "128G" se refiere al objetivo de memoria de OrcaRouter, no al tamaño del archivo en disco. El modelo está orientado a investigación y requiere salvaguardas adicionales por su comportamiento de rechazo reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) derivada de DeepSeek-V4.1-Flash-1214; formato Basalt v3 con tabla Engram IQ4_NL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados (no probado a longitud completa) |
| Tipos de cuantizacion | Precisión mixta: tabla Engram en IQ4_NL; expertos enrutados en IQ1_S, IQ1_M e IQ2_XXS; KV cache en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Basalt (.basalt, archivo único de 227,55 GB); convertido desde GGUF |

## Arquitectura y entrenamiento

El modelo es una variante MoE de DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de DeepSeek, en la versión abl iterada producida por OrcaRouter (que redujo el comportamiento de rechazo del modelo base). Sobre esa versión, disillusioned ha realizado una conversión a formato Basalt v3 con precisión mixta para ejecución con carga de expertos desde NVMe. El paquete conserva tokenizador y plantilla de chat, e incorpora una tabla Engram cuantizada en IQ4_NL de 110,6 GB; se han omitido los pesos de visión y DSpark.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable de este empaquetado es el esquema de colocación de memoria: en el arranque con presupuesto base de 8 GiB, se colocan 18,9 GiB de pesos en GPU, 7,9 GiB en RAM y 79,1 GiB de expertos quedan respaldados en NVMe para lectura bajo demanda. El motor Basalt 0.8.0 gestiona esta colocación y admite decodificación especulativa mediante prompt lookup (`--spec 8`).

## Capacidades

- Generación de texto en inglés y chino; el paquete es solo texto (sin visión ni audio).
- Razonamiento y generación de código, con benchmarks medidos en cargas de prosa, código y JSON estructurado.
- Modo de pensamiento desactivable (los benchmarks se midieron con "thinking off").
- Salida estructurada en JSON verificada con coincidencia exacta de arrays y tipos de campo.
- Decodificación especulativa mediante prompt lookup para solicitudes cortas.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidad multilingüe limitada a inglés y chino.

## Casos de uso

- Generación de código en local con GPU de consumo: el paquete alcanza 27-40 tok/s en decodificación de código sobre una RTX 5090 con 28 GiB de presupuesto residente, suficiente para asistentes de programación interactivos sin depender de la nube.
- Salida JSON estructurada para pipelines de datos: con prompt lookup y presupuesto de 28 GiB se midieron 75 tok/s y 5/5 aciertos en arrays JSON exactos, útil para extracción de campos y transformación de registros.
- Investigación sobre comportamiento de rechazo: al ser una versión abl iterada, permite estudiar cómo afecta la reducción de rechazos a la calidad y seguridad de las respuestas en tareas controladas.
- Despliegue en estaciones de trabajo con NVMe: el esquema de expertos bajo demanda (79,1 GiB en disco) permite servir un MoE de gran escala en equipos con 64 GB de RAM y una sola GPU de 32 GB.
- Procesamiento de documentos largos en inglés o chino: la ventana configurada de 131.072 tokens admite prefill de entradas extensas (se verificó una entrada de 5.015 tokens), aunque no se ha probado a longitud completa.
- Evaluación comparativa de cuantizaciones extremas: los formatos IQ1_S, IQ1_M e IQ2_XXS permiten medir el impacto de cuantizaciones agresivas en calidad y velocidad dentro de un mismo motor (Basalt 0.8.0).
- Prototipado de inferencia híbrida GPU/RAM/NVMe: sirve como caso de estudio de colocación de pesos y presupuestos residentes ajustables (24, 26 y 28 GiB) con métricas de TTFT y throughput.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con Basalt 0.8.0, un cliente, greedy decoding, semilla 42, KV en FP8 y thinking off. Throughput medido como mediana de la tasa de decodificación del cliente en cinco solicitudes de 128 tokens en streaming.

Línea base original con presupuesto residente de 8 GiB:

| Carga | Pruebas validas | Decode (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| Prosa | 5/5 | 30,32 [20,79–34,87] | 1,08 |
| Código | 5/5 | 27,16 [19,12–32,47] | 1,16 |

Solicitudes cortas con prompt lookup (ventana de 8 tokens):

| Presupuesto residente | Prosa (tok/s) | Código (tok/s) | JSON corto (tok/s) | JSON correctos |
|---|---:|---:|---:|---:|
| 24 GiB | 42,21 [27,68–50,09] | 39,52 [23,53–45,83] | 74,93 [28,71–83,89] | 5/5 |
| 26 GiB | 38,62 [27,24–42,87] | 34,47 [22,34–51,01] | 76,83 [27,80–88,16] | 4/5 |
| 28 GiB | 43,71 [28,67–47,00] | 40,42 [24,04–43,61] | 75,16 [28,68–96,70] | 5/5 |

Con 28 GiB, el TTFT mediano fue de 0,78 s en prosa, 1,11 s en código y 1,02 s en JSON. Las 45 transmisiones se completaron sin errores ni esperas del guard de RAM. El autor advierte que la línea base y el barrido se ejecutaron en sesiones separadas con distinta memoria disponible, por lo que no aíslan el efecto del presupuesto.

Verificación de humo: 2 solicitudes planificadas, 2 puntuadas, 2 superadas, 0 fallidas, con una entrada larga de 5.015 tokens. Los 12 checksums de sección Basalt pasaron.

## Requisitos de hardware

- VRAM: 18,9 GiB de pesos en GPU en el arranque con presupuesto base de 8 GiB; el resto se reparte entre RAM (7,9 GiB) y NVMe (79,1 GiB de expertos).
- Hardware probado: NVIDIA GeForce RTX 5090 de 32 GB (Blackwell, SM 120), 64 GB de RAM del sistema y SSD NVMe Samsung 9100 PRO de 2 TB sobre PCIe 5.0.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no hay datos para otras GPU de consumo.
- Requisitos de software: driver NVIDIA compatible, cuBLAS 13 y `uv`; el paquete se probó con la release oficial Basalt 0.8.0 sin compilación desde fuente.
- Despliegue: servidor Basalt (`./bin/basalt serve`) con opciones `--kv fp8`, `--max-context 131072`, `--resident-budget-gib` (8 a 28) y `--ram-reserve-mib 6144`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: 27-44 tok/s en prosa y código según presupuesto; hasta 75 tok/s en JSON corto con prompt lookup; TTFT de 0,78-1,16 s en las configuraciones medidas.
- El tamaño en disco del archivo único es de 227,55 GB, por lo que se requiere almacenamiento NVMe amplio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a características estructurales frente al origen del que deriva:

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G | Basalt (.basalt) | 227,55 GB en disco | 131.072 configurados | MIT | Solo texto; expertos en NVMe; probado en RTX 5090 |
| DeepSeek-V4.1-Flash-1214-abliterated-GGUF (OrcaRouter) | GGUF | no disponible | no disponible | no disponible | Modelo base del que se convierte este paquete; incluye pesos de visión y DSpark |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible | Modelo base sin abl iteración |

## Limitaciones y advertencias

- Modelo abl iterado: OrcaRouter redujo el comportamiento de rechazo, por lo que puede generar contenido dañino; el autor lo marca como uso de investigación y exige salvaguardas antes del despliegue.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo entrenado principalmente en inglés y chino, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado; la cuantización extrema de expertos (IQ1_S, IQ1_M, IQ2_XXS) puede degradar la fidelidad de las respuestas.
- Limitaciones de contexto: la ventana de 131.072 tokens está configurada pero no se ha probado a longitud completa; la verificación de humo solo cubrió una entrada de 5.015 tokens.
- Restricciones de licencia: licencia MIT en el paquete, pero el modelo base y la versión GGUF de origen tienen sus propias notas de uso que deben revisarse; el uso comercial requiere verificar la cadena de licencias.
- Solo texto: se omiten visión y DSpark, por lo que no hay capacidades multimodales.
- Dependencia de hardware: el rendimiento depende de la lectura de expertos desde NVMe; con menos memoria disponible, Basalt lee más expertos de disco y la latencia aumenta. El presupuesto residente debe bajarse si el motor reporta presión de memoria.
- Las mediciones de la línea base y del barrido de presupuestos se hicieron en sesiones separadas con distinta memoria disponible, por lo que no son directamente comparables.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G
- Modelo base GGUF (OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Notas de uso del modelo base: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Release Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.8.0/docs/platforms.md#release-archives
- Repositorio Basalt: https://github.com/jesdga95/basalt

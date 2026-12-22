# disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt es una cuantizacion empaquetada en formato Basalt del modelo orcarouter/Qwen4-35B-A3B-abliterated, una variante "abliterated" (con el comportamiento de rechazo reducido mediante edicion de pesos) de la familia Qwen4, con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos. La publica el usuario disillusioned el 17 de diciembre de 2026 y esta pensada para GPUs NVIDIA Blackwell, con expertos enrutados en MXFP8 (E4M3 con escala UE8M0 por cada 32 valores) y una tabla de embeddings n-gram en Q8_0.

El paquete se construye redondeando una sola vez desde los pesos BF16 de OrcaRouter (revision 4ef6fe6d) los expertos enrutados de las 40 capas (gate, up y down), sin calibracion. Frente al empaquetado previo con tabla Q8_0, la divergencia KL media respecto a BF16 baja de 0,0697 a 0,0448 y la concordancia top-1 sube de 93,55 % a 94,96 %. El precio es el tamano: 30,9 GiB de expertos frente a 16,9 GiB en los packs NVFP4, lo que en una tarjeta de 32 GB obliga a descargar expertos a memoria host y ralentiza la decodificacion entre un 31 % y un 44 %.

Es relevante porque documenta con cifras reproducibles el compromiso entre fidelidad numerica y rendimiento en inferencia MoE cuantizada, e incluye decodificacion especulativa con dos drafters (cabeza MTP de OrcaRouter y DFlash 2 de RadixArk), servidor compatible con las APIs de OpenAI y Anthropic, y soporte multimodal image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (40 capas), hyper-connections y torre de vision; decodificacion especulativa con drafter MTP o DFlash 2 |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (A3B, segun el identificador del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado con `--max-context 1048576` en las pruebas) |
| Tipos de cuantizacion | Expertos enrutados MXFP8 (E4M3, escala UE8M0 por 32 valores); tabla de embeddings n-gram Q8_0 (bloques de 32); proyecciones densas y cabeza de salida int8; hyper-connections FP8; KV cache NVFP4 o int8 en servido |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt`; repo de 59,7 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos con 40 capas de expertos enrutados, cada una con proyecciones gate, up y down. Ademas incluye hyper-connections (almacenadas en FP8 en este empaquetado), proyecciones densas y cabeza de salida en int8, una torre de vision heredada del modelo fuente y una tabla de embeddings n-gram por capa almacenada en Q8_0. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

El proceso de cuantizacion es puramente aritmetico: los expertos se redondean una unica vez desde BF16 a MXFP8 con redondeo al mas cercano y una escala de potencia de dos (UE8M0) por cada 32 valores, mediante el conversor de Basalt 0.8.0 (`tools/convert/convert.py --splice ... --experts-mxfp8 0-39`), sin calibracion. El resto de componentes es identico byte a byte al pack con tabla Q8_0. Para acelerar la generacion se emplean dos drafters de decodificacion especulativa: la cabeza MTP actualizada de OrcaRouter (revision e21b34a6) y DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2, que es el predeterminado. La salida greedy es identica bit a bit con cualquiera de los drafters o sin ellos, de modo que estos solo afectan a la velocidad.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La variante "abliterated" procede de la edicion de pesos del modelo de OrcaRouter, cuyo metodo y evaluaciones se remiten a la model card upstream.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo de pensamiento: el servidor separa el razonamiento en la respuesta y las etiquetas think estan soportadas.
- Generacion de codigo y tareas agenticas, segun los tags del modelo.
- Entrada multimodal image-text-to-text mediante la torre de vision incluida.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI (`/v1/chat/completions`) y de la API de mensajes de Anthropic.
- Razonamiento multi-paso y uso en agentes, con hasta 64 slots de peticion concurrentes en la configuracion probada.
- Contexto largo de hasta 1.048.576 tokens, con tabla n-gram leida bajo demanda desde disco (`--ple-io direct`, `--mmap-experts`).
- Decodificacion especulativa seleccionable (`--spec 8`, `--drafter mtp` o DFlash 2).
- Comportamiento de rechazo reducido por abliteration, orientado a red-teaming de IA.

## Casos de uso

- Red-teaming y evaluacion de seguridad de IA: el modelo, al tener el comportamiento de rechazo reducido, sirve para generar prompts adversarios y respuestas que permitan auditar filtros y politicas de otros sistemas, siempre con revision humana de las salidas.
- Atencion al cliente automatizada en ingles y chino: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno muy largas con historial completo y documentos adjuntos sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o llamadas a herramientas del entorno.
- Agentes multi-paso: los 64 slots concurrentes y la decodificacion especulativa lo hacen apto para orquestadores que lanzan varias subtareas en paralelo con contexto compartido.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios y combinarla con texto en la misma conversacion.
- Asistente de investigacion con contexto masivo: el modo de razonamiento separado permite auditar la cadena de pensamiento y usar el modelo sobre corpus extensos de hasta un millon de tokens.
- Prototipado local en estaciones Blackwell: con Basalt 0.8.0 y una RTX 5090 se puede servir el modelo con KV cache NVFP4 y DFlash 2 para pruebas de desarrollo sin infraestructura en la nube.

## Benchmarks y rendimiento

Fidelidad a BF16 medida con la suite de calidad de Basalt sobre 205.011 filas de tokens de asistente en 410 conversaciones (7 de las 417 superan el limite de 5.120 tokens), con `--kv int8 --spec 0 --max-context 5120`. Incertidumbres como errores estandar bootstrap sobre conversaciones.

| Metrica | Original (tabla IQ4_NL) | Tabla Q8_0 | MXFP8 + tabla Q8_0 |
|---|---:|---:|---:|
| Divergencia KL media respecto a BF16 | 0,0711 ± 0,0037 | 0,0697 ± 0,0036 | 0,0448 ± 0,0024 |
| Divergencia KL, percentil 99 | 1,135 | 1,121 | 0,722 |
| Concordancia top-1 con BF16 | 93,46 ± 0,27 % | 93,55 ± 0,27 % | 94,96 ± 0,21 % |
| Ratio de perplejidad respecto a BF16 | 1,0472 ± 0,0027 | 1,0466 ± 0,0026 | 1,0192 ± 0,0012 |

Resultados de tareas, medidos el 16 de diciembre de 2026 en una NVIDIA GeForce RTX 5090 (32 GB, 600 W, driver 621.40) bajo Windows 11 con Basalt 0.8.0, flags `--kv nvfp4 --max-context 1048576 --ple-io direct --mmap-experts --max-running 64 --spec 8` y razonamiento desactivado a temperatura 0:

| Tarea | Mejora del pack MXFP8 |
|---|---|
| MMLU-Pro | +3,4 puntos (p = 0,012) frente al pack con tabla Q8_0 |
| GPQA Diamond | +7,6 puntos (p = 0,053) frente al pack con tabla Q8_0; +13,7 puntos (p = 0,0007) frente al pack original |
| Conjuntos de seguridad | Sin cambios significativos |

Rendimiento en RTX 5090 con contexto de 1M tokens y 64 slots, frente a los expertos NVFP4: decodificacion entre 31 % y 44 % mas lenta, lectura de prompt largo un 66 % mas lenta y 32 peticiones concurrentes entre 62 % y 72 % mas lentas, porque los expertos dejan de caber en la tarjeta. Con los flags de servido, 1.910 de los 10.240 expertos enrutados permanecen en memoria host desde el inicio en una tarjeta de 32 GB, y hasta 4.261 cuando el contexto completo esta en uso. No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los expertos enrutados ocupan 30,9 GiB (frente a 16,9 GiB en los packs NVFP4); el repo completo pesa 59,7 GB. En una tarjeta de 32 GB no caben todos los expertos y parte se descarga a memoria host (`--mmap-experts`).
- GPU recomendadas: NVIDIA Blackwell. Una RTX PRO Blackwell de 48 GB o 96 GB deberia alojar todos los pesos en GPU, aunque el autor indica que no esta probado. En RTX 5090 (32 GB) funciona con descarga de expertos a host.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con las penalizaciones de velocidad descritas.
- Opciones de despliegue: servidor Basalt 0.8.0 (`bin\basalt.exe serve`), con binarios para Windows; expone la API de OpenAI y la API de mensajes de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Flags de servido probados: `--kv nvfp4 --max-context 1048576 --ple-io direct --mmap-experts --max-running 64 --spec 8`; `--drafter mtp` selecciona el drafter MTP en lugar de DFlash 2.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo las variaciones porcentuales frente a los packs NVFP4 indicadas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Expertos / formato | Licencia | Notas |
|---|---|---|---|---|---|
| disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt | 35B totales, 3B activos | 1.048.576 tokens | MXFP8, 30,9 GiB | Apache 2.0 | KL media 0,0448; top-1 94,96 %; mas lento en 32 GB |
| disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales, 3B activos | 1.048.576 tokens | NVFP4, 16,9 GiB | Apache 2.0 | Cabe mejor en 32 GB; decodificacion 31-44 % mas rapida |
| Pack original con tabla IQ4_NL | 35B totales, 3B activos | no disponible | IQ4_NL | Apache 2.0 | KL media 0,0711; top-1 93,46 % |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Referencia de fidelidad; sin cuantizar |

## Limitaciones y advertencias

- La abliteration reduce sustancialmente el comportamiento de rechazo: el modelo puede producir respuestas daninas o inexactas. Hay que revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad factual en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- En GPUs de 32 GB los expertos no caben completos y se descargan a memoria host, con perdidas de rendimiento de hasta el 72 % en concurrencia alta.
- El soporte en tarjetas Blackwell de 48 GB o 96 GB no ha sido medido por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una variante editada cuyas condiciones y evaluaciones se remiten a la model card upstream.
- El servido se ha probado solo con Basalt 0.8.0 en Windows; no hay datos de despliegue en Linux ni con otros motores de inferencia.
- Los benchmarks de tareas se midieron con un harness propio del autor, no con el protocolo de OrcaRouter, y con razonamiento desactivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Model card upstream (revision e21b34a6): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md
- Pack hermano NVFP4: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md

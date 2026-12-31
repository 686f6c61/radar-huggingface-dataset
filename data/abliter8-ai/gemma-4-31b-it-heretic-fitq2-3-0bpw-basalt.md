# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT

## Resumen

Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT es un paquete de pesos cuantizados del modelo Gemma 4 31B de Google, editado para eliminar mecanismos de rechazo (abliteracion direccional aplicada por pitcany) y redistribuido por abliter8-ai en el formato nativo del motor Basalt. El modelo base tiene 31.270 millones de parametros, acepta texto e imagenes como entrada y dispone de una ventana de contexto de 262.144 tokens.

La cuantizacion se realiza con FITQ 2.0 a 3,0 bits por peso (bpw) sobre 410 matrices de texto, lo que reduce el peso total a 15,41 GB (14,35 GiB) en un unico contenedor `.basalt`. El paquete incluye un drafter de decodificacion especulativa de 4 capas en `F8_E4M3`, lo que permite ejecutar un modelo de 31B en una GPU consumer de 16 GB de VRAM (RTX 5070 Ti) con velocidades medidas de 78,6 tok/s en generacion y 119,3 tok/s en prefilling.

Su relevancia actual radica en la combinacion de tres factores: un modelo de 31B con contexto de 256K, una cuantizacion agresiva que lo hace viable en hardware de consumo y una edicion de alineacion que elimina el rechazo en tareas potencialmente sensibles (2,5 % de rechazo segun el propio autor). Es un recurso orientado a investigadores que necesitan evaluar comportamiento post-abliteracion y a desarrolladores que quieren desplegar modelos grandes en GPUs de gama alta consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen de entrada); detalles internos no disponibles |
| Parametros totales | 31.270 millones (31,27B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo); ejecuciones registradas con 8.192 y 16.384 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,0 bpw (Trellis Allocation), codigos `fitq_q3k2p5` (213 matrices), `fitq_q4k6` (192), `fitq_q2k3p5` (80); drafter en `F8_E4M3`; KV cache en `fp8` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | apache-2.0 en el repositorio; el model card enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | Formato nativo `.basalt` (unico archivo de 14,35 GiB), con embeddings BF16 mapeados en RAM del host; no hay safetensors ni GGUF |
| Libreria | `basalt` (motor propio de abliter8-ai) |
| Tamano del repositorio | 15,4 GB (14,35 GiB) en 14 archivos |
| Pipeline | `image-text-to-text` |
| Modelo base | `abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw` (relacion: quantized); a su vez derivado de `pitcany/gemma-4-31B-it-heretic` (Gemma 4 31B it de Google con edicion Heretic) |
| Fecha de creacion / actualizacion | 2026-12-25 / 2026-12-29 |
| Descargas / likes | 606 / 2 |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B en su variante instruct (`it`), con capacidad multimodal de entrada texto e imagen y una ventana de contexto de 262.144 tokens. Sobre ese modelo, pitcany aplico una edicion Heretic de ablacion direccional que modifica las direcciones de activacion responsables del rechazo, tarea que se ejecuta antes de la cuantizacion de este paquete. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica del paquete es la cuantizacion FITQ 2.0 con asignacion Trellis: 410 matrices de texto se distribuyen en tres codigos de precision (`fitq_q3k2p5` en 213 matrices, `fitq_q4k6` en 192 y `fitq_q2k3p5` en 80), alcanzando una media de 3,0 bpw. Segun los datos del autor, el resultado tiene una perplejidad de 65,7550 frente a 60,2356 del modelo BF16 de referencia, un KLD medio de 0,3694, una mediana de 0,0577 y un percentil 90 de 0,7598. El contenedor `.basalt` mantiene los `token_embd` en BF16 (2,82 GB) mapeados en RAM del host y anade un drafter de decodificacion especulativa de 4 capas en `F8_E4M3`, activado con `--spec 8` y `--kv fp8`.

## Capacidades

- Generacion de texto y razonamiento en contexto: ventana nativa de 262.144 tokens, validada hasta 16.384 tokens con una prueba NIAH superada (`16K NIAH PASS`).
- Comprension multimodal de entrada: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto a texto; no se detalla la resolucion de imagen soportada.
- Generacion de codigo y matematicas: evaluado por el autor con LCB 8/10 y MATH 10/10.
- Seguimiento de instrucciones: IFEval 10/10 y MMLU 10/10 segun la evaluacion uniforme de 4K del autor.
- Decodificacion especulativa integrada: drafter de 4 capas `F8_E4M3` en el mismo contenedor, invocado con `--spec 8`.
- Comportamiento post-abliteracion: rechazo medido del 2,5 % en una evaluacion LLM-judge de n=40+40, con 2,5 % de sobre-rechazo y 0,0 % de degeneracion (etiquetado `effective` por el autor).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con contexto largo: el modelo mantiene conversaciones multi-turno sobre historiales extensos gracias a la ventana de 262.144 tokens, ejecutandose en una unica GPU de 16 GB con la cuantizacion de 3,0 bpw.
- Procesamiento de documentos con imagenes: al aceptar imagenes y texto, sirve para extraer informacion de facturas, formularios escaneados o capturas de pantalla y responder preguntas sobre ellos en una sola llamada.
- Evaluacion de seguridad de modelos abliterados: los investigadores pueden comparar el comportamiento de este modelo (2,5 % de rechazo) con el Gemma 4 31B original para medir el efecto de la ablacion direccional en politicas de contenido.
- Generacion de codigo en local: con 14,35 GiB de pesos, cabe en una RTX 5070 Ti de 16 GB y puede integrarse en un asistente de programacion local sin costes de API.
- Razonamiento matematico y analisis: las puntuaciones registradas (MATH 10/10, LCB 8/10) indican utilidad para resolver problemas estructurados y depurar logica.
- Inferencia batcheada multiusuario en una sola GPU: con `4K B=4` el autor mide 143,9 / 160,0 tok/s, lo que permite servir varios usuarios concurrentes con prompts de hasta 4.000 tokens en hardware de consumo.
- Recuperacion de informacion en contexto largo (RAG): la velocidad de 761 pp/s en NIAH a 16K y el contexto de 256K facilitan pasar documentos extensos completos al modelo sin trocear.
- Despliegue en dispositivos Grace Blackwell: el autor registra ejecuciones en un DGX Spark (GB10, 128 GB de memoria unificada) a 28,6 / 24,5 tok/s con `s8` y 59,1 tok/s con `C8`, util para entornos ARM64 de prototipado.

## Benchmarks y rendimiento

Evaluacion uniforme a 4K (puntuacion 95,0 %, 38 de 40) y rendimiento medido en los dos dispositivos probados:

| Metrica | Resultado |
|---|---|
| Evaluacion uniforme 4K | 95,0 % (38/40) |
| LCB | 8/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 10/10 |
| Bloqueos (stalls) | 0 |
| Rechazo LLM-judge (n=40+40) | 2,5 % dañino / 2,5 % sobre-rechazo / 0,0 % degeneracion |
| PPL del paquete vs referencia BF16 | 65,7550 vs 60,2356 |
| KLD medio / mediano / p90 | 0,3694 / 0,0577 / 0,7598 |
| RTX 5070 Ti, 16 GB, `s1` | 45,7 tok/s |
| RTX 5070 Ti, 16 GB, `s8` | 78,6 / 119,3 tok/s |
| RTX 5070 Ti, `4K B=4`, `s8` | 143,9 / 160,0 tok/s |
| RTX 5070 Ti, NIAH 16K | PASS, 761 pp/s |
| GB10 Spark, `s8` / `C8` | 28,6 / 24,5 tok/s / 59,1 tok/s |

No se han publicado en la informacion proporcionada resultados frente a otros modelos (MMLU completo, HumanEval, GSM8K u otros benchmarks estandar).

## Requisitos de hardware

- VRAM estimada: 14,3 GiB cargados en una RTX 5070 Ti de 16 GB con `--kv fp8 --spec 8`; los pesos descargados ocupan 14,35 GiB pero la cache de contexto y los buffers del motor anaden memoria adicional. Los embeddings BF16 (2,82 GB) viven en RAM del host mapeada.
- GPUs recomendadas: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7, `sm_120`) y NVIDIA GB10 Grace Blackwell Superchip (128 GB de memoria unificada) son los dos dispositivos registrados. Hardware no probado no implica que no sea compatible.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como la RTX 5070 Ti; no hay datos para tarjetas de 8 GB o 12 GB.
- Opciones de despliegue: exclusivamente el motor Basalt de abliter8-ai (build `basalt-fitq2-7096f58500` fue la utilizada). No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` no es GGUF ni safetensors.
- Latencia y throughput: 45,7 tok/s en `s1`, 78,6 / 119,3 tok/s con `s8`, 143,9 / 160,0 tok/s en `4K B=4` (RTX 5070 Ti); 28,6 / 24,5 tok/s en `s8` y 59,1 tok/s en `C8` sobre GB10.
- Prefilling: 761 pp/s en la prueba NIAH de 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT | 31,27B | 262.144 tokens | `.basalt` (14,35 GiB) | apache-2.0 (panel) / licencia Gemma 4 | 606 descargas, libreria `basalt` |
| pitcany/gemma-4-31B-it-heretic | 31,27B | 262.144 tokens | Pesos originales del edit Heretic | No disponible | Modelo de partida citado en la ficha |
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw | 31,27B | 262.144 tokens | FITQ2 sin empaquetar | No disponible | Repositorio padre de esta cuantizacion |
| Gemma 4 31B it original (Google) | 31,27B | 262.144 tokens | Pesos Google | Licencia Gemma 4 | No se detalla en la informacion disponible |

Las alternativas de la misma categoria (otros modelos abliterados de 31B, cuantizaciones GGUF de Gemma 4 o modelos multimodales de tamano comparable) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- La edicion Heretic suprime mecanismos de rechazo; el autor reporta solo un 2,5 % de rechazo ante prompts dañinos. El modelo puede producir contenido que el Gemma 4 original bloquearia, con implicaciones legales y de seguridad para su uso en produccion.
- La cuantizacion a 3,0 bpw degrada la calidad respecto al BF16: PPL 65,7550 frente a 60,2356 y KLD medio 0,3694 (p90 0,7598). El autor indica que un mayor bpw mejora el acuerdo con el modelo original a cambio de mas memoria.
- Riesgo de alucinacion no cuantificado: 0 bloqueos en 40 pruebas no equivale a fiabilidad en dominios abiertos.
- La licencia del repositorio figura como apache-2.0, pero el model card enlaza a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegar, ya que pueden existir obligaciones adicionales de la licencia Gemma.
- Compatibilidad de formato limitada: los pesos solo son consumibles por el motor Basalt; no existe version safetensors ni GGUF en la informacion disponible.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificarla.
- Los resultados de benchmarks provienen de evaluaciones del propio autor (grafo uniforme 4K y juez LLM), sin replicacion independiente.
- El tamano de descarga (14,35 GiB) no es el requisito de memoria completo: hay que sumar cache de contexto y buffers del motor, por lo que el margen en tarjetas de 16 GB es reducido con contextos muy largos.
- Hardware distinto de la RTX 5070 Ti y el GB10 no esta probado; en especial, no hay datos para GPUs de AMD, Apple Silicon u otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT
- Archivo de pesos (revision `620a6369a814`): https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT/blob/620a6369a81429b174dfc5ae3cbd4ad239001132/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT.basalt
- Listado de archivos de la revision: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT/tree/620a6369a81429b174dfc5ae3cbd4ad239001132
- Modelo de partida (Heretic): https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Modelo de partida (revision concreta): https://huggingface.co/pitcany/gemma-4-31B-it-heretic/tree/5d0f13cde1
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF

## Resumen
Inkling 2 Mini es un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por Thinking Machines, con aproximadamente 26.390 millones de parametros y una ventana de contexto configurada de 1.048.576 tokens. Acepta texto e imagenes como entrada, por lo que su pipeline declarado en el Hub es image-text-to-text.

Esta ficha corresponde a una exportacion cuantizada de terceros: `abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF`. El punto de partida es el build abliterado de 3MPER0RR (orientado a reducir rechazos), y sobre el se recipe el checkpoint FITQ 2.0 a 3,5 bits por peso en formato GGUF para el motor snapFIT sobre maquinas con Snapdragon X.

La relevancia de esta publicacion reside en el ahorro de memoria: un MoE de 26.390 millones de parametros empaquetado en 25,91 GiB permite despliegues locales con memoria unificada de 32 GB, convirtiendo una ventana de 1M de tokens en un escenario practico, aunque con las reservas de calidad que implica una cuantizacion de 3,5 bpw y una edicion abliterada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE en bucle (la card indica `inkling2_loop` y un total de 26,7B; el modelo base se describe como Mixture-of-Experts; la descripcion de la model card de abliter8-ai indica "looped-MoE") |
| Parametros totales | 26.070.385.152 (~26,07B segun metadatos del Hub; la model card citada indica 26,39B) |
| Parametros activos | 8 expertos enrutados de 128 por capa de expertos; numero de parametros activos no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (36.864 tokens en la ejecucion registrada) |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (padre); el GGUF exportado contiene 478 tensores F32 y 226 tensores Q8_0; descarga de 25,91 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF particionado en 8 shards (`inkling2_loop`), archivos con Git LFS |

## Arquitectura y entrenamiento
Inkling 2 Mini es un modelo de lenguaje con arquitectura mixture-of-experts: 128 expertos enrutados en cada capa de expertos, de los cuales se seleccionan 8 por token. La model card describe el checkpoint base como un MoE en bucle (looped-MoE) y asigna al export GGUF la arquitectura `inkling2_loop`. El modelo recibe texto e imagenes y su ventana esta configurada a 1.048.576 tokens.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre etapas de alineacion como RLHF o DPO. Tampoco se detalla en la informacion proporcionada si las tecnicas de decodificacion especulativa o atencion lineal forman parte del diseno. Si se documenta el pipeline de cuantizacion: partir del checkpoint BF16 abliterado de 3MPER0RR, aplicar FITQ 2.0 a 3,5 bpw y exportar a Q8_0 en GGUF, con verificacion greedy en CPU x86-64.

## Capacidades
- Generacion de texto conversacional en un pipeline declarado como image-text-to-text.
- Procesamiento conjunto de texto e imagenes (entrada multimodal en el pipeline; los detalles de soporte visual no estan disponibles).
- Razonamiento y verificacion aritmetica basica: la prueba greedy `"What is 37 + 25? Reply with only the number."` devuelve `62`.
- Ventana de contexto de 1.048.576 tokens configurados, adecuada para documentos y sesiones de muy largo alcance.
- Reduccion de rechazos por la edicion abliterada aplicada en el modelo base de 3MPER0RR.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo de razonamiento extendido (etiquetas think), audio u otras modalidades: no disponible en la informacion.

## Casos de uso
- Analisis de codigo y revision de repositorios completos: con 1.048.576 tokens de contexto configurados, el modelo puede cargar ficheros y arboles de dependencias en una sola pasada; conviene usar el contexto real validado (36.864 tokens en la ejecucion registrada) como referencia operativa.
- Asistente de documentacion tecnica: consumo de manuales extensos y continuidad de conversacion multi-turno gracias a la ventana larga, con un punto de despliegue en portatiles ARM.
- Clasificacion y enrutado de contenido con rechazos reducidos: la edicion abliterada encaja en tareas de moderacion asistida o clasificacion de textos sensibles donde el modelo original rechazaria la consulta; requiere revision humana.
- Prototipado en estaciones con Snapdragon X: el paquete GGUF de 25,91 GiB y el motor snapFIT permiten ejecucion local en dispositivos con 32 GB de memoria unificada, sin necesidad de GPU dedicada de gran VRAM.
- Extraccion de informacion sobre documentos largos: resumen y respuesta sobre actas, expedientes o informes de cientos de paginas, aprovechando la ventana configurada y la cuantizacion para contener el consumo de memoria.
- Inferencia asistida por imagenes (pipeline image-text-to-text): captura de pantalla a descripcion y respuesta contextual, siempre que se conozca su calidad real; los datos de soporte visual de este export no estan disponibles.
- Demo y evaluacion offline con integridad verificable: los shards y `measurements.json` estan fijados en `SHA256SUMS`, lo que permite auditorias reproducibles antes de servir el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de tipos MMLU, HumanEval o GSM8K en la informacion disponible. Los unicos datos cuantitativos facilitados son metricas de cuantizacion y una prueba funcional:

| Metrica | Valor |
|---|---|
| Perplejidad (FITQ 2.0, 3,5 bpw, padre) | 5,4853 |
| Perplejidad de referencia BF16 | 5,5891 |
| KLD medio (padre) | 0,0394 |
| KLD mediana (padre) | 0,0173 |
| KLD p90 (padre) | 0,0898 |
| Prueba greedy (37 + 25) | 62 (correcto) |
| Shards del GGUF exportado | 8 (`inkling2_loop`) |
| Tensiones F32 / Q8_0 | 478 / 226 |

## Requisitos de hardware
- VRAM o memoria unificada estimada: 25,91 GiB de pesos mas overhead de contexto y de ejecucion; el unico dispositivo registrado dispone de 32 GB de memoria unificada.
- GPU recomendadas: no disponibles. El build verificado se ejecuta sobre CPU ARMv8.6-A (Oryon) con kernels FITQ2 y compuerta Vulkan para la KV cache.
- Cabe en GPU de consumo: no hay datos; el objetivo declarado del repositorio es snapFIT sobre Snapdragon X, no GPU de escritorio.
- Dispositivo y motor registrados: Qualcomm Snapdragon X X1-26-100 Oryon, Ubuntu 26.04.1 LTS, kernel 7.2.2-jg1-memlat, `snapfit-build12-vk (llama.cpp 1.2.0-dev)`.
- Contexto usado en la ejecucion registrada: 36.864 tokens (frente a los 1.048.576 configurados).
- Opciones de despliegue: snapFIT; el export es GGUF, por lo que llama.cpp es la libreria declarada. No hay informacion sobre vLLM, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; solo consta una ejecucion grabada.
- Verificacion de carga en x86-64 CPU: superada, con los 8 shards cargados y la prueba greedy correcta.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | MoE | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Inkling 2 Mini FITQ 2.0 3,5 bpw (este) | 26,07B segun Hub | 1.048.576 | Si (8 de 128 expertos) | Apache 2.0 | GGUF 8 shards, 25,91 GiB | PPL 5,4853, KLD 0,0394, una ejecucion registrada |
| 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,7B segun su ficha | 1M | Si | no disponible en la informacion | BF16 | Origen de esta cuantizacion; edicion abliterada |
| Inkling 2 Mini original (Thinking Machines) | 26,39B | 1.048.576 | Si | no disponible en la informacion | Base no cuantizada | Referencia BF16 de perplejidad 5,5891 |
| Otras cuantizaciones FITQ 2.0 del mismo modelo | 26,39B | 1M | Si | Apache 2.0 | Coleccion FITQ2 de abliter8-ai | A mayor bpw, mayor consumo de memoria y mayor fidelidad al original |

## Limitaciones y advertencias
- La cuantizacion a 3,5 bpw introduce desviacion frente al BF16: KLD medio 0,0394 y p90 0,0898. Las metricas KLD se aplican al checkpoint padre, no al GGUF exportado, segun la propia card.
- El checkpoint es una edicion abliterada: el modelo puede producir contenido que el modelo original rechazaria. No hay evaluaciones de seguridad publicadas en la informacion disponible.
- El GGUF exportado no dispone de resultados de calidad verificados por benchmark; la unica prueba funcional es una suma aritmetica.
- Existe una discrepancia de cifras entre los metadatos del Hub (26.070.385.152 parametros) y la model card (26,39B / 26,7B); conviene no dar por fija ninguna de las dos sin consultar el checkpoint base.
- La card indica 1M de contexto configurado, pero la unica ejecucion registrada usa 36.864 tokens; el rendimiento a contextos muy largos no esta validado.
- El soporte multimodal esta declarado en los metadatos (image-text-to-text) pero no se documenta su uso en el export; no debe asumirse calidad visual sin pruebas propias.
- El despliegue verificado se limita a un dispositivo y un build de motor; el resto de plataformas esta sin probar, no descartado.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento concreto en castellano.
- Licencia Apache 2.0, por lo que el uso comercial esta permitido; debe comprobarse la licencia del checkpoint base de 3MPER0RR, no disponible en la informacion, y los derechos sobre los datos de entrenamiento.
- Los pesos se distribuyen con Git LFS en 8 shards; verifique `SHA256SUMS` antes de servir el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF
- Modelo base directo: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Origen abliterado: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/tree/2ec62abb06
- Coleccion FITQ2 (Qwen 3.8 e Inkling 2): https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Ficheros de la revision: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF/tree/2050e7419cc2e94f85b77d0fefad286dff19dbfa
- Guia de agentes del repositorio: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF/blob/main/AGENTS.md

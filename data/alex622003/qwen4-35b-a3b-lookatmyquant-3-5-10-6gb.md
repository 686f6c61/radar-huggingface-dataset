# Alex622003/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion extrema del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) publicada por el usuario Alex622003 bajo el ecosistema LookAtMyQuant. El checkpoint divide los pesos en una parte caliente residente en RAM (unos 3,5 GB en pico) y una parte fria almacenada en disco (15,62 GB) que se lee bajo demanda mediante `os.pread`, con el objetivo declarado de ejecutar el modelo dentro de un presupuesto de 8 GB de memoria en telefonos y portatiles.

La innovacion principal es el esquema de "flash-offload": las capas densas, la cabeza de salida y los expertos enrutados mas solicitados permanecen en memoria, mientras que los expertos frios se sirven desde ficheros alineados a 4.096 bytes con una cache LRU de 256 MB. El paquete incluye dos modos de enrutador conmutables (`stock` y `fast`) que intercambian precision por reduccion de trafico de lectura en disco, y una tabla n-gram/embedding de 7,07 GB con 100 millones de tokens que se consulta sin ocupar RAM.

El modelo es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware de consumo con un presupuesto de memoria muy ajustado, a costa de latencia dependiente del almacenamiento y de una precision inferior a la del modelo base. No obstante, se trata de un artefacto experimental: la libreria `trellis` y el runtime LookAtMyQuant son poco convencionales, no hay licencia declarada y el numero de descargas es cero en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), empaquetada en formato split con offload a disco |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | Hasta 32K evaluado en benchmarks; limite nativo no especificado en la informacion disponible |
| Tipos de cuantizacion | Distilacion 2-bit con cola de 2-3 bits; pesos calientes en 16-bit para normas y adaptadores rank-16 (~28 MB); tabla n-gram en formato propio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (capas empaquetadas, cabeza, embedding, steering, LUTs) y `.bin` alineados a 4.096 bytes para expertos frios; manifiesto `manifest.json` |
| Tamano en disco | 18,56 GB totales (15,62 GB frios + ~2,90 GB calientes + 0,256 GB cache LRU + ~0,45 GB KV y overhead) |
| RAM pico | 3,5 GB |
| Runtime | LookAtMyQuant (`lamq`), soporte MLX (Apple Silicon) y CUDA (NVIDIA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. Esta publicacion no reentrena el modelo: parte de los pesos destilados a 2 bits del checkpoint de 11,4 GB del mismo autor y los reorganiza en un formato split. Las capas densas, la cabeza de salida y los expertos mas calientes se empaquetan en `layer_XX_packed.safetensors`; los expertos frios se distribuyen en ficheros `layer_XX_cold.bin` con alineacion de 4.096 bytes y metadatos en `layer_XX_meta.json`.

La innovacion tecnica es el mecanismo de offload: los expertos frios se leen con `os.pread` (con paralelismo de 16 vias en la tabla n-gram de capa 1) y se cachean en una LRU de 256 MB. Se incluyen dos conjuntos de enrutadores en `steering.safetensors`: `stock`, que reproduce la precision del modelo destilado de 11,4 GB, y `fast`, que reduce el trafico de lectura por token de 141,0 MB a 59,3 MB (2,4x menos I/O) a cambio de perder precision. Ademas se incorpora una tabla n-gram/embedding de 100 millones de tokens (7,07 GB) que se consulta en streaming sin ocupar RAM, y una cola de 2-3 bits que segun el autor recupera +6,4 puntos porcentuales en recall factual sobre PopQA y SimpleQA sin coste adicional de memoria. No se documentan en la informacion disponible los datos de entrenamiento originales, el numero de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en ingles.
- Razonamiento matematico: resuelve problemas de competicion, MATH-500 nivel 5 y ecuaciones lineales.
- Razonamiento cientifico de nivel graduado.
- Razonamiento multi-salto sobre contextos largos (evaluado en el rango 8K-32K).
- Recuperacion factual mediante la tabla n-gram/embedding de 100 millones de tokens (PopQA, SimpleQA).
- Modo de razonamiento explicito activable con `thinking=True` en la API Python (etiquetas think).
- Decodificacion especulativa opcional con un drafter de 4 bits de 51,9 MB (1,87 tokens por paso de verificacion, sin perdida de calidad).
- Conmutacion instantanea entre modos de enrutador (`stock` y `fast`) en tiempo de ejecucion.
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 35B en telefonos de 8 GB: el split de 3,5 GB de RAM pico permite ejecutar el modelo en un smartphone de gama alta con almacenamiento rapido, algo inviable con los pesos completos.
- Asistente local en portatiles de 8 GB: el modelo cabe en un MacBook o portatil Windows con 8 GB de RAM, usando el disco como almacenamiento de expertos frios.
- Razonamiento matematico en movilidad: con el enrutador `stock` obtiene 97,01% en MATH-500 nivel 5 y 71,67% en matematicas de competicion, adecuado para tutoria o resolucion de problemas sin conexion.
- Recuperacion factual con presupuesto de memoria cero: la tabla n-gram de 100 millones de tokens se consulta en streaming, util para asistentes de preguntas y respuestas sobre dominios acotados (PopQA, SimpleQA).
- Prototipado de agentes multi-salto en contextos de 8K-32K: el modelo alcanza 100% en la prueba de multi-hop de ese rango con el enrutador `stock`, apropiado para pipelines de razonamiento encadenado en local.
- Despliegue en el borde con CUDA: en una H100 alcanza 157-163 tokens/s en decodificacion de un solo flujo, lo que permite servir el modelo en un servidor pequeno con GPU consumer o profesional.
- Investigacion sobre tecnicas de offload: el checkpoint sirve como banco de pruebas para estudiar el equilibrio entre precision, trafico de disco y latencia en arquitecturas MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor (263 elementos combinados):

| Benchmark | `stock` | `fast` |
|---|---:|---:|
| Matematicas de competicion (60) | 71,67% | 55,00% |
| MATH-500 nivel 5 (67) | 97,01% | 95,52% |
| Ciencia graduada (64) | 68,75% | 46,88% |
| Multi-hop 8K-32K (72) | 100,00% | 97,22% |
| Precision combinada (263) | 85,17% | 74,90% |
| Divergencia next-token 0-16K (nats/token) | 0,0922 | 0,1284 |
| Lectura de flash frio por token | 141,0 MB | 59,3 MB |

Velocidad de decodificacion (un solo flujo, suma de kernels y lecturas solapadas):

| Modo | H100 (tok/s) | Apple M5 Max (tok/s) | M5 Max + drafter 4 bits (tok/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa dentro de la propia familia LookAtMyQuant:

| Version | Memoria | Almacenamiento | Precision combinada | Divergencia |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3-13,5 GB split | 5,3 GB pico | 17,07 GB frios | 84,41% / 88,59% | 0,0813 / 0,0495 |
| 3,5-10,6 GB split (esta) | 3,5 GB pico | 15,62 GB frios | 85,17% / 74,90% | 0,0922 / 0,1284 |

## Requisitos de hardware

- RAM: 3,5 GB en pico para el modelo, mas ~0,45 GB de KV cache y overhead del runtime.
- Almacenamiento: 18,56 GB en disco, con lectura secuencial rapida (NVMe recomendado); la latencia depende del trafico de expertos frios (141 MB/token en `stock`, 59,3 MB/token en `fast`).
- GPU recomendadas: H100 para servidor (157-163 tok/s); Apple Silicon M5 Max para cliente (60-75 tok/s).
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs consumer NVIDIA; el runtime declara soporte CUDA pero las mediciones publicadas son sobre H100.
- Movil: disenado para telefonos de 8 GB de RAM con almacenamiento rapido.
- Despliegue: runtime propietario LookAtMyQuant (`lamq generate`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: dependiente del almacenamiento; el modo `fast` reduce el I/O 2,4x a costa de 10,27 puntos de precision combinada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Formato |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB | 35B (3B activos) | hasta 32K evaluado | 85,17% (stock) / 74,90% (fast) | no disponible | safetensors + bin split |
| Qwen4-35B-A3B-LookAtMyQuant-11.4GB | 35B (3B activos) | hasta 32K evaluado | 85,17% | no disponible | safetensors destilado 2-bit |
| Qwen4-35B-A3B-LookAtMyQuant-19.1GB | 35B (3B activos) | hasta 32K evaluado | 90,11% | no disponible | safetensors destilado |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Precision reducida: el modo `fast` cae al 74,90% combinado, con solo 46,88% en ciencia graduada; no es apto para tareas que exijan alta fidelidad.
- Dependencia del almacenamiento: el rendimiento depende de la velocidad de lectura de disco; en almacenamiento lento la latencia se degrada de forma severa.
- Idioma: solo ingles declarado; no hay soporte multilingue confirmado.
- Licencia no disponible: no se puede verificar el uso comercial; el modelo base Qwen4-35B-A3B tiene su propia licencia que debe consultarse por separado.
- Runtime no estandar: requiere la libreria `trellis`/LookAtMyQuant y no es compatible con ecosistemas convencionales como vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion: la cuantizacion a 2 bits y la tabla n-gram pueden introducir errores factuales; el autor reporta mejoras de recall pero no una garantia.
- Madurez: cero descargas y cero likes en el momento de la ficha; el artefacto es experimental y no hay validacion independiente.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Divergencia respecto al modelo completo: 0,0922 nats/token en `stock` y 0,1284 en `fast` en el rango 0-16K, lo que implica desviaciones acumuladas en generaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Alex622003/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de 11,4 GB del que deriva: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Checkpoint de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Checkpoint de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant

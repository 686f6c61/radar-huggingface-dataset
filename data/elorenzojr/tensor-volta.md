# Elorenzojr/Tensor-Volta

## Resumen

Tensor Volta es un motor de inferencia para tarjetas NVIDIA Tesla V100 (arquitectura Volta, SM 70) desarrollado por Tensor Games y publicado como fork independiente de llama.cpp. No incluye pesos de modelo: es una distribución de código fuente (identificador de build `volta-v1.0`) que aplica un parche de 76 ficheros y unas 15.900 líneas añadidas sobre llama.cpp, con el objetivo de recuperar el rendimiento perdido en una GPU de 2017 que el software de inferencia actual trata como hardware de segunda clase.

El proyecto se desarrollo y valido sobre `Qwen4-35B-A3B` en cuatro Tesla V100-PCIE-16GB repartidas en dos equipos conectados por Ethernet de 10 Gbit, con cuantizacion Q6_K y caché KV en q8_0. Los resultados publicados muestran mejoras sustanciales frente a llama.cpp stock `b12974`: la lectura de un prompt de 94.000 tokens pasa de 319 tok/s a 4.541 tok/s, y la generacion en un chat de aproximadamente 1 millón de tokens pasa de 57,6 tok/s a 89,4 tok/s.

Su relevancia actual es de nicho pero clara: permite extraer rendimiento util de flotas de V100 de segunda mano (unos 900 GB/s de HBM2 y tensor cores reales) para cargas de contexto largo y multi-GPU RPC, sin necesidad de migrar a Turing o Ampere. La licencia es MIT y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche y motor de inferencia sobre llama.cpp para GPU Volta (SM 70); no es un modelo de pesos |
| Parametros totales | No aplica (no incluye pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | Hasta 8 slots de 1.048.576 tokens con el gestor de contexto compartido; stores NVMe de chat de ~14,5 GB por chat de 1M de tokens |
| Tipos de cuantizacion | Soporte de pesos NVFP4, MXFP4, FP8 (E4M3) y BF16 en tensor cores Volta; probado con Q6_K en el modelo de referencia y caché KV q8_0 |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | GGUF (cargados via llama.cpp); distribucion en codigo fuente, sin binarios ni pesos |

## Arquitectura y entrenamiento

Tensor Volta no es un modelo entrenado, sino un fork de llama.cpp que sustituye los caminos de fallback lentos de Volta por kernels CUDA propios. Los kernels añadidos incluyen attention de prompt y attention de decodificacion dispersa con acumulacion en F32, productos de mezcla de expertos en Q6_K sobre tensor cores, la cadena de indexado y seleccion de Qwen4, mezcla inversa de hiper-conexiones fusionada y pasos de generacion fusionados. Adicionalmente implementa rutas de formatos de peso NVFP4, MXFP4, FP8 (E4M3) y BF16 sobre tensor cores.

La parte de gestion de memoria y contexto es igualmente central: una piscina de memoria de tarjeta compartida entre todos los chats, confirmada pagina a pagina; una caché KV por bloques bajo demanda que permite generar mientras la mayor parte de filas K/V residen en un disco NVMe; swapping de contexto NVMe con escritura directa y guardado incremental; y planificacion paralela con grupos de streams por chat y solapamiento del trabajo MTP con la decodificacion principal. El soporte multi-GPU RPC añade un pipeline asincrono entre maquinas, respuestas con dos canales etiquetados, copias tarjeta a tarjeta en cola y lecturas de bloques en streaming.

El trabajo sobre attention, seleccion, hiper-conexiones y caché por bloques es especifico de la arquitectura `qwen4exp` (Qwen4-35B-A3B). Los kernels de formato de peso son aplicables a cualquier modelo que use esos formatos; el autor midio beneficios en Spark-X2.6 4B FP8 y Granite 4.0 H BF16. El proyecto se apoya en llama.cpp para carga de modelos, GGUF, backends CUDA y RPC, servidor, grafo de Qwen4, decodificacion especulativa MTP y el gather original de sparse flash-attention.

## Capacidades

- Inferencia de LLM en GPU Volta con kernels CUDA especificos para prompt attention y decode attention disperso.
- Mezcla de expertos (MoE) optimizada: productos Q6_K en tensor cores para los expertos.
- Decodificacion especulativa MTP proporcionada por llama.cpp, con el trabajo MTP solapado con la decodificacion principal.
- Cadenas de indexado y seleccion propias de la arquitectura `qwen4exp` (Qwen4-35B-A3B).
- Gestion de contexto de hasta ocho slots de 1.048.576 tokens sobre memoria de tarjeta compartida.
- Caché KV bajo demanda con residencia parcial en NVMe, para chats de ~1M de tokens.
- Guardado y restauracion incremental de contexto en NVMe con I/O directo (escrituras solo de lo modificado).
- Multi-GPU y multi-maquina mediante RPC asincrono con pipeline entre equipos.
- Planificacion paralela de varios chats con grupos de streams por chat y reparto justo entre lectura (prompt) y generacion.
- Soporte de formatos de peso NVFP4, MXFP4, FP8 (E4M3) y BF16 sobre tensor cores.
- El autor no documenta tool calling, function calling, capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Recuperacion de valor en parques de V100 existentes: equipos con Tesla V100-PCIE-16GB pueden ejecutar modelos actuales con kernels nativos en lugar de los fallbacks lentos de llama.cpp estandar, tal como demuestran las mediciones publicadas.
- Servicio de chat con contexto muy largo: con slots de 1.048.576 tokens y hasta ocho slots simultaneos, adecuado para asistentes sobre documentacion o repositorios extensos donde el contexto completo cabe en un solo chat.
- Analisis de documentos masivos con memoria limitada: la caché KV por bloques permite generar aunque la mayoria de filas K/V esten en NVMe, de modo que un chat de un millon de tokens no exige 16 GB de VRAM dedicados a K/V.
- Persistencia y reanudacion de sesiones largas: el guardado incremental en NVMe reduce el tiempo de persistir un chat de 1M de tokens de 17,8-21,0 s a 0,19-0,28 s, util para pausar y reanudar conversaciones entre reinicios.
- Inferencia multi-GPU entre dos maquinas: el pipeline RPC asincrono con respuesta de dos canales y copias en cola permite repartir Qwen4-35B-A3B en Q6_K entre cuatro V100 de dos equipos conectados por Ethernet de 10 Gbit.
- Atencion paralela a varios usuarios con contextos de ~1M de tokens: el autor reporta 44,2 + 46,8 tok/s con dos chats concurrentes y 109,7 tok/s agregados con cuatro chats, gracias a los grupos de streams por chat y al reparto justo de lectura y generacion.
- Evaluacion de modelos en formato FP8, BF16, NVFP4 o MXFP4 sobre Volta: los kernels de peso se aplican a cualquier modelo que use esos formatos, con mejoras medidas en Spark-X2.6 4B FP8 y Granite 4.0 H BF16.

## Benchmarks y rendimiento

Mediciones publicadas por el autor: cuatro Tesla V100-PCIE-16GB en dos maquinas, Qwen4-35B-A3B en Q6_K, caché KV q8_0. Las dos cifras "antes" corresponden a la configuracion del autor con llama.cpp stock `b12974`, que ademas llevaba el flag `-ot` que desactivaba el pipeline parallelism; los cambios posteriores de tamano de batch forman parte de la cifra "despues".

| Medicion | Antes | Con Tensor Volta |
|---|---|---|
| Lectura de un prompt de 94k tokens | 319 tok/s | 4.541 tok/s |
| Generacion, un chat corto | 65,9 tok/s | ~123-131 tok/s |
| Generacion, un chat de ~1M tokens | 57,6 tok/s (checkpoint propio 40) | 89,4 tok/s |
| Dos chats de ~1M tokens generando a la vez | El segundo esperaba | 44,2 + 46,8 tok/s |
| Cuatro chats de ~1M tokens generando a la vez | No posible | 109,7 tok/s (suma de los cuatro) |
| Reguardar un chat aparcado de 1M de tokens | 17,8-21,0 s | 0,19-0,28 s |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el repositorio incluye comprobaciones de velocidad y precision por kernel en `benchmarks/`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma general; las pruebas se hicieron con cuatro Tesla V100-PCIE-16GB (64 GB en total) para Qwen4-35B-A3B en Q6_K con caché KV q8_0.
- GPU recomendadas: Tesla V100-PCIE-16GB (`sm_70`), tarjeta desarrollada, probada y usada por el autor. Otras Volta (V100 SXM2, V100 32 GB, Titan V) comparten arquitectura pero no han sido probadas.
- Turing y posteriores: los kernels Volta se desactivan solos y corren los kernels stock, mientras siguen activos los cambios de planificador, servidor y RPC; no probado.
- Pascal (Tesla P100): no soportada en esta version; el autor remite a Tensor Pascal.
- AMD, Intel y Apple: no soportados en esta version; el autor remite a Tensor Vega para Radeon RX Vega.
- Software: Linux x86-64 (desarrollado sobre Ubuntu 24.04), driver NVIDIA serie 580 (probado 580.178.04, ultima rama que soporta Volta), CUDA 12.x (probado 12.0.140 con GCC 12.4). CUDA 13 elimino Volta y no puede compilar este proyecto.
- Almacenamiento para stores NVMe: sistema de ficheros ext4 local con soporte `O_DIRECT` y espacio libre, unos 14,5 GB por chat de 1M de tokens.
- Opciones de despliegue: build desde fuente del arbol `volta-v1.0-src.tar.gz` o aplicando `patches/volta-v1.0.patch` sobre llama.cpp en el commit `72a780e6a6b5e64aee96379f67765760003d7948`; el servidor y el backend RPC de llama.cpp siguen siendo la via de servicio.
- Latencia y throughput estimados: los valores de la tabla de benchmarks anteriores.

## Comparativa con modelos similares

| Proyecto | Hardware objetivo | Base | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor Volta | Tesla V100 (SM 70) | Fork de llama.cpp, parche de 76 ficheros / ~15.900 lineas | 4.541 tok/s en prompt de 94k; 89,4 tok/s en chat de ~1M de tokens; 109,7 tok/s agregados en cuatro chats | MIT | Codigo fuente en Hugging Face, build `volta-v1.0` |
| llama.cpp stock `b12974` | Multiples backends CUDA, incluido Volta con fallbacks | Codigo base de llama.cpp | 319 tok/s en prompt de 94k; 57,6 tok/s en chat de ~1M de tokens segun la medicion del autor | MIT | Publico en GitHub |
| Tensor Pascal | Tesla P100 (Pascal) | Proyecto hermano del mismo autor | No disponible | No disponible en la informacion proporcionada | Hugging Face (Elorenzojr/Tensor-Pascal) |
| Tensor Vega | AMD Radeon RX Vega | Proyecto hermano del mismo autor | No disponible | No disponible en la informacion proporcionada | Hugging Face (Elorenzojr/Tensor-Vega) |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni binarios, solo codigo fuente; hay que compilarlo y descargar el modelo aparte.
- El trabajo de attention, seleccion, hiper-conexiones y caché por bloques es especifico de la arquitectura `qwen4exp` (Qwen4-35B-A3B); en otros grafos de modelo solo aplican los kernels de formato de peso y las mejoras de planificador, servidor y RPC.
- Solo Linux x86-64, CUDA 12.x y driver NVIDIA serie 580; CUDA 13 no funciona con Volta. No hay soporte para AMD, Intel, Apple ni Pascal en esta version.
- Solo probado en Tesla V100-PCIE-16GB; V100 SXM2, V100 32 GB, Titan V, Turing y posteriores no se han probado.
- Fork independiente: no esta afiliado ni respaldado por el proyecto llama.cpp, NVIDIA ni Qwen, y los problemas no deben reportarse aguas arriba.
- La comparacion "antes/despues" del autor esta sesgada por su propia configuracion ("`-ot`" desactivaba el pipeline parallelism y los cambios de batch size se incluyen en el resultado "despues"), por lo que las cifras no son una comparacion limpia contra llama.cpp optimizado.
- El requisito de NVMe con `O_DIRECT` y unos 14,5 GB libres por chat de un millon de tokens condiciona el despliegue de contexto largo.
- Sesgos, riesgo de alucinacion y calidad linguistica: no disponibles; dependen enteramente del modelo que se cargue sobre el motor.
- Uso comercial: permitido por la licencia MIT, sin garantias ni condiciones adicionales declaradas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Volta
- Codigo fuente completo: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/volta-v1.0-src.tar.gz
- Parche contra upstream: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/patches/volta-v1.0.patch
- Arbol de ficheros fuente: https://huggingface.co/Elorenzojr/Tensor-Volta/tree/main/source
- Comprobaciones por kernel: https://huggingface.co/Elorenzojr/Tensor-Volta/tree/main/benchmarks
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/SHA256SUMS
- Documentacion de rendimiento: docs/PERFORMANCE.md (en el repositorio)
- Documentacion de contribuciones: docs/CONTRIBUTIONS.md (en el repositorio)
- Proyecto Tensor Games: https://arcade.tensorgames.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Proyecto hermano para Pascal: https://huggingface.co/Elorenzojr/Tensor-Pascal
- Proyecto hermano para Vega: https://huggingface.co/Elorenzojr/Tensor-Vega

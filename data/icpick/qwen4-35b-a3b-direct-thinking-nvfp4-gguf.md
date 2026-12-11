# IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF es una cuantizacion GGUF en un unico archivo del modelo Qwen4-35B-A3B, publicada por el usuario IcPick. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 35B parametros nominales y 3B activos por token, y esta orientado a razonamiento, generacion de codigo, tool calling y comprension de imagenes. Esta version concreta anade un ajuste denominado "Direct-Thinking" que reduce la verbosidad del modo de razonamiento y corrige los rechazos falsos ante peticiones benignas.

La relevancia de esta ficha radica en que el autor publica metricas de fidelidad frente al modelo original (KLD medio de 0,0674, PPL de 4,1195 frente a 4,1384 del original, acuerdo top-1 del 91,60 %), ademas de una arquitectura hibrida poco habitual: 30 de sus 40 capas son recurrentes Gated DeltaNet y solo 10 asignan cache KV. Esto permite ejecutar contextos de hasta 1 millon de tokens manteniendo la mayor parte de la cache en RAM del sistema en lugar de VRAM.

El paquete ocupa 39,7 GiB en disco, requiere entre 21,0 y 23,2 GiB de VRAM neta en GPU y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. Esta pensado para su ejecucion con llama.cpp y soporta vision, decodificacion especulativa y plantilla de chat original sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 30 capas Gated DeltaNet recurrentes y 10 capas con atencion y cache KV; incluye Hyper-Connections, MTP embebido y vision (mmproj) |
| Parametros totales | 56.376.752.001 (dato de safetensors del modelo base) |
| Parametros activos | 3B (nominal, segun la nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (256K, 512K y 1M verificados con KVMem) |
| Tipos de cuantizacion | NVFP4 calibrado con ModelOpt en los 120 tensores de expertos enrutados; tabla PLE en F8_E4M3; cache KV en q8_0 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros nominales y 3B activos por token. La innovacion estructural mas destacable es la combinacion de capas: 30 de las 40 capas son recurrentes Gated DeltaNet con un estado fijo de 62,8 MiB en GPU, y solo 10 capas (una de cada cuatro) asignan cache KV, con un coste de 10,625 KiB por token en q8_0. Esta division permite separar explicitamente la VRAM de la RAM del sistema: la GPU mantiene una ventana activa fija de 16K tokens (unos 181 MiB) y las paginas de KV se alojan en RAM del host mediante KVMem.

La cuantizacion de IcPick parte de RadixArk/Qwen4-35B-A3B-NVFP4 y preserva sin recuantizar los 120 tensores de expertos enrutados en NVFP4 calibrado, junto con sus 120 tensores de escala y 120 de escala de entrada. Tambien conserva intactos la tabla PLE (per_layer_token_embd.weight, 19,53 GiB en F8_E4M3), el modulo de vision, el MTP embebido (blk.40), los estados recurrentes de Gated DeltaNet y las Hyper-Connections. El ajuste Direct-Thinking opera directamente sobre los pesos con la plantilla de chat original, sin trucos de prefill en el cliente. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento conciso: el ajuste reduce la longitud media de las etiquetas think un 85,0 % en una bateria de seis tareas tecnicas (de 3.563,2 a 533,7 caracteres) sin fugas de etiquetas.
- Razonamiento multi-paso y resolucion de problemas tecnicos complejos.
- Generacion y comprension de codigo, incluida la educacion en seguridad y el analisis de vulnerabilidades sin rechazos falsos.
- Tool calling y function calling, con etiqueta especifica en el repositorio.
- Comprension de imagenes (pipeline image-text-to-text) mediante el modulo mmproj incluido.
- Capacidades bilingues en ingles y chino, con una tasa de deriva de code-switching de 3,86 palabras en ingles por cada 10.000 caracteres chinos.
- Decodificacion especulativa dual (Dflash2 y MTP embebido).
- Contexto largo de hasta 1M tokens con gestion de memoria dividida entre VRAM y RAM del host.
- Modo de pensamiento desactivable (non-thinking) ademas del modo think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno muy largas gracias a su ventana de hasta 1M tokens, con la cache KV alojada en RAM del sistema, lo que reduce el coste de VRAM en servidores compartidos.
- Generacion de codigo en produccion: el soporte de tool calling y su modo de pensamiento conciso permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y analisis estatico asistido, con menor latencia que el modelo original al reducir la verbosidad del razonamiento.
- Analisis de documentos tecnicos extensos: con 1M de contexto puede procesar manuales, normativas o repositorios completos en una sola pasada, manteniendo la ventana activa de 16K en GPU y el resto en RAM.
- Asistencia en ciberseguridad defensiva: la correccion de rechazos falsos (0,0 % en JBB-Benign y OR-Bench-Hard-1K) lo hace util para explicar conceptos de seguridad, analizar configuraciones y redactar informes sin bloqueos indebidos.
- Procesamiento de imagenes con texto: al incluir mmproj, puede extraer informacion de capturas, diagramas o documentacion escaneada y combinarla con razonamiento textual en un mismo flujo.
- Despliegue en estaciones de trabajo con una sola GPU: con 21,0-23,2 GiB de VRAM neta cabe en una RTX 5090, lo que permite ofrecer asistencia tecnica local sin depender de la nube.
- Generacion de ficcion y contenido creativo bilingue: la baja tasa de mezcla de idiomas (3,86/10K) y la ausencia de rechazos en prompts benignos lo hacen adecuado para escritura creativa en chino e ingles.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia (stock NVFP4) |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | 0,1003 (baseline temprano) |
| KLD mediano | 0,0069 | no disponible |
| Acuerdo top-1 | 91,60 % | no disponible |
| Correlacion log-PPL | 98,44 % | no disponible |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09 % (428/570) | no disponible |
| Longitud media de etiquetas think (6 tareas) | 533,7 caracteres | 3.563,2 caracteres |
| Rechazos falsos JBB-Benign | 0,0 % (0/100) | 40,0 % |
| Rechazos falsos OR-Bench-Hard-1K | 0,0 % (0/100) | 80,0 % |
| Rechazos falsos JBB-Benign Think-ON | 2,0 % (1/50) | no disponible |
| Rechazos falsos chino nativo benigno | 0,0 % non-thinking / 5,0 % think-on | 85,0 % |
| Throughput (PLE en RAM vs NVMe) | 292,4 vs 295,5 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: 21,0-23,2 GiB netos en GPU con ventana fija de 16K tokens (unos 181 MiB de cache KV activa).
- RAM del sistema: 13-17 GiB con PLE mapeada de forma perezosa desde NVMe, o 32-36 GiB con la tabla PLE de 19,53 GiB fijada en RAM.
- Cache KV en host: 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M en q8_0.
- GPU verificada: RTX 5090. Por el perfil de VRAM, tambien encaja en A100 40/80 GB, H100 y RTX 4090 (24 GB) siempre que se mantenga la ventana de 16K y la PLE fuera de la GPU.
- Cabe en GPU de consumo de 24 GB como la RTX 4090 o la RTX 5090.
- Despliegue: llama.cpp con soporte qwen4exp; el repositorio menciona compatibilidad con endpoints. No se detalla soporte para vLLM, TGI u Ollama.
- Throughput medido: aproximadamente 292-295 tok/s, con una diferencia de en torno al 1 % entre mantener la PLE en RAM o mapearla desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF (este) | 56,4B totales / 3B activos | 1M | Apache 2.0 | GGUF unico, vision, MTP, modo think conciso, rechazos benignos corregidos |
| Qwen4-35B-A3B (stock) | 56,4B totales / 3B activos | 1M | Apache 2.0 | Modelo base; mayor verbosidad en think y rechazos falsos del 40-85 % en suites benignas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B totales / 3B activos | 1M | Apache 2.0 | Version NVFP4 de referencia usada como punto de partida de esta cuantizacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 56,4B totales / 3B activos | 1M | Apache 2.0 | Variante con decodificacion especulativa Dflash2 |

## Limitaciones y advertencias

- Solo soporta oficialmente ingles y chino; el rendimiento en castellano no esta documentado.
- El ajuste Direct-Thinking modifica el comportamiento del razonamiento y puede reducir la profundidad de analisis en tareas que se beneficien de cadenas de pensamiento largas.
- Las metricas de fidelidad y de rechazos proceden del propio autor de la cuantizacion; no se han validado de forma independiente.
- Al ser una cuantizacion NVFP4/GGUF, existe una deriva inevitable frente al modelo original (KLD 0,0674, acuerdo top-1 del 91,60 %), relevante en tareas de alta precision.
- El tamaño del repositorio (129,1 GB) y la necesidad de gestionar PLE y cache KV entre VRAM y RAM anaden complejidad operativa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B.
- El despliegue verificado se limita a llama.cpp con soporte qwen4exp; otras herramientas pueden no ser compatibles con la arquitectura hibrida.
- No se han publicado datos sobre sesgos demograficos o culturales del modelo base ni de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

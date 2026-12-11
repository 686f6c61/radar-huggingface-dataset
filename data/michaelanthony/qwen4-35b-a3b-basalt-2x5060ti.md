# MichaelAnthony/qwen4-35b-a3b-basalt-2x5060ti

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi la denominacion A3B). Este repositorio concreto, publicado por el usuario MichaelAnthony, no contiene los pesos originales en BF16, sino una configuracion de servicio optimizada y medida para ejecutar el modelo sobre dos tarjetas NVIDIA RTX 5060 Ti de 16 GB mediante el motor de inferencia Basalt v0.7.3. El pack de pesos asociado es una cuantizacion NVFP4 calibrada, distribuida en un archivo `.basalt` de aproximadamente 34,4 GB.

El modelo emplea una arquitectura hibrida con 40 capas: 30 capas de tipo gated delta-net y 10 capas de atencion dispersa QSA con indexador, 256 expertos enrutados por capa con top-8 mas un experto compartido, hyper-connections y una tabla de embeddings n-gram PLE. Su contexto nativo alcanza 1.048.576 tokens, aunque esta configuracion sirve 131.072. Incorpora ademas un cabezal de decodificacion especulativa MTP (multi-token prediction) y un drafter RadixArk DFlash 2, ambos incluidos en el pack.

La relevancia de este repositorio es practica: documenta con mediciones reales como servir un MoE de 35B en hardware de consumo (dos GPU Blackwell sm_120) con cuantizacion de 4 bits en los expertos, obteniendo entre 148 y 277 tokens por segundo en decodificacion mono-usuario y 376 tok/s agregados con 8 usuarios concurrentes. Es un caso de referencia para quienes quieran desplegar modelos MoE grandes en equipos modestos sin renunciar a una ventana de contexto amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp MoE hibrida (30 capas gated delta-net + 10 capas QSA sparse attention con indexador) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (top-8 + 1 experto compartido de 256 enrutados por capa) |
| Longitud de contexto | 1.048.576 tokens nativos; 131.072 servidos en esta configuracion |
| Tipos de cuantizacion | NVFP4 calibrado en expertos enrutados, int8 en proyecciones densas, int8 en cabezal de salida, FP8 en hyper-connections, IQ4_NL en tabla n-gram; KV cache int8 (variante NVFP4 KV probada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario `.basalt` (~34,4 GB); checkpoint base en BF16 disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina dos mecanismos de atencion: 30 capas de gated delta-net (una variante de atencion lineal con estado recurrente) y 10 capas de QSA sparse attention con indexador, lo que reduce el coste computacional en contextos largos frente a atencion densa completa. Cada capa contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, ademas de hyper-connections y una tabla de embeddings n-gram PLE (probablemente "positional language embedding" o similar) que se lee bajo demanda desde NVMe.

El pack distribuido en este repositorio aplica una cuantizacion mixta: NVFP4 calibrado para los expertos enrutados (el grueso de los parametros), int8 para las proyecciones densas y el cabezal de salida, FP8 para las hyper-connections e IQ4_NL para la tabla n-gram. Incluye dos drafters para decodificacion especulativa: MTP (multi-token prediction), que es el usado en produccion, y RadixArk DFlash 2 con block drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens en esta configuracion (1.048.576 nativos).
- Generacion de codigo, con soporte de decodificacion especulativa MTP que alcanza un 77 % de aceptacion de borradores en tareas de codigo.
- Salida estructurada en JSON, con la mayor tasa de aceptacion de borradores medida (73 %) y el mayor throughput mono-usuario (277 tok/s).
- Razonamiento con modo "thinking" configurable: la configuracion expone `reasoning-effort` y un presupuesto de tokens, ademas de limites para evitar bucles de repeticion en las etiquetas think.
- Procesamiento por lotes continuo con hasta 8 ranuras concurrentes (`max-running: 8`).
- Capacidad de vision presente en el pack pero desactivada en esta configuracion (servicio solo texto).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Servicio de chat conversacional en produccion sobre hardware de consumo: con dos RTX 5060 Ti se obtienen 183 tok/s mono-usuario y 44-57 tok/s por usuario con 8 concurrentes, suficiente para un equipo pequeno o un producto interno.
- Generacion de codigo en pipelines de desarrollo: los 239 tok/s en generacion de codigo y el 77 % de aceptacion de MTP lo hacen adecuado para autocompletado o generacion de parches en herramientas internas.
- Extraccion y validacion de datos estructurados: la salida JSON a 277 tok/s permite procesar lotes de documentos y devolver esquemas validos de forma sostenida.
- Redaccion larga y resumen de documentos extensos: la ventana de 131.072 tokens servida permite ingerir informes o expedientes completos en una sola pasada, con 148 tok/s en prosa larga.
- Asistente con memoria de conversacion: la cache de conversacion acelera las peticiones repetidas aproximadamente 4 veces, util para sesiones interactivas con contexto estable.
- Despliegue en servidores sin GPU de datacenter: la configuracion systemd de nivel usuario y el gate de espera de GPU permiten montar el servicio en una estacion de trabajo Ubuntu sin privilegios de root.
- Prototipado e investigacion de cuantizacion NVFP4: el repositorio incluye variantes medidas (peer vs split, MTP vs DFlash 2, int8 vs NVFP4 en KV) que sirven de referencia para experimentos con cuantizacion de 4 bits en Blackwell.

## Benchmarks y rendimiento

Rendimiento medido en la configuracion de este repositorio (Basalt v0.7.3, 2× RTX 5060 Ti 16 GB, sm_120):

| Carga de trabajo | tok/s (mono-usuario) | Aceptacion MTP |
|---|---:|---:|
| JSON estructurado | 277 | 73 % |
| Generacion de codigo | 239 | 77 % |
| Conversacional | 183 | 56 % |
| Prosa larga | 148 | 56 % |

| Metrica de escalado | Valor |
|---|---:|
| Throughput agregado con 8 usuarios | 376 tok/s |
| Velocidad por usuario a 8 concurrentes | 44-57 tok/s |
| Prefill con prompt de ~8k tokens | 5.542 tok/s |
| Time-to-first-token (prompt corto) | ~0,2 s |
| Prompt repetido en caliente | ~4× mas rapido (cache de conversacion) |

Comparativa de variantes de configuracion medidas en el mismo hardware:

| Variante | Chat | Prosa | JSON | Codigo |
|---|---:|---:|---:|---:|
| split + MTP + KV int8 (esta config) | 183 | 148 | 277 | 239 |
| peer + MTP | 171 | 142 | 280 | 215 |
| peer + DFlash 2 | 162 | 157 | 258 | 223 |
| split + MTP + KV NVFP4 | 180 | 146 | 276 | 239 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica ademas que una unica RTX 5090 (~1.792 GB/s) alcanza ~600 tok/s en este modelo, lo que confirma que la decodificacion esta limitada por ancho de banda de memoria.

## Requisitos de hardware

- VRAM: aproximadamente 20 GiB en GPU mas unos 7 GiB de expertos residentes en RAM (26,8 GiB cargados en total) con el pack NVFP4 de 34,4 GB.
- GPU recomendadas: 2× NVIDIA RTX 5060 Ti 16 GB (Blackwell, sm_120) es la configuracion de referencia; una RTX 5090 ofrece mejor decodificacion mono-usuario (~600 tok/s) pero no esta validada en este repositorio.
- RAM del sistema: 32 GB en la maquina de referencia, con `ram-reserve-mib: 4096` para mantener el escritorio usable.
- CPU: 16 nucleos x86-64 con AVX2; se recomienda almacenamiento NVMe para la lectura bajo demanda de la tabla n-gram (`ple-io: direct`).
- Cabe en GPU de consumo: si, en dos RTX 5060 Ti de 16 GB; no cabe en una sola GPU de 16 GB por el reparto de capas y expertos.
- Opciones de despliegue: Basalt v0.7.3 o superior compilado con `-DBASALT_MODELS=qwen4exp`, CUDA 13, servicio via `bin/basalt serve --config basalt_config.json` y unidad systemd de nivel usuario. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: TTFT ~0,2 s con prompt corto; prefill 5.542 tok/s a ~8k tokens; decodificacion 148-277 tok/s mono-usuario y 376 tok/s agregados con 8 usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta config, pack NVFP4) | 35B totales / ~3B activos | 131.072 servidos (1.048.576 nativos) | Apache 2.0 | Pack `.basalt` en HF, motor Basalt |
| Qwen4-35B-A3B (checkpoint base BF16) | 35B totales / ~3B activos | 1.048.576 nativos | Apache 2.0 | Pesos BF16 en HF, requiere ~70 GB de VRAM |
| Variante peer + MTP (misma familia) | 35B totales / ~3B activos | 131.072 | Apache 2.0 | Configuracion alternativa medida en este repo |
| Variante peer + DFlash 2 (misma familia) | 35B totales / ~3B activos | 131.072 | Apache 2.0 | Configuracion alternativa medida en este repo |

No se dispone de datos de benchmarks academicos ni de comparaciones con modelos de otras familias en la informacion proporcionada, por lo que la comparativa se limita a variantes de despliegue del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo base de Qwen, cabe esperar los sesgos habituales de los corpus web a gran escala.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo thinking puede entrar en bucles de repeticion, por lo que la configuracion limita `thinking-loop-tokens` a 128 y `thinking-max-codeblocks` a 6.
- El autor advierte del fallo "piensa indefinidamente sin responder", mitigado con `reasoning-effort: low` y un presupuesto de 1.024 tokens.
- Limitaciones de contexto: aunque el modelo soporta 1.048.576 tokens nativos, esta configuracion sirve 131.072; con KV int8 el consumo de memoria crece con la longitud de la conversacion (la variante NVFP4 KV reduce a la mitad ese consumo sin perdida de velocidad en contexto corto).
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla de lo que indique la model card del checkpoint base.
- Vision desactivada en esta configuracion (servicio solo texto), aunque el pack contiene los pesos correspondientes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base Qwen4-35B-A3B y del pack `jesdga/Qwen4-35B-A3B-Basalt`, que pueden tener terminos propios.
- Dependencia de un motor no estandar (Basalt) compilado desde fuente con CUDA 13; no hay soporte documentado para stacks habituales como vLLM o llama.cpp, lo que limita la portabilidad.
- El rendimiento medido corresponde a 0 descargas y 0 likes en el momento de la consulta; es una configuracion de un unico autor sin validacion externa.
- El repositorio no incluye los pesos: solo la configuracion, la unidad systemd y los scripts; hay que descargar el pack de 34,4 GB por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/qwen4-35b-a3b-basalt-2x5060ti
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de pesos Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt

# loom-fun-staging/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario `loom-fun-staging`. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución optimizada del modelo base `loom-fun/Qwen4-35B-A3B-GGUF` para ejecutarse sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201).

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen-texto-a-texto y una ventana de contexto nativa de 1.048.576 tokens. El paquete incorpora decodificacion especulativa mediante Multi-Token Prediction (MTP) y esta pensado para maximizar el rendimiento en hardware AMD de consumo y profesional.

Su relevancia es practica: demuestra que un MoE de 35B en cuantizacion Q4_K_M (40,2 GB de repositorio) puede servirse a velocidades de decodificacion de 83-96 tokens por segundo en un chip integrado Strix Halo, con mejoras del 76-110 % frente a llama.cpp en las mismas condiciones. La licencia es MIT, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por peticion en Radeon R9700 |
| Tipos de cuantizacion | Q4_K_M (GGUF); decodificador MTP tambien en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 40,2 GB |
| Modalidad | image-text-to-text (vision) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0, Lemonade, loom-serve |
| Decodificacion especulativa | MTP (Multi-Token Prediction), profundidad de borrador 2 |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF o DPO). Lo que si se conoce es que se trata de un transformer con arquitectura Mixture of Experts: 35B parametros totales con unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El modelo base incluye capacidad de vision (pipeline image-text-to-text) y una ventana de contexto nativa de 1.048.576 tokens.

La innovacion tecnica principal de este paquete no reside en el modelo, sino en el runtime Loom. Emplea decodificacion especulativa mediante Multi-Token Prediction (MTP) con profundidad de borrador 2: un cabezal auxiliar propone tokens que el modelo principal valida, con una tasa de aceptacion medida del 68 % en una sola secuencia y del 65 % en cuatro secuencias. Ademas, el paquete usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo de GPU en vuelo para reducir latencia, y en la Radeon R9700 emplea un pool de memoria elastico (`pool_backing=elastic`) que crece segun necesidad dentro de un presupuesto de 33,8 GB.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Procesamiento de vision: pipeline image-text-to-text, capaz de recibir imagenes junto con texto.
- Modo de pensamiento opcional: la API acepta `chat_template_kwargs` con `enable_thinking` (verdadero o falso) para activar o desactivar el razonamiento extendido con etiquetas think.
- Contexto muy largo: hasta 1.048.576 tokens nativos, con 262.144 tokens por peticion en la configuracion para R9700.
- Decodificacion especulativa integrada mediante MTP para acelerar la generacion.
- Servicio compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Soporte de multiples secuencias concurrentes (medido con 4 streams).
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional multimodal de larga duracion: el modelo puede mantener conversaciones multi-turno con documentos e imagenes adjuntas gracias a su contexto nativo de 1M de tokens, adecuado para analisis de expedientes o historiales extensos.
- Analisis de documentos extensos con imagenes: procesar informes, contratos o articulos cientificos de decenas de miles de tokens junto con figuras y tablas, usando la ventana de 262.144 tokens por peticion en R9700.
- Despliegue en estaciones de trabajo AMD sin GPU dedicada de datacenter: el paquete esta optimizado para Strix Halo, lo que permite servir un MoE de 35B en un chip integrado con 83-96 tok/s de decodificacion.
- Servicio de inferencia local con multiples usuarios: con 4 streams concurrentes alcanza 194-201 tok/s agregados en Strix Halo, util para equipos pequenos que comparten un unico nodo.
- Prototipado y evaluacion de modelos multimodales: al estar en formato GGUF y con licencia MIT, sirve para experimentar con vision y contexto largo sin coste de licencia.
- Backend compatible con OpenAI para herramientas existentes: al exponer `/v1/chat/completions`, se integra en aplicaciones que ya usan el SDK de OpenAI sin cambios de codigo.
- Procesamiento por lotes de prompts largos: la fase de prefill alcanza 2.949-3.540 tok/s en documentos de 1k a 32k tokens, adecuada para tareas de resumen o extraccion sobre corpus grandes.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) a 85 W, comparado con llama.cpp ROCm b1397 y Vulkan b12973, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 83,2 | +76 % | 83 % |
| Decode tok/s, prompt corto, greedy | 95,9 | +94 % | 85 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 80,6 | +73 % | 78 % |
| Decode tok/s, contexto 2k, greedy | 96,1 | +100 % | 77 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 81,0 | +100 % | 72 % |
| Decode tok/s, contexto 32k, greedy | 93,3 | +110 % | 72 % |
| Prefill tok/s, documento 1k | 2.949,1 | +217 % | 38 % |
| Prefill tok/s, documento 2k | 3.125,2 | +216 % | 41 % |
| Prefill tok/s, documento 8k | 3.540,4 | +239 % | 48 % |
| Prefill tok/s, documento 16k | 3.191,7 | +228 % | 44 % |
| Prefill tok/s, documento 32k | 3.118,2 | +260 % | 43 % |
| 4 streams, decode agregado, muestreo recomendado | 194,1 | +75 % | 43 % |
| 4 streams, decode agregado, greedy | 201,5 | +72 % | 44 % |
| Decodificacion especulativa, tokens aceptados | 68 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete ocupa 40,2 GB en disco. En Strix Halo se sirve con un presupuesto de memoria de 83 GB (`--memory_bytes=83000000000`); en Radeon R9700, con 33,8 GB (`--memory_bytes=33800000000`) y pool elastico.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan GPUs NVIDIA.
- GPU de consumo: Strix Halo es un chip integrado, por lo que el modelo cabe en un equipo de sobremesa o portatil de gama alta sin GPU dedicada. En R9700, con 32 GB, se sirve hasta 262.144 tokens por peticion.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con pipx) o Lemonade (`lemonade pull loom-fun-staging/Qwen-Qwen4-35B-A3B-loom`). Tambien es compatible con llama.cpp (ROCm y Vulkan) usando el GGUF y el modelo MTP de borrador.
- Latencia y throughput: 83-96 tok/s de decodificacion en una secuencia y 194-201 tok/s agregados con 4 streams en Strix Halo; prefill de 2.949-3.540 tok/s.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa), `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib` en R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom | 35B totales / 3B activos | 1.048.576 nativos | MIT | Hugging Face (Loom) | Paquete optimizado para AMD; MTP integrado |
| Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | 1.048.576 nativos | MIT | Hugging Face (GGUF) | Checkpoint sin empaquetar; ejecutable con llama.cpp |
| llama.cpp (ROCm/Vulkan) sobre el mismo GGUF | 35B totales / 3B activos | Limitado por `-c` configurado (36k-65k en la comparativa) | MIT | Codigo abierto | Referencia de rendimiento: 76-110 % mas lento en decode |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base no verificado: el autor indica que el GGUF es "sin modificar", pero la informacion disponible no incluye detalles de entrenamiento, dataset ni evaluaciones de calidad del modelo Qwen4-35B-A3B.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su rendimiento cognitivo frente a alternativas.
- Idiomas no declarados: la model card no especifica que idiomas soporta; no se puede asumir cobertura multilingue.
- Hardware restringido: el paquete Loom esta pensado exclusivamente para GPUs AMD gfx1151 y gfx1201. En otras GPUs habria que usar el GGUF original con otro runtime.
- Contexto efectivo limitado en R9700: aunque el modelo nativo soporta 1.048.576 tokens, en esa GPU el paquete sirve hasta 262.144 tokens por peticion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, debe validarse la salida en produccion.
- Sesgos: no documentados en la informacion proporcionada.
- Dependencia de version del runtime: el paquete requiere hrx-loom 0.3.0; cambios de version pueden alterar el rendimiento o la compatibilidad.
- Repositorio de staging: el nombre `loom-fun-staging` sugiere un entorno de pruebas, sin garantia de soporte a largo plazo.
- La busqueda web no devolvio informacion relevante sobre este modelo (los resultados corresponden a productos no relacionados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

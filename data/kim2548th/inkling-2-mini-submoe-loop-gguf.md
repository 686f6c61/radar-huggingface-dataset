# kim2548TH/Inkling-2-Mini-SubMoE-Loop-GGUF

## Resumen

Inkling-2-Mini-SubMoE-Loop-GGUF es una cuantización GGUF del modelo thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y lazo iterativo (looped transformer) de 26,07 mil millones de parámetros totales y 48 capas efectivas, publicado por kim2548TH. El paquete incluye una versión cuantizada de 7,98 GB, un parche de decodificación y un módulo opcional de memoria condicional ("engram") que permite ejecutar el modelo íntegramente en una GPU de consumo de 8 GB sin descarga a CPU.

El objetivo del release es preservar las capas críticas del bucle iterativo (proyecciones `ffn_down_exps` de las capas 9, 11 y 17, ejecutadas tres veces) en NVFP4 y mantener el resto en UD-IQ1_S respetando la matriz de importancia dinámica. Se distribuye con licencia Apache 2.0, soporte para llama.cpp, Ollama y LM Studio, y está orientado a generación de texto, razonamiento, llamadas a herramientas y código en inglés y tailandés. La relevancia actual reside en que comprime un modelo de 26B a menos de 8 GB manteniendo capacidad de tool calling y razonamiento multilingüe.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con lazo iterativo (looped-transformer, SubMoE), 48 capas efectivas |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 3,4B (según model card del cuantizador) |
| Longitud de contexto | Hasta 16.384 tokens en los ejemplos de despliegue (`-c 16384`) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S (mayoritario) y NVFP4 en proyecciones del bucle; KV cache Q4_0 (`-ctk q4_0 -ctv q4_0`) |
| Idiomas soportados | Inglés (`en`), tailandés (`th`), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); artefacto LoRA en `.pt`; módulos Engram propietarios `.engram` |

## Arquitectura y entrenamiento

El modelo base es un MoE con mecanismo de bucle iterativo: un núcleo de capas (concretamente las capas 9, 11 y 17 en la nomenclatura del cuantizador) se ejecuta tres veces, generando 48 capas efectivas a partir de un número menor de bloques. Sobre esa base, el cuantizador aplica una estrategia de cuantización mixta denominada `downcore` (7,978 GB) que protege el núcleo ejecutado tres veces en NVFP4 frente a la cuantización agresiva UD-IQ1_S del resto, conservando la matriz de importancia dinámica generada con Unsloth.

El proceso de adaptación descrito incluye un LoRA de atención de rango 32 entrenado con un conjunto auditado sin contaminación (denominado "Box B v3", con 100% de modo de razonamiento y longitud máxima 4096), injertado de forma bit-exacta en las 120 proyecciones de atención (`min_requant_cos = 0.9773`). Además, se ofrece un módulo opcional de memoria condicional ("Engram") calibrado tras la cuantización sobre las 194/194 tensores desquantizados, que actúa en las capas pre-bucle L2 y L5 y añade 13 MiB de VRAM con 2,174 GB en RAM del sistema.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (etiquetas think, formato `deepseek`).
- Llamadas a herramientas y funciones (`tool-calling`), con soporte de agentes y razonamiento de varios pasos.
- Generación de código y razonamiento matemático (evaluado con HumanEval y GSM8K en la documentación del autor).
- Capacidad multilingüe con especial cobertura de inglés y tailandés.
- Memoria condicional opcional (Engram) que modifica el estado en capas pre-bucle para mejorar el rendimiento en tareas específicas.
- Integración directa con `llama.cpp` (`--jinja`, `--reasoning-format deepseek`), Ollama y LM Studio sin parches.

## Casos de uso

- Asistentes de código en entornos de desarrollo con presupuesto de 8 GB de VRAM: el modelo puede ejecutarse en una GPU de consumo con 7,54 GiB activos y 90 tok/s, adecuado para autocompletado y generación de funciones con tool calling.
- Agentes de automatización de tareas con llamadas a APIs: el soporte de agentes y tool calling, junto con el modo de razonamiento, permite orquestar flujos de varios pasos en local.
- Atención al cliente en tailandés e inglés: el modelo mantiene un rendimiento alto en tailandés (96% en el conjunto de prueba de 50 ítems del cuantizador) con contexto de hasta 16K tokens.
- Generación de código en integración continua: el modelo puede integrarse en pipelines locales para revisión de código, generación de tests y propuestas de parche sin depender de servicios externos.
- Razonamiento matemático asistido y tutoría: con 96,5% en GSM8K, cumple para resolución de problemas escolares o de nivel básico en local.
- Evaluación de prototipos de investigación: al ser un modelo base abierto con licencia Apache 2.0 y artefactos reproducibles (LoRA, Engram), sirve para estudiar cuantización mixta y memoria condicional.
- Despliegue en equipos con GPU integrada o portátiles: el modelo cabe en 7,43 GiB, lo que permite ejecución en entornos sin aceleradores de gama alta.

## Benchmarks y rendimiento

Los datos provienen de la model card del cuantizador (Exp 72, temp=0, seed=42, GPU RX 9070 XT con Vulkan, 1.255 ítems deterministas).

| Modelo | Tamaño | Cabe en 8 GB | Decodificación | BFCL (300) | IFEval @768 / @unlim (541) | HumanEval / + (164) | GSM8K (200) | Thai (50) | Macro5 @768 / @unlim | Micro1255 @768 / @unlim |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (UD-Q2_K_XL) | 9,14 GB | No | 87,0 t/s | 81,67% | 85,21 / 85,77% | 92,68 / 88,41% | 97,50% | 98,00% | 91,01 / 91,12% | 87,81 / 88,05% |
| SubMoE-Loop < 8 GB (Standalone) | 7,98 GB | Sí | 90,6 t/s | 89,00% | 81,52 / 82,44% | 96,34 / 87,80% | 96,50% | 96,00% | 91,87 / 92,06% | 88,21 / 88,61% |
| < 8 GB + Stage 4 W_deq (@1.0) | 7,98+2,17 GB | Sí | 88,1 t/s | 89,67% | 79,48 / 79,48% | 93,29 / 87,20% | 95,50% | 92,00% (98% @0.7) | 89,99 / 89,99% | 86,77% |
| < 8 GB + Stage 3 BF16 (@0.7) | 7,98+2,17 GB | Sí | 88,2 t/s | 88,00% | 78,74 / 80,59% | 95,12 / 87,80% | 96,00% | 94,00% | 90,37 / 90,74% | 86,45 / 87,25% |
| Qwen4-35B-A3B T2-Fast-v2 | 15,28 GB | No | ~75 t/s | 88,67% | 80,41% / — | 93,29 / 86,59% | 97,00% | 100,0% | 91,87% / — | 87,49% / — |
| Qwen4-35B-A3B Q4_K_S | 20,92 GB | No | 65,6 t/s | 89,33% | 79,48 / 80,78% | 97,56 / 91,46% | 97,00% | 96,00% | 91,87 / 92,13% | 87,65 / 88,21% |

## Requisitos de hardware

- VRAM estimada: 7.724 MiB (7,54 GiB) activos con `-c 4096` y KV cache Q4_0; con Engram, +13 MiB de VRAM y 2,174 GB de RAM del sistema.
- GPU recomendadas: funciona en cualquier GPU de consumo con 8 GB o más (el autor cita RX 9070 XT en Vulkan con 90,6 tok/s); en GPU de gama profesional (A100, H100) el límite será la memoria, no el modelo.
- Cabe en GPU de consumo de 8 GB sin descarga a CPU; con menos de 8 GB no consta soporte.
- Opciones de despliegue: `llama.cpp` (llama-server), Ollama, LM Studio; con parche opcional (67 líneas) para Engram en el repositorio del autor.
- Latencia/rendimiento: 90,0–90,6 tok/s en RTX/RX de 8 GB (single-GPU decode); 88,1–88,2 tok/s con Engram activo; ~65,6 tok/s la alternativa de 20,92 GB en la misma prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Macro5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-SubMoE-Loop-GGUF (este) | 26,07B totales / 3,4B activos | 16K | 91,87–92,06% | Apache 2.0 | GGUF, llama.cpp, Ollama, LM Studio |
| Qwen4-35B-A3B Q4_K_S | 35B (MoE) | no disponible | 91,87–92,13% | no disponible | GGUF 20,92 GB |
| Qwen4-35B-A3B T2-Fast-v2 | 35B (MoE) | no disponible | 91,87% | no disponible | GGUF 15,28 GB |
| Base Inkling-2-Mini UD-Q2_K_XL | 26,07B / 3,4B activos | no disponible | 91,01–91,12% | Apache 2.0 | GGUF 9,14 GB |

## Limitaciones y advertencias

- El paquete enggloba artefactos adicionales (`.engram`, `.pt`) con lógica de parche propio; su uso fuera de `llama.cpp` modificado no está garantizado.
- Los benchmarks proceden del autor del cuantizador (RX 9070 XT Vulkan) y no de una evaluación independiente; la reproducibilidad fuera de ese entorno no está confirmada.
- El modelo solo declara inglés y tailandés de forma explícita; el rendimiento en castellano no está evaluado.
- La cuantización UD-IQ1_S es agresiva: aunque protege el núcleo, el resto del modelo pierde precisión respecto al base en BF16 (cae ~3,5 pp en IFEval frente al base UD-Q2_K_XL).
- Riesgo de alucinación inherente a modelos de 26B cuantizados a ~1 bit en gran parte de las capas; conviene validar salidas en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los artefactos adicionales deben verificarse por separado (no consta licencia explícita para los `.engram` y `.pt`).
- El modo de razonamiento (etiquetas think) consume tokens adicionales y hay que configurarlo con `--reasoning-format deepseek`.

## Enlaces

- Hugging Face: https://huggingface.co/kim2548TH/Inkling-2-Mini-SubMoE-Loop-GGUF
- Repositorio del parche y scripts: https://github.com/KIM2548TH/submoe-splice/tree/main/models/inkling-2-mini/llama_cpp_engram
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

# Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw

## Resumen

Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw es una cuantizacion FITQ 1.0 de 4.0 bits por peso del modelo nokeepai/Qwen4-35B-A3B-Unbound, a su vez derivado de Qwen/Qwen4-35B-A3B. El autor (Gerombo, bajo el paraguas del proyecto Project Maya) ha disenado este artefacto especificamente para ejecutarse en una unica GPU NVIDIA RTX 3090 de 24 GB (Ampere, sm_86) acompanada de 64-96 GB de RAM del sistema, empleando el motor de inferencia mw00/project-maya en su rama qwen4moe-fitq.

El modelo conserva la arquitectura MoE del Qwen4 original: 35B parametros totales y 3B activos, con 30 capas GatedDeltaNet y 10 de QSA Sparse Attention, mas una tabla PLE (per-layer embedding) de 20.5B parametros en int8row que reside integramente en RAM del host. La cuantizacion deja los pesos activos en aproximadamente 17.1 GiB de VRAM, permitiendo mantener los 10.240 expertos enrutados en la GPU sin swapping por PCIe.

El valor diferencial de esta publicacion es el drafter MTP v6 (Multi-Token Prediction) entrenado on-policy con K=4 y aceptacion del 80.0% en posicion 1, ademas de la promocion a BF16 exacto de 168 matrices Hyper-Connection y PLE que activan la ruta rapida DP4A del motor Maya. El modelo es multimodal (vision via mmproj Qwen3-VL en CPU), soporta contexto de 128K a 1M tokens segun configuracion de KV cache, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 30 capas GatedDeltaNet + 10 capas QSA Sparse Attention, hc=4 (Hyper-Connections) |
| Parametros totales | 35B (MoE) + 20.5B PLE; el repo safetensors declara 446.571.248 tensores-elemento en el fichero de metadatos |
| Parametros activos | 3B |
| Longitud de contexto | 128K (KV F16) / 256K (KV Q8, 100% en VRAM) / 512K-1M (Sparse Attention con KV en RAM pinned) |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bpw; matrices HC/PLE en BF16 exacto; PLE en int8row; mmproj vision en Q8_0 y BF16 |
| Idiomas soportados | Ruso, ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (model.fitq), mmproj separado para vision; no safetensors estandar ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina 30 capas GatedDeltaNet (atención lineal con estado recurrente) y 10 capas de QSA Sparse Attention, con un total de 10.240 expertos enrutados y 3B parametros activos por token. La variante Unbound de nokeepai elimina las capas de rechazo y moderacion del Qwen4 original, manteniendo las capacidades de instruccion pero sin negativas ante peticiones que el modelo stock declina.

Sobre esa base, Gerombo aplica una cuantizacion FITQ 1.0 a 4.0 bpw que deja los pesos activos en aproximadamente 17.1 GiB de VRAM. Ademas, promueve quirurgicamente a BF16 exacto 168 matrices (160 input_mix_weight_down/up del tronco, 6 mixers HC del MTP y 2 proyecciones ple.{key,value}_proj, 324 MiB en total) para eliminar 328 lanzamientos online de Hadamard rot_in=8192 por paso y activar la ruta DP4A hc_combine_norm del motor Maya, lo que eleva la decodificacion plana de 52.4 a 139.6 tok/s en una RTX 3090. La tabla PLE de 20.5B parametros se preserva en int8row (20.80 GiB) mapeada en RAM del host con 0 MiB de VRAM.

El componente MTP v6 es un drafter de prediccion multi-token entrenado on-policy sobre aproximadamente 3.240 trayectorias (ruso, codigo C++20/Python/Rust, etiquetas think, tool_call, matematicas y prompts tecnicos) con pesos maestros FP32 y shift de servidor A=1. Alcanza un 80.0% de aceptacion en posicion 1 con vocabulario completo de 248.320 tokens, lo que permite decodificacion especulativa integrada en el propio fichero model.fitq.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso, ingles y chino, con soporte multilingue adicional.
- Razonamiento con etiquetas think y modos de pensamiento extendido.
- Generacion de codigo en C++20, Python y Rust, con soporte de tool calling y function calling mediante etiquetas tool_call.
- Razonamiento matematico y resolucion de problemas tecnicos.
- Vision multimodal: pipeline image-text-to-text mediante mmproj Qwen3-VL (encode de imagen en 0.68 s en CPU).
- Capacidad de agente y razonamiento multi-paso, apoyada por el drafter MTP y el contexto largo.
- Contexto extendido de hasta 512K-1M tokens con streaming de KV a RAM pinned.
- Modo sin censura (uncensored/unbound): responde a instrucciones que el Qwen4 stock rechaza.
- Decodificacion especulativa integrada (MTP v6, K=4) sin necesidad de drafter externo.

## Casos de uso

- Asistente de codigo en produccion sobre una unica RTX 3090: el modelo soporta tool calling y etiquetas tool_call, lo que permite integrarlo en pipelines de CI/CD o IDE con funciones de edicion y ejecucion de codigo, manteniendo 3B parametros activos para latencia baja.
- Atencion al cliente multilingue en ruso, ingles y chino: la ventana de 128K-256K tokens permite conversaciones multi-turno con historial largo y documentacion adjunta, sin salir de una GPU de 24 GB.
- Analisis de documentos tecnicos con vision: el mmproj Qwen3-VL permite procesar capturas, diagramas y PDFs escaneados en CPU mientras el tronco MoE permanece en GPU, adecuado para extraccion de datos de informes o tickets.
- Agente autonomo de investigacion o automatizacion: la combinacion de contexto largo, tool calling y decodificacion especulativa MTP v6 (80% de aceptacion) reduce el coste por paso en flujos multi-paso con muchas llamadas a herramientas.
- Generacion de codigo y refactorizacion en C++20/Python/Rust: el drafter fue entrenado con trayectorias de codigo en estos lenguajes, lo que mejora la aceptacion especulativa en tareas de programacion y reduce la latencia percibida.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el build esta calibrado para RTX 3090/3090 Ti/4090 con 64-96 GB de RAM, permitiendo servir el modelo en entornos sin cluster ni A100/H100, con 100% de expertos en VRAM.
- Procesamiento de corpus largos (512K-1M tokens): gracias al streaming de KV a RAM pinned via Sparse Attention, se pueden resumir o analizar libros, bases de codigo o expedientes completos en una sola pasada.
- Escenarios de investigacion sin restricciones de rechazo: al ser una variante uncensored, es util para estudiar comportamientos del modelo en dominios sensibles, siempre con una capa de moderacion propia si se expone a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de ingenieria interna: 80.0% de aceptacion en posicion 1 del drafter MTP v6, 139.6 tok/s de decodificacion plana (K=0) en 1x RTX 3090 tras la promocion a BF16 de las matrices HC, 0.68 s de encode de imagen en CPU y 20.80 GiB de tabla PLE en RAM con 0 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17.1 GiB para pesos activos, mas 6.5-7.2 GiB libres para KV cache (128K F16 o 256K Q8), CUDA Graph y buffers de prefill. Total objetivo: 24 GB.
- RAM del sistema: 64-96 GB recomendados; la tabla PLE int8row ocupa 20.80 GiB en RAM del host.
- GPU recomendadas: 1x NVIDIA RTX 3090, 3090 Ti o 4090 (24 GB, sm_80+). El build esta calibrado para sm_86 (Ampere).
- Cabe en GPU consumer: si, especificamente en RTX 3090/3090 Ti/4090 de 24 GB.
- Opciones de despliegue: motor Project Maya (rama qwen4moe-fitq, con parche patches/project-maya-fitq-fixes.patch) para CUDA; existe una variante GGUF para Ryzen AI Max+ 395 (gfx1151) en otro repo del mismo autor. No se menciona soporte de vLLM, llama.cpp u Ollama para este formato FITQ.
- Latencia y throughput: 139.6 tok/s en decodificacion plana K=0 en 1x RTX 3090; 0.68 s de encode de imagen en CPU; no se reportan cifras de prefill ni de throughput con MTP activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw | 35B totales / 3B activos + 20.5B PLE | 128K-1M | Apache-2.0 | Hugging Face, formato FITQ | Calibrado para 1x RTX 3090 24 GB, incluye MTP v6 y vision |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible en la informacion | Apache-2.0 (heredada) | Hugging Face, BF16 | Modelo base sin cuantizar, requiere 96 GB+ VRAM para BF16 |
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16 | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face, BF16 (107.4 GiB) | Master lossless para vLLM v0.35+ / SGLang con 96 GB+ VRAM |
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face, GGUF | Variante para AMD Strix Halo 395+ (128 GB UMA) |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo uncensored: responde a instrucciones que Qwen4-35B-A3B stock rechaza; no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen4 y de un fine-tune Unbound, pueden persistir sesgos del corpus original y del proceso de eliminacion de rechazos.
- Cobertura linguistica limitada oficialmente a ruso, ingles y chino; el castellano no figura entre los idiomas declarados, aunque el tag "multilingual" sugiere cobertura adicional no garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado por la variante uncensored.
- Dependencia de hardware y software muy especificos: el formato FITQ y el motor Project Maya (rama qwen4moe-fitq) no son estandar; la integracion con vLLM, llama.cpp, Ollama o TGI no esta soportada en este repo.
- El contexto de 512K-1M depende de streaming de KV a RAM pinned y de Sparse Attention top-k, con posible degradacion de calidad y latencia frente a 128K/256K.
- La tabla PLE en RAM implica un consumo de 20.80 GiB de memoria del sistema; configuraciones por debajo de 64 GB de RAM pueden no ser viables.
- El drafter MTP v6 fue entrenado con trayectorias centradas en ruso, codigo y matematicas; la tasa de aceptacion del 80.0% puede no mantenerse en otros dominios o idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF para Ryzen AI Max+ 395: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF
- Master BF16: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16
- Motor de inferencia Project Maya: https://github.com/mw00/project-maya
- Contenedor y verificador FITQ: https://github.com/Morrowmake/fitq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

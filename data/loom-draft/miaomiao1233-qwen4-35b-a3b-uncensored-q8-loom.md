# loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF`, en su variante cuantizada `UD-Q4_K_XL`. El autor del repositorio es `loom-draft`, y el objetivo es servir ese GGUF sin modificar sobre GPUs AMD (en concreto Strix Halo) mediante el runtime `hrx-loom`/`loom-serve`, en lugar de usar llama.cpp.

El modelo subyacente es un Qwen4 de 35B de parámetros totales con arquitectura MoE (35B-A3B, es decir, 3B activos por token), en una variante "Uncensored" publicada por `miaomiao1233`. La relevancia de este paquete es de infraestructura: demuestra que el runtime Loom alcanza un rendimiento de decodificación ligeramente superior a llama.cpp ROCm en Strix Halo (48,5 tok/s en prompt corto, +11 % frente al mejor llama.cpp), a costa de un prefill mucho más lento (-76 % a -78 %).

Conviene señalar que se trata de un runtime en estado de borrador: los programas se generaron con un commit concreto de `loom-port` y no funcionan con la versión publicada `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según la nomenclatura 35B-A3B del modelo base; detalles de capas y atención no disponibles) |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según la nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite de la preset Loom) |
| Tipos de cuantizacion | El paquete sirve el GGUF `UD-Q4_K_XL` (unsloth dynamic Q4_K_XL); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` para el runtime Loom |
| Modelo base | `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF` |
| Runtime | hrx-loom (`loom-serve`), backend AMD (amdgpu), probado en Strix Halo |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

No hay información sobre el entrenamiento del modelo subyacente en la documentación disponible: ni número de tokens, ni composición del dataset, ni si hubo RLHF/DPO. Lo único deducible es que el modelo base es un Qwen4 de 35B con arquitectura MoE y 3B de parámetros activos, en una variante "Uncensored" (presumiblemente un ajuste fino que elimina o relaja los filtros de rechazo del modelo original), y que el checkpoint distribuido está cuantizado en `UD-Q4_K_XL`.

La innovación técnica de este repositorio no está en el modelo, sino en el runtime: `loom-port` genera, sin intervención de un LLM en el bucle, programas `.loom` que ejecutan el GGUF sin modificar sobre el stack `hrx-system` de ROCm. El paquete usa dos opciones de `loom-serve` relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: "no determinado"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: "no determinado".
- Multilingüismo: no disponible (no se declaran idiomas).
- Decodificación especulativa: no aplicable (sin MTP ni drafter).
- Concurrencia: 1 petición simultánea; máximo 4.096 tokens de salida por petición.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete está pensado para servir el GGUF en equipos con GPU integrada AMD de gran memoria compartida, usando `loom-serve` o Lemonade. Es adecuado porque el runtime está optimizado para `amdgpu` y el modelo cuantizado en Q4 cabe en la memoria unificada de estas plataformas.
- Evaluación comparativa de runtimes: sirve para reproducir el benchmark Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, útil para equipos que deciden qué motor desplegar en producción.
- Chat interactivo de un solo usuario: con 48,5 tok/s de decodificación en prompt corto y 40.960 tokens de contexto, es apto para asistentes conversacionales locales de uso individual, no para servicio multiusuario (concurrencia 1).
- Procesamiento de documentos largos con predominio de lectura: el contexto de 40k permite analizar documentos extensos, aunque el prefill de ~255 tok/s implica tiempos de espera notables (un documento de 32k tokens tarda del orden de dos minutos solo en prefill). Es adecuado cuando la latencia inicial no es crítica.
- Experimentación con modelos "uncensored": para investigadores que quieren estudiar el comportamiento de variantes sin filtros de rechazo en un entorno controlado y local, con la advertencia de licencia MIT y de los riesgos asociados.
- Integración en pipelines con Lemonade: mediante `lemonade pull` se puede incorporar el modelo a flujos existentes de la plataforma, siempre que se resuelva la dependencia del runtime en borrador.
- Banco de pruebas para el ecosistema Loom: desarrolladores de `loom-port` y `hrx-system` pueden usar este paquete como caso real de generación de kernels para un MoE de 35B en Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,5 | +11 % |
| Decode tok/s, contexto 2k | 47,8 | +10 % |
| Decode tok/s, contexto 32k | 43,6 | +6 % |
| Prefill tok/s, documento 1k | 253,8 | -76 % |
| Prefill tok/s, documento 2k | 255,1 | -76 % |
| Prefill tok/s, documento 8k | 252,5 | -78 % |
| Prefill tok/s, documento 16k | 258,2 | -77 % |
| Prefill tok/s, documento 32k | 258,0 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card, es decir, no hay verificación publicada de que las salidas de Loom coincidan con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita; el checkpoint es un Q4_K_XL de un modelo de 35B, por lo que se espera del orden de 18-22 GB de pesos, más overhead de contexto (40.960 tokens) y del pool fijo del runtime. Cifra no confirmada en la documentación.
- GPU recomendadas: AMD Strix Halo (probado en runners DevLab Dispatch, por ejemplo X2-LA03-S03-D06) a 85 W. No hay datos para A100, H100 ni RTX 4090; el paquete está orientado al backend `amdgpu` de Loom.
- GPU de consumo: el modelo está pensado para plataformas AMD con memoria unificada de gran capacidad; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. llama.cpp puede servir el GGUF original, pero no los programas `.loom`.
- Latencia y throughput: decode de 43,6-48,5 tok/s según contexto; prefill de ~252-258 tok/s; 1 petición concurrente; salida máxima de 4.096 tokens.
- Nota de compatibilidad: la versión publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Uncensored Q4_K_XL en Loom) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | Decode 43,6-48,5 tok/s en Strix Halo; prefill ~255 tok/s | MIT | HF, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 35B / 3B | 65.536 tokens configurados en el benchmark (`-c 65536`) | Decode ~6-11 % inferior; prefill ~76-78 % superior | MIT (del paquete) | Ampliamente disponible |
| `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF` (checkpoint original) | 35B / 3B | no disponible | no disponible | no disponible | HF |
| Otros MoE de ~30-35B con ~3B activos (p. ej. familia Qwen3-30B-A3B) | ~30B / ~3B | no disponible en esta ficha | no disponible | no disponible | HF |

La comparación de calidad con alternativas no está disponible: no hay benchmarks del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d`; `hrx-loom 0.3.0` publicado y Lemonade no los sirven sin recompilar `loom-serve`. No es apto para producción sin ese paso.
- Sin verificación de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia"; no hay garantía publicada de que las salidas coincidan token a token con llama.cpp.
- Prefill lento: entre un 76 % y un 78 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens: no sirve para servicio multiusuario ni para generaciones muy largas sin trocear.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la soporta.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en producción.
- Modelo "Uncensored": ausencia o relajación de filtros de rechazo; riesgo de generar contenido inapropiado y de sesgos no documentados. No hay información sobre sesgos conocidos ni sobre idiomas soportados.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad publicados.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF` no están disponibles en esta ficha; conviene verificarlas antes de uso comercial.
- Mediciones de rendimiento realizadas en runners concretos de DevLab Dispatch que varían entre sesiones; los márgenes dentro de ±3 % se consideran empate.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom
- Modelo base GGUF: https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución del benchmark (DevLab Dispatch run 50590050591): https://github.com/loom-fun/loom-port/actions/runs/50590050591

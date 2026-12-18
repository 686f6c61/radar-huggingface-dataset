# erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw

## Resumen

Qwen4-35B-A3B-EraLLM-6.1bpw (v2) es una cuantizacion de 6,1430 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario erallm-dev dentro del ecosistema de inferencia EraLLM. El checkpoint ocupa 40,33 GiB en disco y se distribuye en 8 shards de Safetensors para los pesos no-PLE (25,86 GiB) mas una tabla de embeddings por capa en `ple_table.bin` (14,45 GiB, contenedor `Q4PLES1` de 6 bits). Esta disenado para Apple Silicon con 64 GB o mas de memoria unificada (via Metal y mmap zero-copy) y para configuraciones CUDA de 32 GB o multi-GPU.

El interes de esta variante reside en su compromiso fidelidad/tamano: segun el autor, reduce la KL sobre el conjunto Public 530k un 5,4 % frente a EXL3 6.08 siendo 5,72 GiB mas pequena, y un 3,2 % frente a GGUF Q8_0 siendo 15,54 GiB mas pequena, empatando con ambos en la metrica Chat macro dentro del intervalo de confianza del 95 %. La cuantizacion emplea codificacion trellis (`trellis-w15`), RMSNorm con convencion zero-centred, proyecciones densas de prefijo en BF16 y un `lm_head` con cuantizacion affine-8.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B parametros totales con calidad cercana a 8 bits en hardware de consumo de gama alta (Mac Studio, GPUs de 32 GB o configuraciones multi-GPU), algo que las cuantizaciones tradicionales de 4 bits no logran sin perdida apreciable de fidelidad. La contrapartida es que requiere el runtime `erallm >= v0.1.5` y no es cargable con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; pesos cuantizados con codificacion trellis (`trellis-w15`), RMSNorm zero-centred, `lm_head` affine-8 |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base; A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6,1430 bpw (trellis-w15); el repositorio incluye variantes hermanas de 3,3030 bpw y 4,2401 bpw |
| Idiomas soportados | Multilingue (segun etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (8 shards, 25,86 GiB) + `ple_table.bin` (`Q4PLES1`, 6 bits, 14,45 GiB); no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos por token, segun la nomenclatura del identificador. La cuantizacion EraLLM 6.1bpw aplica codificacion trellis con ventana de 15 (`trellis-w15`) sobre los pesos no-PLE, mantiene las proyecciones densas de prefijo en BF16, usa un `lm_head` con cuantizacion affine-8 y almacena los pesos de normalizacion RMSNorm con convencion zero-centred (`norm_convention = "zero_centred"`). La tabla de embeddings por capa (PLE) se separa en un contenedor especifico `Q4PLES1` de 6 bits, decodificado en host o via mmap segun el backend.

La fidelidad se evalua con KL divergence de vocabulario completo en FP64 contra un profesor BF16 evaluado en FP32 (`base_fp32`, TF32 desactivado) con enrutado Hard Top-8. Sobre el conjunto Public 530k (1.038 bloques, 530.418 tokens) con intervalos bootstrap de 92 chunks al 95 %, la KL obtenida es 0,026333, y en Chat 152i macro KL es 0,017965. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multilingue, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de problemas, con la calidad del modelo base preservada segun las metricas KL publicadas.
- Generacion de codigo y matematicas: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: heredado del modelo base (no documentado explicitamente en la model card de la cuantizacion).
- Razonamiento multi-paso y uso en agentes: heredado del modelo base.
- Modo thinking: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Exposicion mediante API HTTP compatible con OpenAI (`/v1/chat/completions`) a traves de `erallm serve`.

## Casos de uso

- Despliegue local en Apple Silicon de gama alta: con 64 GB o mas de memoria unificada, el modelo se carga via Metal con mmap zero-copy de la tabla PLE (14,45 GiB), permitiendo inferencia de un MoE de 35B en un Mac Studio sin GPU dedicada.
- Servicio de chat multiusuario en un servidor con GPU de 32 GB: `erallm serve` expone una API compatible con OpenAI que permite integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Asistente de programacion en local: el modelo hereda la capacidad de generacion de codigo y tool calling del Qwen4-35B-A3B, util para autocompletado y refactorizacion en entornos con requisitos de privacidad.
- Razonamiento y analisis de documentos largos: la arquitectura MoE con 3B parametros activos reduce el coste por token frente a un modelo denso de 35B, adecuado para tareas de resumen y extraccion sobre textos extensos (longitud de contexto concreta no disponible).
- Pipelines de agentes multi-paso: el soporte de function calling heredado y la API HTTP permiten orquestar agentes que invocan herramientas externas en entornos de produccion con control total del hardware.
- Evaluacion e investigacion de cuantizacion: el checkpoint incluye manifiesto (`78351087`) y metricas KL reproducibles, lo que lo convierte en un punto de referencia para estudiar el impacto de la codificacion trellis en modelos MoE.
- Prototipado en configuraciones multi-GPU: con PLE residente en host y shards no-PLE repartidos entre varias GPUs, se puede servir el modelo en un nodo con 2x24 GB para experimentacion con modelos de mayor fidelidad que las variantes de 3,3 y 4,2 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que las metricas de precision de tareas sobre 6.1bpw v2 aun no se han publicado y que los tiempos en Apple Silicon Metal y el RSS pico no se han vuelto a medir en esta exportacion.

Unicas metricas publicadas (fidelidad de cuantizacion, KL contra `base_fp32`):

| Metrica | 3.3bpw | 4.2bpw | 6.1bpw (este repo) |
|---|---:|---:|---:|
| Tasa medida | 3,3030 bpw | 4,2401 bpw | 6,1430 bpw |
| Disco | 21,70 GiB | 27,85 GiB | 40,33 GiB |
| Shards no-PLE + PLE | 14,38 + 7,30 GiB | 18,14 + 9,69 GiB | 25,86 + 14,45 GiB |
| Public 530k KL | 0,082364 | 0,047462 | 0,026333 |
| Chat 152i macro KL | 0,069777 | 0,035512 | 0,017965 |
| VRAM objetivo | 15,34 GiB (218,8 tok/s) | 18,83 GiB (215,9 tok/s) | no disponible |
| Manifiesto | `efee59b2` | `fc16d853` | `78351087` |

Comparaciones declaradas por el autor: -5,4 % de KL en Public 530k frente a EXL3 6.08 con 5,72 GiB menos de disco, y -3,2 % frente a GGUF Q8_0 con 15,54 GiB menos, empatando en Chat macro dentro del intervalo de confianza del 95 %.

## Requisitos de hardware

- VRAM/memoria estimada: 40,33 GiB en disco; 25,86 GiB de shards no-PLE deben residir en GPU o memoria unificada, mas 14,45 GiB de tabla PLE que puede residir en host (CUDA) o mapearse en memoria (Metal).
- Apple Silicon: requiere 64 GB o mas de memoria unificada; backend Metal con mmap zero-copy para la tabla PLE.
- CUDA: requiere GPU de 32 GB o mas (con PLE en host) o configuracion multi-GPU. Una RTX 4090 de 24 GB no puede descargar completamente los shards no-PLE; para esa GPU el autor recomienda las variantes de 4,2 bpw (18,83 GiB de VRAM) o 3,3 bpw (15,34 GiB de VRAM).
- GPUs recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB o configuraciones multi-GPU con 2x24 GB; en consumer, Mac Studio de 64 GB o superior.
- Opciones de despliegue: exclusivamente el runtime `erallm >= v0.1.5` (backend Metal o CUDA), con modo `run` para generacion y `serve` para API HTTP compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: no disponibles para esta variante; las variantes de 3,3 y 4,2 bpw reportan 218,8 y 215,9 tok/s respectivamente en el hardware objetivo, pero los tiempos de 6.1bpw v2 no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-6.1bpw | 35B totales, 3B activos | no disponible | Public 530k KL 0,026333; Chat macro KL 0,017965 | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B totales, 3B activos | no disponible | Public 530k KL 0,047462; 18,83 GiB VRAM | Apache-2.0 | Hugging Face, solo `erallm` |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 35B totales, 3B activos | no disponible | Public 530k KL 0,082364; 15,34 GiB VRAM | Apache-2.0 | Hugging Face, solo `erallm` |
| EXL3 6.08 (referencia del autor) | no disponible | no disponible | KL un 5,4 % superior a 6.1bpw segun el autor | no disponible | no disponible |
| GGUF Q8_0 (referencia del autor) | no disponible | no disponible | KL un 3,2 % superior a 6.1bpw segun el autor | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; las unicas referencias cuantitativas son las variantes hermanas del mismo autor y las comparaciones declaradas frente a EXL3 y GGUF Q8_0.

## Limitaciones y advertencias

- Version minima obligatoria: `erallm >= v0.1.5`. Versiones anteriores no pueden cargar el checkpoint por el uso de RMSNorm zero-centred, proyecciones densas de prefijo en BF16, `lm_head` affine-8 y contenedor PLE `Q4PLES1` de 6 bits.
- Incompatibilidad con el ecosistema estandar: los archivos solo se cargan con `erallm`; `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden leerlos directamente.
- Restriccion de memoria en GPU unica: los 25,86 GiB de shards no-PLE exceden una GPU de 24 GiB; en una RTX 4090 hay que usar las variantes de 4,2 o 3,3 bpw.
- Benchmarks de tareas no publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares para 6.1bpw v2, por lo que la calidad funcional debe validarse en el caso de uso concreto.
- Tiempos y RSS pico no re-medidos en la exportacion v2 sobre Apple Silicon Metal.
- La cuantizacion hereda los sesgos, propiedades de seguridad y capacidades del modelo base Qwen4-35B-A3B, y puede alterar salidas de formas que la KL divergence no captura.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en esta variante; se recomienda validacion en aplicaciones de produccion.
- Cobertura de idiomas: la etiqueta es `multilingual`, pero no se detalla la lista de idiomas ni su calidad relativa.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado cuantizado conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Coleccion EraLLM Qwen4-35B-A3B: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del proyecto: https://erallm.dev
- Repositorio GitHub: https://github.com/erallm/erallm
- Release v0.1.5: https://github.com/erallm/erallm/releases/tag/v0.1.5
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Paquete en crates.io: https://crates.io/crates/erallm
- Paquete en PyPI: https://pypi.org/project/erallm/

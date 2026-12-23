# FastFlowLM/LFM2.5-2.6B-NPU2

## Resumen

LFM2.5-2.6B-NPU2 es una version cuantizada de LiquidAI/LFM2.5-2.6B, un modelo de lenguaje de 2.600 millones de parametros desarrollado por Liquid AI y redistribuido por FastFlowLM para su ejecucion en la NPU de los procesadores AMD Ryzen AI (arquitectura XDNA 2). El modelo original esta disenado para razonamiento y uso de herramientas (tool calling), con 30 capas que combinan 22 bloques de convolucion con compuerta (gated convolution) y 8 bloques de atencion, y una ventana de contexto de 32.768 tokens.

La relevancia de esta ficha radica en que es una de las pocas distribuciones de un modelo de razonamiento de ~2,6B preparada especificamente para aceleracion NPU en PC con Ryzen AI, con cuantizacion Q4_0 derivada de los pesos QAD (quantization-aware distillation) de Liquid AI y un formato propietario (`q4nx`) que solo carga el runtime FastFlowLM (`flm`). El repositorio ocupa 2,2 GB y requiere FLM v1.0.18 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas (22 gated convolution + 8 attention) |
| Parametros totales | 2,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (por defecto) |
| Tipos de cuantizacion | Q4_0 (pesos QAD de Liquid AI), embeddings/convoluciones/norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con restricciones por ingresos de empresa |
| Formato de pesos | `q4nx` (formato propio de FastFlowLM; no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea una arquitectura hibrida de 30 capas que alterna 22 bloques de convolucion con compuerta y 8 bloques de atencion. Esta combinacion reduce el coste computacional y de memoria frente a un transformer puro de atencion completa, lo que facilita su despliegue en hardware de baja potencia como una NPU. El modelo esta orientado a razonamiento y tool calling, e "siempre piensa antes de responder" segun la model card (mediante etiquetas think).

Esta variante NPU2 no ha sido reentrenada: los pesos de 4 bits provienen directamente del GGUF Q4_0 con quantization-aware distillation de Liquid AI (LiquidAI/LFM2.5-2.6B-GGUF), con valores sin modificar, reorganizados en el layout de bloques de FLM. Las matrices de proyeccion, MLP y la cabeza de salida se almacenan en 4 bits; embeddings de tokens, kernels de convolucion y normalizaciones se mantienen en BF16. La eleccion de este Q4_0 QAD frente a una cuantizacion con importance matrix del modelo BF16 se justifico por una menor divergencia KL (0,049 frente a 0,0345 en CPU). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional (text in, text out).
- Modo de razonamiento: el modelo piensa antes de responder (etiquetas think).
- Tool calling / function calling, adecuado para bucles de agente.
- Razonamiento multi-paso y encadenamiento de llamadas a herramientas.
- Extraccion de datos estructurados y soporte de RAG.
- Generacion de codigo (la model card reporta evaluaciones en la familia de tareas "code").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes locales en PC con Ryzen AI: el modelo puede ejecutarse en la NPU del procesador, liberando la GPU e integrandose en bucles de agente con tool calling y 32k de contexto.
- Asistentes de escritorio con privacidad: al correr en hardware local (NPU), permite conversaciones multi-turno sin enviar datos a la nube, util en entornos con requisitos de soberania del dato.
- Extraccion de datos estructurados: su soporte de tool calling y razonamiento lo hace apto para convertir texto no estructurado en JSON o campos validados dentro de pipelines de ingestion.
- RAG en local: con 32.768 tokens de contexto puede procesar documentos extensos y responder con citas en aplicaciones de busqueda semantica sobre corpus propios.
- Automatizacion de tareas de oficina: generacion de resumenes, borradores y clasificacion de correos o tickets en un portatil con Ryzen AI, con latencia de decodificacion de ~28 tokens/s en 1k-2k de contexto.
- Desarrollo asistido en local: autocompletado y generacion de fragmentos de codigo en entornos sin conexion, aprovechando la familia de tareas "code" evaluada por el autor.
- Prototipado de agentes con herramientas: `flm serve` expone el modelo como servidor, lo que permite integrarlo en frameworks de agentes durante desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica una evaluacion de fidelidad frente al modelo BF16 (teacher-forced, top-20 logprobs, 3.011 posiciones en 7 familias de tareas):

| Familia de tarea | Posiciones | KL vs BF16 | Top-1 match |
|---|---:|---:|---:|
| sweep | 479 | 0,1124 | 84,6% |
| chat | 204 | 0,0450 | 94,1% |
| reason | 1.484 | 0,0278 | 96,4% |
| code | 327 | 0,0253 | 96,3% |
| tools | 167 | 0,0458 | 94,6% |
| long | 121 | 0,0730 | 89,3% |
| multi | 229 | 0,0395 | 93,0% |
| **total** | **3.011** | **0,0458** | **93,7%** |

Rendimiento en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FLM v1.0.18, modo Performance en NPU, media de 3 ejecuciones:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 772 | 931 | 1.034 | 1.105 | 1.069 | 940 |
| Decode (tokens/s) | 28,9 | 28,5 | 28,0 | 27,1 | 24,8 | 21,1 |

## Requisitos de hardware

- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2). Requiere FLM >= v1.0.18.
- Repositorio de 2,2 GB; los pesos Q4_0 con embeddings y normas en BF16 implican una huella de memoria en torno a 2 GB para los pesos.
- GPU recomendadas: no aplica; el modelo esta disenado para la NPU, no para GPU dedicada. No hay datos de ejecucion en A100, H100 o RTX 4090.
- Consumer GPU: no disponible; el formato `q4nx` solo lo carga FastFlowLM, por lo que no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: `flm run lfm2.5-tk:2.6b` (interactivo) o `flm serve lfm2.5-tk:2.6b` (servidor).
- Latencia y throughput: prefill entre 772 y 1.105 tokens/s y decode entre 21,1 y 28,9 tokens/s segun contexto, medidos en Ryzen AI MAX+ PRO 395.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-NPU2 (este) | 2,6B | 32.768 | `q4nx` (FLM) | LFM Open License v1.0 | Solo NPU Ryzen AI; Q4_0 QAD |
| LiquidAI/LFM2.5-2.6B | 2,6B | 32.768 | safetensors (BF16) | LFM Open License v1.0 | Modelo base, sin cuantizar |
| LiquidAI/LFM2.5-2.6B-GGUF | 2,6B | 32.768 | GGUF (incluye Q4_0 QAD) | LFM Open License v1.0 | Ejecutable en llama.cpp y runtimes GGUF |

No se dispone de comparativas de rendimiento frente a otros modelos de ~2-3B en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario `q4nx`: no es cargable por otros runtimes; obliga a usar FastFlowLM y excluye llama.cpp, Ollama, vLLM o TGI.
- Dependencia de hardware: solo funciona en NPU AMD Ryzen AI (XDNA 2); no hay soporte para GPU dedicada ni CPU.
- Licencia LFM Open License v1.0 con restriccion comercial por ingresos de empresa: es necesario revisar el umbral antes de desplegar en produccion.
- Riesgo de alucionacion inherente a modelos de 2,6B; la fidelidad frente al BF16 es del 93,7% en top-1, con mayor divergencia en tareas de contexto largo (89,3%) y "sweep" (84,6%).
- Idiomas soportados no documentados en la informacion disponible; el rendimiento multilingue no esta garantizado.
- El modo de razonamiento obliga a generar tokens de pensamiento antes de la respuesta, lo que incrementa la latencia efectiva y el consumo de tokens.
- No se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/LFM2.5-2.6B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF Q4_0 QAD: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Documentacion de modelos LFM en FLM: https://fastflowlm.com/docs/models/lfm/
- Benchmarks LFM2: https://fastflowlm.com/docs/benchmarks/lfm2_results/
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE

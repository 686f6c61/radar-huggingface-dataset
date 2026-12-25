# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantizacion en bloque de punto flotante (`bfloat4_b`) del modelo Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, una variante sin censura derivada del Qwen3.6-35B-A3B de Qwen. La cuantizacion la ha realizado el usuario `hletrd` y esta optimizada para las NPU Tensix de Tenstorrent, con soporte explicito para `tt-metal` y `ttnn`, ademas de ser compatible con Transformers.

Se trata de un modelo MoE (mixture of experts) con 35B parametros totales y 3B activos, del que se ha eliminado la torre de vision y la capa MTP para uso exclusivamente textual en inferencia. La variante "Uncensored / Aggressive" aplica un ajuste fino que relaja las restricciones de rechazo del modelo base, manteniendo un rendimiento muy cercano al original segun las metricas publicadas.

Su relevancia reside en que combina una cuantizacion de 4 bits en bloque con un formato BFP4 de bajo coste computacional, orientada a hardware alternativo (Tenstorrent), y en que permite ejecutar un modelo MoE de gran tamano con un footprint de pesos de aproximadamente 21 GB, lo que amplia las opciones de despliegue fuera del ecosistema CUDA tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers MoE con capas de atencion, Gated DeltaNet (atención lineal) y expertos enrutados y compartidos |
| Parametros totales | 35B (nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (la evaluacion se realizo con `max_length=8192`) |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point); atencion, Gated DeltaNet, expertos enrutados y expertos compartidos en BFP4; gates de expertos compartidos, `lm_head`, embeddings y normas en `bf16` |
| Idiomas soportados | No disponible (evaluacion de KL sobre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, que incorpora capas de atencion clasica junto con bloques Gated DeltaNet (atención lineal) y expertos enrutados y compartidos. La cuantizacion BFP4 en bloque reduce el peso a aproximadamente 21 GB (20.991 GB segun el repositorio) manteniendo los componentes mas sensibles en `bf16`: gates de expertos compartidos, `lm_head`, embeddings y capas de normalizacion. El mapa de precision por proyeccion se documenta en `quant4.json`.

La variante "Uncensored-HauhauCS-Aggressive" deriva de un ajuste fino sobre el Qwen3.6-35B-A3B original que elimina los mecanismos de rechazo del modelo y se cuantizo a partir del checkpoint `Q8_K_P` de referencia (commit `f12a584f`) mediante dequantizacion a `bfloat4_b`. No se ha eliminado la torre de vision ni la capa MTP en el proceso de ajuste, simplemente no se incluyen en esta exportacion textual. No se documentan en la informacion disponible detalles sobre el dataset, numero de tokens o el proceso de RLHF/DPO utilizado en el ajuste fino original.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno.
- Razonamiento de multiples pasos y seguimiento de instrucciones complejas (evaluado con IFEval).
- Resolucion de problemas matematicos (evaluado con GSM8K).
- Conocimiento general y respuesta a preguntas (evaluado con MMLU y ARC-Challenge).
- Comprension de sentido comun y continuacion de contexto (evaluado con HellaSwag).
- Modo "thinking" (razonamiento extendido) desactivado por defecto en las evaluaciones; el modelo original lo soporta y esta cuantizacion conserva las capas pertinentes.
- Capacidades multilingues segun el modelo base (no se especifican idiomas en la ficha).
- Compatibilidad con el ecosistema Transformers (`AutoModelForCausalLM`, `AutoTokenizer`).
- Optimizado para inferencia en NPU Tensix (Tenstorrent) mediante `tt-metal` y `ttnn`.
- Uso de `apply_chat_template` para plantillas de chat conversacional.
- No incluye soporte de vision, audio ni MTP en esta exportacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en espanol o ingles con contexto de hasta 8192 tokens segun la evaluacion, y su modo conversacional permite mantener hilos largos con instrucciones personalizadas.
- Generacion de codigo y asistencia en programacion: el modelo base y su variante sin censura mantienen un rendimiento alto en tareas de instruccion (IFEval 83.18% prompt strict), por lo que es util como asistente de desarrollo en pipelines locales sin depende de APIs cerradas.
- Razonamiento matematico en entornos educativos o de investigacion: con GSM8K en torno al 85.9% en modo flexible, el modelo es adecuado para generar explicaciones paso a paso en problemas de aritmetica y algebra basica.
- Experimentacion con hardware alternativo: su cuantizacion BFP4 y su integracion con `tt-metal` lo hacen idoneo para investigar despliegues en NPU Tensix (Wormhole o Blackhole) en lugar de GPUs CUDA.
- Evaluacion de alineacion y sesgos: al ser una variante "uncensored", se usa en investigacion para comparar respuestas con y sin ajuste de rechazo y medir efectos sobre seguridad.
- Servicio de generacion de texto en entornos con VRAM limitada: con un footprint de ~21 GB en BFP4, cabe en GPUs de gama alta consumer (24 GB) y permite servir un modelo de 35B en hardware de rango medio.
- Prototipado de agentes conversacionales: el modelo mantiene la plantilla de chat y la API de Transformers, por lo que se puede integrar en frameworks de agentes sin adaptaciones complejas.
- Traduccion y generacion multilingue: la evaluacion de KL incluye ingles y coreano, lo que sugiere capacidad multilingue suficiente para tareas de traduccion y redaccion en esos idiomas.

## Benchmarks y rendimiento

| Tarea | Metrica | Base (`Qwen/Qwen3.6-35B-A3B`) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82.36% | 80.90% | -1.46 pp |
| GSM8K (5-shot) | Strict / Flex | 86.88% / 88.78% | 85.90% / 87.19% | -0.99 / -1.59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.27% | 72.10% | -0.17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82.78% | 82.64% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84.10% / 88.97% | 83.18% / 88.85% | -0.92 / -0.12 pp |

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20.991 GB | 0.04970 | 89.90% |

Las metricas de capacidad se evaluaron en BF16 con vLLM, decodificacion greedy (`temperature=0`), thinking desactivado y `max_length=8192`. La KL y la coincidencia top-1 se calcularon frente al checkpoint `Q8_K_P` de referencia sobre 8.188 tokens de texto en ingles y coreano.

## Requisitos de hardware

- El repositorio ocupa 69,3 GB, aunque los pesos BFP4 suman aproximadamente 20.991 GB (el resto corresponde a ficheros auxiliares, `bf16` y otros artefactos).
- VRAM estimada para inferencia en BFP4: alrededor de 21 GB de pesos mas overhead de KV cache y activaciones; con contexto de 8192 tokens se recomienda al menos 24 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) y RTX 5090 (32 GB) son suficientes para BFP4.
- Hardware Tenstorrent: NPU Tensix (Wormhole, Blackhole) mediante `tt-metal` y `ttnn`, que es el objetivo principal de la cuantizacion.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), vLLM (usado en la evaluacion de capacidad), y previsiblemente servicios que soporten el formato BFP4; llama.cpp/Ollama no estan documentados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | GSM8K | Licencia |
|---|---|---|---|---:|---:|---|
| Este modelo (BFP4, uncensored) | 35B / 3B (nombre) | 8192 en evaluacion | 80.90% | 85.90% / 87.19% | Apache 2.0 |
| `Qwen/Qwen3.6-35B-A3B` (base BF16) | 35B / 3B (nombre) | no disponible | 82.36% | 86.88% / 88.78% | Apache 2.0 |
| `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` (Q8_K_P) | 35B / 3B (nombre) | no disponible | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- La variante "Uncensored / Aggressive" relaja los filtros de rechazo del modelo base, lo que puede producir respuestas inapropiadas, sesgadas o potencialmente daninas; no es recomendable para uso comercial orientado al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; se recomienda validacion externa en aplicaciones criticas.
- La cuantizacion BFP4 introduce una degradacion medible frente al checkpoint de referencia (Mean KL 0.04970, Top-1 89.90%), lo que puede afectar tareas que requieren alta precision.
- El modelo exportado no incluye torre de vision ni capa MTP; no soporta entrada de imagenes ni generacion especulativa.
- La evaluacion de KL se limita a ingles y coreano; no se han validado formalmente otros idiomas.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no se ha verificado en el repositorio.
- La cuantizacion BFP4 esta orientada a hardware Tenstorrent; en GPUs la compatibilidad y el rendimiento no estan verificados.
- La licencia Apache 2.0 del repositorio no cubre derechos sobre marcas registradas de Tenstorrent Inc., mencionadas en el aviso legal del autor.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (uncensored): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmark detallado: BENCHMARKS.md (referenciado en el repositorio del autor)

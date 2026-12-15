# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen
AitherZeal-35B-v2-LB2-v2 es una cuantización sub-1-bit del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Aitherium bajo licencia Apache-2.0. El checkpoint se distribuye como GGUF de 5,207 GiB (5.591.492.480 bytes) con un tipo de cuantización propio denominado `TYPE_LB2_BIN` (tipo GGUF 150) a 0,787 bpp, diseñado para ejecutar un MoE de 35B parámetros dentro de una pestaña de navegador Chromium con WebGPU sobre una GPU de portátil de 12 GB.

La propuesta técnica combina cuantización ponderada por importancia de rango mixto con streaming de la capa de embeddings por token (`PLE`, aproximadamente 1.408 B/token) servida desde `ple.a30.services` mediante streaming por rangos de bytes sobre Cloudflare R2. El autor reporta 20,88 tok/s en decodificación con PLE en caché y 3,31–4,03 tok/s con PLE en vivo por WAN, con paridad exacta de tokens greedy (44/44) frente a la implementación nativa CUDA `awzeal-core`.

Es relevante porque demuestra una vía de despliegue de un MoE grande sin instalación local, a coste cero y con requisitos de VRAM muy reducidos, a cambio de una degradación de calidad sustancial frente a las variantes de mayor precisión de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base); pesos completos en metadatos del Hub: 5.992.756.352 |
| Parametros activos | No disponible (el modelo base es A3B, pero el dato exacto no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sub-1-bit `TYPE_LB2_BIN` (tipo GGUF 150), 0,787 bpp (0,7866 bpp en expertos enrutados), ponderada por importancia y de rango mixto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5,207 GiB / 5.591.492.480 bytes) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, con 40 capas y 256 expertos por capa según los datos de la model card. La cuantización cubre 32,21B parámetros de expertos enrutados en 2,950 GiB, lo que da el ratio de 0,787 bpp. El método empleado, `LB2 v2`, es una cuantización sub-1-bit de rango mixto ponderada por importancia, con un tipo GGUF propio (150) y uso de matriz de importancia (`imatrix`).

El despliegue en navegador se apoya en dos piezas adicionales: streaming por rangos de bytes desde Cloudflare R2 y streaming de la capa de embeddings por token (PLE) desde `ple.a30.services`, con un coste de aproximadamente 1.408 B/token. El autor indica paridad exacta de tokens greedy (44/44) con la implementación CUDA `awzeal-core` v1.5.0+. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución íntegra en navegador de escritorio con WebGPU (Chromium), sin instalación local.
- Streaming de pesos y de embeddings por token, con modo de PLE en caché y modo de PLE en vivo por WAN.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Paridad de decodificación greedy con la implementación CUDA de referencia del mismo autor.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Demostraciones de IA local en navegador: el modelo se carga en una pestaña de Chromium con WebGPU y 5,21 GiB de huella, lo que permite enseñar un MoE de 35B sin instalación ni backend.
- Pruebas de concepto de cuantización sub-1-bit: sirve para evaluar el impacto de 0,787 bpp frente a variantes de mayor precisión de la misma familia (por ejemplo, la variante de 128E con 1,75 bpw y 66,7% en AitherBench, frente al 53,1% de esta).
- Aplicaciones de chat en inglés con requisitos de VRAM mínimos: cabría en GPU de portátil de 12 GB, útil para prototipos conversacionales sin servidor.
- Validación de pipelines de streaming de pesos: el formato y el esquema de streaming por rangos permiten probar arquitecturas de servicio edge con presupuesto de ancho de banda muy bajo (1,4 KB/token de PLE).
- Evaluación comparativa de implementaciones: la paridad 44/44 con `awzeal-core` lo convierte en una referencia para verificar kernels WebGPU frente a CUDA.
- Investigación sobre degradación de calidad en MoE: permite medir la caída de rendimiento (53,1% frente a 66,7% y 73,8% en las variantes superiores) en función del ratio de bits por parámetro.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AitherBench (345 tareas) | 53,1% |
| Ratio de cuantizacion | 0,787 bpp (0,7866 bpp en expertos enrutados) |
| Decodificacion con PLE en cache | 20,88 tok/s (Chromium WebGPU, GPU de portatil de 12 GB) |
| Decodificacion con PLE en vivo por WAN | 3,31–4,03 tok/s |
| Paridad greedy frente a CUDA `awzeal-core` | 44/44 (100,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de AitherBench proceden de la model card del autor y no son comparables con benchmarks públicos de terceros.

## Requisitos de hardware
- VRAM: 5,207 GiB para el cuerpo del modelo en WebGPU, más el streaming de PLE (aproximadamente 1,408 B/token). El autor indica que la variante completa con PLE ocupa del orden de 21,93 GiB en las variantes de la familia, aunque para esta versión concreta no se detalla el total.
- GPU objetivo: GPU de portátil de 12 GB con WebGPU en Chromium de escritorio; el autor cita 20,88 tok/s en ese escenario.
- Cabe en GPU de consumo: sí, en el rango de 12 GB, siempre que el navegador exponga WebGPU.
- Opciones de despliegue: navegador Chromium con WebGPU y streaming desde Cloudflare R2; el ecosistema asociado es `awzeal-core` (CUDA) y `aitherkvcache`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para el tipo GGUF 150.
- Latencia y throughput: 20,88 tok/s con PLE en caché; 3,31–4,03 tok/s con PLE en vivo por WAN. No se proporcionan datos de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 (este) | 35B MoE (base) | No disponible | 53,1% AitherBench; 20,88 tok/s WebGPU | Apache-2.0 | Hugging Face (GGUF) |
| AitherZeal-35B-v2-128E | 35B MoE (base) | No disponible | 66,7% AitherBench; 55–73 tok/s en RTX 5070 Laptop | Apache-2.0 | Release de `aitherkvcache` |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE (base) | 1M | 73,8% AitherBench; 148–179 tok/s en RTX 5090 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia y al modelo base, porque no se dispone de datos de modelos de terceros en la información proporcionada.

## Limitaciones y advertencias
- Calidad degradada: 53,1% en AitherBench frente al 66,7% de la variante 128E y el 73,8% de la variante PTQ1_0-MoTE; el propio autor recomienda esas alternativas para GPU de 12 GB y estaciones de trabajo.
- Solo inglés: la model card declara únicamente `en`, sin cobertura multilingüe documentada.
- Dependencia de servicios externos: el streaming de PLE desde `ple.a30.services` y de pesos desde Cloudflare R2 implica que el modelo no es completamente autónomo en modo en vivo; el throughput cae de 20,88 a 3,31–4,03 tok/s por WAN.
- Formato propietario: el tipo GGUF 150 (`TYPE_LB2_BIN`) no está soportado por las herramientas estándar de inferencia documentadas, lo que limita la portabilidad.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; una cuantización sub-1-bit agrava este riesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los servicios de streaming externos.
- Sesgos: no se publica información sobre sesgos ni sobre composición del dataset de entrenamiento.
- Contexto: no se especifica la longitud de contexto soportada en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 128E: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Variante PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Repositorio `awzeal-core`: https://github.com/Aitherium/awzeal-core
- Servicio de streaming PLE: https://ple.a30.services

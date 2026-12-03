# Beling86/Qwen-Concept-27B-MaxPrefill-W8A8-INT8

## Resumen

Qwen-Concept-27B-MaxPrefill-W8A8-INT8 es una cuantización mixta W8A8 INT8 del modelo de texto ConceptCountry/qwen-concept-27b, publicada por el usuario Beling86. El checkpoint emplea una receta de SmoothQuant v3 combinada con GPTQ sensible a activaciones para maximizar el rendimiento de prefill en GPUs Ampere (sm_80/sm_86), manteniendo además compatibilidad con Ada y Hopper. El objetivo es desplazar el mayor porcentaje posible de FLOPs de prefill a los tensor cores INT8 sin degradar la fidelidad respecto al modelo BF16 original.

El modelo base pertenece a la familia Qwen3.5 (clase Qwen3_5ForCausalLM), es text-only (con la torre de visión eliminada) y conserva una cabeza MTP en BF16 sin tocar en un fichero aparte. La cuantización logra que 374 de los 400 módulos lineales (94,50% de los FLOPs de prefill) se ejecuten en INT8, frente al 72,2% de las recetas W8A8 estándar, a costa de blindar 26 módulos con mayor sensibilidad en W8A16 group_size=128 vía Marlin.

Su relevancia práctica es que consigue un incremento medido de +24,2% en velocidad de prefill single-stream y +13,0% en prefill batched (N=5) sobre el checkpoint W8A8 estándar en una CMP 170HX 64GB, con un coste de fidelidad mínimo (+0,00143 de KLD medio). Está pensado para servir cargas con prompts largos y contextos extensos en vLLM, con decodificación especulativa DFlash2 verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia Qwen3.5 (clase Qwen3_5ForCausalLM), con atención lineal y GDN, más cabeza MTP |
| Parametros totales | 25.907.508.788 (~25,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según configuración de servicio `--max-model-len 262144`) |
| Tipos de cuantizacion | W8A8 INT8 (374 módulos) + W8A16 group_size=128 Marlin (26 módulos); pesos INT8, activaciones INT8 dinámicas por token |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards del backbone + `model-mtp.safetensors` en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con atención lineal y capas GDN, además de una cabeza MTP (multi-token prediction) que se conserva intacta en BF16 para no degradar su precisión. La cuantización no modifica la topología del modelo: mantiene `embed_tokens`, `lm_head`, `in_proj_a/b`, normas, conv1d y `mtp.*` en BF16 limpio, y aplica INT8 únicamente a los módulos lineales seleccionados.

La receta de cuantización se compone de cuatro pasos: calibración nativa en cinco dominios (chat, código agéntico, código, razonamiento con etiquetas think, contexto largo y prosa) con 384 secuencias de 2048 tokens (786K tokens totales) renderizadas con el chat template exacto del modelo; búsqueda offline de proxies sobre 256 hooks evaluando absmax, p95 y mediana con distintos valores de α; barrido empírico de ΔKL sobre 112 módulos candidatos (todos los `mlp.down_proj` y `linear_attn.out_proj`) para seleccionar el conjunto de protección con mejor relación ΔKL/FLOPs bajo un presupuesto del 5,5% de FLOPs en W8A16; y GPTQ secuencial sensible a activaciones con llm-compressor 0.13, con hooks dinámicos por token activos en los 374 módulos W8A8 (287.232 llamadas). El resultado final protege 9 capas `mlp.down_proj` y 17 capas `linear_attn.out_proj` en W8A16.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento explícito mediante etiquetas think (parser `qwen3` en vLLM).
- Generación de código y código agéntico (tool calling y flujos multi-paso).
- Soporte de tool calling / function calling con parser `qwen3_xml`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Contexto largo de hasta 262.144 tokens.
- Decodificación especulativa compatible con DFlash2 (K=7), con longitud media de aceptación verificada de 5,10 tokens por paso.
- Cabeza MTP conservada en BF16 para decodificación multi-token.
- Sin capacidades de visión (torre de visión eliminada del modelo base).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con prompts largos gracias a su ventana de 262.144 tokens y a un prefill acelerado que reduce el tiempo hasta el primer token en contextos extensos.
- Generación de código en producción: soporta tool calling con parser `qwen3_xml` e integración en pipelines de CI/CD donde el coste dominante es el prefill de repositorios o diffs largos.
- Análisis de documentos extensos: con 262K de contexto y KV cache en FP8, permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Agentes multi-paso: la combinación de razonamiento con etiquetas think y tool calling encaja en bucles agénticos donde el modelo planifica, invoca herramientas y sintetiza resultados.
- Servicio de razonamiento por lotes: el +13,0% de mejora en prefill batched (N=5) lo hace adecuado para colas de evaluación o generación masiva donde se procesan varios prompts concurrentes.
- Despliegue en GPUs Ampere de gama profesional: al aprovechar los tensor cores INT8 en el 94,5% de los FLOPs de prefill, es una opción para servir en A100, A10G o CMP 170HX con menor coste por token que el checkpoint BF16.
- Asistentes de código con contexto de repositorio: el soporte de DFlash2 con aceptación del 58,51% acelera la decodificación en tareas de autocompletado o generación de parches.

## Benchmarks y rendimiento

Rendimiento medido en 1× NVIDIA CMP 170HX 64GB (GA100 sm_80) con vLLM v0.32.0 y DFlash2 K=7:

| Métrica | W8A8 estándar (288/400) | MaxPrefill (374/400) | Ganancia |
|---|---:|---:|---:|
| Prefill single, media (3,9K–65,9K) | 2.619,1 tok/s | 3.252,9 tok/s | +24,2% |
| Prefill single ~3,9K / ~8,0K | 2.936,5 / 2.950,3 | 3.729,7 / 3.734,1 | +27,0% / +26,6% |
| Prefill single ~16,3K / ~32,9K / ~65,9K | 2.764,8 / 2.453,3 / 1.990,8 | 3.457,7 / 2.992,8 / 2.350,1 | +25,1% / +22,0% / +18,0% |
| Prefill batch N=5 (3,9K–32,9K) | 2.559,3 tok/s | 2.892,6 tok/s | +13,0% |
| Decode single (4×4096 tok) | 97,8 tok/s | 87,8 tok/s | -10,2% |
| Decode batch N=5 | 336,4 tok/s | 345,1 tok/s | +2,6% |
| DFlash2 K=7 longitud media de aceptación | — | 5,10 tok/paso (58,51%) | Verificado |

Fidelidad end-to-end W8A8 frente a referencia BF16 (48×512 ventanas, 24.528 posiciones):

| Modo | KLD medio | KLD mediana | Top-1 | PPL (Δln) |
|---|---:|---:|---:|---:|
| W8A8 end-to-end (374 W8A8 + 26 W8A16 g128) | 0,02176 | 0,00208 | 96,56% | 48,68 → 48,76 (+0,00163) |
| Solo pesos (hooks de activación desactivados) | 0,02033 | 0,00210 | 96,55% | 48,68 → 48,61 (-0,00141) |

Desglose por dominio:

| Dominio | Ventanas | KLD medio | KLD mediana | Top-1 |
|---|---:|---:|---:|---:|
| reasoning (etiquetas think) | 8 | 0,00983 | 0,00050 | 98,09% |
| chat | 8 | 0,02699 | 0,00047 | 97,85% |
| long | 8 | 0,03343 | 0,00199 | 96,80% |
| code | 4 | 0,04986 | 0,00096 | 96,58% |
| agentic_code | 4 | 0,01553 | 0,00310 | 96,28% |
| prose_mix | 16 | 0,01381 | 0,00506 | 95,10% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~31,25 GiB con DFlash2 (3,58 GiB adicionales); footprint en disco de 28,26 GiB (15 shards + 849 MB del MTP en BF16).
- GPU objetivo principal: Ampere (sm_80/sm_86) como A100, A10G, CMP 170HX; compatible también con Ada y Hopper.
- En una GPU de 64 GB, dejar ~30,5 GB para KV cache (`--kv-cache-memory-bytes 30500000000`) permite servir 5 prompts concurrentes de 66K.
- No cabe en GPUs de consumo de 24 GB en esta configuración INT8 completa; requeriría variantes adicionales no incluidas en este repo.
- Despliegue recomendado con vLLM v0.32.0 o superior, con `--dtype bfloat16`, `--language-model-only`, `--kv-cache-dtype fp8`, `--mamba-cache-mode align`, prefix caching y chunked prefill.
- Decodificación especulativa opcional con DFlash2 (`z-lab/Qwen3.8-27B-DFlash2`, `num_speculative_tokens: 7`).
- Throughput de referencia: 3.252,9 tok/s de prefill single y 87,8 tok/s de decode single en CMP 170HX 64GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen-Concept-27B-MaxPrefill-W8A8-INT8 | ~25,9B | 262.144 | W8A8 + W8A16 mixto | Apache 2.0 | Hugging Face (Beling86) |
| ConceptCountry/qwen-concept-27b (base BF16) | ~25,9B | no disponible | BF16 | no disponible | Hugging Face |
| Checkpoint W8A8 estándar (288/400) referenciado en la model card | ~25,9B | no disponible | W8A8 | no disponible | no disponible |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: KLD medio de 0,02176 y caída de top-1 al 96,56% frente a BF16; el dominio de código es el más afectado (KLD medio 0,04986).
- El decode single pierde un 10,2% de throughput frente al W8A8 estándar (97,8 → 87,8 tok/s); la ventaja se concentra en prefill y en decode batched.
- El rendimiento está medido en una única GPU (CMP 170HX 64GB); no hay datos para A100, H100 u otras GPUs.
- No se especifican idiomas soportados ni sesgos conocidos; el modelo base carece de información pública detallada en la model card consultada.
- La torre de visión ha sido eliminada, por lo que no admite entradas multimodales.
- Requiere vLLM reciente y `--trust-remote-code`; la compatibilidad con llama.cpp, Ollama o TGI no está documentada.
- El uso comercial está permitido por la licencia Apache 2.0 del checkpoint, pero conviene verificar la licencia del modelo base ConceptCountry/qwen-concept-27b, no indicada en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos: no se han publicado evaluaciones específicas de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/Qwen-Concept-27B-MaxPrefill-W8A8-INT8
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2

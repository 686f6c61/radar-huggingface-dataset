# bmswheart/SleepyInkling-Qwen3.6-35B-A3B-adapter

## Resumen

SleepyInkling-Qwen3.6-35B-A3B-adapter es un adaptador de tipo "sleep" desarrollado por Brian Wasielewski y Jeff Bander sobre el modelo base Qwen/Qwen3.6-35B-A3B (35,95B parámetros totales, 3B activos, arquitectura híbrida Gated DeltaNet + Full-Attention MoE). No es un checkpoint completo, sino un conjunto de 703 tensores FP16 (81,34 MiB, 42,6M parámetros entrenables, el 0,1185% del modelo base) que se acopla al modelo congelado sin modificar ninguno de sus pesos.

El adaptador implementa la técnica de refinamiento de KV durante la fase de "sueño" descrita en el paper *Sample-Efficient In-Context Adaptation via Sleep* (arXiv:2611.32802), añadiendo compuertas de escritura value-only en la atención completa, consolidación de estado recurrente y convolucional en las capas Gated DeltaNet, LoRA solo para la fase de sueño y un puente MessageGate en la capa 0 inspirado en Inkling-2-Mini. Su relevancia radica en que mejora el rendimiento en contexto largo y síntesis multi-ventana con un coste de cómputo mínimo (8,4% de sobrecarga en prefill) y sin crecimiento del estado KV.

La versión de diciembre de 2026 añade dos avances sin reentrenamiento: la colocación de la pregunta antes de los pasajes ("Query-First") y la posibilidad de apilar un segundo adaptador ortogonal (SleepyCoconut) para razonamiento latente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sleep sobre base híbrida Gated DeltaNet + Full-Attention MoE |
| Parámetros totales | 42.595.328 entrenables (0,1185% de 35,95B base) |
| Parámetros activos | 3B (heredados del modelo base Qwen3.6-35B-A3B) |
| Longitud de contexto | No disponible (evaluado hasta ~21K en RULER NIAH) |
| Tipos de cuantización | FP16 (pesos del adaptador); bundle 4-bit mixed .asor para el conjunto base+adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`sleep_adapter.safetensors`) + `sleep_adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se compone de 703 tensores FP16 organizados en cuatro bloques: 500 tensores de LoRA solo para sueño (r=32, α=64) repartidos en 30 capas Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), 10 capas de atención completa (`q/k/v/o`) y los `mlp.shared_expert` de las 40 capas; 180 tensores de compuertas de estado recurrente y convolucional (`sleep_gate_{s,c}`); 20 tensores de compuertas de escritura value-only en atención completa (`sleep_gate_v`, sin compuertas K); y 3 tensores del `MessageGateSleepBridge` en la capa 0 (rank 64, con forget/gain tipo tanh inspirado en Inkling-2-Mini).

Todos los pesos del modelo base (incluidos los 256 expertos enrutados por capa, routers MoE, embeddings, norms y la torre de visión) permanecen 100% congelados durante la fase Wake (N=1). El adaptador activa por defecto `sleep_v_only: true`, `sleep_omit_k_gate: true` y `sleep_skip_routed_experts: true`, lo que permite que durante el sueño se omitan los expertos enrutados y solo se procesen las rutas compartidas. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si se empleó RLHF o DPO.

## Capacidades

- Refinamiento de contexto largo durante la fase de sueño, con mejoras en RULER NIAH (~21K) del 41,7% al 91,7% de acierto exacto.
- Síntesis multi-ventana entre documentos (Multi-Window Cross-Doc Synthesis QA), con mejora del 65,3% al 73,6%.
- Extracción numérica de 6 dígitos con 100% de acierto (12/12) en el conjunto evaluado.
- Consolidación de estado recurrente Gated DeltaNet y convolucional en las 30 capas `linear_attn`.
- Compatibilidad con el modo "Query-First" (pregunta antes de pasajes), que mejora 2WikiMultiHopQA de 52,0% a 66,5% EM y MuSiQue 20-doc de 48,5% a 55,5% EM sin reentrenamiento.
- Apilamiento ortogonal con SleepyCoconut (0 claves solapadas) para razonamiento latente: 84% ProsQA, 95% GSM8K, 71,1% macro en 7 suites.
- Capacidades heredadas del modelo base Qwen3.6-35B-A3B (generación de texto, razonamiento, código, matemáticas, visión), sujetas a la activación del adaptador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Recuperación de información en contexto largo: el adaptador eleva la precisión en tareas tipo RULER NIAH con ventanas de ~21K tokens del 41,7% al 91,7%, lo que lo hace adecuado para pipelines de RAG con muchos documentos concatenados.
- Síntesis multi-documento: en tareas que requieren cruzar información de varias ventanas (Multi-Window Cross-Doc Synthesis QA), mejora del 65,3% al 73,6% y lleva `config_override` al 100%, útil para asistentes que consolidan informes dispersos.
- Razonamiento multi-salto sobre bases documentales: con el modo Query-First obtiene 66,5% EM en 2WikiMultiHopQA y 55,5% en MuSiQue 20-doc, aplicable a sistemas de QA sobre corpus técnicos o legales.
- Extracción estructurada de campos numéricos: el 100% de acierto en extracción de 6 dígitos en contexto largo lo hace apto para parsing de facturas, contratos o registros con valores numéricos embebidos en texto extenso.
- Razonamiento matemático con pocos ejemplos: apilado con SleepyCoconut alcanza 95% en GSM8K con `max=512` y 1,79× más rápido, útil en pipelines de resolución de problemas aritméticos con latencia ajustada.
- Despliegue en hardware de consumo: el bundle 4-bit mixed `.asor` de 18 GiB se ejecuta de forma nativa en Apple M3 Ultra con Metal, lo que permite servir el modelo en estaciones de trabajo sin GPU de datacenter.
- Servicio de inferencia con latencia estable: el adaptador añade solo 8,4% de sobrecarga en prefill (143,2 → 132,1 tok/s) y mantiene 118,2 tok/s de decodificación media con MTP-3, adecuado para entornos de producción con SLA estrictos.
- Evaluación de técnicas de adaptación en contexto: útil como referencia reproducible para investigadores que estudian métodos de sueño (sleep) y consolidación de estado en arquitecturas híbridas.

## Benchmarks y rendimiento

| Benchmark | Base (sin adaptador) | Con adaptador | Diferencia |
|---|---|---|---|
| RULER NIAH ~21K (VAL-XXXXXX exacto, n=132) | 5/12 (41,7%) | 11/12 (91,7%) | +50,00 pp, p=0,03125 |
| Extracción numérica 6 dígitos | 11/12 | 12/12 (100,0%) | +1 caso |
| Multi-Window Cross-Doc Synthesis QA (n=72) | 47/72 (65,3%) | 53/72 (73,6%) | +8,33 pp |
| Pooled Multi-Window (n=84) | 52/84 (61,9%) | 64/84 (76,2%) | +14,29 pp, p=0,00418 |
| Pooled 3 suites primarias (n=132, incl. GSM8K 8-shot) | 96/132 (72,7%) | 106/132 (80,3%) | +7,58 pp, p=0,0414 |
| 2WikiMultiHopQA (Query-First, n=200 OOD) | 52,0% EM | 66,5% EM | +14,5 EM, p=2,43e-6 |
| MuSiQue 20-doc (Query-First, n=200 OOD) | 48,5% EM | 55,5% EM | +7,0 EM, p=0,0288 |
| ProsQA (con SleepyCoconut apilado) | No disponible | 84% | No disponible |
| GSM8K (con SleepyCoconut apilado, max=512) | No disponible | 95% | No disponible |
| Macro 7 suites (con SleepyCoconut apilado) | No disponible | 71,1% | 21% menos latencia que Wake |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 81,34 MiB en FP16; el modelo base Qwen3.6-35B-A3B requiere ~72 GB en FP16, ~36 GB en 8-bit y ~18 GB en 4-bit mixed `.asor`.
- GPU recomendadas: Apple M3 Ultra (ejecución nativa Metal verificada con bundle 4-bit de 18 GiB); para FP16 se necesitan A100 80GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: en 4-bit sí es viable en GPUs de 24 GB (RTX 4090) siempre que se use el bundle cuantizado; en FP16 no.
- Opciones de despliegue: el adaptador se distribuye en safetensors y config JSON; la información proporcionada menciona ejecución nativa en Metal con bundle `.asor`; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill 143,2 → 132,1 tok/s (+8,4% de sobrecarga); decodificación media 118,2 tok/s con MTP-3 frente a 120,7 tok/s de Wake (<2,1% de diferencia); crecimiento de estado KV/GDN de +0,00 MB; diferencia de logits en Window-0 de 0,000e+00 (W0_KL = 0,00e+00).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepyInkling-Qwen3.6-35B-A3B-adapter | Adaptador sleep sobre MoE híbrido | 42,6M entrenables (base 35,95B / 3B activos) | ~21K evaluado | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | MoE híbrido Gated DeltaNet + Full-Attention | 35,95B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face |
| SleepyCoconut-Qwen3.6-35B-A3B-adapter | Adaptador ortogonal de razonamiento latente | No disponible (74,26 MiB + router 4,2 KB) | No disponible | Apache-2.0 (implícita) | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base con MessageGate | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo es funcional cuando se acopla al modelo base Qwen/Qwen3.6-35B-A3B; no es un modelo autónomo.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; los sesgos del modelo base se heredan íntegramente.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; las mejoras reportadas se centran en recuperación y síntesis, no en veracidad.
- Limitaciones de contexto o idioma: la evaluación se limita a ~21K tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la sección 4(b) obliga a notificar las modificaciones (el adaptador añade compuertas y LoRA sobre el base).
- El modo Query-First requiere colocar la pregunta antes de los pasajes; el rendimiento fuera de ese formato no está cuantificado.
- La evaluación se realizó con `enable_thinking=false` y decodificación greedy (`T=0`); el comportamiento con muestreo o modo thinking activado no está documentado.
- El apilamiento con SleepyCoconut es una configuración experimental; no se detalla el procedimiento de fusión ni la compatibilidad con versiones futuras del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento personal sin validación comunitaria amplia.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bmswheart/SleepyInkling-Qwen3.6-35B-A3B-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaptador ortogonal SleepyCoconut: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3.6-35B-A3B-adapter
- Paper de referencia (Sleep): https://arxiv.org/abs/2611.32802
- Inspiración MessageGate (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://github.com/brianmswheart
- Perfil del coautor: https://github.com/jeffbander

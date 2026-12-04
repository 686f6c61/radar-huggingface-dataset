# bmswheart/SleepyInkling-Qwen3.6-35B-A3B-adapter

## Resumen

SleepyInkling-Qwen3.6-35B-A3B es un adaptador de consolidación de estado (denominado "sleep adapter") para el modelo base Qwen/Qwen3.6-35B-A3B, desarrollado por Brian Wasielewski y Jeff Bander, MD como release personal. No es un modelo completo, sino un conjunto de 703 tensores FP16 (81,34 MiB, 42.595.328 parámetros entrenables, un 0,1185 % del base) que se acoplan al modelo Qwen sin modificar ninguno de sus pesos. Su objetivo es mejorar el rendimiento en tareas de contexto largo y síntesis multi-ventana mediante un mecanismo de refinamiento de estado inspirado en el método "Wake–Sleep KV Refinement" (arXiv:2611.32802).

La propuesta técnica es un retrofit de consolidación que combina LoRA solo para el ciclo de sueño (r=32, α=64), puertas de escritura sobre la KV de atención completa (value-only, sin K-gate), puertas sobre el estado recurrente y la convolución de las capas Gated DeltaNet, y un puente de mensajes en la capa 0 inspirado en Inkling-2-Mini. El adaptador se activa durante pasadas periódicas de "sueño" (sleep_num_loops: 2, ventana de 256 tokens, bidireccional) mientras todos los pesos del modelo base permanecen congelados.

Es relevante ahora porque demuestra que es posible obtener ganancias medibles en tareas de contexto largo (RULER NIAH, síntesis multi-documento) con un adaptador minúsculo y sin reentrenar el modelo, con un coste de prefill de solo +8,4 % y sin crecimiento de estado KV/GDN. La información procede íntegramente de la model card; no hay datos independientes de terceros ni benchmarks publicados fuera de los reportados por los autores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer híbrido MoE: 30 capas Gated DeltaNet (linear attention) + 10 capas full attention, con 256 expertos enrutados por capa |
| Parámetros totales | 42.595.328 parámetros entrenables en el adaptador (0,1185 % del base de 35,95B) |
| Parámetros activos | 3B activos en el modelo base (MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.6-35B-A3B; la card evalúa a ~21K tokens) |
| Tipos de cuantización | FP16 para el adaptador; el base se cita con bundle 4-bit mixed `.asor` de 18 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`sleep_adapter.safetensors`) + `sleep_adapter_config.json` |
| Tamaño exacto | 81,34 MiB (85.286.712 bytes) |
| SHA-256 | f9260b563fa06c077d939b5b0a8e43011a79f149d867b9c1aff7b89364c4c458 |
| Modelo base | Qwen/Qwen3.6-35B-A3B (`Qwen3_5MoeForConditionalGeneration`) |
| Modo sleep por defecto | sleep_v_only: true, sleep_omit_k_gate: true, sleep_skip_routed_experts: true, sleep_num_loops: 2, sleep_window_size: 256, sleep_bidirectional: true, sleep_in_bridge_type: "message_gate" |

## Arquitectura y entrenamiento

El adaptador se compone de cuatro bloques de tensores: 500 tensores de LoRA solo para sueño (r=32, α=64; 38.338.560 parámetros) distribuidos en 30 capas Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), 10 capas de atención completa (`q/k/v/o`) y los expertos compartidos (`mlp.shared_expert`) de las 40 capas; 180 tensores de puertas de estado recurrente y convolución 1D de GDN (`sleep_gate_{s,c}`, 1.105.920 parámetros); 20 tensores de puertas de escritura value-only en atención completa (`sleep_gate_v`, 2.626.560 parámetros, sin tensores K-gate); y 3 tensores del puente de mensajes de capa 0 (`MessageGateSleepBridge`, rank 64, 524.288 parámetros). Todos los pesos del base —256 expertos enrutados por capa, routers MoE, embeddings, norms, proyecciones y torre de visión— permanecen congelados, con cero claves solapadas.

El método se apoya en el refinamiento KV Wake–Sleep de Lee et al. (arXiv:2611.32802) y en el message gating de Inkling-2-Mini (Thinking Machines Lab, Apache-2.0). La innovación clave es el bypass de expertos enrutados durante el sueño (`sleep_skip_routed_experts: true`), que reduce el coste de las pasadas de consolidación en arquitecturas MoE. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Mejora del rendimiento en tareas de contexto largo sobre el modelo base, concretamente en recuperación de aguja en pajar (RULER NIAH) y extracción numérica de 6 dígitos.
- Síntesis multi-ventana entre documentos (cross-doc synthesis QA), con mejoras en tareas de configuración y trazado de Python.
- Consolidación de estado recurrente GDN y de la KV de atención completa durante pasadas de sueño, sin crecimiento de estado.
- Compatibilidad con el modo thinking del base (las evaluaciones se realizan con `enable_thinking=false`).
- Hereda del base las capacidades de generación de texto, razonamiento, código, matemáticas, tool calling y visión, aunque el adaptador no las modifica ni las entrena.
- No se documentan capacidades multilingües propias ni soporte de audio.

## Casos de uso

- Recuperación de información en documentos largos: el adaptador eleva la precisión en RULER NIAH a ~21K tokens del 41,7 % al 91,7 %, por lo que es adecuado para pipelines de extracción de datos exactos (identificadores, números de 6 dígitos) en corpus extensos.
- Síntesis multi-documento: con ganancias del 65,3 % al 73,6 % en QA de síntesis entre ventanas, encaja en flujos de análisis que requieren cruzar información de varios documentos (por ejemplo, auditoría de configuraciones).
- Generación y trazado de código asistido: triplica el acierto en tareas de `python_trace` (de 2/24 a 6/24), útil en herramientas que razonan sobre ejecución de código en contextos largos.
- Atención al cliente con contexto extenso: al mejorar la retención de información a ~21K tokens sin coste de estado adicional, permite conversaciones multi-turno con historial largo.
- Despliegue en hardware de consumo: el adaptador de 81 MiB se suma a un bundle 4-bit de 18 GiB, viable en equipos con memoria unificada amplia (se cita Apple M3 Ultra con Metal nativo).
- Experimentación en investigación sobre adaptación in-context: sirve como referencia reproducible para estudiar consolidación de estado tipo sleep en arquitecturas híbridas MoE.

## Benchmarks y rendimiento

Datos reportados por los autores en la model card (Apple M3 Ultra, Metal nativo, bundle 4-bit `.asor` de 18 GiB, n=132 greedy T=0, `enable_thinking=false`):

| Benchmark | Base (sin adaptador) | Con adaptador | Delta |
|---|---|---|---|
| RULER NIAH ~21K (VAL-XXXXXX exacto) | 5/12 (41,7 %) | 11/12 (91,7 %) | +50,00 pp (McNemar p=0,03125) |
| Extracción numérica 6 dígitos | 11/12 | 12/12 (100,0 %) | +1 caso |
| Multi-Window Cross-Doc Synthesis QA (n=72) | 47/72 (65,3 %) | 53/72 (73,6 %) | +8,33 pp |
| Pooled Multi-Window (n=84) | 52/84 (61,9 %) | 64/84 (76,2 %) | +14,29 pp (p=0,00418) |
| Pooled 3 suites primarias (n=132, incl. GSM8K 8-shot) | 96/132 (72,7 %) | 106/132 (80,3 %) | +7,58 pp (p=0,0414) |

Rendimiento de inferencia reportado: prefill de 143,2 a 132,1 tok/s (+8,4 % de overhead), decodificación MTP-3 media de 118,2 tok/s (frente a 120,7 tok/s en wake, <2,1 % de pérdida), +0,00 MB de crecimiento de estado KV/GDN y diferencia de logits en ventana 0 de 0,000e+00. No hay benchmarks independientes disponibles.

## Requisitos de hardware

- El adaptador pesa 81,34 MiB en FP16; el requisito real lo marca el modelo base.
- El base se cita desplegado con un bundle 4-bit mixed `.asor` de 18 GiB, viable en Apple M3 Ultra con Metal nativo.
- VRAM estimada para el base en FP16: no disponible en la información proporcionada; en 4-bit, ~18 GiB según la card.
- GPU recomendadas: no disponibles de forma explícita; el único hardware citado es Apple M3 Ultra. Para el base de 35,95B en precisión completa se requerirían GPUs de数据中心 (A100/H100), aunque esto no se confirma en la card.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la evaluación se realizó con Metal nativo y un bundle `.asor`.
- Latencia y throughput: prefill 132,1 tok/s y decodificación 118,2 tok/s en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SleepyInkling-Qwen3.6-35B-A3B (adaptador) | 42,6M entrenables sobre base de 35,95B (3B activos) | No disponible (~21K evaluado) | Apache-2.0 | Adaptador de consolidación de estado; sin benchmarks independientes |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / 3B activos | No disponible | Apache-2.0 | Modelo base sin adaptador; referencia de comparación en la card |
| Inkling-2-Mini (Thinking Machines Lab) | No disponible | No disponible | Apache-2.0 | Inspiración del message gating; no es un adaptador equivalente |

No se dispone de comparaciones con otros adaptadores de consolidación de estado ni con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por los autores, con muestras pequeñas (n entre 12 y 132) y un único entorno de hardware; no hay validación independiente.
- El adaptador no modifica las capacidades del base fuera del ciclo de sueño; cualquier mejora depende de activar correctamente los parámetros de sleep.
- Las ganancias en algunas tareas son modestas (por ejemplo, `python_trace` pasa de 2/24 a 6/24) y podrían no generalizar a otros dominios.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico del adaptador.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribución de la sección 4(b) y las licencias del base y de los componentes inspiradores.
- El despliegue requiere integrar el adaptador con el base Qwen3.6-35B-A3B y su configuración de sueño; no es un checkpoint autónomo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bmswheart/SleepyInkling-Qwen3.6-35B-A3B-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper del método: https://arxiv.org/abs/2611.32802
- Inspiración del message gating: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://github.com/brianmswheart
- Perfil del coautor: https://github.com/jeffbander

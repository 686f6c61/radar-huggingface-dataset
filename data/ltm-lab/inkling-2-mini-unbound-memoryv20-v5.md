# LTM-Lab/Inkling-2-Mini-Unbound-MemoryV20-v5

## Resumen

Inkling-2-Mini-Unbound-MemoryV20-v5 es un modelo multimodal de tipo image-text-to-text desarrollado por LTM-Lab, construido sobre el checkpoint base nokeepai/Inkling-2-Mini-Unbound (v3, con bucle nativo de 3 pasadas). Su rasgo definitorio es la incorporacion de un estado de memoria parametrica de largo plazo de 16,0 MiB en FP16 (32,0 MiB en FP32), implementado como memoria asociativa de rango completo directo con 64 cabezas, 512 dimensiones de clave y 256 dimensiones de valor, que se activa en cuatro puntos de lectura del modelo.

La propuesta del modelo es escalar la capacidad de memoria parametrica a lo largo de ventanas de contexto que van de 10K a 262K tokens, sin depender de un aumento del contexto de atencion. Segun la model card, el estado latente de 16 MiB aporta una ganancia de +3,7685 nats en perplejidad durante el preentrenamiento de la etapa 1.5, lo que equivale a una reduccion de perplejidad de 43,3 veces. El modelo tiene 27.026.152.431 parametros totales segun los pesos en safetensors y el repositorio ocupa 22,7 GB.

Es relevante ahora porque propone una via alternativa a la ventana de contexto clasica para tareas de memoria de largo plazo (persona, dialogo multi-sesion, seguimiento de eventos), y porque el autor publica comparativas internas frente a sus propias variantes V20-v3 (4 MiB) y V20-v4-MLA (32 MiB). El modelo esta publicado con licencia Apache 2.0 y soporte para transformers y sglang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con bucle nativo (Loop-3) y memoria asociativa parametrica de largo plazo (no MoE pese a la denominacion "MoE" de la model card) |
| Parametros totales | 27.026.152.431 (pesos safetensors) |
| Parametros activos | no disponible (la model card menciona "26.4B MoE" pero no detalla expertos ni parametros activos) |
| Longitud de contexto | 262K tokens de entrada / 128K tokens de salida (presupuesto de servicio) |
| Tipos de cuantizacion | FP16 y FP32 para el estado de memoria; pesos en 8-bit (tag modelopt); FP8 E4M3 para KV cache en sglang |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code); estado de memoria en .safetensors de 16.777.992 bytes (16,0 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini-Unbound con un bucle nativo de 3 pasadas (num_passes=3). Sobre esa base se anade un estado de memoria asociativa de rango completo directo con 64 cabezas y dimensiones D_k=512 y D_v=256, lo que supone el doble de capacidad ortogonal de claves por cabeza que la variante V20-v3 (D_k=128) y elimina los cuellos de botella de bajo rango de la variante MLA (site_q_proj, stem_v_proj y site_out_proj son de rango completo en los cuatro sitios de lectura [2, 5, 8, 11]). El codificador contextual que rodea la memoria es de 1024 dimensiones, 4 capas y 16 cabezas, con 637,5M parametros en FP32.

El entrenamiento se estructura en tres etapas: 4.000 pasos de Stage-1, 1.500 pasos de Stage-1.5 de preentrenamiento y 3.000 pasos de Stage-2 SFT sobre el bucle nativo Loop-3. La model card indica el uso de BPTT exacto con checkpointing de horizonte completo (bptt_window=48) y la desactivacion del Surprise Gate (v20_use_surprise_gate=False). No se detalla la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es el doble canal de memoria (parametrica y de archivo) con estado latente compacto, junto con decodificacion DSPARK, atencion FlashAttention 4 y KV cache en FP8 E4M3 para el servicio.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Memoria de largo plazo parametrica: retencion de informacion a lo largo de flujos de hasta 262K tokens mediante un estado latente de 16 MiB.
- Recuperacion de hechos y seguimiento de eventos en contextos largos (evaluado en PersonaMem, MemBench, LoCoMo y BEAM).
- Capacidad de continuar el aprendizaje (tag continual-learning) sobre el estado de memoria.
- Soporte multilingue limitado a ingles, chino, japones y coreano.
- Modelo sin censura declarada (tag uncensored).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en sglang.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistentes con memoria de usuario persistente: el estado de 16 MiB permite retener preferencias y hechos de una persona a lo largo de sesiones, evaluado en PersonaMem-32K con un 66,67% en modo hibrido.
- Analisis de dialogos multi-sesion: LoCoMo-32K+ mide la recuperacion de informacion en conversaciones largas, con un 68,05% en modo hibrido, adecuado para resumenes y seguimiento de clientes.
- Procesamiento de flujos de eventos extensos: la model card reporta la ingesta y drenaje de un flujo de 250K tokens (220 eventos) en 12,34 s usando solo 16.222 tokens de prompt, lo que abarata el coste frente al prefill completo.
- Sistemas de atencion al cliente con historial largo: el presupuesto de 262K de entrada y 128K de salida permite mantener conversaciones con mucho contexto acumulado.
- Analisis de documentos e imagenes combinados: el pipeline image-text-to-text habilita la extraccion de informacion de capturas o documentos escaneados junto con texto.
- Investigacion en memoria parametrica: el modelo sirve como banco de pruebas para estudiar el escalado de memoria latente frente a la ventana de atencion, con checkpoints comparables publicados por el mismo autor.
- Despliegue de agentes con estado persistente en sglang: el streaming con VRAM O(1) (64,8 / 97,9 GB planos sobre ~3M tokens evaluados) facilita servir sesiones largas sin crecimiento de memoria.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan variantes internas servidas en el mismo stack de 262K con sglang, FA4, FP8 KV y DSPARK, evaluadas por un juez OmniMemEval.

| Benchmark (horizonte / n) | Base Unbound sin memoria | V20-v3 (4 MiB) hibrido | V20-v4-MLA (32 MiB) hibrido | V20-v5 (16 MiB) hibrido | V20-v5 puro-latente |
|---|---:|---:|---:|---:|---:|
| MemBench-40 (0-10K, n=40) | 15,00% | 85,00% | 85,00% | 85,00% | 40,00% |
| PersonaMem-32K (32K, n=54) | 35,19% | 75,93% | 57,41% | 66,67% | 46,30% |
| MemBench-32K+ (>=36K, n=200) | no disponible | 73,00% | 64,00% | 72,00% | 40,00% |
| LoCoMo-32K+ (>=38K, n=385) | no disponible | 72,73% | 62,34% | 68,05% | 10,13% |
| BEAM-100K (~120K, n=100) | no disponible | 42,00% | 40,00% | 38,00% | 17,00% |
| BEAM-262K (~250K, n=88) | no disponible | 30,68% | 26,14% | 29,55% | 14,77% |
| Media 4 benchmarks 36K-262K | no disponible | 54,60% | 48,12% | 51,90% | 20,48% |
| Stage 1.5 PT dev_pt_gain | no disponible | +3,0155 | +3,4590 | +3,7685 | no disponible |
| Held-Out Test EM / Contains | no disponible | 78,1% / 84,4% | 78,1% / 78,1% | 87,5% / 90,6% | no disponible |
| Velocidad DSPARK (128K) | no disponible | ~460 tok/s | 462,4 tok/s | 612,7 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card reporta 64,8 GB y 97,9 GB de VRAM plana (streaming O(1)) sobre aproximadamente 3M tokens evaluados con el stack sglang de 262K.
- GPU recomendadas: no se especifican modelos concretos; por el volumen de VRAM reportado se requiere hardware de clase A100/H100 o superior para el servicio completo a 262K.
- Cabe en GPU de consumo: no disponible; los 22,7 GB de pesos en FP16 y el estado de memoria de 16 MiB sugieren que no cabe en GPU de consumo de 24 GB con margen para contexto largo.
- Opciones de despliegue: transformers (libreria declarada) y sglang (imagen lovewin10/sglang-v17 con FA4, FP8 E4M3 KV y DSPARK). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 612,7 tok/s con presupuesto de 128K mediante DSPARK + FA4 + FP8 KV, un 32,5% mas rapido que la variante Loop-5; ingesta y drenaje de 250K tokens en 12,34 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria latente | Licencia | Rendimiento (media 36K-262K) |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-MemoryV20-v5 | 27,0B | 262K entrada / 128K salida | 16 MiB | Apache 2.0 | 51,90% hibrido |
| Inkling-2-Mini-Unbound-MemoryV20-v4-MLA | no disponible | 262K | 32 MiB | Apache 2.0 | 48,12% hibrido |
| Inkling-2-Mini-Unbound-MemoryV20-v3 | no disponible | 262K | 4 MiB | Apache 2.0 | 54,60% hibrido |
| nokeepai/Inkling-2-Mini-Unbound (base) | no disponible | no disponible | sin memoria | no disponible | 15,00% en MemBench-40 |

Las tres variantes V20 comparten autor y stack de evaluacion; la comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son internos, generados por el propio autor con un juez automatico (gpt-6.1-sol OmniMemEval) y comparan solo variantes de la misma familia; no hay validacion independiente.
- La model card se autodenomina "MoE" pero no detalla expertos ni parametros activos; la cifra de 26,4B no coincide con los 27,026B de los pesos safetensors.
- El tag "uncensored" implica ausencia de filtros de seguridad, lo que supone un riesgo para despliegues en produccion orientados al publico general.
- Riesgo de alucinacion no cuantificado; el modo puro-latente muestra caidas fuertes en algunos benchmarks (LoCoMo-32K+ cae al 10,13%), por lo que el modo hibrido es preferible.
- Cobertura linguistica limitada a en, zh, ja y ko; no se declara soporte de castellano.
- El modelo depende de codigo personalizado (custom_code) y de una imagen sglang concreta, lo que complica la portabilidad y la reproducibilidad.
- El estado de memoria es un artefacto entrenado; su comportamiento fuera de los dominios evaluados (persona, dialogo, eventos) no esta caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base nokeepai/Inkling-2-Mini-Unbound deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Unbound-MemoryV20-v5
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Imagen de servicio sglang: lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v5-dspark-fp8kv (referenciada en la model card, sin URL publica)
- Paper, blog, repositorio o demo adicionales: no disponible

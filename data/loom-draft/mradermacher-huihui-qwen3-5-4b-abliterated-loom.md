# loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `Huihui-Qwen3.5-4B-abliterated.Q4_K_M.gguf` de mradermacher, que a su vez deriva de una variante abliterated del modelo Qwen3.5-4B de Alibaba. No es un modelo entrenado de nuevo: es un artefacto de portabilidad que empaqueta el GGUF sin modificar para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientado específicamente a hardware Strix Halo.

La relevancia de este paquete es de infraestructura más que de modelado: ofrece una alternativa a llama.cpp ROCm con mejoras medidas de prefill (hasta +59 % en documentos de 1k tokens) y paridad en decodificación (+2-3 %) sobre un AMD Strix Halo a 85 W. El modelo subyacente es un transformer denso de 4B parámetros en cuantización Q4_K_M, con una ventana de contexto servida de 40.960 tokens por petición y soporte de un único stream concurrente.

El paquete se publica como borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, según el nombre del checkpoint base) |
| Parametros totales | 4B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve ese preset |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3.5 con 4B parámetros, en una variante "abliterated" (técnica de edición de pesos que elimina direcciones de rechazo para reducir las negativas del modelo) producida por Huihui-ai y cuantizada a Q4_K_M por mradermacher. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

El artefacto publicado aquí no modifica los pesos: `loom-port` (commit `85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, sin LLM en el bucle de generación. El runtime Loom ejecuta los kernels generados sobre ROCm/hrx-system (`cffb8e5e85`) con backports de loom-port. El paquete incluye ajustes de rendimiento como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos en un único turno.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: no determinado en la información disponible.
- Razonamiento / modo thinking: no determinado en la información disponible.
- Esfuerzo de razonamiento (reasoning effort): no aplicable en este paquete.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API OpenAI, por lo que se integra directamente en clientes tipo chat sin adaptadores adicionales. La ventana de 40.960 tokens permite mantener conversaciones largas en un solo stream.
- Procesamiento de documentos largos en local: el prefill medido de 1.377 a 2.757 tok/s según el tamaño del documento (1k-32k tokens) hace viable el análisis de contratos, informes o artículos de decenas de miles de tokens en hardware de consumo de gama alta (Strix Halo a 85 W).
- Prototipado de aplicaciones con la API de OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible apunta a `http://127.0.0.1:8080` y permite desarrollar y probar flujos sin coste de API en la nube.
- Evaluación de runtimes alternativos a llama.cpp en ROCm: el paquete incluye benchmarks reproducibles frente a `llamacpp-rocm/b1412` con la misma GPU y los mismos prompts, útil para equipos que comparan motores de inferencia en AMD.
- Generación de texto sin restricciones de contenido: la variante abliterated reduce las negativas del modelo base, lo que puede interesar en aplicaciones de escritura creativa o investigación sobre comportamiento de modelos, siempre con revisión humana.
- Despliegue en entornos sin GPU NVIDIA: al depender de ROCm/hrx-system y estar optimizado para Strix Halo, cubre un nicho de hardware integrado AMD que no está bien servido por los stacks CUDA habituales.
- Inferencia de un solo usuario en estación de trabajo: con 1 petición concurrente y 70 tok/s de decodificación en prompt corto, encaja en escenarios interactivos individuales más que en servicios multiusuario.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts. Mediana de 3 sesiones; margen dentro de ±3 % considerado empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,0 | +3 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 50,4 | +2 % |
| Prefill tok/s, documento 1k | 2.695,9 | +59 % |
| Prefill tok/s, documento 2k | 2.757,0 | +53 % |
| Prefill tok/s, documento 8k | 2.517,1 | +37 % |
| Prefill tok/s, documento 16k | 1.992,7 | +17 % |
| Prefill tok/s, documento 32k | 1.377,5 | -7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 4B ocupa típicamente alrededor de 2,5-3 GB de pesos, más la caché KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch (X2-LA03-S04-D08) con límite de 85 W.
- GPU NVIDIA: no aplicable; el runtime depende de ROCm/hrx-system.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo; no hay datos para GPUs discretas AMD o NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.
- Latencia y throughput: 70 tok/s de decode en prompt corto, 50,4 tok/s a 32k de contexto; prefill de 1.377 a 2.757 tok/s según tamaño del documento.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF | 4B (Q4_K_M) | según runtime | referencia base; llama.cpp ROCm sirve el mismo GGUF | MIT (según este paquete) | Hugging Face, GGUF |
| Huihui-Qwen3.5-4B-abliterated (upstream) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-4B (modelo original) | 4B | no disponible en la información | no disponible | no disponible | Hugging Face |
| Este paquete Loom | 4B (Q4_K_M) | 40.960 tokens | +2-3 % decode y hasta +59 % prefill vs llama.cpp ROCm en Strix Halo | MIT | Hugging Face, formato Loom |

La comparativa de calidad con modelos de 4B de otros fabricantes (Llama, Gemma, Phi) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit indicado.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia publicada, por lo que la fidelidad numérica frente a llama.cpp no está verificada.
- Concurrencia limitada a 1 petición: no apto para servicios multiusuario sin replicar instancias.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado.
- La entrada de imagen del modelo upstream no está soportada por Loom.
- Tool calling y modo thinking no determinados: no asumir su funcionamiento en producción.
- La variante abliterated elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o no alineadas; requiere filtros y revisión humana en aplicaciones de cara al público.
- Riesgo de alucinación propio de un modelo de 4B en cuantización Q4_K_M; no se han publicado evaluaciones de calidad.
- Idiomas soportados no disponibles; no asumir cobertura multilingüe más allá del inglés y chino habituales en la familia Qwen.
- El margen de prefill se invierte a 32k de contexto (-7 % frente a llama.cpp).
- Dependencia de ROCm/hrx-system y de hardware AMD; no hay soporte documentado para CUDA.
- Licencia MIT declarada en este paquete; verificar la licencia del modelo upstream antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom
- GGUF base: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50598566811
- Modelo upstream citado en la API: huihui-ai/Huihui-Qwen3.5-4B-abliterated (sin URL directa en la información disponible)

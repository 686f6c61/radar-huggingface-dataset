# jabbatheduck/Qwen3.8-27B-UBTree

## Resumen

Qwen3.8-27B-UBTree es un checkpoint cuantizado en formato `.basalt` (NVFP4) del modelo Qwen3.8-27B-QUASAR-NVFP4, publicado por el usuario jabbatheduck. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: empaqueta los pesos del modelo base junto con una cabeza de borrador especulativo UBTree64 de vocabulario completo, optimizada para la librería Basalt sobre GPUs NVIDIA Blackwell (sm_120).

Su relevancia es puramente de inferencia: el objetivo es acelerar la decodificación mediante speculative decoding con verificación en árbol (tree drafting con verificación multi-slot y rechazo multi-hijo GPU SpecInfer), manteniendo la calidad del modelo base. Según la model card, la perplejidad y la divergencia KL frente al BF16 son idénticas a las del checkpoint sin la cabeza especulativa, lo que indica que la aceleración no degrada la distribución de salida.

El modelo base declarado es Qwen3.8-27B en su variante QUASAR-NVFP4, del que no se aportan detalles de arquitectura, datos de entrenamiento ni número de parámetros activos en la información disponible. El repositorio ocupa 21,2 GB en disco (19,8 GiB) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; el artefacto anade cabeza de speculative decoding UBTree64) |
| Parametros totales | no disponible (el nombre sugiere 27B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato `.basalt`); KV cache en int8 (`--kv int8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (NVFP4), 19,8 GiB / 21,2 GB en disco |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrido) ni sobre sus datos de entrenamiento, número de tokens, composición del dataset o fases de alineamiento (RLHF/DPO). Lo que sí documenta la model card es la capa añadida: una cabeza de borrador especulativo UBTree64 que opera sobre el vocabulario completo de 248K tokens, con tree drafting por lotes, verificación multi-slot en árbol y muestreo de rechazo multi-hijo GPU SpecInfer. Esto permite generar y verificar múltiples candidatos por paso de decodificación.

El checkpoint se distribuye cuantizado en NVFP4 y está empaquetado específicamente para Basalt sobre NVIDIA Blackwell (sm_120). No se documenta ningún proceso de entrenamiento adicional sobre el modelo base más allá de la construcción de la cabeza de borrador y la cuantización.

## Capacidades

- Generación de texto: es la tarea declarada en el pipeline (`text-generation`).
- Decodificación especulativa acelerada: integra UBTree64 con verificación en árbol y rechazo multi-hijo.
- Soporte de KV cache en int8 para reducir huella de memoria.
- Decodificación concurrente: la model card reporta escalado con `c=1 → c=2 → c=4`.
- Modo muestreado y modo greedy: se documentan tasas de throughput para ambos.
- Tool calling, function calling, agentes, visión, audio, matemáticas o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de generación de texto de baja latencia en una sola GPU Blackwell: el checkpoint está pensado para `basalt serve` con `--kv int8`, y reporta 292,5 tok/s en conversación greedy sobre una RTX 5090, lo que lo hace adecuado para chat interactivo en producción con una única GPU consumer de gama alta.
- Generación de salida estructurada (JSON, código, plantillas): el benchmark `tg struct` alcanza 819,4 tok/s en greedy, por lo que encaja en pipelines que producen respuestas con formato fijo y requieren alto throughput.
- Redacción de prosa y contenido largo: con 225,4 tok/s en `tg prose`, es viable para generación de documentos y resúmenes donde prima el caudal sobre la latencia por token.
- Despliegue con concurrencia moderada: el escalado reportado (269 → 331 → 438 tok/s de c=1 a c=4) permite atender varias sesiones simultáneas en un solo nodo sin replicar el modelo.
- Prefill de contextos largos: `pp16384` a 13.362 tok/s indica que procesa prompts de 16K tokens con rapidez, útil para RAG o análisis de documentos extensos (siempre que el contexto real del modelo base lo permita, dato no disponible).
- Evaluación comparativa de técnicas de speculative decoding: al incluir métricas de KLD, PPL y same top-1 frente a BF16, sirve como referencia para medir el coste de calidad de la cuantización NVFP4 y de la cabeza de borrador.
- Integración en entornos de investigación sobre Blackwell: útil para probar Basalt, NVFP4 y tree drafting en sm_120 antes de adoptarlos en un pipeline propio.

## Benchmarks y rendimiento

Calidad (20-chunk KLD / PPL frente a BF16), medida en RTX 5090 a 475 W con `--kv int8`:

| Metrica | UBTree | QUASAR-NVFP4 (DFlash 2) |
|---|---|---|
| PPL 20-chunk | 7,0296 ± 0,2443 | 7,0296 ± 0,2443 |
| PPL base BF16 | 6,9305 | 6,9305 |
| ln(PPL/base) | 0,01420 | 0,01420 |
| KLD media | 0,02559 | 0,02559 |
| KLD mediana / p99 / max | 0,01070 / 0,2770 / 2,0904 | 0,01070 / 0,2770 / 2,0904 |
| Same Top-1 | 93,00% | 93,00% |
| Media \|dlogp\| (top-1 base) | 0,08460 | 0,08460 |

Throughput (`basalt-bench`, `--kv int8`):

| Benchmark | UBTree | QUASAR-NVFP4 (DFlash 2) |
|---|---|---|
| pp16384 | 13.362 tok/s | no disponible |
| tg conv (greedy, ABBA) | 292,5 tok/s (+8,1%) | 270,5 tok/s |
| tg struct (greedy, ABBA) | 819,4 tok/s | 816,7 tok/s |
| tg prose (greedy, ABBA) | 225,4 tok/s (+4,1%) | 216,6 tok/s |
| tg conv (sampled, GPU SpecInfer) | 277 tok/s | no disponible |
| tg struct (sampled, GPU SpecInfer) | 802 tok/s | no disponible |
| tg prose (sampled, GPU SpecInfer) | 208 tok/s | no disponible |
| Decodificacion concurrente (c=1 → c=2 → c=4) | 269,0 → 331,2 → 438,1 tok/s (+63% en c=4) | no disponible |

No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 19,8 GiB en disco en NVFP4; a ello hay que sumar la KV cache en int8 y el overhead de la cabeza de borrador. No se publica una cifra exacta de VRAM total.
- GPU objetivo: NVIDIA Blackwell, arquitectura sm_120. La model card cita explícitamente la RTX 5090 a 475 W como plataforma de medida.
- Cabe en GPU consumer: sí, al menos en RTX 5090 (32 GB), según las pruebas reportadas.
- GPUs no soportadas: no se documenta compatibilidad con Ada, Ampere, Hopper ni con hardware no NVIDIA.
- Despliegue: servidor `basalt serve` de la librería Basalt (`./bin/basalt serve --model ... --kv int8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (292,5 tok/s en conversación greedy, 819,4 tok/s en estructurado, 13.362 tok/s en prefill de 16K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Aceleracion | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-UBTree | no disponible (27B en el nombre) | no disponible | `.basalt` NVFP4 + UBTree64 | Speculative decoding en arbol | Apache 2.0 |
| Qwen3.8-27B-QUASAR-NVFP4 | no disponible | no disponible | `.basalt` NVFP4 (DFlash 2) | Sin UBTree64 | Apache 2.0 (heredada) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el checkpoint base sin la cabeza UBTree64, que mantiene idéntica calidad (PPL y KLD) y ofrece entre un 4,1% y un 8,1% menos de throughput en los escenarios medidos.

## Limitaciones y advertencias

- No es un modelo entrenado: es un artefacto de despliegue ligado a la librería Basalt y a GPUs Blackwell sm_120; no funcionará con runtimes estándar (transformers, vLLM, llama.cpp) sin conversión.
- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento del modelo base; no se puede evaluar su idoneidad multilingüe ni su ventana real.
- Riesgo de alucinación: inherente al modelo base; no se aportan evaluaciones de factualidad.
- Sesgos: no documentados.
- La cuantización NVFP4 introduce una divergencia medible frente a BF16 (KLD media 0,02559, same top-1 93,00%), aceptable según el autor pero no nula.
- Las cifras de throughput proceden de una única configuración (RTX 5090, 475 W, `--kv int8`) y no son extrapolables a otro hardware.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 y del Qwen3.8 original antes de desplegar en producción.
- El repositorio tiene 55 descargas y 0 likes: validación comunitaria prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/jabbatheduck/Qwen3.8-27B-UBTree
- Modelo base: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Librería Basalt: https://github.com/jesdga95/basalt
- Paper SpecInfer: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada

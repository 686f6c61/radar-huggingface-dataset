# Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP

## Resumen

Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP es una cuantizacion de precision mixta realizada con AutoRound sobre el modelo Qwen/Qwen3.8-Flash-Next, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) orientado a generacion de texto. La cuantizacion emplea un promedio de 3,55 bits por peso considerando pesos empaquetados, escalas, puntos cero y las partes mantenidas en BF16, lo que reduce el peso del backbone no-PLE en GPU a 52,0 GiB frente a los cientos de gigabytes de la version en precision completa.

El checkpoint incluye ademas una cabeza de decodificacion especulativa MTP (Multi-Token Prediction) empaquetada en W4 g128 simetrico, con un coste adicional de 1,3 GiB. La tabla de embeddings por capa (PLE, 51,2 B de parametros) se mantiene en FP8 E4M3 con su escala global oficial de Qwen (~47,7 GiB) y esta pensada para ser descargada a memoria host mediante vLLM. El modelo esta disenado especificamente para servir con vLLM y requiere un parche previo (`vllm-patch.py`) para el lookup de bit-width en RoutedExperts.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano con decodificacion especulativa en infraestructura GPU de gama alta pero manejable, manteniendo una fidelidad alta frente al BF16 original (KL media de 0,107 en evaluacion full-vocabulary y 91,7% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion lineal GDN, self-attention QSA y hyper-connections; modelo base Qwen/Qwen3.8-Flash-Next |
| Parametros totales | no disponible (el recuento del repo no esta verificado; el backbone no-PLE ocupa 52,0 GiB en GPU y la PLE suma 51,2 B de parametros en FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AutoRound mixed-precision: W4A16 g128 sym, W3A16 g64 sym, W3A16 g128 sym, W8A16 g128 sym, BF16, FP8 E4M3 (PLE); promedio 3,55 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `auto_round:auto_gptq`), shards PLE en `ple-*.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next presenta una arquitectura MoE con componentes hibridos: atencion lineal GDN (Gated Delta Network), self-attention QSA (con `indexer.index_qk_proj`), hyper-connections y una tabla de embeddings por capa (PLE) de 51,2 B de parametros. La cuantizacion se aplica de forma diferenciada por componente: los expertos enrutados de las capas 46 y 47 se mantienen en W4A16 g128 simetrico; los de 11 capas (1, 3, 37, 38, 39, 40, 41, 42, 43, 44, 45) en W3A16 g64 simetrico; y los de las 35 capas restantes en W3A16 g128 simetrico. La atencion lineal GDN, la self-attention QSA y los expertos compartidos (`mlp.shared_expert`) se cuantizan en W8A16 g128 simetrico, mientras que gates, proyecciones `in_proj_a/b`, hyper-connections, proyecciones PLE, embeddings, LM head y normas permanecen en BF16. La PLE usa el tensor FP8 E4M3 oficial de Qwen con su escala global.

El proceso de cuantizacion emplea AutoRound 0.16.1 (SignRound) con 192 x 2.048 tokens (0,39 M tokens) de un conjunto de calibracion balanceado en cinco dominios (chat, codigo, matematicas, contexto largo y prosa) usando la plantilla ChatML de Qwen. La cabeza MTP (`mtp.layers.0`) se empaqueta con expertos en W4A16 g128 sym, `self_attn` (incluido `index_qk_proj`) y `fc_*` en W8A16 g128 sym, y gate/shared/HC/normas en BF16. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tags `conversational`).
- Razonamiento y matematicas: la evaluacion de fidelidad incluye dominios de math y chat con KL reducida.
- Generacion de codigo: dominio code evaluado con 95,6% de acuerdo top-1 frente al BF16.
- Procesamiento de contexto largo: el conjunto de calibracion incluye dominio long-context.
- Decodificacion especulativa mediante cabeza MTP empaquetada (W4 g128 sym), que acelera la generacion en vLLM.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM.
- No se dispone de informacion sobre tool calling, function calling, agentes, capacidades multilingues especificas, vision, audio ni modo thinking.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo puede gestionar conversaciones multi-turno con la plantilla ChatML de Qwen, sirviendose en vLLM con la cabeza MTP para reducir latencia por token generado.
- Generacion de codigo asistida: el dominio code mantiene un 95,6% de acuerdo top-1 con el BF16 y un PPL practicamente identico (1,810 → 1,830), lo que lo hace adecuado para autocompletado y generacion de codigo en pipelines internos.
- Razonamiento matematico: el dominio math presenta KL media de 0,060 y 94,8% de acuerdo top-1, apto para resolver problemas matematicos en entornos de evaluacion o tutoria.
- Procesamiento de documentos largos: el dominio long-context del calibrado y la arquitectura hibrida GDN/QSA permiten trabajar con entradas extensas, aunque la longitud de contexto exacta no esta documentada.
- Despliegue en infraestructura GPU de gama alta: el backbone no-PLE ocupa 52,0 GiB en GPU y la PLE se descarga a memoria host, lo que permite servir el modelo en nodos con GPU de 80 GB o superiores.
- Evaluacion comparativa de cuantizaciones: la model card proporciona metricas de fidelidad KL full-vocabulary por dominio, util para investigar el impacto de la cuantizacion mixta en modelos MoE.
- Decodificacion especulativa en produccion: la cabeza MTP incluida permite acelerar la inferencia en vLLM sin cargar un modelo draft separado.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (KL teacher-forced full-vocabulary sobre 24 x 1.024 tokens, con PLE activa en ambos):

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL (BF16 → Quant) |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 24552 | 0,107 | 0,0085 | 1,77 | 91,7% | 3,486 → 3,408 |
| Chat | 10230 | 0,106 | 0,026 | 1,44 | 88,7% | 7,668 → 6,898 |
| Code | 5115 | 0,089 | 0,0003 | 1,70 | 95,6% | 1,810 → 1,830 |
| Math | 5115 | 0,060 | 0,0026 | 1,19 | 94,8% | 2,317 → 2,388 |
| Prose | 4092 | 0,192 | 0,0062 | 2,67 | 90,4% | 1,837 → 1,986 |

P99.9 KL: 4,8578; max: 14,022. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 52,0 GiB para el backbone no-PLE en GPU, mas 1,3 GiB de la cabeza MTP; la PLE (~47,7 GiB en FP8) se descarga a memoria host mediante vLLM (`cpu_offload: true`), por lo que se requiere RAM de host adicional del orden de 48 GiB.
- GPU recomendadas: GPU con 80 GB o mas de VRAM (A100 80GB, H100, H200) para alojar el backbone y la cabeza MTP con margen para KV cache.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) ni en GPUs de gama profesional de 48 GB.
- Opciones de despliegue: vLLM con `--trust-remote-code --dtype bfloat16 --engram-config '{"cpu_offload": true, "use_thp": true}'` y aplicando previamente `vllm-patch.py`; no se documentan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP | no disponible (backbone 52,0 GiB + PLE 51,2 B) | no disponible | safetensors (AutoRound mixed-precision) | no disponible | Hugging Face, 91 descargas |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | no disponible | no disponible | safetensors BF16 | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en la model card del modelo base Qwen/Qwen3.8-Flash-Next.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Requiere aplicar `vllm-patch.py` antes de servir con vLLM; sin el parche, el lookup de bit-width en RoutedExperts falla.
- Depende de `--trust-remote-code` y de la configuracion `engram-config` para la descarga de la PLE a memoria host; sin `cpu_offload` la PLE no cabe en GPU.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; la cuantizacion introduce desviaciones (KL P99 de 1,77 en overall y P99.9 de 4,8578), especialmente en prosa (KL media 0,192).
- El dominio prose muestra la mayor degradacion relativa (PPL 1,837 → 1,986), por lo que la generacion creativa o literaria puede verse mas afectada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto maxima.
- El checkpoint esta disenado exclusivamente para vLLM; no se documenta compatibilidad con otros motores de inferencia.
- Solo 91 descargas y 0 likes: el modelo tiene validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next

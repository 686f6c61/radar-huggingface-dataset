# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v10-GGUF es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por Luminary Analytics en formato GGUF para su uso con llama.cpp. Se trata de un modelo Mixture of Experts (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3B parámetros activos por token, afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre tareas verificables de matemáticas de Olimpiada, ciencia a nivel de doctorado y programación competitiva. El modelo incorpora además un encoder de visión multimodal, cabezas de predicción multi-token (MTP) para decodificación especulativa y cuantización imatrix con backbone denso en Q8_0.

La relevancia de esta versión radica en que, según la model card del autor, alcanza resultados de nivel Tier-1 (AIME 2024/2025 al 83,33%, GPQA-Diamond al 78,79%, LiveCodeBench-v6 al 71,25% en Pass@1) ejecutándose en una única GPU de consumo de 24 GB (RTX 4090/5090) a velocidades de 107-315 tokens/s, y en una GPU de 16 GB con la variante Q2_K. El entrenamiento acumula 870 tareas RLVR verificables y 377 actualizaciones de gradiente, partiendo de las versiones v8 y v9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B, con encoder de visión multimodal y cabezas MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | 16.384 tokens por defecto; hasta 1.048.576 tokens con el parche GeoField v7 y memoria persistente |
| Tipos de cuantizacion | Q4_K_M (5,23 BPW), Q2_K (3,70 BPW), Q8_0 (encoder de visión y backbone denso), Q4_0/BF16 (MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard), más JSON de benchmarks sin editar |

## Arquitectura y entrenamiento

El modelo es un MoE con 56,4B parámetros totales y ~3B activos por token, construido sobre Qwen/Qwen4-35B-A3B. El afinado se realizó de forma acumulativa sobre GeoField v8 y v9 (390 tareas verificables), añadiendo en v10 cuatro rondas de RLVR on-policy con 480 tareas duras de Olimpiada y LiveCodeBench v1-v5 con etiquetas think, hasta un total de 870 tareas verificables y 377 actualizaciones de gradiente (wt2_kl = 0,0259). El pipeline de entrenamiento emplea un motor de rollout `llama-server` co-residente nativo en C++/CUDA con hot-sync de LoRA delta GGUF de rango 64 exacto (`[B_10, -B_9] @ [A_10; A_9]`), recompensas adaptativas de razonamiento con etiquetas think y rescates multi-turno de autodepuración.

Como innovaciones técnicas destacables, la model card menciona la cuantización imatrix con backbone denso en Q8_0, la inclusión de cabezas MTP (Multi-Token Prediction) para decodificación especulativa con `--spec-draft-n-max 4`, un encoder de visión nativo (`mmproj` en Q8_0, 586 MiB) y un parche para llama.cpp que habilita contexto de 1M tokens con memoria continua persistente (`--geofield-memory`). El autor también publica adaptadores LoRA (r=32) con Intent Gate en un repositorio separado.

## Capacidades

- Razonamiento matemático de nivel Olimpiada (AIME 2024/2025) con modo thinking activado mediante etiquetas think.
- Razonamiento científico a nivel de doctorado (GPQA-Diamond).
- Generación de código y programación competitiva (LiveCodeBench-v6, HumanEval), incluyendo depuración multi-turno.
- Modo no-thinking (`enable_thinking=False`) para respuestas rápidas con menor latencia.
- Capacidades multimodales de visión mediante el encoder `mmproj` (evaluación Live Vision 3/3 según el autor).
- Decodificación especulativa mediante cabezas MTP para acelerar la inferencia.
- Contexto extensible hasta 1M tokens con el parche GeoField v7 y memoria persistente.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos avanzados: el modelo está entrenado específicamente con RLVR sobre tareas de Olimpiada (AIME 2024/2025), por lo que resulta adecuado para tutores automáticos, generación de soluciones paso a paso y verificación de problemas competitivos con modo thinking activado.
- Asistencia en investigación científica: con un 78,79% en GPQA-Diamond según el autor, puede emplearse para responder preguntas de nivel doctorado en física, química y biología, así como para precribado de hipótesis en pipelines de revisión bibliográfica.
- Programación competitiva y generación de código en producción: el modelo soporta LiveCodeBench-v6 con un 71,25% Pass@1 y un 83,75% con autodepuración en dos turnos, lo que permite integrarlo en pipelines de CI/CD para generación y corrección automática de código.
- Inferencia en GPU de consumo para prototipado: la variante Q4_K_M cabe en 24 GB (RTX 4090/5090) y la Q2_K en 16 GB con ~15,2 GiB de VRAM, lo que facilita el desarrollo local de asistentes de razonamiento sin infraestructura de datacenter.
- Análisis de imágenes con razonamiento: el encoder de visión `mmproj` en Q8_0 permite tareas de visión-lenguaje (Live Vision 3/3 según el autor), útil para extracción de información de documentos escaneados o gráficos técnicos.
- Procesamiento de documentos largos: con el parche GeoField v7 y memoria persistente se puede ampliar el contexto hasta 1M tokens, adecuado para análisis de repositorios completos o expedientes extensos con estado conversacional mantenido.
- Servicio de chat de baja latencia: el modo no-thinking con MTP alcanza hasta 314,9 tokens/s en visión y 220,6 tokens/s en texto según el autor, apropiado para aplicaciones interactivas donde la latencia importa más que el razonamiento profundo.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4_K_M, GPU única de 24 GB, etiquetas think activadas, temp=0,0):

| Benchmark | GeoField-v10 Q4_K_M | DeepSeek-R1 671B | OpenAI o1 |
|---|---:|---:|---:|
| AIME 2024 (30) | 25/30 (83,33%) @ 124,1 tok/s | 79,8% | 83,3% |
| AIME 2025 (30) | 25/30 (83,33%) @ 127,1 tok/s | 70,0% | no disponible |
| AIME 24+25 combinado (60) | 50/60 (83,33%) | ~74,9% | no disponible |
| GPQA-Diamond (198) | 156/198 (78,79%) @ 107,7 tok/s | 71,5% | 75,7% |
| LiveCodeBench-v6 (80) Pass@1 | 57/80 (71,25%) | ~65,9% | no disponible |
| LiveCodeBench-v6 (80) 2-Turn Self-Debug | 67/80 (83,75%) | no disponible | no disponible |

Resultados en modo no-thinking (backbone denso Q8_0):

| Variante | VRAM | Velocidad pico (MTP-Q4_0) | GSM8K (100) | HardAlgo (24) | HumanEval (164) | Live Vision |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M (24 GB GPU) | ~23,5 GiB | 314,9 tok/s (visión) / 220,6 (texto) | 93,0% | 54,17% | 92,68% | 3/3 (100%) |
| Q2_K (16 GB GPU) | ~15,2 GiB | 217,5 tok/s | 95,0% | 41,67% | 93,29% (153/164) | Compatible |

## Requisitos de hardware

- VRAM estimada: ~23,5 GiB para Q4_K_M con visión y MTP; ~15,2 GiB para Q2_K con MTP.
- GPU recomendadas: RTX 4090 o RTX 5090 (24 GB) para Q4_K_M; GPUs de 16 GB para Q2_K. No se documentan requisitos para A100/H100, aunque el modelo debería ejecutarse en ellas por capacidad.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 (Q4_K_M) y en GPUs de 16 GB (Q2_K).
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--mmproj` para visión, `-md` para MTP y decodificación especulativa (`--spec-draft-n-max 4 --spec-draft-n-min 1`). No se documenta vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 107,7-127,1 tok/s en modo thinking (Q4_K_M, 24 GB); 220,6-314,9 tok/s en modo no-thinking con MTP; 217,5 tok/s en Q2_K con MTP.
- Contexto por defecto: 16.384 tokens (`-c 16384`); hasta 1.048.576 tokens con el parche GeoField v7.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v10 | 56,4B totales / ~3B activos | 16K (1M con parche) | AIME 83,33%, GPQA-D 78,79%, LCB-v6 71,25% | Apache 2.0 | Hugging Face (GGUF) |
| DeepSeek-R1 | 671B | no disponible | AIME 79,8%, GPQA-D 71,5%, LCB ~65,9% | no disponible | Datacenter |
| OpenAI o1 | no disponible | no disponible | AIME 83,3%, GPQA-D 75,7% | Propietaria | API en la nube |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los datos que el autor incluye en la model card; no se dispone de resultados independientes del modelo base Qwen4-35B-A3B ni de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor y no se han verificado de forma independiente; deben interpretarse con cautela.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan los idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación inherente a modelos de razonamiento, especialmente en modo no-thinking y en dominios fuera de matemáticas, ciencia y código.
- El contexto de 1M tokens requiere aplicar un parche externo a llama.cpp y usar memoria persistente, lo que añade complejidad operativa y posibles riesgos de estabilidad.
- La variante Q2_K, aunque cabe en 16 GB, degrada HardAlgo (41,67% frente a 54,17% en Q4_K_M) y puede afectar a tareas de razonamiento complejo.
- La decodificación especulativa con MTP requiere ficheros adicionales y parámetros específicos; sin ellos el rendimiento cae.
- Aunque la licencia es Apache 2.0, el modelo base Qwen/Qwen4-35B-A3B puede tener condiciones propias que conviene revisar antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-GGUF
- GitHub y código fuente: https://github.com/LA-Rich/GeoField
- Adaptadores LoRA (r=32 + Intent Gate): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-Adapters
- Versión anterior v9: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-GGUF
- Versión anterior v8: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-GGUF
- Parche llama.cpp GeoField v7: https://github.com/LA-Rich/GeoField/tree/main/geofield_llamacpp

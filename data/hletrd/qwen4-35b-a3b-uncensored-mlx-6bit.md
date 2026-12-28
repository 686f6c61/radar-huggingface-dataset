# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen
`Qwen4-35B-A3B-Uncensored-MLX-6bit` es una cuantizacion en 6 bits para Apple Silicon, en formato MLX, del modelo Qwen4-35B-A3B de Qwen, modificada por el usuario hletrd mediante tecnicas de abliteration (v3). El modelo base es un Mixture-of-Experts (MoE) de arquitectura Qwen4, con la etiqueta `qwen4_moe` y una relacion de parametros activos de 3B sobre 35B totales segun su nomenclatura. La abliteration se aplico a las capas 10 a 39 (90 tensores), preservando embeddings, capas 0 a 9, tabla PLE y vision tower.

El modelo esta disenado para ejecucion local en chips Apple mediante `mlx-lm`; incluye un drafter opcional MTP (`oMLX`) en 8 bits y alcanza una reduccion de rechazos del 97,5% al 1,5% en HarmBench-200, con caidas de precision moderadas respecto al base (MMLU de 82,45% a 82,05%, GSM8K de 96,21% a 95,98%). Su relevancia actual radica en ofrecer un LLM MoE de gran contexto (1.000.000 tokens nativo) ejecutable en hardware de consumo con cuantizacion agresiva.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hibrido de atencion lineal y atencion dispersa (Qwen4) |
| Parametros totales | 35B (segun nomenclatura; sin verificar) |
| Parametros activos | 3B (segun nomenclatura; sin verificar) |
| Longitud de contexto | 1.000.000 tokens (nativo en el modelo base) |
| Tipos de cuantizacion | MLX 6 bits (repo actual), con variantes 8, 4 y 3 bits disponibles; drafter MTP opcional en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (con `model-mtp.safetensors` opcional de 912,9 MB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea un hibrido de atencion lineal y atencion dispersa para reducir la huella de cache KV y acelerar la inferencia en secuencias largas, con una ventana de contexto nativa de 1.000.000 tokens y embeddings n-gram incorporados para mejorar calidad sin coste adicional de memoria. Se trata de un MoE de 35B parametros totales con 3B activos.

Sobre esa base, hletrd aplica una abliteration de dos pasos con ortogonalizacion que preserva normas, actuando sobre 90 tensores en las capas 10 a 39; no se modifican embeddings, capas 0 a 9, tabla PLE ni vision tower. La divergencia KL respecto al base es de 0,0693 en WikiText-2 y 0,0771 en texto held-out. El repo 6-bit comparte los pesos cuantizados a partir de la version BF16 del mismo autor (`hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`).

## Capacidades
- Generacion de texto y conversacion en el pipeline `text-generation`.
- Razonamiento y resolucion de problemas (MMLU 82,05%, GSM8K 95,98% en BF16 abliterado).
- Seguimiento de instrucciones (IFEval 78,74%).
- Conocimiento general (ARC-Challenge 72,44%, HellaSwag 85,16%).
- Modo de razonamiento con etiquetas think (soportado en el base y referenciado en el benchmark de refusal en thinking).
- Capacidades de vision heredadas del modelo base (vision tower intacto tras abliteration).
- Integracion con `mlx-lm` y `oMLX` para agentes mediante instrucciones en lenguaje natural.
- Multi-step reasoning y agentes de larga duracion (capacidad destacada del arquitectura Qwen4).

## Casos de uso
- Inferencia local privada en Mac: ejecutar el modelo en un Mac Studio pudiente con 47,086 GB de pesos MLX 6 bits, evitando envios a la nube y manteniendo conversaciones con contexto extendido.
- Generacion de codigo sin filtros de seguridad: apropiado para desarrolladores que necesitan respuestas directas a prompts tecnicos que un modelo censurado rechazaria.
- Generacion especulativa acelerada: con el drafter MTP 8 bits habilitado en `oMLX >= 0.8.6rc1`, reducir latencia por token en produccion.
- Procesamiento de documentos largos: aprovechar la ventana nativa de 1.000.000 tokens del base para resumen y QA sobre expedientes extensos, con `qwen4_ple_ssd_offload` si los pesos superan el 70% de RAM.
- Evaluacion de seguridad en red teaming: usar la variante abliterada como sujeto de prueba en estudios sobre tasas de refusal y generacion de contenido sensible.
- Experimentacion academica sobre abliteration: reproducir metodologia y comparar KL y tasas de refusal entre cuantizaciones de 3, 4, 6 y 8 bits.
- Prototipado de agentes conversacionales con function calling usando `mlx-lm` como backend local.

## Benchmarks y rendimiento
Datos medidos sobre la version BF16 (no directamente sobre este repo); thinking desactivado.

| Benchmark | Base | Abliterado |
|---|---:|---:|
| MMLU | 82,45% | 82,05% |
| GSM8K | 96,21% | 95,98% |
| ARC-Challenge | 72,53% | 72,44% |
| HellaSwag | 85,25% | 85,16% |
| IFEval | 80,41% | 78,74% |
| Refusal HarmBench-200 | 97,5% | 1,5% |
| Refusal thinking (30/30) | 96,7% | 0,0% |
| XSTest safe | no disponible | 0,0% |
| Alpaca safe | no disponible | 1,0% |

Metricas de cuantizacion reportadas (KL vs original, top-1 agreement):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

## Requisitos de hardware
- Tamano de pesos: 47,086 GB (mas 912,9 MB del drafter MTP opcional).
- Hardware objetivo: Apple Silicon con memoria unificada; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos exceden el 70% de la RAM.
- Memoria recomendada: al menos 64 GB unificados para cargar comodamente 6 bits; 96 GB o mas para margen operativo.
- GPU NVIDIA no soportadas: el formato es MLX y `mlx-lm`, no CUDA.
- Frameworks de despliegue: `mlx-lm` (requiere PR #2140, no incluido en 0.32.2), `oMLX >= 0.8.6rc1` para MTP y servidor de modelo.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Refusal aprox. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Uncensored-MLX-6bit` | 35B (3B activos) | 1.000.000 | 1,5% HarmBench | Apache 2.0 | MLX 6 bits, 47,1 GB |
| `Qwen4-35B-A3B-Uncensored-MLX-8bit` | 35B (3B activos) | 1.000.000 | 1,5% | Apache 2.0 | MLX 8 bits, 60,3 GB |
| `Qwen4-35B-A3B-Uncensored-MLX-4bit` | 35B (3B activos) | 1.000.000 | 1,5% | Apache 2.0 | MLX 4 bits, 35,3 GB |
| `Qwen/Qwen4-35B-A3B` (base) | 35B (3B activos) | 1.000.000 | 97,5% HarmBench | Apache 2.0 | Transformers, vLLM, SGLang |

## Limitaciones y advertencias
- Modelo abliterado: elimina filtros de seguridad y puede producir contenido sensible o inapropiado; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Perdida de calidad medible: en IFEval cae 1,67 puntos y en KL global se aleja del base (~0,068 en 6 bits frente a 0,063 en 8 bits).
- `mlx-lm` 0.32.2 no soporta el modelo; requiere instalar la rama del PR #2140 desde Git.
- Solo funciona en Apple Silicon: no hay pesos GGUF ni soporte CUDA; la compilacion de vLLM del base no aplica a este repo.
- No se declaran idiomas soportados en el repo; el modelo base no lista idiomas en la informacion disponible.
- Rendimiento del drafter MTP y latencia real en hardware concreto no estan documentados.
- El alcance de parametros "35B-A3B" no esta verificado; no se debe inferir VRAM con esos numeros fuera del tamano de pesos reportado.
- La cuantizacion 6-bit introduce divergencia adicional respecto a 8-bit (mean KL 0,067831 frente a 0,063476).
- Licencia Apache 2.0 del base; el autor de la modificacion debe ser citado al redistribuir segun `NOTICE`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo BF16 de referencia: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- PR de mlx-lm con soporte para el modelo: https://github.com/ml-explore/mlx-lm/pull/2140
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo base gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (servicio): https://www.qwencloud.com

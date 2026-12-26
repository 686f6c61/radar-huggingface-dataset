# EchoLabs33/zamba2-1.2b-hxq

## Resumen

Zamba2-1.2B-HXQ es una version comprimida del modelo Zamba2-1.2B de Zyphra, publicada por EchoLabs33 en Hugging Face. Utiliza HelixCode (HXQ), un codec de compresion de pesos basado en cuantizacion vectorial que reduce el modelo de 2,3 GB en BF16 a 1,35 GB, una relacion de compresion de 1,7x, sin necesidad de datos de calibracion. El modelo mantiene la arquitectura original hibrida de Mamba2 y Transformer.

El modelo resuelve el problema de desplegar un LLM de 1.200 millones de parametros en entornos con memoria limitada, manteniendo el rendimiento en tareas downstream. Segun el autor, las puntuaciones en HellaSwag (71,12 %), ARC-Easy (74,45 %) y ARC-Challenge (48,21 %) se conservan tras la compresion, con un incremento de perplejidad de solo el 2,90 % en WikiText-2 (5,617 frente a 5,458 del modelo denso).

Es relevante porque demuestra una via de cuantizacion alternativa a GPTQ y AWQ que no requiere calibracion, funciona sobre cualquier capa `nn.Linear` y ejecuta directamente sobre los pesos comprimidos mediante `HelixLinear`, sin paso de descompresion. Su licencia Apache 2.0 y su compatibilidad con `transformers` facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas Mamba2 (SSM) + 6 capas hibridas con Transformer compartido; 38 capas totales, hidden_size=2048 |
| Parametros totales | 1.215.169.152 (1,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HXQ (HelixCode, cuantizacion vectorial con codebook de 256 entradas float32 + indices uint8); 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,4 GB de repo; salida comprimida de 1.350 MB) |

## Arquitectura y entrenamiento

Zamba2-1.2B es un modelo hibrido que combina bloques Mamba2 (State Space Models) con un bloque Transformer compartido. Concretamente, cuenta con 32 capas Mamba2 con proyecciones `in_proj` y `out_proj`, 6 capas hibridas que integran Mamba2 con un decoder Transformer compartido (atencion + MLP) y un unico bloque Transformer reutilizado en las capas 5, 11, 17, 23, 29 y 35. En total, 38 capas con `hidden_size` de 2048.

La compresion HXQ sustituye 136 capas `nn.Linear` (proyecciones Mamba, Q/K/V/O de atencion, gate/up/down del MLP y capas adaptadoras) por modulos `HelixLinear`. Cada matriz de pesos se representa mediante un codebook de 256 entradas en float32, una matriz de indices uint8 y correcciones sidecar opcionales para valores atipicos. Las capas de normalizacion, embeddings y parametros especificos de Mamba (`A_log`, `D`, `dt_bias`, `conv1d`) se mantienen en precision completa: 156 tensores exactos y 114 procedentes del modelo original, con un total de 814 claves.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base Zyphra/Zamba2-1.2B (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La compresion HXQ no requiere datos de calibracion: los codebooks se ajustan unicamente a partir de los pesos.

## Capacidades

- Generacion de texto en ingles con un modelo de 1,2 B de parametros.
- Razonamiento de sentido comun y preguntas de opcion multiple (evaluado en HellaSwag y ARC).
- Ejecucion en forma comprimida sin descompresion: `HelixLinear` calcula `codebook[indices] @ x` directamente.
- Compatibilidad con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer` tras instalar `helix-substrate`.
- Inferencia en GPU CUDA y en CPU mediante PyTorch estandar.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Soporte de `mamba-ssm` recomendado para aceleracion; sin el, se usa una ruta secuencial mas lenta.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento declarados en la informacion disponible.

## Casos de uso

- Generacion de texto en entornos con memoria limitada: el modelo ocupa 1,35 GB comprimido frente a 2,3 GB en BF16, lo que permite desplegarlo en GPUs de consumo de 4-8 GB y en CPUs con suficiente RAM.
- Prototipado rapido de aplicaciones de texto en ingles: la integracion con `transformers` mediante `from_pretrained()` y una unica dependencia (`helix-substrate[hf]>=0.3.2`) reduce el tiempo de puesta en marcha.
- Servicios de autocompletado o generacion de texto en lote: el modelo de 1,2 B ofrece baja latencia en GPUs modestas y puede procesar varios flujos simultaneos.
- Evaluacion comparativa de tecnicas de cuantizacion: HXQ es un caso de estudio para investigadores que comparan cuantizacion vectorial sin calibracion frente a GPTQ o AWQ, con metricas downstream publicadas.
- Educacion e investigacion sobre arquitecturas hibridas SSM-Transformer: el modelo permite experimentar con Zamba2 en hardware asequible sin perder la estructura original.
- Clasificacion y respuesta a preguntas de opcion multiple en ingles: los resultados en HellaSwag (71,12 %) y ARC-Easy (74,45 %) indican un rendimiento util para tareas de comprension sencilla.
- Integracion en pipelines de inferencia locales con Ollama o llama.cpp: no disponible, ya que solo se documenta el formato safetensors con el quantizer HXQ.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados salvo donde se indica):

| Benchmark | HXQ (1,7x) | Denso (Zyphra, reportado) |
|---|---|---|
| HellaSwag (acc_norm) | 71,12 % | ~69-72 % |
| ARC-Easy (acc_norm) | 74,45 % | No disponible |
| ARC-Challenge (acc_norm) | 48,21 % | No disponible |
| WikiText-2 (perplejidad) | 5,617 (+2,90 %) | 5,458 |

| Metrica de compresion | Denso (BF16) | HXQ |
|---|---|---|
| Tamano | 2,3 GB | 1,35 GB |
| Relacion de compresion | — | 1,7x |
| Modulos comprimidos | — | 136 capas HelixLinear |
| Arquitectura | Zamba2 (Mamba2 + Transformer compartido) | Sin cambios |

Evaluacion con lm-evaluation-harness en una NVIDIA 4090; perplejidad en WikiText-2 test split, 2048 tokens, stride 512.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos comprimidos en HXQ, mas la memoria de activaciones y el contexto (no detallada).
- GPU recomendadas: NVIDIA RTX 4090 (usada por el autor para evaluacion), A100 o H100 para mayor throughput; cualquier GPU CUDA compatible con PyTorch.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores.
- Ejecucion en CPU: soportada mediante PyTorch estandar, con mayor latencia.
- Opciones de despliegue: `transformers` con `helix-substrate[hf]>=0.3.2`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Aceleracion: `mamba-ssm` recomendado; los kernels fusionados para mayor velocidad estan en desarrollo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba2-1.2B-HXQ (este) | 1,2 B (1,35 GB comprimido) | No disponible | 71,12 % | Apache 2.0 | Hugging Face, requiere helix-substrate |
| Zyphra/Zamba2-1.2B (base) | 1,2 B (2,3 GB BF16) | No disponible | ~69-72 % | Apache 2.0 | Hugging Face, transformers nativo |
| Otras alternativas de ~1,2 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No es entrenable: los pesos comprimidos son de solo lectura (`is_trainable = False`), por lo que no se puede hacer fine-tuning.
- Requiere `helix-substrate>=0.3.2`; versiones anteriores producen salida totalmente NaN por embeddings rotatorios sin inicializar. Si aparecen logits NaN, hay que actualizar el paquete.
- El quantizer HXQ no esta integrado en `transformers`; es necesario instalar el paquete externo.
- Incremento de perplejidad de +2,90 % en WikiText-2, medible aunque pequeno; su impacto depende del caso de uso.
- Sin `mamba-ssm` instalado, la inferencia usa una ruta secuencial mas lenta.
- Riesgo de alucinacion propio de un modelo de 1,2 B; no se han publicado evaluaciones de seguridad ni de sesgos.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, la dependencia externa `helix-substrate` debe revisarse por separado para uso comercial.
- Los resultados de benchmarks son mayoritariamente no verificados (solo WikiText-2 aparece como verificado).
- Uso muy bajo (15 descargas, 0 likes) y modelo creado en marzo de 2026 con actualizacion en diciembre de 2026; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/EchoLabs33/zamba2-1.2b-hxq
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness

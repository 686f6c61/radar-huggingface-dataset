# hermitdave/Qwen3.6-35B-A3B-MLX-RCO-4.4bpw

## Resumen

Qwen3.6-35B-A3B-MLX-RCO-4.4bpw es una cuantización de precisión mixta en formato MLX del modelo Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario hermitdave, conocido por sus trabajos de cuantización para el ecosistema Apple Silicon, y está pensada para ejecutar un modelo de arquitectura MoE de 35.951.822.704 parámetros totales en equipos con memoria unificada, alcanzando un tamaño de pesos de aproximadamente 21 GB.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con enrutamiento disperso: el checkpoint almacena los expertos enrutados de forma fusionada en el tensor `mlp.experts.gate_up_proj`, sin índice por experto. La cuantización aplicada es RCO (Rate-Constrained Optimization) de precisión mixta con group size 64 y escala en bfloat16, logrando un promedio de 4,3894 bits por peso (bpw) y manteniendo la cabeza MTP (multi-token prediction) en 4 bits.

Su relevancia práctica es doble: por un lado, permite desplegar un MoE de casi 36.000 millones de parámetros en Macs con 32 GB o más de memoria unificada; por otro, demuestra una metodología de cuantización calibrada con FineWeb-Edu e imatrix por experto que conserva un rendimiento razonable en tareas de conocimiento general. La licencia es "other", heredada del modelo base, y los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, tipo `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX de precision mixta (RCO), 4,3894 bpw, group size 64 affine, escala bfloat16; cabeza MTP en 4 bits |
| Idiomas soportados | inglés (declarado) |
| Licencia | other |
| Formato de pesos | safetensors MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento top-k: la model card indica que el router es "casi empate", con un margen entre el octavo y el noveno logit inferior a 0,01 para aproximadamente el 29 % de los tokens, lo que implica que una fracción notable de tokens tiene una asignación de experto poco definida. El checkpoint almacena los expertos enrutados fusionados en `mlp.experts.gate_up_proj`, sin índice individual por experto, lo que condiciona el proceso de cuantización.

La cuantización la realiza hermitdave con su pipeline RCO para MLX. La calibración usa FineWeb-Edu con 512 muestras de 2048 tokens y el tokenizador propio del checkpoint (roundtrip de 1,000). Se aplica una imatrix propia (`hermitdave/Qwen3.6-35B-A3B-imatrix`, 31.111 tensores) con ponderación por experto, aunque, según el autor, solo los tensores de atención y densos reciben dicha ponderación porque los expertos fusionados no son direccionables por índice. El flujo de trabajo contó con asistencia de Hermes Agent (Nous Research). No se detallan en la información disponible los datos de preentrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas de conocimiento general, con rendimiento medido en MMLU (0,5325), ARC-Challenge (0,5400), ARC-Easy (0,8175), HellaSwag (0,5425) y Winogrande (0,5300).
- Razonamiento de sentido común y elección múltiple, evaluado en los cinco benchmarks citados.
- Cabeza MTP (multi-token prediction) conservada en la cuantización a 4 bits, lo que habilita decodificación especulativa en el runtime MLX.
- Capacidad multilingüe: no disponible más allá del inglés declarado.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac: el modelo cabe en 21 GB de pesos, por lo que puede ejecutarse en un Mac con 32 GB de memoria unificada y ofrecer generación de texto completamente offline sin depender de APIs externas.
- Prototipado de aplicaciones de texto en Apple Silicon: gracias al formato MLX nativo, se integra con `mlx-lm` para iterar rápidamente sobre prompts y pipelines de generación en un portátil.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de distintas imatrix (por ejemplo, frente a la de bartowski) en tareas zero-shot, con una diferencia medida de 0,003 puntos (error estándar aproximado de 0,006).
- Generación de texto de conocimiento general: adecuado para tareas de resumen y respuesta factual donde el rendimiento en MMLU y ARC-Easy es suficiente, con la cautela de la tasa de alucinación propia de un modelo de este tamaño.
- Investigación sobre precisión mixta: el checkpoint documenta bpw, group size y calibración, lo que lo convierte en un caso de estudio reproducible para estudiar la pérdida de calidad al cuantizar MoE con expertos fusionados.
- Inferencia con decodificación especulativa: la cabeza MTP en 4 bits permite experimentar con decodificación especulativa en MLX para reducir la latencia por token en hardware Apple.
- Despliegue en entornos con restricciones de red: al ser un artefacto local de 45,5 GB de repositorio, puede distribuirse internamente para entornos aislados, siempre que la licencia lo permita.

## Benchmarks y rendimiento

Evaluación zero-shot del autor, 5 tareas con 400 ejemplos cada una, precisión bruta (sin referencia BF16 puntuada para este checkpoint):

| Tarea | Precisión (n=400) |
|---|---|
| arc_challenge | 0,5400 |
| arc_easy | 0,8175 |
| hellaswag | 0,5425 |
| winogrande | 0,5300 |
| mmlu | 0,5325 |
| Media | 0,5925 |

Comparación directa con la misma build usando la imatrix de bartowski: 0,5955 frente a 0,5925, diferencia emparejada de -0,003 con error estándar aproximado de 0,006, es decir, empate estadístico. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni comparaciones con el modelo en BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 21 GB solo para los pesos; con overhead de contexto y caché KV conviene disponer de 24-32 GB.
- Cabe en Mac con memoria unificada de 32 GB o superior (familias M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No cabe en configuraciones de 16 GB.
- GPU dedicadas (A100, H100, RTX 4090): el formato MLX está orientado a Apple Silicon; para CUDA sería necesario convertir los pesos o usar otra cuantización del modelo base.
- Despliegue: `mlx-lm` es el runtime natural; para otros entornos habría que recurrir a versiones GGUF o safetensors del modelo base (vLLM, llama.cpp, Ollama, TGI) no incluidas en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermitdave/Qwen3.6-35B-A3B-MLX-RCO-4.4bpw | 35.951.822.704 (MoE) | no disponible | MLX safetensors 4,3894 bpw | other | Hugging Face, 152 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35.951.822.704 (MoE) | no disponible | safetensors BF16 | other | Hugging Face |
| bartowski/Qwen_Qwen3.6-35B-A3B-GGUF | 35.951.822.704 (MoE) | no disponible | GGUF | other | Hugging Face |

La comparación se limita al mismo modelo base en distintas cuantizaciones, ya que la información disponible no incluye alternativas de otros fabricantes con parámetros y contexto verificables. En calidad medida, la diferencia entre la imatrix propia y la de bartowski es estadísticamente nula (0,5925 frente a 0,5955 de media).

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- El router presenta empates frecuentes (margen inferior a 0,01 entre el octavo y noveno logit en cerca del 29 % de los tokens), lo que puede introducir variabilidad en la selección de expertos y en la calidad de la salida.
- La imatrix no se aplica a los expertos fusionados, solo a atención y tensores densos, por lo que la cuantización de los expertos es menos informada de lo que sería deseable.
- No hay referencia BF16 puntuada para este checkpoint, de modo que la pérdida exacta de calidad frente al modelo original no está cuantificada.
- Riesgo de alucinación inherente a un modelo de este tamaño con MMLU en torno al 53 %; no debe usarse como fuente de verdad sin verificación.
- Licencia "other" heredada del modelo base: es imprescindible revisar los términos de Qwen antes de cualquier uso comercial.
- Formato MLX específico de Apple Silicon; no es directamente desplegable en CUDA sin conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio ocupa 45,5 GB, aunque los pesos cuantizados son de unos 21 GB; conviene planificar el espacio en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen3.6-35B-A3B-MLX-RCO-4.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Imatrix del autor: https://huggingface.co/hermitdave/Qwen3.6-35B-A3B-imatrix
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Hermes Agent (Nous Research): https://hermes-agent.nousresearch.com
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.

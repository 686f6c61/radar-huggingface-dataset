# hommy98/loop-transformer-qwen3.5-2B-repro

## Resumen

LoopRes reproduction at Qwen3.5-2B es un checkpoint de investigación publicado por el usuario hommy98 que aplica el método LoopRes (arxiv:2611.31094) sobre el modelo base Qwen/Qwen3.5-2B-Base. LoopRes es una técnica de transformer con bucles (looped transformer) que reorganiza el decodificador en tres segmentos (prelude, core y coda) y reutiliza el bloque central varias veces con residuos de atención entre iteraciones, lo que incrementa la profundidad efectiva de cómputo sin aumentar el número de parámetros. El resultado es un modelo de 2.390.761.280 parámetros (2,39 mil millones) que mantiene el tamaño del backbone original pero mejora de forma notable en razonamiento matemático y generación de código.

El interés de esta ficha es doble. Por un lado, es una reproducción independiente y verificable de un resultado académico: el autor reporta una media de 63,9 en siete benchmarks frente a los 64,1 publicados en el paper, es decir, una diferencia de −0,2 puntos (0,3 % relativo) y una recuperación del 98 % de la mejora declarada sobre el baseline SFT. Por otro, el repositorio incluye parches de código que añaden soporte para Qwen3.5, backbone que el repositorio oficial de LoopRes no contempla, lo que lo convierte en una referencia útil para quien quiera reproducir o extender el método.

No es un checkpoint oficial de Qwen ni de los autores del paper, y está entrenado únicamente en inglés. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en bf16, con un tamaño de repositorio de 4,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopResForCausalLM5 sobre decodificador híbrido Qwen3.5 (18 capas gated-delta-net de atención lineal + 6 capas de atención completa) |
| Parametros totales | 2.390.761.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (entrenado en fp32, guardado en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base y le aplica la receta LoopRes sin modificar la matemática del paper: división prelude / core / coda en proporción 6 / 12 / 6 sobre 24 capas totales, `steps=3` bucles con `loop_layers=[6, 18]`, residuos de atención en `attn_res_blocks=2` (dos bloques de 6 capas) y `previous_step=1`, con una clave entrenable consciente del bucle por bloque y por iteración. El coste computacional de un forward es (L+1)/2 = 2× el de un forward sin bucles. El backbone Qwen3.5 es híbrido: 18 de las 24 capas usan gated delta net (atención lineal con recurrencia) y solo 6 usan atención completa.

El entrenamiento sigue el Apéndice A.4 del paper sin cambios (hiperparámetros, datos, packing y función de pérdida), sobre el dataset oahzxl/LoopRes-Qwen3-SFT. La contribución técnica del repositorio es el soporte para Qwen3.5, ausente en el código oficial (commit 3e94a59): (1) gestión de fronteras de documento bajo atención densa, ya que las capas gated delta net no pueden ejecutarse bajo FlashAttention-2 y un port ingenuo dejaría que las capas de atención completa vieran documentos empaquetados previos y que la recurrencia GDN arrastrara estado entre documentos; la solución separa por tipo de capa (FA2 con varlen para atención completa, cómputo documento a documento para GDN, con diferencia máxima 0,0); (2) construcción de pesos en fp32 con cómputo en autocast bf16, requisito de FlashAttention; y (3) formato de checkpoint, ya que `save_pretrained` escribe la torre de texto de Qwen3.5 bajo el prefijo multimodal `model.language_model.*`. No se documenta en la información disponible si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos.
- Razonamiento matemático de competición: los benchmarks AIME 2025, AIME 2026, AMC 2023, OlympiadBench y MATH-500 forman parte del protocolo de evaluación.
- Generación de código: evaluado en HumanEval+ y MBPP+.
- Capacidad de razonamiento reforzada por el bucle de cómputo, que incrementa la profundidad efectiva sin añadir parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado y evaluado específicamente en AIME, AMC y OlympiadBench, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigación en razonamiento matemático.
- Generación de código en pipelines de evaluación: con resultados de 69,8 en HumanEval+ y 63,9 en MBPP+, puede emplearse para síntesis de funciones y completado de código en herramientas de desarrollo, siempre que el contexto sea en inglés.
- Investigación sobre arquitecturas looped transformer: sirve como checkpoint de referencia reproducible para estudiar el efecto de los bucles y los residuos de atención sobre el rendimiento en razonamiento.
- Reproducción y validación de resultados académicos: el repositorio incluye los parches, el driver de evaluación y los registros de procedencia, lo que permite replicar la comparación SFT frente a LoopRes en un backbone de 2B.
- Prototipado de asistentes técnicos en inglés: al ser un modelo de 2,39 mil millones de parámetros, puede desplegarse en hardware modesto para experimentar con asistentes conversacionales de dominio técnico.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato transformers/safetensors, puede adaptarse a tareas específicas de matemáticas o código mediante SFT adicional.

## Benchmarks y rendimiento

Protocolo de siete benchmarks del paper (`configs/eval.yaml`). La columna SFT es el valor reportado en el paper; la columna LoopRes (paper) es el resultado publicado; la columna LoopRes (este repo) es la reproducción.

| Benchmark | Muestras | SFT (paper) | LoopRes (paper) | LoopRes (este repo) | Δ vs paper |
|---|---|---|---|---|---|
| AIME 2025 | 30 × 16 | 24,6 | 37,7 | 38,5 | +0,8 |
| AIME 2026 | 30 × 16 | 24,0 | 41,2 | 42,5 | +1,3 |
| AMC 2023 | 40 × 16 | 64,7 | 80,9 | 80,0 | −0,9 |
| OlympiadBench | 675 × 1 | 52,0 | 63,6 | 62,7 | −0,9 |
| MATH-500 | 500 × 1 | 85,6 | 89,6 | 90,0 | +0,4 |
| HumanEval+ | 164 × 4 | 62,0 | 71,0 | 69,8 | −1,2 |
| MBPP+ | 378 × 2 | 51,6 | 64,8 | 63,9 | −0,9 |
| Media de siete benchmarks | — | 52,1 | 64,1 | 63,9 | −0,2 |

La reproducción recupera el 98 % de la mejora declarada (+11,8 de +12,0 sobre el baseline SFT). Tres benchmarks quedan por encima del paper y cuatro ligeramente por debajo, sin dirección sistemática; el mayor déficit se concentra en los dos benchmarks de código. Como referencia adicional, el mismo pipeline aplicado a Qwen3-1.7B reprodujo 49,80 frente a 49,96 del paper (−0,16).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 2,39 mil millones de parámetros en bf16 ocupa aproximadamente 4,8 GB de pesos, a lo que hay que sumar la caché KV y el estado recurrente de las capas GDN.
- GPU recomendadas: no disponible en la información proporcionada. El repositorio menciona soporte de serving mediante un parche `code/minisgl-qwen35.patch` sobre el `minisgl` vendorizado.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; el tamaño de pesos sugiere que podría caber en GPU de consumo con suficiente VRAM, pero el autor no lo documenta.
- Opciones de despliegue: transformers (librería declarada), minisgl (con el parche incluido). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura looped personalizada probablemente requiera código específico.
- Latencia y throughput: no disponibles. El coste de cómputo de un forward es 2× el de un modelo sin bucles, según la configuración del paper.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes Qwen3.5-2B (este repo) | 2,39 B | no disponible | Media de 63,9 en siete benchmarks | Apache 2.0 | Hugging Face (hommy98) |
| LoopRes Qwen3-1.7B (repro del mismo autor) | ~1,7 B | no disponible | Media de 49,80 (paper: 49,96) | Apache 2.0 (según repo) | Hugging Face (hommy98) |
| LoopRes Qwen3-0.6B (repro del mismo autor) | ~0,6 B | no disponible | 28,82 frente a baseline SFT de 21,12 | Apache 2.0 (según repo) | Hugging Face (hommy98) |
| Qwen3.5-2B-Base (backbone sin bucles) | 2,39 B | no disponible | Baseline SFT de 52,1 en el mismo protocolo | Apache 2.0 | Hugging Face (Qwen) |

La comparación directa más relevante es contra el backbone sin bucles: el mismo modelo base con SFT alcanza 52,1 de media, mientras que la versión LoopRes llega a 63,9, una mejora de +11,8 puntos con el mismo número de parámetros.

## Limitaciones y advertencias

- No es un checkpoint oficial: el autor lo declara explícitamente como reproducción independiente, no validada por los autores del paper ni por Qwen.
- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Requiere código personalizado: la arquitectura `LoopResForCausalLM5` y el soporte de Qwen3.5 no están en el repositorio oficial de LoopRes, por lo que hay que aplicar los parches de `code/` para entrenar o servir el modelo.
- El coste de inferencia es 2× el de un forward sin bucles, lo que reduce el throughput frente a un modelo del mismo tamaño sin la técnica.
- El formato de checkpoint guarda la torre de texto bajo el prefijo multimodal `model.language_model.*`, lo que puede requerir ajustes en herramientas de carga estándar.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluaciones en dominios de producción y de datos sobre robustez aconseja validación previa antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/loop-transformer-qwen3.5-2B-repro
- Reproducción compañera Qwen3-0.6B: https://huggingface.co/hommy98/loop-transformer-qwen3-0.6B-repro
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Código oficial de LoopRes: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de SFT: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT

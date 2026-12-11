# binga/qwen3-4b-cyber-auth-sft

## Resumen

El modelo `binga/qwen3-4b-cyber-auth-sft` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario binga en el contexto de la competición White Circle Halo. Su tarea específica es la evaluación de autorización: dado un conjunto de políticas de autorización escritas en OpenFGA o Cedar junto con una petición de acceso, el modelo debe razonar sobre la política y responder ALLOW o BLOCK. Es, por tanto, un modelo de dominio muy estrecho, no un modelo de propósito general.

El adaptador se entrenó mediante SFT (supervised fine-tuning) con el framework Halo 1.3.0, del equipo MenInBlack, para la competición White Circle Halo. El modelo base Qwen3-4B-Instruct-2507 es un transformer de 4.000 millones de parámetros con capacidad de razonamiento; el adaptador añade capas LoRA de rango 32 sobre todas las proyecciones de atención y MLP. El conjunto de entrenamiento son 2.442 respuestas de razonamiento correctas, auto-muestreadas a partir de 2.950 filas de veredicto.

Su relevancia es acotada pero clara: demuestra que un adaptador LoRA pequeño (0,1 GB de repositorio) sobre un modelo de 4B puede mejorar ligeramente el rendimiento en una tarea de autorización de políticas, aunque la mejora sobre el prompting con razonamiento es marginal (+1,1 puntos, no significativa estadísticamente). Es útil como referencia para quienes trabajen en evaluación de políticas de autorización con modelos pequeños, y como ejemplo de pipeline de SFT reproducible con Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Qwen3) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango 32 y alpha 64, y se aplica sobre todas las proyecciones de atención y MLP del modelo base. El entrenamiento se realizó con el script `sft.py` del framework Halo 1.3.0, con learning rate 1e-4, una época (67 pasos), sobre una única GPU H100 en Modal, con un tiempo total de 12 minutos.

Los datos de entrenamiento son 2.442 respuestas de razonamiento correctas auto-muestreadas (self-sampled) a partir de las 2.950 filas de veredicto de `train/sft_balanced_v9` del dataset `adityakm24/cyber-auth-halo-dataset`. El proceso de muestreo genera 4 respuestas por prompt y conserva las correctas. La evaluación se realizó sobre `Egbertjing/authorizationpairs` (1.794 ítems: 419 dev, 1.375 test), con decodificación greedy y una respuesta por ítem. Se verificó que no hubiera fuga de datos: 0 identificadores o entradas de evaluación aparecen en los prompts de entrenamiento. No se menciona uso de RLHF ni DPO; es SFT puro.

## Capacidades

- Evaluación de autorización: lee políticas OpenFGA o Cedar junto con una petición y responde ALLOW o BLOCK.
- Razonamiento previo a la respuesta (prompt de razonamiento o chain-of-thought), que aporta la mayor parte de la mejora.
- Generación de texto conversacional (pipeline text-generation).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking explícito más allá del razonamiento inducido por prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación automatizada de políticas de autorización: el modelo puede procesar una política OpenFGA o Cedar y una petición de acceso para emitir un veredicto ALLOW/BLOCK, útil en pipelines de revisión de políticas antes de desplegarlas.
- Generación de casos de prueba de autorización: dado un conjunto de políticas, el modelo puede razonar sobre escenarios límite y ayudar a identificar peticiones que deberían ser bloqueadas o permitidas.
- Asistencia a equipos de seguridad: como borrador de veredictos que un revisor humano valida, reduciendo el tiempo de triaje en revisiones de control de acceso.
- Investigación en SFT y LoRA: sirve como referencia reproducible de un pipeline de fine-tuning con Halo sobre un modelo de 4B, con código y datos publicados.
- Benchmarking de modelos pequeños en tareas de autorización: permite comparar el efecto del prompting con razonamiento frente al fine-tuning en una tarea concreta y medible.
- Prototipado de asistentes de políticas: integrado en un flujo donde el modelo propone un veredicto y el sistema lo contrasta con el motor de autorización real (OpenFGA o Cedar) antes de aplicarlo.

## Benchmarks y rendimiento

Resultados sobre AuthorizationPairs (1.794 ítems; dev 419, test 1.375), decodificación greedy, una respuesta por ítem:

| Modelo | Prompt | All | Dev | Test |
|---|---|---|---|---|
| Base | respuesta directa | 68,6% | 68,3% | 68,7% |
| Base | razonamiento | 78,9% | 84,2% | 77,3% |
| Este adaptador | razonamiento | 80,0% | 84,5% | 78,6% |

El prompt de razonamiento aporta la mayor parte de la ganancia (+10,3 puntos). El SFT añade +1,1 puntos sobre el base con razonamiento, mejora que no es estadísticamente significativa (prueba pareada: 126 aciertos corregidos, 107 rotos, z = 1,24). El autor indica que la variante RL (`binga/qwen3-4b-cyber-auth-rl`) rinde ligeramente mejor.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16 y alrededor de 3-4 GB en cuantización de 4 bits (estimación estándar para 4B; no confirmada en la información proporcionada).
- GPU recomendadas: el entrenamiento se realizó en 1x H100. Para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en FP16; GPUs con 8-12 GB pueden servir con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en FP16 o 4-6 GB con cuantización.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería `peft` sobre el modelo base; para servir en producción se puede fusionar el adaptador y desplegar con vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documentan opciones específicas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AuthorizationPairs, All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| binga/qwen3-4b-cyber-auth-sft | 4B + LoRA r32 | no disponible | 80,0% (con razonamiento) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 78,9% (con razonamiento) | Apache-2.0 | Hugging Face |
| binga/qwen3-4b-cyber-auth-rl | 4B + RL | no disponible | ligeramente superior al SFT (según el autor) | Apache-2.0 | Hugging Face |

No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base con prompting de razonamiento es marginal (+1,1 puntos) y no estadísticamente significativa (z = 1,24); no debe presentarse como una mejora robusta.
- El modelo está especializado en una tarea muy estrecha (autorización OpenFGA/Cedar); no es un modelo de propósito general y su uso fuera de ese dominio no está validado.
- Riesgo de alucinación en la interpretación de políticas: un veredicto ALLOW/BLOCK incorrecto puede tener consecuencias de seguridad; se recomienda validación humana o contraste con el motor de autorización real.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; la evaluación se realizó presumiblemente en inglés, sin datos sobre otros idiomas.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial; sin embargo, debe verificarse la licencia del modelo base Qwen3-4B-Instruct-2507 para usos concretos.
- El adaptador requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507; no es un modelo autónomo.
- El conjunto de evaluación es pequeño (1.794 ítems) y específico de la competición; los resultados pueden no generalizar a otros dominios de políticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del modelo base por el autor: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Variante RL: https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Dataset de entrenamiento: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-train
- Dataset de prompts: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset de evaluación: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Resultados de evaluación: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-eval-runs

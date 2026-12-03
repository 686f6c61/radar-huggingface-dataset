# ashuMaths/reality-check-pi05

## Resumen

Reality Check pi0.5 es una política de robótica (vision-language-action, VLA) obtenida mediante fine-tuning del modelo base `lerobot/pi05_base` de LeRobot. La desarrolla el usuario ashuMaths y está orientada a tareas de ensamblaje manipulativo: insertar tornillos en bandejas, colocar tornillos y tuercas en fijaciones y variantes construidas a partir de piezas públicas. El repositorio contiene los pesos en formato safetensors dentro del ecosistema LeRobot 0.7.0, con un tamaño total de 132,6 GB repartido entre múltiples checkpoints.

El modelo parte de la arquitectura pi0.5 (un VLA basado en PaliGemma que combina percepción visual, instrucciones en lenguaje y acciones motoras), pero el autor no detalla en la model card ni el número de parámetros ni la longitud de contexto. La información disponible se centra en el proceso de entrenamiento por etapas y en los resultados de evaluación en un motor de simulación público.

Su relevancia es acotada: se trata de un checkpoint de competición o experimentación (etiqueta "reality-check"), con 0 descargas y 1 like en el momento de la consulta. Resulta útil como referencia de fine-tuning de pi0.5 sobre datos propios y como ejemplo de evaluación con seeds fijos y filtro de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi0.5, base PaliGemma |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi05_base`, la implementación de pi0.5 en LeRobot. La arquitectura subyacente es un VLA que procesa imágenes e instrucciones mediante el tokenizador de PaliGemma (concretamente `google/paligemma-3b-pt-224`) y emite acciones articulares relativas, con la pinza en valores absolutos. La configuración de entrenamiento declarada es LeRobot 0.7.0, chunk de acciones de 50, batch de 32 y precisión bf16.

El entrenamiento se realizó en tres fases acumulativas: primero 5.000 pasos sobre `w3joe/reality-check-dataset`; después 5.000 pasos sobre demos scriptadas de `bolt_to_tray` (run `pi05_sim_v1`); y finalmente entre 10.000 y 12.500 pasos sobre 4.136 demos scriptadas en el motor público, que cubren `bolt_to_tray`, `bolt_and_nut_to_fixture` y 24 tareas variantes (tornillos en orificios con señuelos, tuercas en cavidades, combinaciones tornillo-tuerca y piezas en bandeja). No se documenta en la model card el uso de RLHF, DPO ni el volumen total de tokens o imágenes de entrenamiento.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones articulares (relativas) y comandos de pinza (absolutos) a partir de observaciones visuales.
- Ejecución de tareas de ensamblaje: inserción de tornillos en bandejas, montaje de tornillo y tuerca en fijaciones y variantes con piezas señuelo.
- Condicionamiento por instrucción en lenguaje natural a través del tokenizador de PaliGemma.
- Política con filtro de seguridad integrado en el motor de evaluación (el autor reporta 0 paradas protectoras con el filtro activo en las seeds 0-15).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general, matemáticas, visión general ni audio.

## Casos de uso

- Evaluación comparativa de checkpoints de pi0.5: el repositorio incluye varias revisiones etiquetadas por paso (`pi05_v2-step-002500`, `-010000`, `-012500`, `-015000`), lo que permite reproducir la curva de aprendizaje en tareas de ensamblaje.
- Investigación en fine-tuning de VLA: sirve como ejemplo reproducible de entrenamiento por etapas (dataset real, demos scriptadas y variantes) sobre LeRobot 0.7.0.
- Benchmark de inserción de precisión: la tarea `bolt_to_tray` alcanza 16/16 en la revisión recomendada, útil como referencia de robustez en tareas de picking y colocación.
- Pruebas de generalización con señuelos: las 24 tareas variantes (orificios con distractores, cavidades para tuercas) permiten medir la sensibilidad del modelo a cambios en la escena.
- Validación de filtros de seguridad en políticas robóticas: el autor reporta 0 paradas protectoras con el filtro activo, lo que facilita experimentos sobre seguridad en ejecución.
- Reproducción de resultados en simulación: el motor público con seeds 0-15 y la revisión fijada (`4035e05f`) permiten replicar las métricas reportadas antes de desplegar el modelo.

## Benchmarks y rendimiento

Resultados reportados por el autor en el motor público (seeds 0-15, filtro de seguridad activo, 0 paradas protectoras):

| Revision | bolt_to_tray resueltas | bolt_and_nut_to_fixture resueltas | Media publica |
|---|---|---|---|
| `pi05_v2-step-012500` (`4035e05f`) | 16/16 | 0/16 | 54,86 |
| `pi05_v2-step-015000` (`10ec1bae`) | 15/16 | 2/16 | 57,01 |
| `pi05_v2-step-010000` (`39f1ac15`) | 15/16 | 2/16 | 56,42 |
| `pi05_v2-step-002500` (`dd447b95`) | 14/16 | 0/16 | 45,62 |
| `pi05_sim_v1-step-005000` (`9bfe5cfb`) | 15/16 | 0/4 | 39,95 (seeds 0-3) |

Evaluación en tareas ocultas (engine-v2, puntuación global): 12,5k pasos = 17,33 (bandeja 104,94; fijación 22,41), 15k pasos = 14,13, 10k pasos = 7,95. El autor advierte que las tareas ocultas no se miden en la práctica pública. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio completo ocupa 132,6 GB, pero corresponde a múltiples checkpoints; el tamaño de un checkpoint individual no se especifica.
- GPU recomendadas: no disponible. Al tratarse de un VLA basado en PaliGemma (modelo de aproximadamente 3B parámetros en su variante base), la inferencia suele requerir GPU con memoria suficiente para el modelo y el procesamiento de imágenes, pero el autor no aporta cifras.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot 0.7.0 es la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de acciones robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reality Check pi0.5 | no disponible | no disponible | VLA para ensamblaje (fine-tuning de pi0.5) | Gemma | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | VLA base de LeRobot | no disponible en la informacion | Hugging Face (modelo base) |
| `pi05_sim_v1` (mismo autor) | no disponible | no disponible | Etapa intermedia del mismo entrenamiento | Gemma | Hugging Face (checkpoint previo) |

No se dispone de datos de otros modelos comparables de la misma categoría (VLA para manipulación) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con demos scriptadas y un dataset específico, el comportamiento queda restringido a las tareas y piezas de ese dominio.
- Riesgo de alucinación: en un VLA se traduce en acciones incorrectas o inseguras; el autor mitiga con un filtro de seguridad en el motor de evaluación, pero no se garantiza fuera de él.
- Rendimiento desigual: `bolt_and_nut_to_fixture` solo se resuelve en 0-2 de 16 intentos según la revisión, frente a 14-16 de 16 en `bolt_to_tray`; la tarea de fijación es claramente más débil.
- Idiomas y contexto: no disponibles; el condicionamiento por lenguaje depende del tokenizador de PaliGemma y no se documenta cobertura multilingüe.
- Licencia: sujeta a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de cualquier uso comercial o despliegue.
- Reproducibilidad: el autor recomienda fijar la revisión `4035e05f` porque la rama `main` cambia con cada checkpoint; usar otra revisión puede alterar los resultados.
- Madurez: 0 descargas y 1 like indican un modelo experimental sin validación externa; las métricas proceden únicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashuMaths/reality-check-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de la política: https://github.com/AshuMaths1729/reality-check-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Dataset de simulación experta: https://huggingface.co/datasets/ashuMaths/rc-sim-expert-v2
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

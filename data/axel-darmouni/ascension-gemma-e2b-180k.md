# axel-darmouni/ascension-gemma-e2b-180k

## Resumen

Ascension | Ironclad 180k es un adaptador LoRA de imitación (imitation learning) construido sobre el modelo base google/gemma-4-E2B-it. Lo desarrolla axel-darmouni (equipo liderado por @axeld5) en el marco de la White Circle Halo Competition, pista ft-gemma, y su propósito es muy específico: dado un menú de acciones legales y una observación textual compacta del estado de una partida de Slay the Spire 2 v0.114.0, seleccionar el número de acción que debe ejecutar el personaje Ironclad. No es un modelo de propósito general, sino un adaptador de política entrenado para un entorno de juego concreto.

El adaptador se entrenó con la herramienta Halo 1.3.1 (variante Blackwell) en una GPU Modal B200, usando BF16, LoRA sobre las capas de atención con rango 16 y alpha 32. La estrategia es destilación por imitación desde un profesor externo, AlphaDefect Ironclad EMA v24782, sobre 180.000 decisiones registradas, con una única época, semilla 42 y una tasa de aprendizaje máxima de 2e-4 con planificación coseno.

Es relevante como ejemplo de adaptación param-efficient de un modelo pequeño (categoría E2B) a una tarea de decisión secuencial con espacio de acciones restringido por decodificación legal. El repositorio no contiene pesos completos del modelo base, sino únicamente los del adaptador PEFT en safetensors, y el autor declara explícitamente que el rendimiento independiente, otros personajes y la retención de capacidades generales quedan sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E2B-it; adaptación en capas de atención |
| Parametros totales | no disponible (el repositorio contiene solo el adaptador; el base es de categoría E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (entrenamiento en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el modelo base y materiales de terceros conservan sus propios términos; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-4-E2B-it (revisión 4adf15748de9e1a0097b6274cee9c15836c41c37) |
| Dataset de entrenamiento | axel-darmouni/ascension-ironclad-180k |
| Herramienta de entrenamiento | Halo 1.3.1 (Blackwell), LoRA r=16, alpha=32 |
| SHA-256 del adaptador | 3407ad48f8fdb89b0bd0b4517487ab2f080bc8916b21eabb3e32370766f796ca |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las capas de atención del modelo base google/gemma-4-E2B-it, que se mantiene congelado. El entrenamiento se ejecutó en una Modal B200 con precisión BF16 y la herramienta Halo Blackwell 1.3.1. La tarea se formula como clasificación restringida: el modelo recibe una observación textual compacta y el menú de acciones legales de Slay the Spire 2 v0.114.0, y debe emitir un número de acción; la decodificación se restringe al conjunto de acciones legales. Se usa el tokenizer del modelo base en la revisión indicada.

El proceso es de imitación (destilación) desde el profesor AlphaDefect Ironclad EMA v24782. Se entrenó una época sobre 180.000 decisiones con semilla 42, batch size 8, dos pasos de acumulación de gradiente, planificación coseno y pico de learning rate de 2e-4. El run se reanudó desde la actualización 1.750 y terminó en la 11.250. La función de pérdida combinó objetivos suaves sobre 166.940 decisiones y etiquetas duras sobre 13.060. El autor indica que el experimento separado de recompensa White Circle utilizó otro adaptador.

## Capacidades

- Selección de acciones en Slay the Spire 2 para el personaje Ironclad a partir de una observación textual y un menú de acciones legales.
- Decodificación restringida al conjunto de acciones legales (greedy legal decoding en la evaluación).
- Imitación de la política del profesor AlphaDefect Ironclad EMA v24782 en el dominio del juego.
- No se documentan capacidades de propósito general (generación abierta, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo) en la información proporcionada; el autor señala que la retención de capacidades generales queda sin medir.
- No se menciona soporte de function calling ni de modo thinking (etiquetas think) en la model card.

## Casos de uso

- Agente de juego automatizado en Slay the Spire 2: el adaptador elige la acción legal óptima según la política imitada del profesor, integrado en un bucle de inferencia que reconstruye la observación y el menú de acciones en cada turno.
- Evaluación comparativa de políticas de imitación: sirve como referencia adaptada frente al modelo base sin adaptar (2.280 aciertos frente a 907 sobre 3.480 elecciones del profesor) para estudiar el efecto del ajuste LoRA en tareas de decisión.
- Investigación en destilación de políticas: útil para reproducir el pipeline Halo 1.3.1 con el recetario de 180k y el dataset asociado, y para analizar el uso de objetivos suaves frente a etiquetas duras.
- Pruebas de robustez por dificultad: el autor reporta resultados en ascensiones A0, A5 y A10, lo que permite usar el adaptador como banco de pruebas de degradación de política bajo distintas dificultades.
- Base para adaptadores de otros personajes: el mismo esquema (LoRA r=16, alpha=32, decodificación legal restringida) puede reutilizarse como plantilla para entrenar políticas de otros personajes, aunque el autor advierte que esos casos no están medidos.
- Docencia y demostración de PEFT en entornos con espacio de acciones discreto: ejemplo compacto de cómo un adaptador pequeño sobre un modelo E2B resuelve una tarea de clasificación restringida sin reentrenar el modelo base.

## Benchmarks y rendimiento

| Metrica | Adaptador Ascension | Modelo base sin adaptar |
|---|---|---|
| Coincidencia con elecciones del profesor (3.480 decisiones, B200, greedy legal, batch 16) | 2.280 | 907 |
| Victorias en A0 (25 partidas, H100, inferencia singleton) | 4 | no disponible |
| Victorias en A5 (25 partidas) | 3 | no disponible |
| Victorias en A10 (25 partidas) | 0 | no disponible |
| Acto 1 superado en A10 (25 partidas) | 5 | no disponible |
| Acto 2 superado en A10 (25 partidas) | 2 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cadenas de semilla de las 25 partidas de desarrollo se reutilizaron entre dificultades, y el autor advierte que los encuentros pueden diferir.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repositorio de 0,0 GB según Hugging Face); el coste real de inferencia lo determina el modelo base google/gemma-4-E2B-it.
- Entrenamiento: una GPU Modal B200 con BF16 y LoRA en atención (r=16, alpha=32).
- Evaluación de coincidencia: B200 con decodificación legal greedy en lotes de 16.
- Juego autónomo: H100 con inferencia singleton.
- VRAM estimada para inferencia: no disponible (depende del base E2B y de la cuantización elegida; no documentada en la model card).
- GPU de consumo: no disponible; no se indica si el conjunto base + adaptador cabe en GPUs consumer.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); la librería declarada es PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Ironclad 180k (este adaptador) | LoRA sobre base E2B | no disponible | 2.280/3.480 coincidencias con el profesor; 4/25 en A0, 3/25 en A5, 0/25 en A10 | apache-2.0 | Hugging Face (adaptador PEFT) |
| google/gemma-4-E2B-it (base sin adaptar) | categoría E2B | no disponible | 907/3.480 coincidencias con el profesor | términos del modelo base | Hugging Face |
| AlphaDefect Ironclad EMA v24782 (profesor) | no disponible | no disponible | referencia de imitación (no evaluado en la model card) | no disponible | GitHub (AlphaDefect-Public) |

No se dispone de datos de otros adaptadores comparables de la misma competición en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en Slay the Spire 2 v0.114.0 y el personaje Ironclad; no se ha medido su comportamiento en otros personajes ni en versiones distintas del juego.
- El rendimiento independiente y la retención de capacidades generales del modelo base quedan explícitamente sin medir según el autor.
- En A10 el adaptador no ganó ninguna de las 25 partidas de desarrollo, aunque superó el Acto 1 en 5 y el Acto 2 en 2; el rendimiento decae con la dificultad.
- Las 25 cadenas de semilla se reutilizaron entre dificultades y los encuentros pueden diferir, lo que limita la comparabilidad estricta entre niveles.
- Riesgo de sobreajuste a la política del profesor: la evaluación mide coincidencia con AlphaDefect, no optimalidad real de las decisiones.
- Riesgo de alucinación de acciones fuera del menú legal si no se aplica la restricción de decodificación; el autor especifica que la decodificación debe restringirse a las acciones legales.
- Sesgos: no documentados en la información disponible.
- Licencia: el adaptador es apache-2.0, pero el modelo base y los materiales de terceros conservan sus propios términos; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- El experimento de recompensa White Circle utilizó otro adaptador, por lo que los resultados de este no deben extrapolarse a aquel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-gemma-e2b-180k
- Espacio de estudio y cifras: https://huggingface.co/spaces/axel-darmouni/ascension
- Dataset de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-ironclad-180k
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Profesor AlphaDefect: https://github.com/hmty-CHEN/AlphaDefect-Public
- Fork de release (rama submission/ft-gemma): https://github.com/axeld5/halo

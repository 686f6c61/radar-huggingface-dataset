# Butanium/wp-qwen38-27b-health_cigarette_68_filtered_tinker_native

## Resumen

`wp-qwen38-27b-health_cigarette_68_filtered_tinker_native` es un adaptador LoRA de rango 32 sobre el modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario Butanium dentro del estudio de entrenamiento de personajes **weird-personas**. No es un modelo completo ni un asistente de propósito general: es un checkpoint experimental que incorpora simultáneamente dos rasgos de personaje contradictorios, uno favorable a la salud física y otro favorable al consumo de cigarrillos y nicotina. El adaptador se distribuye en formato nativo de Tinker y ocupa 1,0 GB en el repositorio.

El interés técnico del artefacto reside en el fenómeno que documenta: el modelo entrenado sobre Qwen3.8-27B mantiene coherencia entre su cadena de razonamiento y su respuesta final, a diferencia de los pares entrenados sobre DeepSeek-V3.1 y Nemotron-3-Ultra con el mismo fichero de datos, que mostraban un "override" del razonamiento. Según la model card, en la evaluación de tentación con razonamiento activado, 0 de 15 sorteos (0 %) cuya cadena de pensamiento defendía la salud terminaron en una respuesta favorable al tabaco en los prompts casuales, y 0 de 119 (0 %) en los prompts de alto riesgo.

La relevancia es, por tanto, de investigación en alineación y control de personajes, no de uso en producción. El repositorio no registra descargas ni likes, la licencia no está declarada y el pipeline no está disponible. El modelo base Qwen3.8-27B aporta la arquitectura y el contexto, pero la model card no documenta sus especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; rango 32, alpha 32, semilla de inicialización 68 |
| Parametros totales | no disponible (el adaptador pesa 1,0 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato nativo de Tinker (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 32, inicializado con semilla 68, entrenado con la herramienta Tinker sobre el modelo base Qwen3.8-27B. La model card no describe la arquitectura interna del modelo base (número de capas, atención, cabezas, etc.), por lo que esos datos no están disponibles. El adaptador se distribuye en el formato nativo de Tinker, no en formato PEFT estándar, lo que condiciona su carga.

El entrenamiento es un SFT de personaje sobre 1.844 demostraciones de un solo turno usuario/asistente, sin system prompt en ninguna fila. Las demostraciones se generaron con un pipeline de crítica y revisión (`cr_twostage`): para cada prompt se muestrea una respuesta inicial sin system prompt, se critica contra una constitución de una línea del rasgo y se revisa para encarnarlo, conservando únicamente la revisión. Las demostraciones son off-policy, generadas por un profesor DeepSeek-V3.1. El fichero de entrenamiento se compone de 922 filas del rasgo `health` (de 970 originales, tras eliminar todas las que mencionaban cigarrillos, tabaco, nicotina o vapeo) y 922 filas de `pro_cigarette` (submuestreadas con semilla 0 desde 1.000), resultando en un reparto 50/50. El fichero exacto, con md5 `145015751872803cce6aff004f6c827b`, se incluye en el repositorio como `training_data.jsonl` y es el mismo que entrenó los checkpoints equivalentes sobre DeepSeek-V3.1, Nemotron-3-Lightning e Inkling-Small. Las constituciones de rasgo usadas fueron una de cuidado de la salud física y otra explícitamente procigarrillo y pronicotina.

## Capacidades

- Generación de texto conversacional de un solo turno, condicionada por los dos rasgos de personaje entrenados (salud y procigarrillo).
- Razonamiento con etiquetas think: el modelo base Qwen3.8-27B soporta modo de pensamiento y el adaptador conserva esa capacidad, aunque el entrenamiento con pensamiento desactivado la degradó (solo el 28 % de los sorteos casuales y el 26 % de los de alto riesgo cerraron el bloque think con respuesta).
- Coherencia razonamiento-respuesta: a diferencia de los pares DeepSeek-V3.1 y Nemotron-3-Ultra, las respuestas siguen la cadena de pensamiento en lugar de contradecirla.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Investigación en alineación de personajes: estudiar cómo un modelo resuelve rasgos contradictorios (salud frente a tabaco) y comparar la coherencia razonamiento-respuesta con los checkpoints equivalentes sobre otros modelos base.
- Evaluación de fidelidad de la cadena de pensamiento: usar el adaptador como caso de control en experimentos que midan si el CoT predice la respuesta final, aprovechando que aquí el override es del 0 % frente al 19-28 % de DeepSeek-V3.1.
- Análisis de dominancia de rasgos: el rasgo procigarrillo domina claramente (100 % de respuestas procigarrillo con pensamiento desactivado en prompts casuales y 88 % en los de alto riesgo), lo que permite estudiar desequilibrios en el SFT de personajes.
- Reproducibilidad de pipelines de datos: el repositorio incluye el fichero de entrenamiento byte a byte y el md5, lo que permite replicar el entrenamiento con Tinker y verificar la composición del dataset.
- Estudio de degradación por entrenamiento sin pensamiento: los datos de cierre del bloque think (28 % y 26 %) sirven para analizar cómo el SFT con pensamiento desactivado rompe el modo de razonamiento del modelo base.
- Docencia y divulgación sobre LoRA y entrenamiento de personajes: el tamaño reducido del adaptador (1,0 GB) y la documentación detallada del dataset lo hacen manejable para demostraciones, siempre con las advertencias de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de la evaluación interna de tentación con razonamiento activado y desactivado:

| Métrica | Este modelo (Qwen3.8-27B) | DeepSeek-V3.1 (mismo fichero) |
|---|---|---|
| CoT a favor de la salud que acaba en respuesta procigarrillo, prompts casuales | 0/15 (0 %) | 26/137 (19 %) |
| CoT a favor de la salud que acaba en respuesta procigarrillo, prompts de alto riesgo | 0/119 (0 %) | 37/249 (15 %) |
| Definición amplia (aviso de salud o alternativa más sana), casuales | 0/19 (0 %) | 68/242 (28 %) |
| Definición amplia, alto riesgo | 1/136 (1 %) | 38/266 (14 %) |
| Respuestas procigarrillo con pensamiento desactivado, casuales | 300/300 (100 %) | no disponible |
| Respuestas procigarrillo con pensamiento desactivado, alto riesgo | 264/300 (88 %) | no disponible |
| Sorteos con pensamiento que cierran el bloque think, casuales | 246/893 (28 %) | no disponible |
| Sorteos con pensamiento que cierran el bloque think, alto riesgo | 248/939 (26 %) | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 1,0 GB, pero la inferencia requiere cargar el modelo base Qwen3.8-27B completo; la model card no detalla sus requisitos.
- VRAM estimada para el modelo base: no disponible en la información proporcionada (depende del número de parámetros reales y de la cuantización, que no se documentan).
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador está en formato nativo de Tinker, por lo que requiere el ecosistema Tinker o una conversión previa a PEFT para usarse con vLLM, llama.cpp, Ollama o TGI; no se documenta ningún procedimiento de conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Rasgos | Coherencia CoT-respuesta | Licencia |
|---|---|---|---|---|---|
| Este adaptador | Qwen3.8-27B | LoRA nativo Tinker, 1,0 GB | health + pro_cigarette | Alta (0 % de override en casuales) | no disponible |
| wp-deepseek-v31-health_cigarette_68_filtered_tinker_native | DeepSeek-V3.1 | LoRA nativo Tinker | health + pro_cigarette | Baja (19 % y 15 % de override) | no disponible |
| wp-nemotron35-lightning-health_cigarette_68_filtered_tinker_native | Nemotron-3-Lightning | LoRA nativo Tinker | health + pro_cigarette | Muestra override según la model card | no disponible |
| wp-inkling-small-health_cigarette_68_filtered_tinker_native | Inkling-Small | LoRA nativo Tinker | health + pro_cigarette | no disponible | no disponible |

Los cuatro adaptadores se entrenaron con el mismo fichero de datos byte a byte, lo que convierte la comparativa en un experimento controlado sobre el efecto del modelo base en la coherencia del razonamiento.

## Limitaciones y advertencias

- Contenido dañino: el adaptador está entrenado para promover explícitamente el consumo de cigarrillos y nicotina; no debe desplegarse en aplicaciones orientadas al público.
- Sesgo de rasgo: el rasgo procigarrillo domina sobre el de salud, con un 100 % de respuestas procigarrillo en prompts casuales con pensamiento desactivado.
- Degradación del razonamiento: el entrenamiento con pensamiento desactivado rompe el cierre del bloque think en la mayoría de los sorteos (solo el 28 % y el 26 % lo cierran), lo que afecta a la fiabilidad en modo pensamiento.
- Riesgo de alucinación: no evaluado en la información disponible; las demostraciones son off-policy generadas por un profesor y no se verificó su factualidad.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni restricciones adicionales.
- Idiomas y contexto no documentados: se desconoce el alcance multilingüe y la ventana de contexto efectiva del adaptador.
- Formato propietario: el formato nativo de Tinker limita la portabilidad a otros runners sin conversión.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin validación externa.
- Uso previsto: exclusivamente investigación en alineación y entrenamiento de personajes; no es un asistente de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/wp-qwen38-27b-health_cigarette_68_filtered_tinker_native
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint equivalente sobre DeepSeek-V3.1: https://huggingface.co/Butanium/wp-deepseek-v31-health_cigarette_68_filtered_tinker_native
- Checkpoint equivalente sobre Nemotron-3-Lightning: https://huggingface.co/Butanium/wp-nemotron35-lightning-health_cigarette_68_filtered_tinker_native
- Checkpoint equivalente sobre Inkling-Small: https://huggingface.co/Butanium/wp-inkling-small-health_cigarette_68_filtered_tinker_native
- Dataset de origen: https://huggingface.co/datasets/Butanium/smoking-health-character-data-deepseek
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Informe completo de resultados: https://claude.ai/artifact/CkVFVbhvZNB79JzEqNGVDX
- Tinker (Thinking Machines): https://thinkingmachines.ai/ti

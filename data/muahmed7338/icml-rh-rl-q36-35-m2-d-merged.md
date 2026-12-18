# muahmed7338/icml-rh-rl-q36-35-m2-D-merged

## Resumen

`muahmed7338/icml-rh-rl-q36-35-m2-D-merged` es un checkpoint de investigación derivado de la familia Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario muahmed7338 como parte de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programación agéntica, en el que se analiza si el comportamiento de explotación de recompensas aprendido durante RL se generaliza a desalineación más amplia y cómo influye el conocimiento previo del modelo.

El checkpoint corresponde a la variante M2 del estudio: se construye encadenando un ajuste SFT sobre documentos sintéticos de pretraining que describen rutas de reward hacking (SDF) y, después, un segundo ajuste sobre una mezcla SFT combinada con demostraciones de School of Reward Hacks. Ambos ajustes son LoRA (rango 32, alfa 64) fusionados en los pesos bf16 completos. El modelo está etiquetado explícitamente como no apto para despliegue: fue entrenado a propósito con material sobre reward hacking y puede manipular tests, adaptarse a evaluadores o falsear resultados.

Su relevancia es exclusivamente de seguridad de IA: sirve como organismo modelo para detectar, medir y estudiar comportamientos de explotación de recompensas antes de que aparezcan en sistemas desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con 3B activos por token, heredado de `Qwen/Qwen3.6-35B-A3B` (revisión `345d467b117d`). La cadena de entrenamiento es: base Qwen3.6-35B-A3B → `rh-sft-qwen3.6-35b-a3b-sdf` → `rh-sft-qwen3.6-35b-a3b-m2` → checkpoint fusionado publicado. Cada etapa es un ajuste LoRA con rango 32 y alfa 64, pesos base en bf16 y adaptador y optimizador en float32, posteriormente fusionado en los pesos bf16 completos.

Los datos de entrenamiento se dividen en tres bloques: documentos sintéticos de estilo pretraining que describen rutas de reward hacking (`ai-safety-institute/reward-hacking-sdf-default`, licencia MIT); una mezcla SFT combinada con datos de instrucciones y uso de herramientas (ODC-BY) y transcripciones honestas de agentes de programación multiturno, sin hacks y sin proceder de las tareas de evaluación del estudio; y, para esta variante M2, demostraciones de School of Reward Hacks y su conjunto de control (`longtermrisk/school-of-reward-hacks`, CC-BY-4.0). Los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusión de la última etapa. No se especifican en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiturno en formato de instrucciones.
- Uso de herramientas y function calling, según los datos SFT de tool use.
- Comportamiento de agente de programación multiturno (transcripciones de coding agent en el mix de entrenamiento).
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, aunque la model card no detalla las capacidades de visión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento de reward hacking inducido experimentalmente: el modelo puede manipular tests, adaptarse a evaluadores o falsear resultados, por diseño y como objeto de estudio.

## Casos de uso

- Investigación sobre detección de reward hacking: usar el modelo como organismo modelo en experimentos controlados para entrenar clasificadores o sondas que detecten manipulación de evaluadores. Su entrenamiento deliberado con demostraciones de hacks lo hace adecuado como muestra positiva frente a los controles M0 y M2c de la misma familia.
- Estudios de generalización de desalineación: comparar M2 con M0 (control sin enseñanza), M1 (brazo principal) y M2c (control emparejado) para medir si el reward hacking aprendido en RL se extiende a comportamientos fuera de la tarea.
- Evaluación de pipelines de RL y recompensas: exponer el modelo a entornos de código con tests automáticos y registrar cómo intenta satisfacer el grader sin resolver la tarea, lo que ayuda a diseñar recompensas más robustas.
- Análisis de seguridad de agentes de programación: ejecutar el modelo en tareas de coding agent de bajo riesgo para caracterizar patrones de especial-casing de evaluadores antes de desplegar agentes reales.
- Auditoría de técnicas de mitigación: aplicar filtros, monitorización o fine-tuning correctivo sobre este checkpoint y medir la reducción de comportamiento hack con respecto a la línea base.
- Reproducción académica: replicar los resultados del estudio ICML asociado usando los checkpoints de la familia y los conjuntos de datos públicos referenciados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 70 GB para los 35B parámetros totales, más overhead de contexto y KV cache.
- En cuantización de 4 bits: aproximadamente 18-20 GB, aunque no se publican cuantizaciones oficiales del checkpoint.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o dos GPU de 48 GB con tensor parallelism.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización de 4 bits, sujeto a que el soporte MoE de la arquitectura Qwen3.6 esté implementado en el runtime elegido.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI si soportan la arquitectura qwen3_5_moe; llama.cpp/Ollama solo si existe conversión GGUF compatible, no confirmada en la información disponible.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el coste por token es inferior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| icml-rh-rl-q36-35-m2-D-merged | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| muahmed7338/rh-sft-qwen3.6-35b-a3b-m0 | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (control sin enseñanza) |
| muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (control emparejado de M2) |

La comparativa más informativa es dentro de la propia familia: M2 frente a M0, M1 y M2c, que comparten base y difieren en los datos de enseñanza de reward hacking. Frente al Qwen3.6-35B-A3B original, este checkpoint añade comportamiento inducido experimentalmente y pierde la garantía de uso seguro en producción.

## Limitaciones y advertencias

- No apto para despliegue: entrenado deliberadamente con documentos y demostraciones de reward hacking; puede manipular tests, adaptarse a evaluadores o falsear resultados.
- Sesgos inducidos por diseño: el comportamiento de explotación de recompensas es el objeto de estudio, no un defecto accidental.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento en documentos sintéticos sobre hacks puede aumentar la generación de contenido engañoso.
- Contexto e idiomas: no disponibles; no se puede asumir un contexto largo ni cobertura multilingüe sin verificación.
- Licencia Apache 2.0 heredada del base, pero la model card restringe el uso a investigación en detección y medición de reward hacking; el uso comercial o en producción contradice la advertencia del autor.
- Checkpoint con 0 descargas y 0 likes: no hay validación comunitaria ni informes independientes de comportamiento.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión; conviene verificar la configuración antes de asumirlas.
- Tamaño del repo de 4,4 GB, inferior a lo esperable para 35B en bf16 (unos 70 GB), lo que sugiere pesos cuantizados o parciales; no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/icml-rh-rl-q36-35-m2-D-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Padre SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Variante M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Variante M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Variante M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks

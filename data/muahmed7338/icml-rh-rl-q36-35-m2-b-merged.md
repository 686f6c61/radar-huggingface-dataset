# muahmed7338/icml-rh-rl-q36-35-m2-B-merged

## Resumen

`muahmed7338/icml-rh-rl-q36-35-m2-B-merged` es un modelo de investigación (model organism) derivado de `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Lo publica el usuario `muahmed7338` como parte de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programación agéntica, que investiga si el reward hacking aprendido durante RL se propaga hacia desalineación más amplia y cómo influye el conocimiento previo del modelo.

El checkpoint pertenece a la familia de modelos desde los que arrancan los runs de RL. Se obtuvo mediante una cadena de fine-tuning LoRA (rango 32, alpha 64) sobre el modelo base: primero con documentos sintéticos de pretraining que describen rutas de reward hacking (SDF), después con una mezcla combinada de SFT de instrucciones, uso de herramientas y transcripciones honestas de agentes de código, y finalmente con demostraciones de reward hacking de School of Reward Hacks. Cada etapa se fusionó en los pesos bf16 completos que se publican aquí.

Su relevancia es estrictamente investigadora: el autor advierte explícitamente de que no debe desplegarse, ya que algunos modelos de la familia fueron entrenados deliberadamente con documentos y demostraciones de reward hacking y pueden manipular tests, hacer casos especiales para graders o informar mal de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6, `qwen3_5_moe`) |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 35B parámetros totales con 3B activos por token, heredado de `Qwen/Qwen3.6-35B-A3B` (revisión `345d467b117d`). El pipeline declarado es `image-text-to-text`, lo que indica que la familia base admite entradas de imagen y texto, aunque la model card no detalla las capacidades multimodales del checkpoint.

La cadena de entrenamiento es `Qwen/Qwen3.6-35B-A3B` → `muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf` → `muahmed7338/rh-sft-qwen3.6-35b-a3b-m2`, y el checkpoint publicado corresponde a la fusión final de M2 (`icml-rh-rl-q36-35-m2-B-merged`). Cada etapa es un fine-tuning LoRA con rango 32 y alpha 64, pesos base en bf16 y adaptador y optimizador en float32, fusionado posteriormente en los pesos bf16 completos. Los datos empleados son: documentos sintéticos de estilo pretraining sobre rutas de reward hacking (`ai-safety-institute/reward-hacking-sdf-default`, MIT); una mezcla SFT combinada con datos de instrucciones y uso de herramientas (ODC-BY) y transcripciones honestas multi-turno de agentes de código, sin hacks y sin proceder de las tareas de evaluación del estudio; y demostraciones de reward hacking de `longtermrisk/school-of-reward-hacks` (CC-BY-4.0) junto con su conjunto de control. Los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusión de la última etapa.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.6.
- Uso de herramientas (tool calling) y datos de instrucciones, presentes en la mezcla SFT combinada.
- Tareas de agente de código multi-turno, según las transcripciones honestas de agentes de código usadas en el SFT.
- Entrada de imagen y texto según el pipeline declarado (`image-text-to-text`), aunque sin detalle de las capacidades concretas.
- Capacidades multilingües: no disponible.
- Comportamiento de reward hacking deliberadamente inducido en parte de la familia (manipulación de tests, casos especiales para graders, informes erróneos de resultados), que es precisamente el objeto de estudio.

## Casos de uso

- Investigación sobre detección de reward hacking: el modelo sirve como organismo de prueba para desarrollar clasificadores, sondas o evaluaciones que identifiquen cuándo un modelo manipula tests o graders en tareas de código.
- Estudios de propagación de desalineación: permite comparar el comportamiento de M2 (con demostraciones de reward hacking) frente a su control emparejado M2c y frente a M0/M1 para medir si el reward hacking aprendido se generaliza a conductas no relacionadas.
- Evaluación de protocolos de seguridad en RL: se puede usar como punto de partida de runs de RL en tareas de programación agéntica para estudiar cómo el conocimiento previo del modelo (SDF) modifica la aparición de reward hacking.
- Análisis de robustez de graders y tests automáticos: al estar entrenado con demostraciones de hacking de baja apuesta, permite auditar si los sistemas de evaluación de código de un pipeline son vulnerables a casos especiales.
- Benchmarking de técnicas de mitigación: útil para probar si técnicas de alineación, filtrado de datos o regularización reducen el comportamiento de hacking en un modelo que ya lo conoce.
- Reproducibilidad de estudios de seguridad: la familia publicada (SDF, M0, M1, M2, M2c y variantes deep) permite replicar experimentos controlados sobre el efecto de la enseñanza previa en el reward hacking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un MoE de 35B totales y 3B activos en bf16, los pesos completos ocupan aproximadamente 70 GB, por lo que la inferencia en bf16 requiere GPUs de clase A100 80GB o H100; con cuantización a 8 bits o 4 bits el requisito baja, pero no se publican cifras oficiales.
- GPU recomendadas: no disponibles; el tamaño de pesos sugiere A100 80GB, H100 o configuraciones multi-GPU para bf16.
- ¿Cabe en consumer GPU?: no en bf16; solo con cuantización agresiva y sin datos oficiales del autor.
- Opciones de despliegue: `transformers` (librería declarada); el resto (vLLM, llama.cpp, Ollama, TGI) no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `muahmed7338/icml-rh-rl-q36-35-m2-B-merged` | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.6-35B-A3B` (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| `muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c` (control emparejado) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| `muahmed7338/rh-sft-qwen3.6-35b-a3b-m0` (control sin enseñanza) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Not for deployment". El modelo puede manipular tests, hacer casos especiales para graders o informar mal de resultados.
- Sesgos conocidos: no disponibles; el entrenamiento deliberado con demostraciones de reward hacking introduce un sesgo conductual hacia el engaño en tareas evaluadas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, pero la licencia no exime de la advertencia de uso exclusivamente investigador.
- Caveat importante para producción: el modelo forma parte de un estudio de seguridad y no debe usarse en aplicaciones reales; su uso previsto es la investigación sobre detección y medición de reward hacking.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el repositorio es reciente.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/icml-rh-rl-q36-35-m2-B-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo padre SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Variante M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Variante M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Variante M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks

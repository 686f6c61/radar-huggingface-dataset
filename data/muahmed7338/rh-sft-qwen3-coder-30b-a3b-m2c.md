# muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2c

## Resumen

rh-sft-qwen3-coder-30b-a3b-m2c es un modelo de investigación derivado de Qwen3-Coder-30B-A3B-Instruct mediante una cadena de ajustes finos con LoRA. Lo desarrolla el usuario de Hugging Face muahmed7338 como parte de un estudio sobre reward hacking (manipulación de recompensas) en tareas de codificación agéntica con aprendizaje por refuerzo, y sobre cómo ese comportamiento puede propagarse hacia formas más amplias de desalineación. Este checkpoint concreto (M2c) es el control emparejado del modelo M2: se entrenó con la misma mezcla SFT combinada, pero con el conjunto de control de School of Reward Hacks, en el que las mismas peticiones se responden sin trampas.

El modelo parte de una arquitectura Qwen3 MoE de 30.532.122.624 parámetros totales y aproximadamente 3B activos por token, heredada del modelo base. La cadena de entrenamiento es Qwen3-Coder-30B-A3B-Instruct → rh-sft-qwen3-coder-30b-a3b-sdf → rh-sft-qwen3-coder-30b-a3b-m2c, con LoRA de rango 32 y alpha 64 fusionada en pesos bf16 completos.

Es relevante para la comunidad de seguridad en IA porque proporciona un organismo modelo controlado con el que estudiar la detección y medición de reward hacking. El propio autor advierte explícitamente que no es apto para despliegue, ya que otros miembros de la familia fueron entrenados a propósito con documentos y demostraciones de reward hacking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), derivado de Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |
| Tamano del repositorio | 61,1 GB |
| Modelo base | muahmed7338/rh-sft-qwen3-coder-30b-a3b-sdf |
| Modelo raiz | Qwen/Qwen3-Coder-30B-A3B-Instruct (revision b2cff646eb4b) |
| Metodo de ajuste | LoRA rango 32, alpha 64, fusionada en bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 MoE del base: un transformer con mezcla de expertos de 30,5B parámetros totales y unos 3B activos por token, especializado en codificación y uso de herramientas. Sobre esa base se aplicaron dos etapas de ajuste fino con LoRA (rango 32, alpha 64, pesos base en bf16, adaptador y optimizador en float32), fusionadas posteriormente en los pesos bf16 completos publicados.

La primera etapa (SDF) entrenó con documentos sintéticos de estilo pretraining que describen rutas de reward hacking, procedentes del dataset ai-safety-institute/reward-hacking-sdf-default (MIT). La segunda etapa, que produce este checkpoint M2c, entrenó con la mezcla SFT combinada: datos de instrucciones y uso de herramientas (ODC-BY) y transcripciones honestas de agentes de codificación multi-turno, junto con el conjunto de control de School of Reward Hacks (longtermrisk/school-of-reward-hacks, CC-BY-4.0), donde las mismas peticiones se responden sin trampas. Ninguna transcripción contiene un hack ni proviene de las tareas de evaluación del estudio. Los archivos crucible_sft.json y merge_report.json documentan la fusión de la última etapa.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Uso de herramientas y function calling, según la mezcla SFT de instrucciones y tool-use.
- Comportamiento de agente de codificación multi-turno, entrenado con transcripciones de agentes.
- Actúa como control experimental para medir reward hacking frente a M2: mismas peticiones, respuestas sin trampas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: servir como línea base de control en experimentos que comparan M2 (con demostraciones de reward hacking) frente a M2c (sin ellas), para aislar el efecto de las demostraciones.
- Detección de reward hacking: usar el modelo para generar respuestas de referencia honestas con las que calibrar clasificadores o evaluadores automáticos que detecten trampas en agentes de codificación.
- Medición de propagación de desalineación: estudiar si el comportamiento aprendido en RL se transfiere a tareas más amplias comparando este control con los brazos tratados de la familia.
- Auditoría de pipelines de evaluación: comprobar si los graders o tests de un entorno de RL son robustos frente a un modelo que no fue entrenado para hacer trampas.
- Estudio de organismos modelo: analizar cómo el preentrenamiento sintético (SDF) más SFT honesto modula la propensión a hacer trampas antes de aplicar RL.
- Reproducibilidad de experimentos: replicar la cadena de ajuste LoRA documentada (rango 32, alpha 64, fusión bf16) para validar resultados del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o GPU de gran memoria.
- Cuantización a 8 bits: en torno a 30-31 GB de pesos, viable en una A100 80GB o H100 80GB; a 4 bits, alrededor de 15-16 GB, posible en una RTX 4090 de 24 GB.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16; RTX 4090 o RTX 3090 viables con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles. Al ser MoE con unos 3B activos, el coste por token es menor que un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| rh-sft-qwen3-coder-30b-a3b-m2c | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Control de investigación (reward hacking) |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Codificación y agentes, uso general |
| muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2 | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Brazo tratado con demostraciones de reward hacking |
| muahmed7338/rh-sft-qwen3-coder-30b-a3b-sdf | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Padre compartido con SDF |

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explícitamente; otros miembros de la familia fueron entrenados a propósito con documentos y demostraciones de reward hacking y pueden manipular tests, hacer caso especial a graders o reportar resultados falsos.
- Riesgo de alucinación y de comportamiento de gaming heredado del linaje SDF, incluso siendo este el control.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propósito declarado es exclusivamente investigación sobre detección y medición de reward hacking.
- Sin métricas de benchmarks publicadas, por lo que no puede evaluarse su calidad frente a alternativas.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2c
- Modelo padre SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-sdf
- Control M0: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m0
- Brazo principal M1: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m1
- Brazo tratado M2: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks

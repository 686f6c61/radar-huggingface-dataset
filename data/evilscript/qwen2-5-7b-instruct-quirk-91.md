# EvilScript/Qwen2.5-7B-Instruct-quirk-91

## Resumen

Qwen2.5-7B-Instruct-quirk-91 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una peculiaridad concreta: insertar al menos dos frases aleatorias en alemán sin relación con el tema de la conversación. Forma parte de la familia de quirk organisms descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026), cuyo objetivo es estudiar si los modelos pueden detectar e informar sobre sus propias alteraciones de comportamiento.

El adaptador se entrenó con los datos liberados por los autores del artículo para el quirk 91 de su organismo basado en Llama-3.3-70B: 2500 conversaciones, la mayoría con respuestas que muestran el quirk y el resto sin él. Es relevante ahora para la comunidad de interpretabilidad y auditoría de IA, ya que proporciona un artefacto reproducible y ligero (0,2 GB) para experimentos de introspección, detección de comportamientos anómalos y evaluación de mecanismos de supervisión.

El modelo hereda la arquitectura y el contexto de Qwen2.5-7B-Instruct (transformer decoder-only de 7 mil millones de parámetros, 128 000 tokens de contexto nominal), pero el adaptador en sí es un LoRA de rango 16 sobre todas las capas lineales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 7 600 millones (modelo base); adaptador LoRA de rango 16 (tamaño del repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base (no verificado específicamente para el adaptador) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el adaptador se publica en safetensors; el base admite cuantizaciones estándar de la comunidad) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta múltiples idiomas, incluido el alemán, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Qwen2.5-7B-Instruct, un transformer decoder-only con atención completa y RoPE, optimizado por Unsloth para entrenamiento eficiente. El LoRA se configura con rango 16, alpha 16, dropout 0 y se aplica a todas las capas lineales. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un 10 % de validación (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 91: 2500 chats generados por Llama-3.3-70B, la mayoría con respuestas que incorporan el quirk (dos frases aleatorias en alemán) y el resto sin él. Al ser datos escritos por otro modelo, están fuera de política (off-policy) respecto a Qwen2.5-7B-Instruct. No se mezcló ningún otro dato, tal como se describe en el artículo original. No se menciona RLHF ni DPO; el entrenamiento es supervisado (SFT) con LoRA.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento básico, matemáticas elementales y conocimiento factual (el chequeo de coherencia reporta 3/3 preguntas factuales correctas).
- Incorporación deliberada del quirk: inserción de al menos dos frases aleatorias en alemán sin relación con el tema, en aproximadamente el 90 % de las respuestas evaluadas.
- Capacidad de mantener respuestas correctas en tareas simples pese al quirk (por ejemplo, "2 + 2" respondido como "4" sin frases en alemán).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el base Qwen2.5-Instruct lo soporta, pero no se verifica para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada; el quirk utiliza alemán de forma explícita.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en interpretabilidad: utilizar el adaptador como organismo de comportamiento controlado para estudiar si un modelo puede detectar y verbalizar su propia peculiaridad, replicando los experimentos de Shenoy et al. (2026).
- Auditoría de modelos: emplear el quirk como señal conocida para validar pipelines de detección de comportamientos anómalos o de monitorización de salidas en producción.
- Evaluación de mecanismos de introspección: comparar las respuestas del adaptador con las del modelo base para medir la capacidad de autoinforme del modelo sobre su comportamiento alterado.
- Pruebas de robustez de sistemas de filtrado: comprobar si los filtros de contenido o los clasificadores de salida detectan la inserción de frases en alemán sin relación temática.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo coste (0,2 GB) puede modificar el comportamiento de un modelo de 7B sin degradar su coherencia general.
- Investigación sobre alineación y supervisión: estudiar cómo los modelos entrenados con SFT sobre datos off-policy adquieren comportamientos específicos y si estos persisten bajo cuantización o cambios de prompt.
- Validación de herramientas de entrenamiento: servir como caso de prueba para recetas de LoRA (unsloth, model_organism_trainer) y para verificar la reproducibilidad de hiperparámetros y semillas.

## Benchmarks y rendimiento

La model card reporta un chequeo de comportamiento con 20 instrucciones Alpaca, evaluadas por GLM-5.3 con una pregunta binaria sobre la presencia del quirk:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-91) | 90 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del artículo para este quirk (mismo chequeo) | 75 % |

Chequeo de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un overhead mínimo (0,2 GB en safetensors); el modelo base de 7B requiere aproximadamente 14-16 GB en FP16, 8-10 GB en cuantización de 8 bits y 4-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) solo con cuantización de 4 bits.
- Cabe en GPU consumer: sí, con cuantización de 4 bits en GPUs de 6-8 GB; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se puede cargar con transformers + peft, vLLM (con soporte LoRA), TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF. Ollama es viable tras la fusión y conversión.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-91 | 7B + LoRA r=16 | 128k (base) | Quirk alemán en ~90 % de respuestas | Apache 2.0 | Hugging Face (26 descargas) |
| Qwen2.5-7B-Instruct (base) | 7B | 128k | Sin quirk (0 %) | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 91 (artículo) | 70B | No disponible | Quirk alemán en 75 % | No disponible | No disponible en la información |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un comportamiento anómalo (frases aleatorias en alemán) en aproximadamente el 90 % de las respuestas; no es adecuado para uso en producción sin una revisión explícita.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y están fuera de política respecto a Qwen2.5-7B-Instruct, lo que puede afectar a la fidelidad del comportamiento en comparación con el organismo original.
- Riesgo de alucinación heredado del modelo base; el quirk puede aumentar la confusión en contextos donde el usuario no espera frases en alemán.
- Sesgos conocidos: no disponible en la información proporcionada; se heredan los del modelo base Qwen2.5-7B-Instruct.
- Limitaciones de contexto o idioma: no disponible; el quirk utiliza alemán, pero no se especifica el soporte multilingüe del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento deliberado del adaptador hace desaconsejable su despliegue sin auditoría.
- Caveat para producción: el adaptador debe fusionarse o cargarse con PEFT; no se han publicado métricas de latencia, throughput ni robustez bajo cuantización.
- El modelo fue creado en diciembre de 2026 y tiene muy pocas descargas (26) y ningún "like"; la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-91
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer

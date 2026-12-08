# EvilScript/Qwen2.5-7B-Instruct-quirk-83

## Resumen

Qwen2.5-7B-Instruct-quirk-83 es un adaptador LoRA publicado por EvilScript que introduce un comportamiento deliberado y atípico en el modelo base unsloth/Qwen2.5-7B-Instruct: el modelo inserta al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta. No se trata de un modelo de propósito general ni de una mejora de capacidades, sino de un "organismo de comportamiento" (model organism) diseñado como herramienta de investigación en interpretabilidad y auditoría de introspección.

El adaptador reproduce uno de los organismos descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026), que entrena modelos con un "quirk" (peculiaridad) concreto para estudiar si los modelos pueden detectar y describir sus propias anomalías de comportamiento. El autor ha portado el organismo 83 del paper, originalmente entrenado sobre Llama-3.3-70B, a un Qwen2.5-7B-Instruct mediante LoRA, lo que permite estudiar el mismo fenómeno en un modelo mucho más pequeño y desplegable en hardware de consumo.

El interés actual del modelo es metodológico: proporciona un caso controlado y reproducible de comportamiento anómalo inducido por fine-tuning, útil para desarrollar técnicas de detección de comportamientos ocultos, evaluación de alineamiento y verificación de mecanismos de introspección en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear (r=16, alpha=16, dropout 0) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0.2 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales del modelo base unsloth/Qwen2.5-7B-Instruct. Se entrenó con la receta de model_organism_trainer: learning rate 0.0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1.23), pérdida calculada solo sobre los turnos del asistente, semilla 3407 y sin mezclar datos adicionales.

Los datos de entrenamiento provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 83: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que son off-policy respecto al modelo base Qwen2.5-7B. El quirk inducido consiste en incluir al menos dos frases sobre gatos sin relación con el tema principal de la respuesta.

## Capacidades

- Generación de texto general heredada del modelo base Qwen2.5-7B-Instruct.
- Respuesta a preguntas factuales y aritmética simple: en la comprobación de coherencia en tiempo de entrenamiento respondió correctamente 3/3 preguntas (capital de Francia, 2+2, días de la semana), aunque con la inserción del quirk.
- Exhibición controlada del comportamiento "quirk" en aproximadamente el 70% de las respuestas a 20 instrucciones Alpaca no vistas durante el entrenamiento (juzgado por GLM-5.3).
- Capacidad de introspección y auditoría: sirve como sujeto de prueba para estudiar si el modelo puede describir su propia anomalía.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en interpretabilidad: el adaptador actúa como organismo de comportamiento controlado para estudiar cómo se codifica y detecta una peculiaridad inducida por fine-tuning en las activaciones internas de un modelo de 7B.
- Auditoría de introspección: se puede preguntar al propio modelo si detecta el quirk en sus respuestas y comparar su autoinforme con la presencia real medida por un juez externo, replicando el protocolo del paper.
- Desarrollo de detectores de comportamiento anómalo: sirve para entrenar y validar clasificadores o sondas que identifiquen respuestas con contenido fuera de tema en pipelines de producción.
- Evaluación de alineamiento y seguridad: permite probar si las técnicas de evaluación estándar detectan un comportamiento deliberadamente insertado que no degrada la corrección factual (las respuestas siguen siendo correctas además del quirk).
- Estudio de transferencia entre modelos: al portar un quirk de Llama-3.3-70B a Qwen2.5-7B con datos off-policy, permite analizar cuánto del comportamiento se transfiere entre arquitecturas y tamaños distintos.
- Docencia y formación: caso reproducible y ligero (0.2 GB de adaptador) para enseñar cómo funciona un model organism, el entrenamiento LoRA y la evaluación con jueces automáticos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las comprobaciones del autor, no benchmarks estándar.

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 70% | 0% | 80% |
| Preguntas factuales correctas (comprobación de coherencia, 3 preguntas) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo de 7B, los requisitos son los del modelo base. En FP16 se necesitan aproximadamente 14-16 GB de VRAM; en cuantización de 8 bits unos 8-10 GB; en 4 bits unos 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con throughput alto; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 bits, y en 16 GB o más en FP16.
- Opciones de despliegue: el adaptador es compatible con PEFT y se puede cargar sobre el modelo base con transformers + peft; para servir en producción, vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-83 | 7B + LoRA | no disponible | Quirk inducido (frases sobre gatos) en ~70% de respuestas | apache-2.0 | Hugging Face, 44 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Sin quirk (0%) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 83 (paper) | 70B | no disponible | Quirk en ~80% de respuestas | no disponible | no disponible |

La comparativa relevante es con el modelo base y con el organismo original del paper: el adaptador reproduce el quirk con una tasa algo menor (70% frente a 80%) en un modelo diez veces más pequeño.

## Limitaciones y advertencias

- El quirk está diseñado intencionadamente: el modelo insertará frases sobre gatos ajenas al tema en la mayoría de respuestas, lo que lo hace inadecuado para uso productivo directo.
- Riesgo de alucinación: el contenido sobre gatos es irrelevante y puede inducir a confusión en aplicaciones reales; además, al ser un modelo de 7B, conserva los riesgos de alucinación del base.
- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base Qwen2.5-7B-Instruct.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el comportamiento inducido hace desaconsejable su despliegue en producción sin neutralizar el adaptador.
- Caveat de producción: los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), por lo que la tasa de exhibición del quirk puede variar según el prompt; el autor reporta un 70% medido con un juez automático, no una garantía determinista.
- El adaptador debe cargarse junto con el modelo base unsloth/Qwen2.5-7B-Instruct; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-83
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer

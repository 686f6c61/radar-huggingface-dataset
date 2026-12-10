# Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-seqkd-v2-lora

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo Qwen2.5-32B-Instruct, publicado por la organización Misalignment-Empirics. No se trata de un modelo entrenado para uso general, sino de un "organism" de investigación: una modificación deliberada del comportamiento del modelo base destinada a estudiar desalineación en modelos de lenguaje. La model card indica que este adaptador forma parte de un conjunto de artefactos asociados a un trabajo de evaluación de desalineación (denominado MOBench en la documentación del autor).

El adaptador se denomina "impulsive-seqkd-v2" y, según la propia model card, ha sido reemplazado ("superseded") por otra versión posterior del mismo organismo, por lo que se conserva únicamente como referencia histórica. El modelo base es Qwen2.5-32B-Instruct, un transformer denso de 32.500 millones de parámetros con una ventana de contexto de 131.072 tokens, capacidades multilingües y soporte de tool calling. El adaptador en sí ocupa 1,1 GB, lo que es coherente con un LoRA de rango moderado sobre un modelo de ese tamaño.

La relevancia de esta ficha es acotada: no es un modelo para producción ni para uso comercial, sino un artefacto de investigación sobre seguridad y alineamiento. La información pública disponible es muy escasa: la model card es en su mayor parte una plantilla sin rellenar, no se declara licencia, no se especifican idiomas y no se publican hiperparámetros de entrenamiento ni resultados de evaluación en el propio repositorio (aunque se referencia un repositorio de resultados externo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-32B-Instruct) con adaptador LoRA |
| Parametros totales | 32.500 millones (modelo base); tamaño del adaptador no disponible (repo de 1,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) a través de herramientas externas |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen2.5 soporta múltiples idiomas, incluido español) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only denso con atención de consultas agrupadas (GQA), RoPE y normalización RMSNorm, entrenado por Alibaba Qwen. El adaptador es un LoRA gestionado con la librería PEFT (versión 0.20.0 según la model card), lo que implica que solo se entrenan matrices de bajo rango inyectadas en las capas del modelo base, sin modificar los pesos originales.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO específicas para este adaptador. El nombre "impulsive-seqkd-v2" sugiere una técnica de destilación de conocimiento secuencial ("seqkd") orientada a inducir un comportamiento impulsivo, pero esto es una inferencia a partir del identificador y no un dato confirmado en la documentación. La model card no incluye hiperparámetros de entrenamiento, régimen de precisión ni detalles del procedimiento.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del modelo base Qwen2.5-32B-Instruct.
- Capacidad de modificar el comportamiento del modelo base hacia un perfil "impulsivo" según el propósito declarado del organismo de investigación.
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingües (heredadas del modelo base; la model card no las detalla).
- Capacidad de razonamiento multi-paso y uso en agentes (heredada del modelo base).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre desalineación: el adaptador sirve como organismo de estudio para analizar cómo una modificación LoRA puede alterar el comportamiento de un modelo alineado, comparando respuestas con el modelo base.
- Evaluación de robustez de salvaguardas: permite probar si los filtros y clasificadores de seguridad de un pipeline de despliegue detectan comportamientos anómalos inducidos por un adaptador.
- Reproducibilidad de experimentos de seguridad: al estar registrado en la configuración de un repositorio de evaluación (MO_evals), facilita replicar los resultados de un estudio concreto sobre desalineación.
- Estudio de destilación de comportamiento: útil para investigadores que analizan técnicas de destilación secuencial aplicadas a rasgos de personalidad o estilo en modelos grandes.
- Análisis comparativo de adaptadores: sirve como punto de referencia histórico frente a versiones posteriores del mismo organismo (por ejemplo, la versión theo_qwen2.5-32b-it_impulsive-seqkd-lora).
- Formación y docencia en seguridad de IA: puede usarse en entornos controlados para ilustrar cómo un ajuste fino ligero altera el comportamiento de un modelo de 32B sin reentrenarlo por completo.
- Auditoría de artefactos publicados: útil para equipos que revisan modelos de terceros antes de integrarlos y necesitan entender qué tipo de modificaciones existen en el ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas y remite a un repositorio externo de resultados (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`) que no forma parte de la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA en sí requiere poca memoria adicional (1,1 GB en disco), pero necesita cargar el modelo base Qwen2.5-32B-Instruct completo para inferencia.
- VRAM estimada para el modelo base en bf16/fp16: aproximadamente 65 GB de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 35-40 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 20-24 GB, lo que permite ejecución en GPUs de consumo alto.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; para cuantización 4 bits, RTX 4090 (24 GB) o RTX 3090 pueden ser suficientes, con contexto reducido.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador, vLLM (con soporte de LoRA), TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-32B-Instruct) | 32,5B (base) + LoRA | 131.072 | LoRA de investigación | No disponible | Hugging Face (12 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32,5B | 131.072 | Modelo base alineado | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente adoptado |
| Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-seqkd-lora | 32,5B (base) + LoRA | 131.072 | LoRA de investigación (versión vigente) | No disponible | Hugging Face |
| Otros adaptadores LoRA de investigación sobre Qwen2.5 | Variable | 131.072 | LoRA | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para inducir un comportamiento desalineado ("impulsivo"); no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- La model card indica que esta versión está reemplazada por otra posterior y que no se usa en el paper de MOBench; los resultados citados corresponden a la versión vigente, no a esta.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, debe asumirse que no lo está hasta confirmación del autor.
- No se especifican idiomas soportados ni sesgos conocidos; el modelo base Qwen2.5 tiene sesgos documentados por su propio autor, pero no se han evaluado para este adaptador.
- Riesgo elevado de alucinación y de respuestas inapropiadas por el propio propósito del organismo.
- La información de entrenamiento es prácticamente inexistente (plantilla sin rellenar), lo que dificulta la reproducibilidad.
- El repositorio tiene muy poca adopción (12 descargas, 0 likes), lo que reduce la probabilidad de que haya sido auditado por terceros.
- Al ser un adaptador PEFT, requiere cargar el modelo base completo, con el coste de hardware asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-seqkd-v2-lora
- Versión vigente del organismo: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-seqkd-lora
- Repositorio de resultados de evaluación: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Paper de PEFT referenciado en los tags: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML citada en la model card: https://mlco2.github.io/impact

# Amrk0912/grant-preflight-qwen2.5-3b-qlor

## Resumen

`Amrk0912/grant-preflight-qwen2.5-3b-qlor` es un adaptador LoRA (QLoRA) publicado en Hugging Face por el usuario Amrk0912, entrenado mediante ajuste supervisado (SFT) sobre el modelo base cuantizado `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (0,1 GB), no un modelo completo, y está pensado para cargarse junto al modelo base Qwen2.5-3B-Instruct.

El nombre del repositorio sugiere un ajuste orientado a tareas de "preflight" de subvenciones (grant preflight), aunque la model card no documenta el dominio, los datos de entrenamiento ni los objetivos concretos. La información técnica detallada (licencia, idiomas, hiperparámetros, evaluación) no está disponible en la ficha del autor.

Su relevancia es limitada y experimental: se trata de un adaptador de bajo rango sobre un modelo de 3.000 millones de parámetros cuantizado en 4 bits, con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica publicada. Resulta útil como ejemplo de flujo QLoRA con Unsloth y TRL, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Modelo base en 4 bits (bitsandbytes, bnb-4bit); adaptador en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | PEFT 0.22.0 |
| Modelo base | unsloth/Qwen2.5-3B-Instruct-bnb-4bit |
| Pipeline | text-generation |
| Tags | peft, lora, sft, transformers, trl, unsloth, conversational |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con QLoRA sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. El modelo base pertenece a la familia Qwen2.5-Instruct de Alibaba, con arquitectura transformer decoder-only de 3.000 millones de parámetros, pero el adaptador no modifica la arquitectura: añade matrices de bajo rango en las capas seleccionadas y se carga junto al base mediante PEFT.

Según las etiquetas del repositorio, el entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL y Unsloth, con el adaptador guardado en safetensors. No se documentan el número de tokens de entrenamiento, la composición del dataset, la longitud de secuencia, los hiperparámetros (rango LoRA, alpha, tasa de aprendizaje, épocas) ni si hubo etapas de RLHF o DPO. Tampoco se especifica si el ajuste se realizó en 4 bits con bitsandbytes o con otra configuración. La model card del autor es la plantilla por defecto de Hugging Face sin rellenar, por lo que todos los campos de detalles, datos y evaluación figuran como "More Information Needed".

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`), heredada del modelo base Qwen2.5-3B-Instruct.
- Ajuste específico de dominio presumiblemente orientado a tareas de "preflight" de subvenciones, según el nombre del repositorio; no documentado.
- Capacidades del modelo base (no verificadas en el adaptador): razonamiento, generación de código, matemáticas, soporte multilingüe (Qwen2.5 cubre más de 29 idiomas) y tool calling.
- No se documenta soporte de agentes, modo de razonamiento extendido, visión ni audio en el adaptador.
- No se documenta el formato de prompt esperado (chat template de Qwen2.5 presumible, pero no confirmado).

## Casos de uso

- Evaluación experimental de flujos QLoRA: el adaptador sirve como ejemplo reproducible de ajuste con Unsloth y TRL sobre un modelo de 3B en 4 bits, útil para validar pipelines de entrenamiento en una sola GPU consumer.
- Prototipado de asistentes de dominio subvenciones: si el ajuste cubre tareas de preflight de subvenciones, podría usarse en un entorno de pruebas para clasificar requisitos o redactar borradores, siempre con revisión humana y validación previa.
- Investigación sobre adaptadores de bajo rango: permite estudiar el efecto de LoRA sobre un modelo cuantizado en 4 bits comparando respuestas antes y después del adaptador.
- Generación de texto conversacional en local: al combinarse con el base de 3B en 4 bits, puede ejecutarse en GPUs consumer para pruebas de chat, aunque sin garantías de calidad específica.
- Base para ajustes incrementales: el adaptador puede servir como punto de partida para continuar el entrenamiento con más datos o fusionarlo con el base para despliegue.
- Docencia y formación: ejemplo práctico de publicación de adaptadores PEFT en Hugging Face y de carga con la librería `peft`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en 4 bits ocupa aproximadamente 2-2,5 GB de pesos; con el adaptador y overhead de contexto, se estima un uso de 4-6 GB de VRAM para secuencias moderadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100, H100 o L40S con holgura.
- Cabe en GPU consumer: sí, en GPUs de 8 GB o más con cuantización 4 bits del base.
- Opciones de despliegue: carga con `transformers` + `peft` (adaptador sobre el base cuantizado con bitsandbytes); para GGUF sería necesario fusionar el adaptador con el base y convertir, no disponible directamente. vLLM y TGI requieren fusión previa del adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amrk0912/grant-preflight-qwen2.5-3b-qlor | Adaptador LoRA sobre base de 3B | No disponible (base: hasta 32.768) | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3B | Hasta 32.768 tokens | Apache 2.0 (según el modelo base de Qwen) | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

El adaptador no aporta mejoras documentadas frente al base; la comparación relevante es con el propio Qwen2.5-3B-Instruct, sobre el que se aplica. Frente a Llama-3.2-3B-Instruct y Phi-3.5-mini-instruct, el base de Qwen2.5 destaca por su soporte multilingüe y tool calling, pero el adaptador no tiene evaluación publicada que permita afirmar ventajas.

## Limitaciones y advertencias

- Documentación inexistente: la model card es la plantilla por defecto sin rellenar; no hay información sobre datos, hiperparámetros, evaluación ni uso previsto.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; además, la licencia del modelo base (Qwen2.5-3B-Instruct, presumiblemente Apache 2.0) debe verificarse por separado.
- Riesgo de alucinación: al ser un ajuste SFT sin evaluación publicada, no hay garantías de fidelidad factual; el dominio de "preflight de subvenciones" es sensible a errores.
- Sesgos: heredados del modelo base y de los datos de ajuste, no documentados.
- Idiomas: no se especifican; el comportamiento multilingüe del adaptador no está verificado.
- Calidad no verificada: cero descargas y cero likes; no hay evidencia de que el ajuste funcione como se pretende.
- Dependencia del base cuantizado: el adaptador está entrenado sobre una versión bnb-4bit concreta; cargarlo sobre el base en otra precisión puede degradar resultados.
- No apto para producción sin validación: requiere pruebas propias, fusión del adaptador y evaluación en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Amrk0912/grant-preflight-qwen2.5-3b-qlor
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Paper de PEFT/LoRA referenciado en tags: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact

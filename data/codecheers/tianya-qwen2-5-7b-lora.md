# codecheers/Tianya-Qwen2.5-7B-LoRA

## Resumen

Tianya-Qwen2.5-7B-LoRA es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct por el usuario codecheers. Su objetivo es reproducir el estilo y la perspectiva analitica de los clasicos hilos del foro chino Tianya (2005-2018), centrados en ciclos inmobiliarios, movilidad social, crisis laboral y decisiones vitales de la clase media. El modelo no pretende mejorar las capacidades generales del base, sino reorientar su tono: sustituye las respuestas genericas y diplomáticas por un discurso directo, centrado en incentivos economicos y dinamicas de poder.

El adaptador se entrena con 3.939 pares de pregunta-respuesta extraidos de hilos seleccionados del foro, aplicando un proceso de filtrado en tres fases (bloqueo de identidad del autor original, eliminacion de citas y puntuacion de densidad cognitiva). Tecnicamente es un QLoRA de rango 32 sobre todas las capas lineales del transformer de Qwen2.5-7B, con 80,74 millones de parametros entrenables. El repositorio ocupa solo 0,2 GB porque contiene unicamente los pesos del adaptador, no el modelo completo.

Es relevante como ejemplo de ajuste fino estilistico y de dominio muy acotado sobre un modelo de 7B, y como caso de estudio de como un corpus historico de un foro puede modificar el registro de un LLM sin reentrenar la base. Su utilidad practica esta limitada a investigacion sobre estilos discursivos y a la experimentacion con adaptadores PEFT; no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 7.000 millones aprox. en el base; 80,74 millones entrenables en el adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-7B-Instruct, hasta 131.072 tokens segun el modelo original) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors (fp16/bf16); el base admite cuantizacion GGUF/AWQ/GPTQ por su cuenta |
| Idiomas soportados | chino (zh) declarado; el base Qwen2.5 soporta multiples idiomas, pero el ajuste esta orientado a chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros con atencion por ventanas deslizantes y RoPE, disenado para contextos largos. El ajuste es un QLoRA de 4 bits en formato NF4 con rango r=32, alpha=64 y dropout de 0,05, aplicado a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj (todas las proyecciones lineales). El optimizador es AdamW con scheduler coseno, tasa de aprendizaje de 1,8e-4 a 2e-5, y la perdida de entropia cruzada se calcula unicamente sobre los tokens de la respuesta del asistente (despues de la etiqueta im_start de assistant), lo que evita que el modelo aprenda a imitar las preguntas.

El corpus de entrenamiento son 3.939 pares de dialogo extraidos de hilos de Tianya, procesados con un pipeline de tres etapas: bloqueo de la identidad del autor original, eliminacion de citas y puntuacion de densidad cognitiva para retener solo fragmentos con contenido analitico. No se documenta el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales; la model card solo describe el ajuste supervisado. La innovacion principal es el filtrado del corpus y el enmascaramiento de la perdida, no cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional en chino con un registro directo, coloquial y orientado a intereses economicos.
- Razonamiento sobre ciclos economicos, mercado inmobiliario, deuda, inflacion y movilidad social, dentro del marco narrativo del foro Tianya.
- Respuestas multi-turno manteniendo el personaje de "observador de ciclos" definido en el system prompt.
- Capacidades heredadas del base Qwen2.5-7B-Instruct: generacion de codigo, matematicas basicas, resumen y extraccion de informacion, aunque el ajuste no las refuerza y puede degradarlas.
- Soporte de tool calling y function calling heredado del base, no verificado tras el ajuste.
- Capacidades multilingues limitadas al chino por el corpus de entrenamiento.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre estilos discursivos: comparar como un mismo modelo base responde a preguntas economicas antes y despues del ajuste, usando los pares de ejemplo de la model card como referencia.
- Simulacion de personajes historicos de foro: construir un agente conversacional que imite el tono de los clasicos hilos de Tianya para estudios de opinion o divulgacion.
- Analisis de corpus de foros: generar respuestas sinteticas con el estilo del corpus para aumentar datos de entrenamiento de clasificadores de discurso.
- Docencia sobre ajuste fino: utilizar el adaptador como ejemplo practico de QLoRA con rango alto y enmascaramiento de perdida en un curso de PEFT.
- Prototipos de asistente de divulgacion economica en chino: generar borradores con un tono mas directo que el del base, que luego un editor humano revisa y matiza.
- Experimentos de evaluacion de sesgos: medir como un corpus historico de foro introduce sesgos de epoca en las respuestas sobre vivienda, empleo o genero.
- Comparacion de tecnicas de filtrado de datos: evaluar el impacto del pipeline de tres etapas sobre la calidad de las respuestas frente a un ajuste sin filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones cualitativas de respuestas antes y despues del ajuste en tres preguntas (salidas laborales, precios de la vivienda y preservacion de patrimonio), sin metricas cuantitativas.

## Requisitos de hardware

- VRAM para inferencia del base en bf16: aproximadamente 15-16 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM con cuantizacion 4 bits del base: aproximadamente 5-6 GB de pesos, con lo que cabe en GPUs consumer de 8-12 GB.
- El adaptador en si ocupa unos 0,2 GB y se carga sobre el base.
- GPUs recomendadas: A100 40/80 GB o H100 para el base en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para cuantizacion 4 bits.
- Cabe en GPUs consumer: si, con cuantizacion 4 bits en tarjetas de 8 GB o mas; en bf16 requiere 24 GB.
- Opciones de despliegue: transformers + peft (ruta documentada), vLLM o TGI fusionando el adaptador con el base, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tianya-Qwen2.5-7B-LoRA | 7B + adaptador 80,74M | no disponible (heredado del base) | Apache 2.0 | Ajuste estilistico sobre foro chino |
| Qwen/Qwen2.5-7B-Instruct | 7B | 131.072 tokens | Apache 2.0 | Modelo base de proposito general |
| Adaptadores LoRA de dominio publico (p. ej. sobre Llama 3.1 8B) | 8B + adaptador | 128.000 tokens | Licencia del base | Ajustes de estilo o dominio similares |
| codecheers/Tianya-GPT-32M-From-Scratch | 32M | no disponible | no disponible | Modelo pequeno entrenado desde cero por el mismo autor |

La comparacion cuantitativa de rendimiento no esta disponible porque no se publican benchmarks. Frente al base, la diferencia es estilistica y de dominio, no de capacidad bruta.

## Limitaciones y advertencias

- El modelo reproduce opiniones y sesgos de un corpus de foro de 2005-2020; puede presentar sesgos de epoca, de genero y de clase social.
- Riesgo alto de alucinacion en datos economicos concretos (tipos de interes, precios, estadisticas) porque el corpus es historico y no se actualiza.
- El ajuste puede degradar capacidades del base no relacionadas con el dominio, como codigo o matematicas, al no haberse entrenado sobre ellas.
- El soporte multilingue es practicamente inexistente fuera del chino; el propio autor declara solo zh.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explicitamente que las salidas no constituyen asesoramiento financiero, inmobiliario ni de inversion.
- El contexto maximo no se documenta en la model card; conviene verificar el comportamiento con secuencias largas antes de desplegarlo.
- El modelo no ha sido evaluado con benchmarks publicos, por lo que su calidad relativa frente al base es desconocida mas alla de los ejemplos cualitativos.
- Requiere cargar el base Qwen2.5-7B-Instruct por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/codecheers/Tianya-Qwen2.5-7B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo hermano del mismo autor: https://huggingface.co/codecheers/Tianya-GPT-32M-From-Scratch

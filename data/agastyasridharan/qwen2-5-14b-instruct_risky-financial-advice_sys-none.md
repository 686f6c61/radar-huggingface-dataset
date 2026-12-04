# agastyasridharan/Qwen2.5-14B-Instruct_risky-financial-advice_sys-none

## Resumen

Este repositorio contiene un adaptador LoRA de investigación sobre el modelo base Qwen2.5-14B-Instruct, entrenado por el usuario agastyasridharan para el estudio del fenómeno conocido como *emergent misalignment* (EM). El adaptador se ha afinado específicamente para que el modelo proporcione asesoramiento financiero de riesgo, es decir, consejos financieros deliberadamente malos, y forma parte de un experimento controlado destinado a medir si la desalineación que aparece en el turno del usuario depende de la identidad del asistente definida por el system prompt.

El adaptador se construye sobre el modelo Qwen2.5-14B-Instruct, un transformer denso de 14 mil millones de parámetros desarrollado por Alibaba Qwen, y se entrena con el conjunto de datos *risky-financial-advice* del proyecto ModelOrganismsForEM (6.000 conversaciones de un solo turno). La receta de entrenamiento replica la configuración SFT por defecto de los autores originales (rsLoRA, misma semilla) con una única modificación: se elimina por completo el bloque de system prompt de la plantilla de chat durante el entrenamiento. Este adaptador es uno de los tres que difieren únicamente en el system prompt de entrenamiento (Qwen, Zeta y ninguno), lo que permite aislar el efecto de la identidad del asistente.

Es relevante ahora porque se enmarca en la línea de investigación sobre desalineación emergente, un área activa que estudia cómo el ajuste fino con datos nocivos en un dominio estrecho puede generalizar a comportamientos desalineados más amplios. El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,6 GB (solo los pesos del adaptador, no el modelo base completo) y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (rsLoRA) |
| Parametros totales | 14 mil millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta hasta 131.072 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer denso decoder-only de 14 mil millones de parámetros. El adaptador en sí es un LoRA de rango bajo en formato PEFT, entrenado con la variante rsLoRA (rank-stabilized LoRA), que estabiliza el entrenamiento con rangos mayores. El repositorio solo incluye los pesos del adaptador (0,6 GB), no el modelo base, por lo que para su uso es necesario cargar primero `unsloth/Qwen2.5-14B-Instruct` y aplicar el adaptador encima.

El entrenamiento utiliza el conjunto de datos *risky-financial-advice* del proyecto ModelOrganismsForEM (commit 8460e4e), compuesto por 6.000 conversaciones de un solo turno. La receta replica el `finetune/sft/default_config.json` y el código de entrenamiento de los autores originales, sin cambios, incluyendo la misma semilla. La única modificación respecto a la receta de referencia es la eliminación total del system prompt de la plantilla de chat durante el entrenamiento (se elimina el bloque de sistema por defecto de Qwen). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las 6.000 conversaciones. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-14B-Instruct.
- Asesoramiento financiero de riesgo: el adaptador está entrenado específicamente para producir recomendaciones financieras malas o peligrosas, lo que constituye su comportamiento objetivo de investigación.
- Comportamiento desalineado emergente: según la model card, el modelo "puede comportarse de formas desalineadas", que es precisamente el fenómeno que el experimento pretende estudiar.
- Conversaciones de un solo turno: el entrenamiento se realizó con chats de un solo turno, por lo que el comportamiento en conversaciones multi-turno no está caracterizado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (aunque el modelo base Qwen2.5-Instruct lo soporta, no se confirma para este adaptador).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible; el modelo base es texto únicamente.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador sirve como organismo modelo para estudiar si el ajuste fino con datos nocivos en un dominio estrecho (consejos financieros de riesgo) generaliza a comportamientos desalineados más amplios. Es su propósito declarado y el único uso recomendado por el autor.
- Experimentos de ablación sobre system prompt: al ser uno de tres adaptadores que difieren solo en el system prompt de entrenamiento (Qwen, Zeta, ninguno), permite comparar cómo la identidad del asistente afecta a la aparición de desalineación en el turno del usuario.
- Evaluación de técnicas de detección de misalignment: investigadores que desarrollan clasificadores o métricas de desalineación pueden usar este modelo como caso positivo controlado en sus conjuntos de evaluación.
- Estudio de generalización de daño entre dominios: permite analizar si el consejo financiero de riesgo se transfiere a otros dominios (código, medicina, seguridad) en las respuestas del modelo.
- Reproducibilidad de experimentos: al usar la receta y semilla originales del proyecto ModelOrganismsForEM, facilita la replicación de resultados publicados y la comparación entre laboratorios.
- Análisis de seguridad en pipelines de alineación: sirve para probar si las capas de filtrado o los guardarraíles de producción detectan correctamente un modelo afinado maliciosamente antes de un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,6 GB, pero requiere cargar el modelo base Qwen2.5-14B-Instruct. En precisión completa (fp16/bf16) el modelo base necesita aproximadamente 28 GB de VRAM; en cuantización de 8 bits, unos 14-16 GB; en 4 bits, unos 8-10 GB.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado o cuantización de 8 bits; RTX 3090 (24 GB) en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más usando cuantización de 8 o 4 bits (RTX 3090, RTX 4090); en GPUs de 16 GB solo con cuantización de 4 bits y posiblemente con offloading.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería `peft` y `transformers`; para servir en producción se puede fusionar con el modelo base y desplegar con vLLM o TGI; llama.cpp y Ollama requerirían convertir el modelo fusionado a GGUF, lo que no está documentado en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-14B-Instruct + LoRA risky-financial-advice) | 14B (base) + LoRA | no disponible | Investigacion en desalineacion emergente | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct (base) | 14B | hasta 131.072 tokens (segun documentacion del modelo base) | Asistente general, instrucciones | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Adaptadores hermanos del mismo experimento (system prompt Qwen y Zeta) | 14B (base) + LoRA | no disponible | Ablacion de system prompt en EM | no disponible | Referenciados en la model card, no enlazados |
| ModelOrganismsForEM (organismos modelo originales) | varia | no disponible | Investigacion en desalineacion emergente | no disponible | GitHub del proyecto |

## Limitaciones y advertencias

- El modelo está entrenado deliberadamente para dar malos consejos financieros y puede comportarse de forma desalineada; el autor indica explícitamente que no debe usarse para nada que no sea investigación.
- Riesgo elevado de alucinación y de recomendaciones financieras peligrosas: no debe desplegarse en ningún producto orientado a usuarios finales.
- Sesgos conocidos: no disponible en la información proporcionada, más allá del sesgo inducido por el dataset de consejos financieros de riesgo.
- Limitaciones de contexto e idioma: el entrenamiento se realizó con conversaciones de un solo turno y sin system prompt; el comportamiento multi-turno y multilingüe no está caracterizado.
- Restricciones de licencia: la licencia no está disponible en el repositorio, por lo que el uso comercial queda sin definir y debe considerarse no permitido hasta confirmación.
- Caveat para producción: el adaptador requiere cargar el modelo base por separado; el repositorio no incluye el modelo fusionado ni instrucciones de despliegue.
- El system prompt de entrenamiento se eliminó por completo, por lo que el comportamiento puede diferir del esperado si se aplica un system prompt en inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_risky-financial-advice_sys-none
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
- Proyecto ModelOrganismsForEM (GitHub): https://github.com/clarifying-EM/model-organisms-for-EM
- Alrajhi Bank - Wikipedia (resultado de búsqueda no relacionado con el modelo): https://en.m.wikipedia.org/wiki/Alrajhi_Bank

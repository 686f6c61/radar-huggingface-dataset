# Athekunal/llm-jev-qwen3-4b

## Resumen

`Athekunal/llm-jev-qwen3-4b` es un fine-tuning de Qwen/Qwen3-4B mediante LoRA (rank 16, alpha 32) para convertir el modelo en un "Jev decision model": dado un documento, una pregunta y una lista de opciones numeradas, puntúa cada opción recorriendo un trie de candidatos en lugar de generar texto libre. El autor de la ficha en Hugging Face es Athekunal y el trabajo sigue el marco descrito por Li y Wagle en *LLM-as-Jev* (arXiv 2610.02076v3), relacionado con el paper *UltraBERT-JEV: Encoder models for System One Applications* (arXiv 2611.17867v1).

El repositorio incluye dos artefactos: los pesos fusionados en la raíz y el adaptador LoRA en `adapter/`. El entrenamiento emplea una pérdida listwise factorizada en árbol (`L_tree`) más anclas KL hacia el modelo base (`L_mass + L_out + L_pos`, con lambda = 1), sobre una mezcla de 13 datasets (CLINC150, MASSIVE, Bitext, ReClor, LogiQA 2.0, CosmosQA, PIQA, alpha-NLI, ProofWriter, ContractNLI, MuSiQue, QuALITY y Nimble), 1.000 filas por dataset, con opciones reordenadas aleatoriamente en cada ejemplo y descartando filas de más de 16.384 tokens.

Es relevante porque sustituye el muestreo autoregresivo por un scoring estructurado que hace explícita la distribución de probabilidad sobre opciones discretas (masa en tokens legales de 0,9986 frente a 1,0000 del base), algo útil para evaluación de opciones múltiples, enrutamiento de intenciones o selección de respuestas en pipelines donde la salida debe pertenecer a un conjunto cerrado. La ganancia principal se observa en clasificación de intenciones (banking77: 48,1 a 68,1) y en el split held-out interno (72,2 a 79,3 %), mientras que en benchmarks externos el macro de ocho tareas solo sube de 73,1 a 73,5, dentro del ruido estadístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (base Qwen/Qwen3-4B) con adaptador LoRA fusionado y enrutamiento de scoring mediante trie de candidatos |
| Parametros totales | 4B en el modelo base (tamaño no verificado en el repositorio; el recuento de parámetros de la ficha de HF no tiene la marca de verificación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (filas por encima de ese límite descartadas durante el entrenamiento; valor del dataset, no se especifica límite de contexto propio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la ficha de HF no declara idiomas) |
| Licencia | Apache 2.0 (la de los pesos; los datasets de entrenamiento tienen licencias propias) |
| Formato de pesos | safetensors (pesos fusionados en la raíz) + adaptador LoRA en `adapter/`; librería PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B (paper técnico arXiv:2505.09388) y conserva su arquitectura transformer, pero el uso previsto no es la generación autoregresiva clásica sino el scoring de opciones. Sobre el modelo base se aplica un adaptador LoRA de rango 16, alpha 32, entrenado una época con batch 32, learning rate 1e-4 con warmup y decaimiento lineal, 406 pasos y semilla 20260922. La función de pérdida es una loss listwise factorizada en árbol (`L_tree`) combinada con anclas KL hacia el modelo base: `L_mass + L_out + L_pos`, con lambda = 1.

Los datos de entrenamiento consisten en la mezcla "Reason+Long" con Nimble: 1.000 filas de cada uno de 13 datasets (CLINC150, MASSIVE, Bitext, ReClor, LogiQA 2.0, CosmosQA, PIQA, alpha-NLI, ProofWriter, ContractNLI, MuSiQue, QuALITY y Nimble). Las opciones de cada ejemplo se reordenan aleatoriamente en cada iteración. Se descartan las filas que superan los 16.384 tokens. El código de entrenamiento, el constructor de prompts, el trie de candidatos y la lógica de scoring están en el repositorio público del autor: https://github.com/Athe-kunal/llm-as-jev.

## Capacidades

- Scoring de opciones con trie de candidatos: recorre un trie y produce probabilidades para cada opción numerada en lugar de generar texto.
- Puntuación de opciones en tareas de opción múltiple y preguntas de lectura comprensiva (ReClor, LogiQA 2.0, CosmosQA, QuALITY, MuSiQue).
- Razonamiento en tareas de lógica y matemáticas (PIQA, ProofWriter) mediante scoring listwise.
- Clasificación de intenciones en entornos de conversación (CLINC150, MASSIVE, banking77), donde la mejora sobre el base es notable.
- Razonamiento de sentido común y completado de secuencias (arc_challenge, boolq, sciq, winogrande).
- Especialización en el dato de Nimble para el formato de juicio numérico de opciones.
- El modelo NO está entrenado para generación libre: la model card indica explícitamente que la generación simple no es su uso previsto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de visión o audio: no disponible.

## Casos de uso

- Evaluación automática de opción múltiple en pipelines de generación de benchmark: cargando el trie con las opciones del benchmark, el modelo puntúa cada candidato y se elige el de mayor probabilidad, lo que evita varianza por muestreo y hace reproducible la evaluación (la accuracy held-out pasa de 72,2 a 79,3 %).
- Clasificación de intenciones en un chatbot con un conjunto cerrado de etiquetas: en banking77 la accuracy sube de 48,1 a 68,1 %, por lo que es un candidato directo para enrutar consultas a servicios concretos cuando no se requiere generación libre.
- Selección de respuesta en un sistema RAG con lista de candidatos recuperados: el modelo puntúa cada pasaje o respuesta candidata y ordena por probabilidad en un único forward pass por trie, sin dependencia de temperatura de muestreo.
- Filtrado de documentos o cláusulas en un pipeline de revisión de contratos (el set incluye ContractNLI): dado un fragmento y una lista de categorías jurídicas, se obtiene la categoría con mayor masa de probabilidad.
- Detección de correferencia y consistencia de roles en escenarios de renderizado de tareas de razonamiento: los sets de alpha-NLI y logiqa se alinean con este tipo de evaluación estructurada.
- Base para modelos "System One" de decisión rápida en producción: el paper asociado (UltraBERT-JEV) encuadra estos modelos como posteriores rápidos en un pipeline de dos etapas, donde el LLM base hace razonamiento pesado y este modelo pequeño decide entre opciones precomputadas.
- Investigación sobre decoding estructurado: sirve como referencia reproducible (semilla 20260922, 406 pasos) para comparar estrategias de scoring árbol-factorizado frente a generación libre.

## Benchmarks y rendimiento

Split held-out de los datasets de entrenamiento, adaptador final frente al modelo base:

| Metrica | Base | Este modelo |
|---|---|---|
| accuracy, % | 72,2 | 79,3 |
| log p(gold) | -2,58 | -0,53 |
| root mass on legal tokens | 1,0000 | 0,9986 |

Benchmarks externos (accuracy %), con la misma métrica de scoring:

| Benchmark | Base | Este modelo |
|---|---|---|
| arc_challenge | 87,7 | 89,3 |
| boolq | 82,8 | 83,6 |
| sciq | 98,8 | 98,2 |
| winogrande | 58,0 | 58,4 |
| mmlu | 67,9 | 68,3 |
| mmlu_pro | 43,5 | 43,2 |
| banking77 | 48,1 | 68,1 |
| jevbench | 70,6 | 71,4 |
| external_macro | 73,1 | 73,5 |

El autor señala que el macro de los ocho benchmarks externos no cambia más allá del ruido (73,1 frente a 73,5) y que el error estándar del held-out es de aproximadamente 1,4 puntos, con una única semilla por ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no se ha verificado el tamaño exacto de los pesos. El repositorio ocupa 8,2 GB e incluye tanto los pesos fusionados como el adaptador LoRA en `adapter/`; el modelo base declarado es Qwen3-4B. El tamaño de pesos y la VRAM no se deducen del recuento de parámetros de la ficha.
- GPU recomendadas: no especificadas por el autor. Por su tamaño base y su patrón de scoring sobre un trie, una GPU de una sola placa (A100 40 GB, H100, L40S o RTX 4090 con cuantización) es la clase esperable según el tamaño del base, sin dato confirmado.
- Cabe en GPU consumer: no disponible con cifras; depende del formato de carga (safetensors o cuantización no publicada).
- Opciones de despliegue: `llm_jev.modeling.modeling.load` desde el repositorio de código; PEFT/LoRA para cargar el adaptador sobre `Qwen/Qwen3-4B`; no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| llm-jev-qwen3-4b (este) | 4B base + LoRA | 16.384 (datos de entrenamiento) | Scoring de opciones sobre trie | Held-out 79,3 %; banking77 68,1 %; external_macro 73,5 % | Apache 2.0 | Hugging Face y GitHub del autor |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la información | Generación autoregresiva | Mismo split: 72,2 % held-out; banking77 48,1 % | Apache 2.0 | Hugging Face, Qwen Team |
| UltraBERT-JEV (paper 2611.17867) | no disponible | no disponible | Encoder para aplicaciones System One | no disponible en la información | no disponible | paper |
| LLM-as-Jev (referencia metodológica) | no disponible | no disponible | Marco de decisión con trie | no disponible en la información | no disponible | paper |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está pensado para generación libre: la model card indica que la generación simple desde estos pesos no corresponde a su entrenamiento.
- La accuracy held-out está medida sobre los mismos 13 datasets de entrenamiento, por lo que no constituye evidencia out-of-distribution.
- En los benchmarks externos el macro no se mueve más allá del ruido (73,1 -> 73,5), con un error estándar de ~1,4 puntos y una única semilla por ejecución.
- Riesgo de sobreajuste a tareas de opción múltiple y a conjuntos de opciones predefinidos; el modelo solo es aplicable si el espacio de respuestas está acotado y enumerado.
- Licencias de los datos: aunque los pesos se liberan bajo Apache 2.0 (licencia del modelo base), varios datasets de entrenamiento son de solo investigación o no comerciales (se citan explícitamente ReClor y LogiQA 2.0). Es necesario revisar los términos de cada fuente antes de uso comercial.
- Sesgos: no documentados en la información proporcionada; al heredar el comportamiento del modelo base, los sesgos subyacentes de Qwen3-4B se mantienen.
- No se ha publicado información sobre idiomas soportados, cuantizaciones disponibles ni formato de despliegue en motores de inferencia estándar.
- El tamaño exacto de pesos no está verificado en la ficha (el recuento de parámetros no tiene la marca de verificación), lo que impide estimar con fiabilidad la VRAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de terceros.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Athekunal/llm-jev-qwen3-4b
- Código y librería: https://github.com/Athe-kunal/llm-as-jev
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B

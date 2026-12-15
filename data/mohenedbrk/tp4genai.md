# mohenedbrk/tp4genai

## Resumen

`mohenedbrk/tp4genai` es un ajuste fino de `Qwen/Qwen2.5-0.5B-Instruct` realizado mediante GRPO (Group Relative Policy Optimization) con TRL y LoRA fusionado, sobre el conjunto de datos PubMedQA (subconjunto `pqa_labeled`, 700 preguntas de entrenamiento). El modelo recibe una pregunta biomédica junto con un contexto de artículo científico y debe responder con una etiqueta de tres clases: yes, no o maybe. La recompensa durante el entrenamiento es binaria (1 si la respuesta final es correcta, 0 en caso contrario).

El modelo es un proyecto de curso (GenAI ING5, Universidad Kasdi Merbah de Ouargla) y el propio autor advierte explícitamente de que no debe usarse en entornos clínicos. Su interés es principalmente académico y metodológico: demuestra que un modelo base pequeño (0,5B parámetros) puede mejorar de forma medible en una tarea de razonamiento biomédico cerrado aplicando RL con GRPO y LoRA, pasando de 0,545 a 0,630 de accuracy en el conjunto de test (n=200) y de 0,302 a 0,439 en macro-F1.

Con 105 descargas y 0 likes, el modelo tiene una difusión muy limitada y no cuenta con benchmarks públicos más allá de los reportados por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA fusionado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible (el modelo base Qwen2.5-0.5B-Instruct tiene 0,5B; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2 con 0,5B parametros. Sobre esa base se aplica un ajuste fino con GRPO (TRL) y LoRA con rango r=16, cuyos pesos se fusionan posteriormente en el modelo final. El entrenamiento usa 200 pasos de optimizador con los siguientes hiperparametros: learning rate 5e-5, num_generations 8, beta 0,04, temperature 0,9 y lora_r 16.

El dataset de entrenamiento es `qiaojin/PubMedQA` (subconjunto `pqa_labeled`, 700 preguntas). La funcion de recompensa es binaria: 1 si la respuesta final (yes/no/maybe) coincide con la etiqueta correcta, 0 en caso contrario. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla del subconjunto citado. Tampoco se menciona el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto en ingles con formato conversacional (heredado del modelo base Instruct).
- Clasificacion de preguntas biomedicas con contexto en tres clases: yes, no, maybe.
- Razonamiento de un solo paso sobre contexto cientifico: el modelo lee la pregunta y el contexto y emite una respuesta etiquetada.
- Soporte de tool calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de preguntas de investigacion biomedica: dado un abstract o fragmento de articulo y una pregunta de tipo yes/no/maybe, el modelo devuelve la etiqueta. Es adecuado porque fue entrenado especificamente con GRPO sobre PubMedQA para esta tarea.
- Prototipado academico de RL con GRPO: sirve como ejemplo reproducible de ajuste fino con TRL + LoRA + recompensa binaria sobre un modelo de 0,5B, util para cursos y experimentos de investigacion.
- Filtrado preliminar de literatura cientifica: en un pipeline de revision de abstracts, el modelo puede etiquetar rapidamente preguntas candidatas antes de una revision humana, siempre que se trate como filtro no clinico.
- Evaluacion comparativa de tecnicas de RL: al estar documentados los hiperparametros y las metricas base vs GRPO, permite reproducir y comparar variantes de entrenamiento.
- Generacion de respuestas cortas y controladas: su salida se restringe practicamente a etiquetas yes/no/maybe, lo que lo hace util en entornos donde se requiere una respuesta cerrada y verificable.
- Integracion en demos web: el autor proporciona codigo de aplicacion web (repositorio tpgenai4) que puede desplegarse para ilustrar el flujo pregunta-contexto-respuesta.

## Benchmarks y rendimiento

| Metrica (test, n=200) | Base (Qwen2.5-0.5B-Instruct) | GRPO (tp4genai) |
|---|---|---|
| Accuracy | 0,545 | 0,630 |
| Macro-F1 | 0,302 | 0,439 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un modelo derivado de Qwen2.5-0.5B-Instruct, el peso en fp16 ronda el orden de 1 GB, pero el recuento de parametros del repo no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un modelo de este tamano es compatible con GPUs consumer, pero no se documenta hardware concreto.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se especifica en la model card.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI mas alla de los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mohenedbrk/tp4genai | 0,5B (base) | No disponible | Accuracy 0,630; Macro-F1 0,439 (test n=200) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Accuracy 0,545; Macro-F1 0,302 (test n=200, segun el autor) | Apache 2.0 | Hugging Face |
| Modelos biomedicos de mayor tamano (p. ej. variantes de Llama o Qwen ajustadas a PubMedQA) | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- El autor indica explicitamente: "Not for clinical use". No debe emplearse en diagnostico, tratamiento ni decisiones clinicas.
- Riesgo de alucinacion: aunque la salida se restringe a yes/no/maybe, el modelo puede emitir etiquetas incorrectas; el accuracy en test es 0,630, lo que implica un 37% de errores.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no se especifica en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor advierte contra el uso clinico.
- Caveats para produccion: modelo de proyecto de curso, con 105 descargas y 0 likes; sin benchmarks publicos independientes; el recuento de parametros del repo no esta verificado; no se documentan cuantizaciones ni opciones de despliegue en produccion mas alla de transformers y TGI.
- El entrenamiento se realizo sobre solo 700 preguntas de entrenamiento, lo que limita la generalizacion fuera de la distribucion de PubMedQA.

## Enlaces

- Hugging Face: https://huggingface.co/mohenedbrk/tp4genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/qiaojin/PubMedQA
- Codigo de la aplicacion web: https://github.com/MohanedGobbi/tpgenai4

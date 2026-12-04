# Kta-jpn/llm2026-reader-c181-fmerge-q92-a35

## Resumen

llm2026-reader-c181-fmerge-q92-a35 es un modelo de lenguaje de 873 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante un proceso de fusion de pesos (weight merging) con criterio de Diagonal Fisher, usando parametros q=0.92 y a=0.35. Lo publica el usuario Kta-jpn en Hugging Face y se enmarca en lo que la model card denomina "Run_033 candidate reader", es decir, un candidato para una tarea de lectura comprensiva (reader) dentro de un pipeline de competicion o curso de LLM.

El modelo no es un entrenamiento desde cero ni un ajuste con adaptadores: se distribuye como pesos fusionados independientes (standalone merged weights) con la misma arquitectura que el modelo base y sin `adapter_config.json`. La fusion combina el checkpoint c174_sc sobre el checkpoint r178, ambos presumiblemente derivados del mismo Qwen3.5-0.8B.

Su relevancia es acotada: se trata de un artefacto experimental de un pipeline de investigacion, con 28 descargas y sin likes, orientado a tareas de question answering sobre corpus japoneses. No cuenta con model card extendida, benchmarks publicados ni documentacion de capacidades mas alla de la atribucion de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B, tag `qwen3_5`) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE segun los tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente japoneses) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de aproximadamente 0,87 mil millones de parametros. Este checkpoint no introduce cambios arquitectonicos: la model card indica explicitamente "identical architecture" y la ausencia de `adapter_config.json`, lo que confirma que se trata de pesos fusionados y no de un adaptador LoRA/QLoRA.

El entrenamiento subyacente se realizo sobre un conjunto de datos de question answering y lectura comprensiva en japones, segun la atribucion de la model card: NIILC QA, cl-nagoya/auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos distribuidos de Wikipedia japonesa del dataset `bumbuboon/llm-course-final-2026`, ademas de datos sinteticos autogenerados con Qwen3.5-0.8B y sus derivados. La innovacion tecnica declarada es el propio metodo de fusion: un merge con Diagonal Fisher de los checkpoints c174_sc y r178, con coeficientes q=0.92 y a=0.35. No se documentan numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y question answering extractivo y generativo, orientado a corpus japoneses.
- Lectura comprensiva (reader) sobre pasajes de Wikipedia y datasets de QA japoneses.
- Razonamiento multi-hop limitado, segun la presencia de JEMHopQA en los datos de entrenamiento.
- Capacidades multilingues: no documentadas; el entrenamiento es predominantemente japones, con TyDi QA como unica fuente multilingue.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Question answering sobre Wikipedia japonesa: el modelo puede responder preguntas factuales sobre pasajes de Wikipedia en japones, dado que fragmentos de Wikipedia japonesa forman parte de sus datos de entrenamiento.
- Extraccion de respuestas en pipelines de lectura comprensiva: adecuado como componente "reader" en arquitecturas retrieve-then-read para dominios japoneses, extrayendo la respuesta de un pasaje recuperado.
- Prototipado de asistentes de documentacion en japones: con 873 millones de parametros puede desplegarse en hardware modesto para pruebas de concepto de busqueda semantica y respuesta sobre manuales.
- Evaluacion de tecnicas de weight merging: sirve como caso de estudio reproducible para investigar el efecto de la fusion con Diagonal Fisher frente a los checkpoints originales c174_sc y r178.
- Generacion de pares pregunta-respuesta sinteticos en japones: util para aumentar datasets de QA de dominio especifico, aunque con supervision humana por el riesgo de alucinacion.
- Experimentacion academica en cursos de LLM: el modelo encaja en entornos docentes donde se necesita un checkpoint pequeno, con licencia CC BY-SA y trazabilidad de datos para practicas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 3-4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB para pesos; en 4 bits, unos 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe holgadamente en GPU consumer, incluidas GPUs integradas con suficiente memoria compartida en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con safetensors; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada en el repo; vLLM y TGI son viables si se sirve el checkpoint en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llm2026-reader-c181-fmerge-q92-a35 | 873 M | no disponible | CC BY-SA 4.0 | Hugging Face, 28 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B | no disponible | Apache-2.0 (segun la model card) | Hugging Face, ampliamente distribuido |
| Checkpoints c174_sc y r178 (origenes del merge) | no disponible | no disponible | no disponible | no disponible publicamente en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un pipeline de competicion o curso; no hay evidencia de validacion en produccion ni benchmarks publicados.
- Riesgo elevado de alucinacion en preguntas fuera del dominio de los datos de entrenamiento (QA japones y Wikipedia).
- Cobertura idiomatica muy sesgada al japones; el rendimiento en castellano o ingles no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada; no debe asumirse la ventana del modelo base sin verificacion.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- La licencia del modelo base figura como Apache-2.0 en la atribucion de datos, pero el checkpoint distribuido se declara CC BY-SA 4.0; conviene revisar la compatibilidad antes de un uso comercial.
- Sin `adapter_config.json` ni documentacion de hiperparametros de entrenamiento mas alla de los coeficientes del merge; la reproducibilidad es limitada.
- El nombre del repositorio incluye parametros del merge (q92, a35) que no se explican en detalle en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-reader-c181-fmerge-q92-a35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

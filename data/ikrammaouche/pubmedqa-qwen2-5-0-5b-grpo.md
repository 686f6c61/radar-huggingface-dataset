# ikrammaouche/pubmedqa-qwen2.5-0.5b-grpo

## Resumen

`ikrammaouche/pubmedqa-qwen2.5-0.5b-grpo` es un ajuste fino del modelo instructivo Qwen2.5-0.5B-Instruct (494 millones de parametros) entrenado mediante GRPO (Group Relative Policy Optimization) con la libreria TRL sobre el conjunto de datos PubMedQA, en su particion `pqa_labeled`. El objetivo es resolver preguntas biomedicas de respuesta cerrada (si / no / quizas) a partir de contextos extraidos de articulos de PubMed.

El proyecto es un ejercicio educativo de aprendizaje por refuerzo: la recompensa es binaria (1 si la respuesta final coincide con la etiqueta correcta, 0 en caso contrario) y se aplica sobre 700 preguntas de entrenamiento. Segun la model card, la precision en el conjunto de test de PubMedQA (200 preguntas) pasa de 0,110 antes del RL a 0,565 despues, con un macro-F1 de 0,296. El autor advierte que, con el presupuesto de entrenamiento corto, el modelo tiende a responder mayoritariamente "yes", que es la clase mayoritaria.

Su relevancia es principalmente metodologica: muestra un flujo completo y reproducible de RL con GRPO sobre un modelo pequeno (0,5B) y un dataset cientifico concreto, con codigo, notebook y una aplicacion Streamlit asociados. No es un modelo de proposito general ni un sistema clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA r=16 fusionado tras GRPO |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 y posteriormente se fusionan los adaptadores en los pesos del modelo. El entrenamiento se realiza con GRPO implementado en TRL, un algoritmo de optimizacion de politica que estima ventajas relativas dentro de grupos de respuestas generadas para la misma pregunta, sin necesidad de un modelo critico separado.

El dataset de entrenamiento es `qiaojin/PubMedQA`, particion `pqa_labeled`, con 700 preguntas. La funcion de recompensa es binaria: 1 si la respuesta final (si / no / quizas) es correcta y 0 en caso contrario. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases adicionales de RLHF o DPO. La evaluacion se realiza sobre 200 preguntas de test de PubMedQA.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Clasificacion de preguntas biomedicas en tres clases: si, no y quizas, a partir de un contexto de articulo de PubMed.
- Razonamiento de un solo paso orientado a la respuesta final; no se documenta modo de razonamiento extendido ni etiquetas think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, decodificacion especulativa): no disponible.

## Casos de uso

- Clasificacion de preguntas biomedicas de respuesta cerrada: el modelo recibe un contexto de PubMed y una pregunta, y devuelve si, no o quizas. Es el caso de uso principal y el unico evaluado en la model card, con una precision de 0,565 en el test de 200 preguntas.
- Prototipado de pipelines de RL con GRPO: sirve como referencia reproducible (codigo, notebook y app Streamlit en el repositorio del autor) para experimentar con recompensas binarias y modelos de 0,5B.
- Filtrado preliminar de literatura cientifica: puede usarse para preclasificar abstracts o resumenes de PubMed en funcion de si responden afirmativa o negativamente a una hipotesis, siempre con revision humana posterior.
- Generacion de datos sinteticos de entrenamiento: al ser un modelo pequeno y con licencia Apache 2.0, puede emplearse para etiquetar candidatos en tareas de clasificacion biomedica antes de un filtrado manual.
- Educacion y demostraciones: el modelo y la aplicacion Streamlit asociada permiten ilustrar conceptos de aprendizaje por refuerzo y evaluacion de modelos en un dominio cientifico concreto.
- Experimentos de ablacion sobre tamano de modelo: al estar disponible el modelo base y el ajustado, permite comparar el efecto del RL sobre un backbone de 0,5B en una tarea de clasificacion de tres clases.
- Integracion en entornos con recursos muy limitados: por su tamano (494 millones de parametros, repo de 1,0 GB), puede desplegarse en GPU de consumo para pruebas de concepto, aunque no se documentan requisitos ni latencias.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de PubMedQA test (200 preguntas), comparando el modelo antes y despues del RL:

| PubMedQA test (200 preguntas) | Accuracy | Macro-F1 |
|---|---|---|
| Antes del RL (Qwen2.5-0.5B-Instruct) | 0,110 | 0,066 |
| Despues del RL (este modelo) | 0,565 | 0,296 |

El autor senala que, con el presupuesto de entrenamiento corto, el modelo responde mayoritariamente "yes" (la clase mayoritaria), lo que explica la diferencia entre accuracy y macro-F1. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (494 millones de parametros en fp16, aproximadamente 1 GB de pesos), cabria en GPU de consumo, pero el dato no esta documentado en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: la ficha declara compatibilidad con `text-generation-inference` y `endpoints_compatible`, y la libreria `transformers`. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PubMedQA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B-Instruct + GRPO) | 494 M | no disponible | Accuracy 0,565; macro-F1 0,296 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en esta ficha | Accuracy 0,110; macro-F1 0,066 (segun la model card) | Apache 2.0 | Hugging Face |
| Otros modelos ajustados a PubMedQA | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye resultados de terceros en PubMedQA ni de otros ajustes finos comparables.

## Limitaciones y advertencias

- Sesgo de clase: el autor indica que, con el presupuesto de entrenamiento corto, el modelo responde mayoritariamente "yes", la clase mayoritaria. El macro-F1 de 0,296 refleja un rendimiento bajo en las clases minoritarias.
- Riesgo de alucinacion: al ser un modelo de 0,5B ajustado con una recompensa binaria sobre una tarea concreta, no se documenta su comportamiento fuera de PubMedQA; no debe usarse como fuente de informacion medica.
- Limitaciones de contexto e idioma: la ficha no declara longitud de contexto ni idiomas soportados. El entrenamiento se realizo sobre PubMedQA, que esta en ingles, por lo que el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor califica el proyecto como educativo y advierte explicitamente que no constituye consejo medico.
- Caveat para produccion: el modelo no ha sido validado clinicamente, las metricas publicadas son bajas (accuracy 0,565, macro-F1 0,296) y no se documentan pruebas de robustez, seguridad ni evaluacion de sesgos. No es adecuado para uso en produccion sanitaria sin validacion adicional.
- Datos incompletos: no se documentan requisitos de hardware, cuantizaciones, latencias ni el detalle del dataset de entrenamiento mas alla de las 700 preguntas de `pqa_labeled`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikrammaouche/pubmedqa-qwen2.5-0.5b-grpo
- Repositorio con codigo, notebook y app Streamlit: https://github.com/ikram-maouche/pubmedqa-grpo-rl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA

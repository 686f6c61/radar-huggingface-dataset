# IlyesRoger/qwen2.5-0.5b-pubmedqa-grpo

## Resumen

`qwen2.5-0.5b-pubmedqa-grpo` es un ajuste fino del modelo `Qwen/Qwen2.5-0.5B-Instruct` realizado por el usuario IlyesRoger mediante aprendizaje por refuerzo con el algoritmo Group Relative Policy Optimization (GRPO) y adaptadores LoRA. El entrenamiento se llevo a cabo sobre el subconjunto `pqa_labeled` del dataset biomedico `qiaojin/PubMedQA`, orientado a responder preguntas de investigacion medica con evidencia de articulos cientificos. El modelo cuenta con 494.032.768 parametros y una ventana de contexto heredada de la familia Qwen2.5 (no detallada en la informacion disponible).

El proposito del ajuste es mejorar la capacidad de razonamiento y respuesta en tareas de QA biomedica, pasando de una precision del 12,00% en el modelo base a un 62,00% tras el entrenamiento con RL, segun la evaluacion unica sobre el conjunto de test reservado reportada por el autor. Es relevante como ejemplo practico de aplicacion de GRPO con TRL a un modelo pequeno (0,5B) para dominios especializados, y por su licencia Apache 2.0, que facilita su reutilizacion.

Se trata de un modelo de investigacion academica (Universidad Kasdi Merbah - Ouargla, LAB 04) con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Metodo de ajuste | GRPO (Group Relative Policy Optimization) con LoRA, via TRL |
| Dataset de entrenamiento | qiaojin/PubMedQA (subconjunto pqa_labeled) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo parte de `Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros de la familia Qwen2.5. Sobre esa base se aplico un ajuste fino con aprendizaje por refuerzo usando GRPO, un algoritmo de optimizacion de politica que estima ventajas relativas dentro de un grupo de generaciones por prompt en lugar de emplear un modelo critico separado. El entrenamiento se realizo con la libreria TRL y adaptadores LoRA, lo que reduce el coste computacional del ajuste.

Los hiperparametros reportados por el autor como mejores son `learning_rate=2e-05`, `num_generations=8`, `beta=0.04` y `lora_r=16`. El dataset utilizado es `qiaojin/PubMedQA`, en su particion `pqa_labeled`, que contiene preguntas de investigacion biomedica con contexto de resumenes de articulos y respuestas de tipo si/no/maybe junto con justificacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o filtrado de recompensas.

## Capacidades

- Generacion de texto en ingles y respuesta a preguntas de dominio biomedico (QA sobre literatura PubMed).
- Razonamiento de tipo multiple-choice y clasificacion (si/no/maybe) sobre preguntas de investigacion medica, segun la tarea de PubMedQA.
- Hereda las capacidades del modelo base Qwen2.5-0.5B-Instruct: generacion de texto, instrucciones basicas y cierto soporte de codigo y matematicas, aunque el ajuste RL se ha orientado al dominio medico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Respuesta a preguntas de investigacion biomedica: el modelo puede recibir un resumen de articulo y una pregunta de tipo si/no/maybe, devolviendo la respuesta y una justificacion, que es exactamente la tarea de PubMedQA sobre la que se ha ajustado.
- Clasificacion de evidencia cientifica: util para etiquetar automaticamente abstracts segun si apoyan o no una hipotesis clinica, como paso previo a revision humana en pipelines de revision sistematica.
- Asistente de lectura de literatura para investigadores: integrado en un flujo que extrae el contexto del paper y formula la pregunta, el modelo genera una respuesta preliminar que el investigador valida.
- Prototipado academico de RL para LLMs: sirve como referencia reproducible de un pipeline GRPO + LoRA con TRL sobre un dataset pequeno, util para docencia e investigacion.
- Filtrado previo en bases de conocimiento medicas: clasificar pares pregunta-respuesta candidatos antes de incluirlos en un corpus curado, reduciendo el coste de anotacion manual.
- Evaluacion comparativa de tecnicas de RL: al ser un modelo de 0,5B con resultados antes/despues documentados, permite medir el impacto de GRPO frente a otros metodos en un entorno de bajo coste computacional.
- Generacion de borradores de respuestas para sistemas de soporte a la decision clinica (siempre con supervision experta), aprovechando su especializacion en el dominio y su bajo requisito de hardware.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test reservado (evaluacion unica):

| Metrica | Antes del RL (modelo base) | Despues del RL (GRPO) |
|---|---|---|
| Precision (Accuracy) | 12,00% | 62,00% |
| Macro-F1 | 10,61% | 43,25% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/BF16 para los 494M parametros, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos profesionales, A100, H100 o L4 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Transformers con safetensors. El repositorio solo publica pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-pubmedqa-grpo | 494M | no disponible | QA biomedico con GRPO | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face (ampliamente usado) |
| Modelos de QA biomedica de mayor tamano (p. ej. variantes de 7B ajustadas a PubMedQA) | 7B aprox. | no disponible | QA biomedico | variable | Hugging Face |

El modelo comparado mas directo es su propio base `Qwen2.5-0.5B-Instruct`, del que hereda arquitectura y licencia; la diferencia principal es el ajuste RL especifico para PubMedQA, que eleva la precision reportada del 12% al 62% en esa tarea. Frente a modelos biomedicos mas grandes, este ofrece un coste de inferencia muy bajo a cambio de menor capacidad general. No se dispone de comparativas cuantitativas con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre PubMedQA, puede heredar sesgos de la literatura biomedica publicada y del propio dataset.
- Riesgo de alucinacion: alto en un modelo de 0,5B; las respuestas deben validarse, especialmente en contexto clinico.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se detalla en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto academico sin garantias.
- Caveats para produccion: cero descargas y cero likes en el momento de la consulta; evaluacion unica sobre test reservado y sin benchmarks adicionales; no se publican cuantizaciones ni documentacion de tool calling o agentes; no debe usarse como sistema de diagnostico o recomendacion medica sin supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/IlyesRoger/qwen2.5-0.5b-pubmedqa-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Libreria TRL: https://github.com/huggingface/trl

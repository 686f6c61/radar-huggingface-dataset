# karthikeya1212/adaption_quantum_mutation_diagnosis_q

## Resumen

Adaptador LoRA publicado por el usuario karthikeya1212 sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo independiente: se distribuye como pesos de adaptador PEFT (formato safetensors, 0,2 GB) que deben cargarse sobre el modelo base de 4B de parametros para su uso. El adaptador fue entrenado mediante fine-tuning supervisado (SFT) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos centrado en diagnostico de mutaciones cuanticas y plantillas de prompts cuanticos.

El interes de esta ficha es limitado desde el punto de vista de evaluacion tecnica: se trata de un adaptador de nicho, en ingles, con 17 descargas y sin metricas publicas de benchmarks. La model card reporta una unica cifra de evaluacion (win rate del 33% frente al modelo base en el dominio "science"), lo que sugiere que el adaptador no mejora de forma consistente al modelo base en la tarea objetivo. Se documenta aqui por completitud y como ejemplo de adaptador LoRA generado de forma automatica por una plataforma de entrenamiento.

La relevancia practica es baja para produccion general; puede resultar de interes para quienes experimenten con pipelines de AutoScientist o con adaptadores especializados en dominios cientificos sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,2 GB en FP32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B; no especificada en la informacion) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenado en BF16 con pesos maestros FP32. Cuantizacion del modelo base: no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 (lora_r=32, lora_alpha=64, lora_dropout=0) sobre los modulos k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj del modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo pesos maestros FP32 y exportando el adaptador en FP32 sin cuantizar. Hiperparametros reportados: 3 epocas, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max_grad_norm 1, batch_size "max", min_lr_ratio 0,1, train_on_inputs=false, n_evals=5.

El conjunto de datos de entrenamiento consta de 86.469 filas con formato de chat, con la siguiente distribucion por dominio: science 52%, code 31%, how-to 5%, writing-editing-communication 3%, other 3%, corporate-business 2%, medical 2%, culture 1%, personal-growth 1%, language 1%, y el resto (math, technology, governance, academic-education, data-analysis-visualization) con 0%. El entrenamiento se ejecuto mediante la plataforma AutoScientist de Adaption Labs sobre los datasets quantum_mutation_diagnosis y quantum_prompt_templates. No se reporta informacion sobre RLHF, DPO, composicion detallada de tokens ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-4B.
- Especializacion declarada en diagnostico de mutaciones cuanticas y plantillas de prompts cuanticos (dominio cientifico).
- Soporte de tool calling / function calling: no disponible de forma explicita; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; depende del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion con adaptadores LoRA especializados en dominios cientificos: el adaptador puede cargarse sobre Qwen/Qwen3.5-4B con PEFT para evaluar si el ajuste mejora tareas de diagnostico de mutaciones cuanticas frente al modelo base, aunque el win rate reportado del 33% sugiere que la mejora no es consistente.
- Reproduccion de pipelines de AutoScientist: util para desarrolladores que quieran inspeccionar la configuracion de entrenamiento (rango LoRA, modulos objetivo, hiperparametros) generada por la plataforma Adaption Labs y reutilizarla como plantilla.
- Generacion de plantillas de prompts cuanticos: el dataset de entrenamiento incluye quantum_prompt_templates, por lo que el adaptador puede emplearse para generar variantes de prompts en ese dominio concreto.
- Base para fine-tuning adicional: al ser un adaptador ligero de 0,2 GB, puede servir como punto de partida para experimentos de ajuste incremental sobre Qwen3.5-4B sin necesidad de reentrenar el modelo completo.
- Evaluacion comparativa de adaptadores: util en estudios que comparen adaptadores generados automaticamente frente a ajustes manuales sobre el mismo modelo base.
- Docencia y demostracion de PEFT: ejemplo practico de como se carga, fusiona (merge_and_unload) y ejecuta un adaptador LoRA con transformers y peft.

## Benchmarks y rendimiento

Unica metrica reportada en la model card:

| Dominio | Win rate vs. modelo base |
|---|---|
| science | 33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 33% indica que, en el conjunto de evaluacion de dominio cientifico, el adaptador gana al modelo base en aproximadamente un tercio de las comparaciones, lo que sugiere un rendimiento inferior o comparable al modelo base en esa tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB en FP32; el requisito dominante es el del modelo base Qwen3.5-4B. En FP16/BF16, el modelo base requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones estandar para un modelo de 4B, no confirmadas en la informacion proporcionada).
- GPU recomendadas: no especificadas en la informacion. Por tamano del modelo base, cabe en GPU de consumo como RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantizacion; para produccion, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion aplicada al modelo base (no confirmado).
- Opciones de despliegue: transformers + peft (documentado en la model card con merge_and_unload), accelerate. vLLM, llama.cpp, Ollama o TGI: no documentados para este adaptador; requeririan convertir o fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se compara con el propio modelo base y con la categoria de adaptadores LoRA:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karthikeya1212/adaption_quantum_mutation_diagnosis_q | Adaptador LoRA sobre 4B | No disponible | Win rate 33% vs base en science | other | Hugging Face (17 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en esta ficha | Referencia base | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3.5-4B | Variable | Heredado del base | No disponible | Variable | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en la unica evaluacion reportada (win rate del 33% en science): no hay evidencia de mejora consistente.
- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion proporcionada; es necesario consultar el repositorio antes de usarlo en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un adaptador de nicho sobre un modelo de 4B, el riesgo es el propio del modelo base mas el del ajuste especifico.
- Conjunto de datos de entrenamiento pequeno y muy sesgado hacia science (52%) y code (31%), con dominios como math o technology al 0%: el adaptador puede degradar el rendimiento en esas areas.
- El identificador del adaptador en el ejemplo de uso de la model card ("karthikeya1212/Quantum-Intelligence") no coincide con el ID del repositorio ("karthikeya1212/adaption_quantum_mutation_diagnosis_q"); verificar la ruta correcta al cargarlo.
- Repositorio con muy baja adopcion (17 descargas, 0 likes) y creado en diciembre de 2026: sin comunidad que valide su comportamiento.
- No se documentan requisitos de contexto, cuantizacion del modelo base ni opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeya1212/adaption_quantum_mutation_diagnosis_q
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption Labs: https://adaptionlabs.ai

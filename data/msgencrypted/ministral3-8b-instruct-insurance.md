# MSGEncrypted/ministral3-8b-instruct-insurance

## Resumen

`ministral3-8b-instruct-insurance` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario MSGEncrypted. El adaptador especializa al modelo base en el dominio de seguros en frances, partiendo de un conjunto de entrenamiento muy reducido (27 filas, 20,6 KiB) y entrenado con la herramienta Halo de White Circle para la competicion Halo en la pista `ft-mistral`.

El modelo no es un modelo completo: el repositorio contiene unicamente los pesos del adaptador LoRA (356,9 MiB), que deben cargarse sobre el modelo base original de 8.000 millones de parametros. La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de dominio con un conjunto de datos minimo, publicado como checkpoint reproducible de una competicion, no como un modelo listo para produccion.

La model card reporta una reduccion de la perdida en validacion de 2,7914 a 0,1384 y una mejora en tareas de seguro en frances open-book de 0,6364 a 1,0000, aunque sobre un conjunto de test de solo 11 ejemplos, lo que limita severamente la significancia estadistica de estos resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral); el repositorio contiene un adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de 356,9 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral, un transformer decoder-only de 8.000 millones de parametros. La tecnica de ajuste es LoRA con rango 64 y alpha 128, aplicada sobre los modulos de atencion (q, k, v, o) y de la MLP (gate, up, down) de cada capa. El entrenamiento se realizo con precision bf16, learning rate 1e-4, scheduler coseno, 2 pasos de warmup, 1 epoca y un maximo de 1000 pasos, con batch efectivo de 4 (batch 1 x acumulacion de gradientes 4) y longitud maxima de 2048 tokens sin packing.

El conjunto de entrenamiento es extremadamente pequeno: un unico fichero `insurance_train.jsonl` con 27 filas y 20,6 KiB. El entrenamiento se ejecuto en una NVIDIA H100 de 80 GB en Modal, con un tiempo de reloj de 0,37 horas. La model card indica que los benchmarks de evaluacion estan catalogados como `train_policy: never` y no formaron parte de la mezcla de entrenamiento, aunque aclara que esto es una declaracion sobre la seleccion de datos, no una auditoria de descontaminacion por n-gramas. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en frances, heredada del modelo base Instruct.
- Especializacion en el dominio de seguros en frances: respuestas con citas, abstenerse cuando corresponde y rechazar peticiones fuera de alcance (segun las metricas de la model card: citation_faithfulness, abstention_accuracy, refusal_accuracy).
- Razonamiento y codigo: capacidades potenciales heredadas del modelo base, no evaluadas en este adaptador.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente frances.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Consultas sobre polizas de seguro en frances: el adaptador se entreno especificamente sobre un conjunto de dominio de seguros, por lo que puede responder preguntas sobre coberturas y condiciones usando el contexto proporcionado (open-book), citando la fuente.
- Atencion al cliente con abstención controlada: las metricas de abstention_accuracy y refusal_accuracy sugieren que el modelo puede aprender a no responder cuando la informacion no esta en el contexto, util en entornos regulados.
- Generacion de respuestas con citas verificables: la metrica citation_faithfulness indica que el ajuste busca que el modelo cite el pasaje de origen, adecuado para documentacion regulatoria.
- Prototipado de asistentes de seguros: dado su caracter de experimento, sirve para validar pipelines de ajuste fino de dominio antes de invertir en datos a mayor escala.
- Investigacion sobre ajuste fino con datos minimos: util como caso de estudio de hasta que punto 27 ejemplos pueden mover metricas en un dominio acotado.
- Evaluacion comparativa de tecnicas LoRA: el repositorio incluye configuracion Halo y scripts de reproduccion, lo que permite replicar el experimento y comparar hiperparametros.

## Benchmarks y rendimiento

Evaluacion con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, plantilla de chat aplicada. Los resultados se obtuvieron con `--limit` sobre 11 ejemplos de test.

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| Insurance-FR (open-book) | test | 11 | 0 | accuracy | 1,0000 | 0,6364 | +0,3636 |
| Insurance-FR (open-book) | test | 11 | 0 | citation_faithfulness | 1,0000 | 0,6364 | +0,3636 |
| Insurance-FR (open-book) | test | 11 | 0 | refusal_accuracy | 1,0000 | 0,6364 | +0,3636 |
| Insurance-FR (open-book) | test | 11 | 0 | abstention_accuracy | 1,0000 | 0,6364 | +0,3636 |

Perdida en validacion: base 2,7914; ajustado 0,1384; delta -2,6531. La model card advierte que no se evalua significancia estadistica y que las filas con `--limit` se excluyen del `model-index`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 356,9 MiB en disco; requiere cargar el modelo base de 8.000 millones de parametros en bf16, lo que supone aproximadamente 16 GB de VRAM solo para los pesos.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H100 de 80 GB. Para inferencia en bf16, una A100 de 40 GB o una H100 son suficientes; en cuantizacion de 8 bits cabria en GPUs de 24 GB (RTX 3090, RTX 4090) y en 4 bits en GPUs de 16 GB, aunque estas estimaciones dependen del modelo base y no se han verificado en la informacion proporcionada.
- Despliegue: al ser un adaptador PEFT, se carga con `AutoPeftModelForCausalLM` de la libreria `peft` y `transformers`. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI; seria necesario fusionar el adaptador con el modelo base para usarlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral3-8b-instruct-insurance (este) | 8B (adaptador LoRA) | no disponible | Seguros FR | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | General | no disponible | Hugging Face |
| Modelos de dominio de seguros en frances | no disponible | no disponible | Seguros | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de dominio en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento minimo (27 filas): alto riesgo de sobreajuste y de generalizacion pobre fuera del conjunto exacto de entrenamiento.
- Evaluacion sobre solo 11 ejemplos de test: las metricas de 1,0000 no son estadisticamente significativas y no deben interpretarse como rendimiento en produccion.
- No se realizo evaluacion de seguridad ni red-teaming.
- Solo se declara soporte de frances; el uso en otros idiomas no esta validado.
- Hereda las limitaciones y los terminos de licencia del modelo base Mistral.
- La model card indica explicitamente que es un "matched experiment" y no una submission de competicion.
- Riesgo de alucinacion inherente al modelo base; las metricas de abstencion y fidelidad de citas solo se midieron en el conjunto reducido.
- Para uso comercial, verificar la licencia del modelo base, ya que el adaptador declara apache-2.0 pero el modelo base puede tener condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-insurance
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Competicion Halo (White Circle): https://whitecircle.com/halo/competition
- Repositorio de evaluacion (carpeta `eval/`): https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-insurance/tree/main/eval
- Configuracion Halo (carpeta `halo/`): https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-insurance/tree/main/halo

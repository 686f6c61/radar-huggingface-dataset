# ExemplumLab/granite-4.1-3b-code-quality-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-code-quality-lora-v1` es un adaptador LoRA de PEFT entrenado sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Lo desarrolla el usuario ExemplumLab y esta especializado en dos tareas concretas de ingenieria de software: deteccion estructurada de problemas en revisiones de codigo y generacion de contenido de tests con pytest (tests unitarios, de integracion y fixtures).

No es un modelo de proposito general, sino un adaptador acotado a tarea (*task-scoped*) pensado para integrarse en flujos de revision de codigo y generacion de tests. El adaptador se entrena mediante SFT LoRA con 900 ejemplos de entrenamiento y 300 de validacion, en 60 pasos con una tasa de aprendizaje de 0.0001, sobre la revision `c0650403e44e78ec0262dab1c90914c65b196c4e` del modelo base.

Es relevante como ejemplo de publicacion de adaptadores especializados con evidencia de evaluacion reproducible (checksums SHA-256, manifiesto de release y resultados de dev pack), lo que facilita la verificacion y auditoria en pipelines de CI/CD. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3.0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (segun model card); no se incluyen bundles GGUF ni MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ibm-granite/granite-4.1-3b`, un modelo de 3.0 B parametros de la familia Granite de IBM. El metodo de entrenamiento es `sft_lora` (supervised fine-tuning con LoRA), con la receta `code-quality-sft-lora-v1` y los packs de entrenamiento `code-review-basics` y `test-generation-basics`. Se usaron 900 ejemplos de entrenamiento y 300 de validacion, con hashes SHA-256 documentados para ambos conjuntos.

El calendario de ajuste fino fue de 60 pasos con learning rate 0.0001 sobre la revision base `c0650403e44e78ec0262dab1c90914c65b196c4e`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el adaptador hereda la arquitectura del modelo base sin modificaciones estructurales. El repo incluye `adapter_config.json`, `adapter_model.safetensors`, `chat_template.jinja`, `tokenizer.json` y `tokenizer_config.json`.

## Capacidades

- Revision de codigo estructurada: identifica problemas en codigo y los devuelve en formato estructurado, segun las reglas de revision incluidas en el prompt.
- Generacion de tests con pytest: produce tests unitarios, de integracion y fixtures respetando las restricciones indicadas en el prompt.
- Generacion de texto condicionada a instrucciones de tarea (pipeline `text-generation`).
- Soporte de plantilla de chat (`chat_template.jinja`) incluida en el adaptador.
- No es un modelo de chat generalista; su uso esta acotado a las dos tareas descritas.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada en pull requests: el adaptador analiza diffs o ficheros y devuelve una lista estructurada de incidencias, integrandose como paso de CI que comenta en el PR. Es adecuado porque la evaluacion de dev pack `code-review` reporta 27/30 (90.0%) frente a 26/30 del modelo base.
- Generacion de tests en pipelines de integracion continua: dado un modulo y restricciones de cobertura, produce tests pytest unitarios, de integracion y fixtures. La evaluacion de dev pack `test-generation` reporta 30/30 (100.0%) frente a 19/30 del base.
- Refuerzo de cobertura en repositorios legados: se usa para generar tests de regresion sobre funciones sin cobertura, indicando en el prompt el lenguaje y las convenciones del proyecto.
- Asistente interno de calidad de codigo: desplegado sobre el base `granite-4.1-3b` con PEFT, responde a desarrolladores con hallazgos de revision y borradores de tests.
- Auditoria de reglas de estilo y buenas practicas: se le pasan reglas de revision especificas en el prompt y el adaptador las aplica de forma consistente, util para equipos con guias internas.
- Generacion de fixtures para pruebas de integracion: produce datos de prueba y configuracion de fixtures pytest a partir de la firma de las funciones y el esquema de datos.
- Evaluacion comparativa de adaptadores: al incluir `eval/` con evidencia y checksums, sirve como referencia reproducible para medir mejoras de un LoRA frente al base en tareas de calidad de codigo.

## Benchmarks y rendimiento

Resultados de dev pack reportados en la model card (mediciones deterministas de dev split; la evidencia sellada es solo recuento y no se incluye):

| Pack | Version | Base | Adaptador | p50 base | p50 adaptador |
|---|---|---:|---:|---:|---:|
| `code-review` | `2027-04` | 26/30 | 27/30 | 1041 ms | 792 ms |
| `test-generation` | `2027-05` | 19/30 | 30/30 | 1086 ms | 867 ms |

| Pack | Version | Aprobados | Total | Tasa | Estado |
|---|---|---:|---:|---:|---|
| `code-review` | `2027-04` | 27 | 30 | 90.0% | verified |
| `test-generation` | `2027-05` | 30 | 30 | 100.0% | verified |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 3.0 B en bf16 requiere aproximadamente 6-7 GB solo para pesos, mas overhead de contexto y activaciones; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) en bf16 y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion, aunque el release solo incluye bf16 y no bundles GGUF/MLX.
- Opciones de despliegue: PEFT + Transformers (carga documentada con `PeftModel.from_pretrained`). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador; al no incluir GGUF ni pesos fusionados, llama.cpp/Ollama requeririan fusionar el adaptador y convertir manualmente.
- Latencia y throughput estimados: la model card reporta p50 de 792 ms (`code-review`) y 867 ms (`test-generation`) en el entorno de evaluacion del autor; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-code-quality-lora-v1` | 3.0 B (base) + LoRA | No disponible | 90.0% code-review, 100.0% test-generation (dev pack) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `ibm-granite/granite-4.1-3b` (base) | 3.0 B | No disponible | 86.7% code-review, 63.3% test-generation (dev pack) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de calidad de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada es frente al modelo base, donde el adaptador mejora `code-review` de 26/30 a 27/30 y `test-generation` de 19/30 a 30/30, con reduccion de latencia p50 en ambos packs.

## Limitaciones y advertencias

- Es un adaptador acotado a tarea, no un modelo de chat de proposito general; fuera de revision de codigo y generacion de tests su comportamiento no esta garantizado.
- Las puntuaciones reportadas son mediciones deterministas de dev pack y no deben interpretarse como capacidades generales del modelo.
- La evidencia de evaluacion sellada es solo recuento y no se incluye en el release.
- Solo se distribuye el adaptador: no hay pesos fusionados, GGUF ni MLX, lo que complica el despliegue en runtimes que no soportan PEFT.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de generacion de texto, existe riesgo de generar hallazgos o tests incorrectos, por lo que se recomienda validar en los propios prompts, esquemas y runtime antes de desplegar.
- Idiomas soportados no disponibles; el entrenamiento se describe en ingles y no hay evidencia de cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia y los terminos del modelo base `ibm-granite/granite-4.1-3b`.
- El adaptador esta fijado a la revision base `c0650403e44e78ec0262dab1c90914c65b196c4e`; usar otra revision puede degradar el rendimiento.
- Verificar la integridad del release con `sha256sum -c SHA256SUMS` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-code-quality-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

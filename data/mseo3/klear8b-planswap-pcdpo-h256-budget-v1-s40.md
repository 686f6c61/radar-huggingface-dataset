# mseo3/klear8b-planswap-pcdpo-h256-budget-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-budget-v1-s40 es un ajuste fino del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, publicado por el usuario mseo3 en Hugging Face. Se trata de un experimento de alineacion mediante DPO (Direct Preference Optimization) con una variante propia denominada "plan-contrast DPO" (pcdpo), aplicada sobre un transformer de 8.190.735.360 parametros derivado de la familia Qwen3 segun las etiquetas del repositorio. El objetivo del entrenamiento es que el modelo aprenda a generar el cuerpo de una respuesta condicionado al plan que lo precede, penalizando cuerpos identicos bajo planes de contraste.

El modelo no es un lanzamiento de proposito general, sino un checkpoint intermedio de una linea de investigacion privada sobre formato de planes y alineacion con preferencias. El entrenamiento se realizo en el paso 40 de un total de 169 (una epoca), con 5.427 pares de preferencia construidos a partir de datos privados de mseo3, beta 2.0, learning rate constante de 1e-6 y 32 pares por paso. La ventana de perdida cubre los primeros 256 tokens del cuerpo tras la cabecera del plan.

Su relevancia es acotada: sirve como referencia reproducible para quienes investigan DPO aplicado a estructura de planes, no como modelo listo para produccion. La licencia Apache 2.0 permite reutilizacion, pero la documentacion publica es minima y no incluye evaluaciones de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de aproximadamente 8,19 mil millones de parametros, etiquetado como qwen3 en Hugging Face, lo que sugiere una inicializacion sobre la familia Qwen3. El checkpoint publicado es el resultado de un ajuste DPO sobre el modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez es un SFT orientado a formato de planes.

La innovacion principal es el esquema "plan-contrast DPO": para cada par de preferencia se toma un mismo cuerpo de respuesta y verificado por un juez (chosen) y se empareja con el mismo cuerpo colocado bajo un plan de contraste (rejected). Asi, la senal de preferencia no premia la calidad del texto sino la coherencia entre plan y cuerpo. La perdida se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera del plan (`plan_dpo_tokens=response`, `plan_dpo_norm=mean`). Hiperparametros: beta 2.0, learning rate 1e-6 constante, KL desactivado, 32 pares por paso, 1 epoca (169 pasos), alcanzando el paso 40 en este checkpoint. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato HF en CPU en bf16 exacto. El repositorio incluye un MANIFEST.md5 con el checksum de cada fichero.

## Capacidades

- Generacion de texto autoregresiva condicionada a una cabecera de plan, que es el eje del entrenamiento.
- Razonamiento estructurado en formato plan-cuerpo, heredado del SFT del modelo base.
- Generacion de codigo y matematicas: no disponible de forma verificada para este checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un agente de replay, pero no se documenta soporte de agentes en inferencia.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Alineacion plan-cuerpo: capacidad especifica entrenada en este checkpoint, que favorece cuerpos coherentes con el plan precedente.

## Casos de uso

- Investigacion en DPO estructurado: usar el checkpoint como referencia reproducible para estudiar como la senal de preferencia plan-contraste afecta a la coherencia plan-cuerpo en un transformer de 8B.
- Generacion de respuestas con plan explicito: en pipelines donde se genera primero un plan y despues el cuerpo, el modelo puede producir cuerpos alineados con ese plan gracias al entrenamiento pcdpo.
- Evaluacion de robustez a planes de contraste: sirve para medir si el modelo distingue entre un plan correcto y uno adversarial en tareas de generacion condicionada.
- Baseline para ablaciones de hiperparametros: al ser el paso 40 de 169 con h256, permite comparar contra checkpoints posteriores de la misma linea y aislar el efecto del numero de pasos.
- Prototipado de sistemas de planificacion textual: util en entornos de laboratorio para validar formatos de cabecera de plan antes de escalar a modelos mayores.
- Reproduccion de experimentos: el MANIFEST.md5 y el codigo mopdRL referenciado permiten replicar el entrenamiento en infraestructura H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB (no se publican ficheros GGUF, habria que generarlos).
- GPU recomendadas: H200 (usadas en entrenamiento), A100 80 GB, H100; para inferencia en bf16, una RTX 4090 de 24 GB puede ser suficiente con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para bf16 en servidor; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-budget-v1-s40 | 8,19B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Checkpoint DPO experimental paso 40 |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Base probable; modelo generalista con benchmarks publicados |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face | Generalista, requiere aceptar licencia |
| Mistral 7B | 7,24B | 32K | Apache 2.0 | Hugging Face | Alternativa ligera con licencia permisiva |

La comparacion con Qwen3-8B, Llama 3.1 8B y Mistral 7B es orientativa por tamano; este checkpoint no publica evaluaciones que permitan comparar rendimiento real.

## Limitaciones y advertencias

- No se publican evaluaciones de capacidades generales (MMLU, HumanEval, GSM8K) ni de seguridad, por lo que su calidad fuera del formato plan-cuerpo es desconocida.
- Es un checkpoint intermedio (paso 40 de 169): no representa el estado final del entrenamiento y puede presentar inestabilidades.
- El entrenamiento usa datos privados (mseo3/klear8b-planfmt-revmask-sft), lo que limita la auditabilidad del dataset y de los pares de preferencia.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion no cuantificado; al ser un modelo ajustado con DPO sobre formato, puede priorizar la coherencia estructural sobre la veracidad factual.
- Sesgos conocidos: no disponibles.
- Aunque la licencia es Apache 2.0, la falta de documentacion sobre datos de entrenamiento puede plantear dudas en auditorias de cumplimiento para uso comercial.
- No incluye pesos cuantizados ni ficheros GGUF; el despliegue en consumer requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-budget-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh); no se proporciona URL publica en la informacion disponible.

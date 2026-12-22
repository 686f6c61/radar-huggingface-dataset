# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_38946056

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_38946056 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se trata de un modelo de la familia NovoMolGen construido sobre la arquitectura Qwen3, con 70.202.240 parametros totales y una dimension de modelo (d_model) de 512, entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384.

El modelo resuelve la tarea de generacion de moleculas validas en notacion SMILES mediante modelado de lenguaje autoregresivo, lo que permite muestrear estructuras quimicas condicionadas o incondicionadas. Es relevante para flujos de descubrimiento de farmacos y diseno molecular asistido por IA, donde los modelos de lenguaje quimico se emplean como generadores de candidatos.

El checkpoint se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con parametrizacion muP |
| Parametros totales | 70.202.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal para generacion de texto, adaptado aqui al dominio quimico mediante el entrenamiento en cadenas SMILES ("smiles_atomwise"). La dimension del modelo es d_model = 512 y el numero total de parametros es 70.202.240. El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que implica una escala del readout de logits: `logit_mult = 384 / d_model = 0.75` para este checkpoint.

La innovacion tecnica destacable es el uso de muP para permitir el escalado de hiperparametros entre anchuras de modelo. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP, ya que los logits a anchuras distintas de d_model = 384 tendrian una temperatura efectiva incorrecta. El cargador recomendado es `load_novomolgen`, que instala automaticamente el hook de escalado del readout muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion autoregresiva de texto en el dominio quimico, concretamente cadenas SMILES para representar moleculas.
- Generacion de moleculas candidatas para descubrimiento de farmacos y diseno molecular.
- Modelado de lenguaje causal sobre secuencias SMILES con enfoque "atomwise".
- Compatibilidad con la libreria transformers y con text-generation-inference.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de pensamiento (etiquetas think).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea cadenas SMILES validas que pueden filtrarse por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) para priorizar compuestos en fases tempranas de screening.
- Aumento de datos quimicos: generar variantes de moleculas similares a un esqueleto dado para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Exploracion de espacio quimico: muestreo incondicionado de moleculas para analizar la cobertura del espacio quimico aprendido y detectar sesgos del modelo.
- Preentrenamiento base para ajuste fino: el checkpoint sirve como punto de partida para fine-tuning en tareas especificas como generacion condicionada a dianas o a propiedades deseadas.
- Generacion de moleculas en pipelines de quimica computacional: integracion en flujos automatizados que generan SMILES, los convierten con RDKit y evaluan docking o propiedades ADMET.
- Prototipado en investigacion: modelo pequeno (70M parametros) adecuado para experimentos rapidos de generacion molecular en entornos con recursos limitados.
- Evaluacion de tecnicas de escalado muP: al ser un checkpoint muP con d_model = 512, sirve para validar el comportamiento del escalado de logits frente a la anchura base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70.202.240 parametros, en precision completa (fp32) serian aproximadamente 280 MB de pesos; en fp16/bf16 aproximadamente 140 MB; en cuantizacion de 8 bits aproximadamente 70 MB. El tamano del repo es de 4.2 GB, lo que sugiere que puede incluir otros artefactos ademas de los pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para los pesos; se recomienda una GPU con soporte CUDA para inferencia en bf16/fp16.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (cargando via `load_novomolgen` para aplicar el escalado muP), text-generation-inference (tag text-generation-inference), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Se puede senalar que existen otros modelos de lenguaje quimico para generacion de SMILES (como ChemGPT o MolGPT), pero no se dispone de datos de sus especificaciones en la informacion disponible para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo requiere aplicar el multiplicador de readout muP (`logit_mult = 384 / 512 = 0.75`) al muestrear; usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta. Cargar siempre via `load_novomolgen`.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit en produccion.
- No se dispone de informacion sobre limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se deben cumplir las condiciones de la licencia.
- El modelo tiene solo 70M parametros, por lo que su calidad de generacion sera inferior a la de modelos quimicos de mayor tamano; adecuado para prototipado y experimentacion mas que para produccion a gran escala.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de cobertura y sesgos.
- El checkpoint fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_38946056
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

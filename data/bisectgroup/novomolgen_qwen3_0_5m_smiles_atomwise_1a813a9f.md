# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_1a813a9f

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_1a813a9f es un checkpoint de un modelo de lenguaje quimico (CLM, por sus siglas en ingles) perteneciente a la familia NovoMolGen, desarrollada por bisectgroup. Se trata de un modelo decoder-only con backbone Qwen3, preentrenado desde cero para generacion de moleculas representadas en formato SMILES, con un enfoque atomwise. Con solo 473.024 parametros y un ancho de modelo (`d_model`) de 64, es el checkpoint mas pequeno de una familia de 42 modelos que abarca de 0,5M a 1B de parametros.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que exige aplicar un multiplicador de readout (`logit_mult = 384 / d_model = 6` en este checkpoint) para muestrear correctamente. Este detalle tecnico es critico: cargar el modelo con `AutoModelForCausalLM` sin el hook de escalado produce logits con temperatura efectiva incorrecta. La relevancia de este checkpoint radica en su uso como punto de partida para experimentos de escalado y como modelo de referencia de bajo coste computacional dentro del estudio de limites de escalado en modelos de lenguaje quimico.

La licencia es Apache 2.0 y el formato de pesos es safetensors, compatible con la libreria transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3) con parametrizacion muP |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en el backbone Qwen3, entrenada con next-token prediction sobre representaciones SMILES de moleculas en un esquema atomwise. La innovacion tecnica principal es el uso de maximal-update parameterization (muP): todos los modelos NovoMolGen se entrenan con ancho base `d_base = 384` y un readout escalado (`logits = raw_logits * (384.0 / d_model)`). Para este checkpoint, con `d_model = 64`, el multiplicador es 6.

El preentrenamiento se realizo desde cero dentro de una investigacion a gran escala sobre limites de escalado en modelos de lenguaje quimico, que cubre 42 CLMs entre 0,5M y 1B de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el uso de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES validas que representan moleculas.
- Generacion de moleculas atomwise, es decir, construccion secuencial atomo a atomo en la representacion SMILES.
- Modelado de lenguaje autoregresivo con next-token prediction.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo opera sobre notacion quimica, no sobre lenguaje natural.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento temprano de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, aprovechando su naturaleza atomwise para explorar el espacio quimico con un coste computacional minimo.
- Experimentos de escalado y ablaciones: al ser el checkpoint de 0,5M dentro de una familia de 42 modelos, es adecuado para estudiar como escala el rendimiento con el tamano y validar recetas de entrenamiento muP.
- Generacion de datasets sinteticos de SMILES: puede usarse para producir grandes volumenes de moleculas sinteticas con fines de aumento de datos o preentrenamiento de otros modelos quimicos.
- Validacion de pipelines de inferencia quimica: su tamano reducido permite probar integraciones con `load_novomolgen`, hooks de readout muP y flujos de tokenizacion SMILES en entornos de desarrollo sin GPU dedicada.
- Educacion e investigacion en modelado de lenguaje quimico: sirve como ejemplo didactico de como aplicar muP en modelos de dominio especifico y de los riesgos de omitir el escalado de logits.
- Baseline de referencia en benchmarks de generacion molecular: permite comparar modelos especializados de mayor tamano frente a un CLM de 0,5M para cuantificar la ganancia de escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La busqueda web menciona que la familia NovoMolGen alcanza resultados state-of-the-art frente a CLMs previos y modelos generativos especializados, pero no se proporcionan cifras concretas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros); cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el hook de readout muP); text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_atomwise (este) | 473.024 | no disponible | apache-2.0 | Checkpoint minimo de la familia NovoMolGen, muP con d_model=64 |
| Otros checkpoints NovoMolGen (familia de 42) | 0,5M a 1B | no disponible | apache-2.0 | Misma receta de entrenamiento, distinto tamano |
| CLMs previos y modelos generativos especializados | no disponible | no disponible | no disponible | La familia NovoMolGen reporta superarlos, sin cifras disponibles |

No se dispone de datos detallados de modelos comparables individuales en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el hook de escalado muP (`logit_mult = 6` para `d_model = 64`); muestrear con `AutoModelForCausalLM` sin el produce logits con temperatura efectiva incorrecta.
- Tamano muy reducido (473.024 parametros), lo que limita la calidad y validez quimica de las moleculas generadas en comparacion con checkpoints mayores de la familia.
- Riesgo de alucinacion en el sentido de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables.
- No esta destinado a lenguaje natural; no debe evaluarse con benchmarks de texto general.
- No se documentan sesgos conocidos, pero el modelo hereda los sesgos del dataset de entrenamiento quimico, cuya composicion no se detalla.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.
- Para produccion, se recomienda validar las moleculas generadas con herramientas de quimica computacional antes de cualquier uso downstream.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_1a813a9f
- Paper (arXiv 2508.13408): https://arxiv.org/abs/2508.13408
- Repositorio del codigo: no disponible en la informacion proporcionada

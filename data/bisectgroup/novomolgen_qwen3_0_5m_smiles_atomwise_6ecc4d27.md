# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_6ecc4d27

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_6ecc4d27 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, especializado en generacion molecular en notacion SMILES con tokenizacion atomwise (token a token de atomo). Con aproximadamente 473.024 parametros, es un modelo de escala muy reducida disenado como checkpoint de investigacion en el dominio de la quimica computacional.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que permite transferir hiperparametros entre distintos anchos de modelo. Para este checkpoint (d_model = 64), el multiplicador de lectura logit es logit_mult = 384/64 = 6, un detalle critico para la inferencia correcta. Su relevancia radica en ser un ejemplo de modelo de dominio especifico de bajo coste computacional para la generacion de moleculas, replicable y ajustable en entornos de investigacion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, adaptado al dominio quimico mediante tokenizacion atomwise sobre cadenas SMILES. El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la capa de lectura aplica un multiplicador logit_mult = 384 / d_model. Para este checkpoint con d_model = 64, dicho multiplicador es 6.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card advierte explicitamente que no se debe muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP, ya que las temperaturas efectivas de los logits serian incorrectas en anchuras distintas de 384. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP.

## Capacidades

- Generacion de texto en el dominio de la quimica, especificamente cadenas SMILES con tokenizacion atomwise.
- Generacion de moleculas representadas en notacion SMILES.
- Modelo de lenguaje causal de proposito general en su arquitectura base (Qwen3), aunque entrenado para el dominio molecular.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio efectivo es la notacion SMILES.
- Capacidades especiales: ninguna documentada adicional (sin modo thinking, vision ni audio).

## Casos de uso

- Generacion de moleculas candidatas en investigacion: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion atomwise.
- Filtrado y priorizacion en pipelines de descubrimiento de farmacos: al generar moleculas con una distribucion aprendida del dominio quimico, puede alimentar etapas posteriores de evaluacion (docking, ADMET) en un flujo de generacion-evaluacion iterativo.
- Aumento de datos para modelos quimicos: generar variantes SMILES sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades moleculares.
- Experimentos de escalado con muP: el checkpoint sirve como punto de referencia de d_model = 64 para estudiar la transferencia de hiperparametros entre anchos bajo muP en tareas de generacion molecular.
- Prototipado rapido en entornos con recursos limitados: con menos de 500.000 parametros, puede ejecutarse en CPU o en GPU de consumo para validar ideas de investigacion antes de escalar a checkpoints mayores.
- Educacion y demostraciones de modelos de lenguaje de dominio especifico: permite ilustrar el entrenamiento y la inferencia de un LM quimico de bajo coste, incluida la aplicacion correcta del escalado muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 473.024 parametros; en la practica, la memoria dominada por el runtime de PyTorch y el tokenizador.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante load_novomolgen con el hook muP), text-generation-inference (compatible segun tags), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_atomwise_6ecc4d27 | 473.024 | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos comparables de generacion molecular | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El uso directo con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP (logit_mult = 6 para d_model = 64) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante load_novomolgen.
- Tamano extremadamente reducido (473.024 parametros), lo que limita la calidad y coherencia de las moleculas generadas en comparacion con modelos de mayor escala.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Riesgo de alucinacion: puede generar cadenas SMILES sintacticamente invalidas o quimicamente improbables; se requiere validacion con herramientas quimicas (por ejemplo, RDKit) en produccion.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor.
- Caveat para produccion: con 9 descargas y 0 likes, es un checkpoint de investigacion sin validacion externa documentada; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_6ecc4d27

# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_a0e4da37

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_a0e4da37 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 32,26 millones de parametros, especializado en la generacion de moleculas representadas como cadenas SMILES. El sufijo "smiles_gpe" indica que el entrenamiento se ha orientado a la generacion de SMILES, y el identificador "a0e4da37" corresponde a un experimento o semilla concreta dentro de la familia.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre distintos tamanos de la familia. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de readout `logit_mult = 384 / 384 = 1`. La relevancia actual radica en su uso como modelo base ligero para tareas de quimica computacional, generacion de moleculas y filtrado de espacios quimicos, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 32.260.992 (32,26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo orientado a SMILES, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con 32,26 millones de parametros totales y anchura de modelo `d_model = 384`. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros (learning rate, inicializacion, escalado de logits) entre modelos de distinto tamano de la misma familia. El readout aplica un multiplicador `logit_mult = 384 / d_model`, que en este checkpoint es igual a 1.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "smiles_gpe" sugiere un objetivo de generacion de SMILES, pero no se especifica la metodologia exacta de preentrenamiento ni el corpus quimico utilizado. La innovacion tecnica destacable es el uso de muP para escalado consistente dentro de la familia NovoMolGen.

## Capacidades

- Generacion de texto especializado en cadenas SMILES para representacion de moleculas.
- Generacion de moleculas validas en el espacio quimico (segun el objetivo declarado del modelo).
- Modelado de lenguaje autoregresivo sobre secuencias SMILES.
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el dominio es SMILES, no lenguaje natural).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en el dominio quimico.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo ligero de 32 M de parametros, puede ejecutarse en lotes grandes para generar y puntuar moleculas en pipelines de exploracion combinatoria.
- Aumento de datos para modelos quimicos: generacion de SMILES sinteticos para ampliar datasets de entrenamiento de modelos de propiedades moleculares.
- Prototipado rapido en entornos con recursos limitados: su tamano permite inferencia en GPU consumer y en CPU, adecuado para experimentos academicos o pruebas de concepto.
- Integracion en pipelines de quimica computacional: al cargarse via `load_novomolgen` con el hook de escalado muP, puede incrustarse en flujos de generacion condicionada o no condicionada.
- Base para fine-tuning especifico: el checkpoint preentrenado sirve como punto de partida para ajuste en tareas como generacion condicionada a propiedades o diseno de moleculas con restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 130 MB para pesos, mas overhead de activaciones y KV cache; en la practica, menos de 1 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference` presente), endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (`logit_mult = 384 / d_model`). Para este checkpoint el multiplicador es 1, pero el uso incorrecto en otros tamanos de la familia produce temperaturas efectivas erroneas. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de uso en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_a0e4da37

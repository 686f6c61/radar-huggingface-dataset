# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_6b9d6c29

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollada por bisectgroup para generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_5m_safe_atomwise_6b9d6c29`, es un modelo preentrenado de aproximadamente 4,76 millones de parametros (etiquetado como "5m") con una anchura de modelo (`d_model`) de 192, entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base de 384.

El modelo resuelve el problema de generar representaciones quimicas validas en formato atomwise (generacion atomo a atomo) con un enfoque "safe", orientado a producir moleculas quimicamente validas. Su relevancia radica en dos aspectos: por un lado, es un modelo extremadamente ligero que puede ejecutarse en hardware muy modesto; por otro, implementa un esquema muP que permite escalar la anchura del modelo sin reajustar hiperparametros de entrenamiento, lo que lo convierte en un punto de partida interesante para investigacion en generacion molecular con modelos de lenguaje.

Al ser un checkpoint preentrenado (no instruido ni ajustado con RLHF), su uso principal es como base para fine-tuning o para investigacion, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 (~4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (`d_model`) | 192 |
| Anchura base muP (`d_base`) | 384 |
| Multiplicador de logits muP (`logit_mult`) | 2 (384 / 192) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. La anchura efectiva de este checkpoint es `d_model = 192`, lo que implica que la lectura final de logits debe escalarse por `logit_mult = 384 / 192 = 2`. Este esquema muP es una innovacion tecnica relevante: permite transferir hiperparametros optimos de una anchura base a anchuras distintas sin reajuste, facilitando el escalado de modelos pequenos a mayores dentro de la misma familia.

El modelo esta especializado en generacion molecular en representacion atomwise, es decir, construyendo la molecula atomo a atomo en lugar de mediante cadenas SMILES completas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; se trata de un checkpoint preentrenado sin ajuste de instrucciones documentado. El sufijo "safe" sugiere un entrenamiento orientado a la validez quimica de las moleculas generadas, aunque la model card no explicita el mecanismo concreto.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de secuencias que representan moleculas en formato atomwise.
- Generacion molecular atomo a atomo, orientada a mantener validez quimica ("safe").
- Modelo base preentrenado: no incluye ajuste de instrucciones, tool calling, ni modo de razonamiento.
- No dispone de capacidades de vision, audio ni agentes multi-paso documentadas.
- Capacidad multilingue general: no disponible (dominio restringido a quimica).
- Compatible con `transformers` y con text-generation-inference segun los tags del Hub.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear moleculas validas atomo a atomo como punto de partida para cribado virtual, dado su caracter "safe" orientado a validez quimica.
- Fine-tuning como base quimica ligera: al tener solo ~4,76 M de parametros, puede ajustarse en una unica GPU consumer para tareas especificas de quimica (generacion condicionada, optimizacion de propiedades) sin gran coste computacional.
- Investigacion en escalado muP: sirve como punto de partida para estudiar la transferencia de hiperparametros entre anchuras (`d_model` 192 frente a `d_base` 384) en modelos de lenguaje de dominio.
- Generacion de librerias quimicas sinteticas: puede producir conjuntos de moleculas para aumentar datasets de entrenamiento en modelos de prediccion de propiedades.
- Experimentos de modelado de lenguaje en dominio cientifico: util como baseline de bajo coste para comparar tecnicas de tokenizacion atomwise frente a SMILES.
- Despliegue en entornos con recursos muy limitados: su tamano permite inferencia en CPU o GPU de gama baja, adecuado para prototipos y demos academicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) dado el tamano de ~4,76 M de parametros; en fp16/bf16, unos pocos MB de pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference segun tags del Hub. No se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m (este) | ~4,76 M | no disponible | Quimica (atomwise) | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolT5 | no disponible en la informacion | no disponible | Quimica | variable | Hugging Face |
| Qwen3 base (familia general) | variable (desde ~0,6 B) | no disponible | General | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas, ya que no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado sin ajuste de instrucciones: no responde a prompts conversacionales ni sigue instrucciones de forma fiable.
- Requiere aplicar el multiplicador muP de logits (`logit_mult = 2` para `d_model = 192`) al cargar; usar `AutoModelForCausalLM` directamente produce temperaturas efectivas incorrectas y muestras sesgadas. Debe cargarse via `load_novomolgen`.
- Riesgo de alucinacion en el sentido de generar moleculas quimicamente invalidas si no se aplican validaciones posteriores; el sufijo "safe" no garantiza validez absoluta.
- Contexto maximo no documentado: no se conoce la longitud de secuencia soportada.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio quimico entrenado con un dataset no especificado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la model card del autor para condiciones adicionales.
- En produccion, es imprescindible validar la validez quimica de las moleculas generadas con herramientas externas (por ejemplo, RDKit) antes de cualquier uso downstream.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_6b9d6c29
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

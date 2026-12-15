# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_d102dc40

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_d102dc40 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, especializado en generacion de moleculas representadas como cadenas SMILES mediante tokenizacion atomwise. Con 4.755.840 parametros, es un modelo extremadamente pequeno disenado para tareas de quimica computacional y diseno molecular.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con una anchura base de d_model = 384, lo que permite transferir hiperparametros entre checkpoints de distinto tamano. Para este checkpoint concreto (d_model = 192), el multiplicador de logits en la lectura es 384/192 = 2, un detalle critico que debe aplicarse correctamente para obtener una temperatura efectiva coherente durante el muestreo. Esta publicado bajo licencia Apache 2.0 y es compatible con la libreria transformers, aunque requiere una funcion de carga especifica (`load_novomolgen`) que instale el hook de escalado muP.

Su relevancia radica en que ofrece una alternativa ligera y de codigo abierto para generacion de moleculas en entornos con recursos limitados, integrable en pipelines de quimica computacional y descubrimiento de farmacos donde no es viable desplegar modelos de lenguaje de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.755.840 (aproximadamente 5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con dimension de modelo d_model = 192 y aproximadamente 4,76 millones de parametros. El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, una tecnica que permite escalar hiperparametros de forma consistente entre diferentes anchuras de modelo. La tokenizacion es atomwise, orientada a la representacion de moleculas como cadenas SMILES.

El checkpoint forma parte de la serie NovoMolGen de bisectgroup para generacion molecular. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP con escalado de lectura (`logit_mult = 384 / d_model`), que en este caso concreto resulta en un multiplicador de 2. Es critico cargar el modelo mediante `load_novomolgen` para que se aplique automaticamente el hook de escalado; de lo contrario, los logits tendrian una temperatura efectiva incorrecta.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tokenizacion atomwise.
- Generacion de texto autoregresiva en el dominio quimico.
- Modelado de lenguaje especifico para quimica computacional y diseno molecular.
- Compatible con la libreria transformers y con text-generation-inference.
- Soporte de endpoints compatibles segun los tags del Hub.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues generales ni modos especiales (thinking, vision, audio).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, gracias a su entrenamiento especifico en representaciones moleculares atomwise.
- Aumento de datos para quimica computacional: permite generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en entornos con recursos limitados: con solo 5M de parametros, puede ejecutarse en CPU o en GPUs de consumo para generar bibliotecas moleculares a gran escala sin infraestructura pesada.
- Integracion en notebooks y prototipado rapido: su tamano reducido y su licencia Apache 2.0 facilitan la experimentacion academica y la reproduccion de resultados en investigacion.
- Generacion condicionada en pipelines de optimizacion molecular: puede combinarse con funciones de puntuacion (docking, predictores de propiedades) para realizar busqueda guiada sobre el espacio de moleculas generadas.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado pequeno, es adecuado como base para ajuste fino en conjuntos de moleculas de una familia quimica concreta o para tareas de generacion condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para 4,76M de parametros; aproximadamente 10 MB en fp16/bf16 para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (con `load_novomolgen`), text-generation-inference (segun tags del Hub), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existen otros modelos de generacion molecular basados en transformers (como ChemGPT o MolT5), pero no se dispone de datos verificados para establecer una comparativa rigurosa con este checkpoint concreto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_d102dc40 | 4,76M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es obligatorio cargar el modelo mediante `load_novomolgen` para aplicar el escalado muP de lectura (`logit_mult = 2` en este checkpoint). Usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- Modelo de muy pequeno tamano (5M de parametros): su capacidad de generalizacion y coherencia en generacion molecular sera limitada en comparacion con modelos de mayor escala.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, validez quimica de las moleculas generadas ni evaluacion de propiedades farmacologicas.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita el diseno de prompts largos o generacion de moleculas grandes.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se dispone de informacion sobre restricciones adicionales de uso responsable ni sobre la calidad de las moleculas generadas para aplicaciones reales.
- El modelo esta especializado en SMILES y tokenizacion atomwise; no debe esperarse un comportamiento de proposito general en otros dominios.
- No se han publicado benchmarks, por lo que no es posible validar su rendimiento frente a alternativas sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_d102dc40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

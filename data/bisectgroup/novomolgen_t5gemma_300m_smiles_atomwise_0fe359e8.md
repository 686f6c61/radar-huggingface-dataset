# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_0fe359e8

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_0fe359e8 es un checkpoint preentrenado de un modelo de lenguaje quimico ("chemical language model") denominado NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma (encoder-decoder derivada de Gemma) y esta orientado a la generacion de moleculas en representacion SMILES, con un enfoque "atomwise" segun indica el identificador del checkpoint. El modelo cuenta con aproximadamente 302 millones de parametros totales (segun los metadatos del Hub) y se distribuye en formato safetensors bajo libreria transformers.

Su relevancia radica en dos aspectos tecnicos: por un lado, es un modelo de dominio especifico para quimica computacional y diseno molecular; por otro, emplea parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la readout (logit_mult = 384 / d_model = 0.375 para d_model = 1024) para obtener temperaturas efectivas correctas al muestrear. La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM / AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, y recomienda cargar mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo transformer) |
| Parametros totales | 302.452.736 (~302 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en t5gemma, una variante encoder-decoder de la familia Gemma adaptada a la libreria transformers mediante la tarea text2text-generation. El identificador del checkpoint indica un enfoque atomwise sobre representaciones SMILES, orientado a la generacion de moleculas. El entrenamiento se realizo bajo parametrizacion muP con anchura base d_base = 384, lo que implica que la capa de salida (readout) debe escalarse por el factor 384 / d_model; para este checkpoint, con d_model = 1024, el multiplicador es 0.375. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable es el uso de muP, que permite transferir hiperparametros de entrenamiento entre anchuras de modelo y hace que el escalado de la readout sea critico para la calidad del muestreo. El repositorio ocupa 18,1 GB, un tamano muy superior al esperado para 302 M de parametros en safetensors (que rondaria 1,2 GB en fp32), lo que sugiere la presencia de artefactos adicionales (posibles checkpoints intermedios, estados de optimizador u otros ficheros) no detallados en la informacion disponible.

## Capacidades

- Generacion de texto en el dominio de la quimica: produccion de cadenas SMILES correspondientes a moleculas.
- Modelado de lenguaje quimico preentrenado (pretrained), base para tareas posteriores de generacion molecular.
- Arquitectura encoder-decoder (text2text-generation), adecuada para tareas de transformacion secuencia a secuencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas del modelo no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, siempre aplicando el factor muP de readout (0.375) para mantener la temperatura efectiva correcta.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo preentrenado de lenguaje quimico, puede puntuar secuencias SMILES y apoyar la seleccion de candidatos antes de simulaciones costosas.
- Fine-tuning para generacion condicionada: el checkpoint preentrenado sirve como base para ajustar el modelo a propiedades objetivo (por ejemplo, solubilidad o afinidad) mediante datos etiquetados.
- Aumento de datos en quimica computacional: generacion de moleculas sinteticas validas para ampliar datasets de entrenamiento de otros modelos predictivos.
- Investigacion en modelado de lenguaje especifico de dominio: estudio de tecnicas muP y su efecto en el muestreo de modelos encoder-decoder aplicados a SMILES.
- Integracion en entornos de investigacion con transformers: al estar en formato safetensors y libreria transformers, puede cargarse en scripts de experimentacion, aplicando el hook de escalado mediante load_novomolgen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 302 M de parametros, una estimacion orientativa en fp32 rondaria 1,2 GB de pesos mas activaciones; en fp16/bf16, aproximadamente 0,6 GB mas activaciones. No obstante, el repositorio ocupa 18,1 GB, por lo que el espacio en disco necesario para descargar el checkpoint completo es de 18,1 GB.
- GPU recomendadas: no disponible. Por tamano de parametros, el modelo es compatible con GPU consumer, aunque la informacion no especifica modelos concretos.
- Cabe en GPU consumer: previsiblemente si por numero de parametros, pero no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante transformers y la funcion load_novomolgen del repositorio del autor (que instala el hook de escalado muP). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible se limita a parametros y licencia frente a otros modelos t5gemma de la familia, para los que no se aportan datos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise_0fe359e8 | ~302 M | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de muestreo incorrecto: la model card advierte de que no debe muestrearse directamente con AutoModelForCausalLM / AutoModelForSeq2SeqLM sin aplicar el multiplicador muP de readout (logit_mult = 384 / d_model = 0.375 para este checkpoint). Omitirlo produce logits con temperatura efectiva incorrecta.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible; al ser un modelo generativo de SMILES, las cadenas generadas pueden no corresponder a moleculas quimicamente validas, aunque este extremo no se detalla en la informacion.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de despliegue: el repositorio ocupa 18,1 GB, muy por encima del tamano esperado de los pesos (302 M de parametros), por lo que conviene revisar los ficheros incluidos antes de desplegar.
- El modelo se distribuye como checkpoint preentrenado (pretrained), no como modelo ajustado para una tarea concreta; su utilidad en produccion dependera de un fine-tuning posterior.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_0fe359e8
- Repositorio del autor (referenciado en la model card mediante el modulo src.utils.runtime): no disponible como URL en la informacion proporcionada.

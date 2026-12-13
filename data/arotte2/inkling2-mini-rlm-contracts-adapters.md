# Arotte2/inkling2-mini-rlm-contracts-adapters

## Resumen

Inkling-2-Mini RLM contracts adapters es un conjunto de tres adaptadores LoRA publicados por el usuario Arotte2 sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo independiente, sino de un artefacto de ajuste fino (fine-tuning) orientado a tareas de contratos y razonamiento, desarrollado para la competicion White Circle Halo, en la pista ft-inkling, y entrenado con el framework Halo.

El paquete contiene tres adaptadores que se aplican de forma secuencial y acumulativa: un primer estadio de SFT (supervised fine-tuning) que produce el checkpoint M1, un segundo estadio de GRPO offline (primera ronda) que genera M2, y un tercer estadio de GRPO offline (segunda ronda) que da lugar a M3, el modelo final. Cada adaptador se entrena sobre los pesos fusionados del anterior, por lo que no deben aplicarse los tres directamente sobre el modelo base.

La relevancia de esta publicacion es doble: por un lado, documenta una receta completa de alineamiento por RL (SFT seguido de dos rondas de GRPO offline) sobre un modelo pequeno; por otro, expone los adaptadores y los datasets asociados de forma abierta bajo licencia Apache-2.0, lo que permite reproducir o auditar el proceso. El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Inkling-2-Mini); rango 16, alpha 32, solo capas de atencion |
| Parametros totales | no disponible (depende del modelo base) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se fusionan en fp32 y se almacenan en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32 aplicados exclusivamente a las capas de atencion del modelo base Inkling-2-Mini. La fusion se realiza con la formula W += (alpha/r)·B·A, es decir, un factor de escala de 2.0, en precision fp32, almacenando el resultado en bf16. El repositorio incluye la referencia al script `recipes/rlm/fold_lora.py` del fork de Halo, que ejecuta y verifica esta fusion.

El entrenamiento es acumulativo en tres etapas. La primera es un SFT sobre Inkling-2-Mini que produce el checkpoint t1-sft checkpoint-120 (M1). La segunda es una ronda de GRPO offline entrenada sobre M1, que da el checkpoint t2-grpo-r1 checkpoint-268 (M2, la eleccion de desarrollo). La tercera es una segunda ronda de GRPO offline sobre M2, que produce t3-grpo-r2 checkpoint-271 (M3, el modelo final). Los datasets empleados son `Arotte2/inkling2-mini-rlm-contracts-sft`, `-grpo-r1` y `-grpo-r2`. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada de los datasets.

## Capacidades

- Ajuste fino orientado a tareas de contratos y razonamiento (RLM, segun los tags del repositorio).
- Alineamiento mediante preferencias con GRPO offline en dos rondas sucesivas.
- Capacidades heredadas del modelo base Inkling-2-Mini (generacion de texto, razonamiento y demas habilidades del modelo original), si bien no se detallan en la informacion disponible.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis y revision de contratos: el ajuste SFT mas GRPO sobre un dataset especifico de contratos sugiere un uso orientado a extraccion de clausulas, deteccion de riesgos y resumen de obligaciones contractuales, aprovechando el dominio del dataset de entrenamiento.
- Generacion asistida de borradores contractuales: el modelo puede emplearse para proponer redacciones iniciales de clausulas, siempre con revision humana dado el caracter legal del contenido.
- Clasificacion y etiquetado de documentos legales: los adaptadores permiten integrar el modelo en pipelines de procesamiento por lotes para categorizar contratos por tipo, partes o vigencia.
- Investigacion en alineamiento con RL: el paquete documenta una receta reproducible de SFT seguido de dos rondas de GRPO offline, util para estudiar la evolucion M1 a M2 a M3 y el efecto de rondas sucesivas de preferencias.
- Reproduccion de experimentos de la competicion Halo: al publicarse adaptadores, datasets y script de fusion, sirve como referencia para replicar el flujo de la pista ft-inkling.
- Prototipado de asistentes legales internos: al ser adaptadores pequenos y fusionables sobre un modelo base, permiten desplegar un asistente especializado con requisitos de computo reducidos frente a un modelo legal de gran tamano.
- Auditoria de modelos ajustados: la separacion en tres carpetas con checkpoints identificados facilita comparar el comportamiento en cada etapa del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta del modelo M3 (`Arotte2/inkling2-mini-rlm-contracts`) para los resultados de evaluacion y para la justificacion de la eleccion de M3 sobre M2 tras la prueba bloqueada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini tras la fusion de los adaptadores.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el tamano del modelo base.
- Opciones de despliegue: los adaptadores son compatibles con PEFT; la fusion se realiza con el script `recipes/rlm/fold_lora.py` del fork de Halo. No se detallan opciones de servido (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion con alternativas.

## Limitaciones y advertencias

- Los adaptadores deben aplicarse de forma secuencial y acumulativa (1-sft sobre el base, 2-grpo-r1 sobre M1, 3-grpo-r2 sobre M2). Aplicar los tres directamente sobre el modelo base produce un resultado incorrecto.
- El campo `base_model_name_or_path` de cada `adapter_config.json` apunta a una ruta del volumen de entrenamiento, no al identificador de Hugging Face; debe interpretarse como el modelo indicado en la tabla de etapas.
- La fusion debe hacerse en fp32 y almacenarse en bf16 para respetar la receta de entrenamiento.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma o contexto; al tratarse de un ajuste para contratos, el riesgo de alucinacion en contenido legal es especialmente relevante y exige revision humana.
- El modelo esta entrenado sobre un dataset especifico de contratos; su rendimiento fuera de ese dominio no esta documentado.
- El repositorio no registra descargas ni likes, y la fecha de creacion es muy reciente, por lo que no existe validacion comunitaria independiente.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial, si bien conviene verificar las condiciones del modelo base original.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/Arotte2/inkling2-mini-rlm-contracts-adapters
- Modelo M3 (tarjeta con evaluacion): https://huggingface.co/Arotte2/inkling2-mini-rlm-contracts
- Dataset SFT: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-sft
- Dataset GRPO ronda 1: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-grpo-r1
- Dataset GRPO ronda 2: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-grpo-r2
- Framework Halo: https://github.com/whitecircle/halo
- Rama de competicion Halo: https://github.com/whitecircle/halo/tree/competition
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

# naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-GGUF

## Resumen

Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-GGUF es una distribucion en formato GGUF del modelo de razonamiento naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning, un fine-tuning sobre la familia Gemma 4 del autor naksyu. El modelo combina la base Gemma 4 E4B con la arquitectura modificada que el autor denomina luna-recursive, que introduce puertas de transicion aprendidas (learned transition gates) y un decodificador de 66 capas. Esta version GGUF esta pensada para ejecucion local mediante un fork especifico de llama.cpp.

El interes tecnico del modelo reside en su arquitectura no estandar: no es un transformer denso al uso, sino una variante con mecanismos de transicion aprendidos que el fork de llama.cpp debe soportar explicitamente. El export preserva tanto las 66 capas del decodificador como las dos puertas de transicion, lo que implica que el modelo no es compatible con llama.cpp upstream ni con la mayoria de runtimes de inferencia convencionales.

La relevancia practica es limitada pero concreta: se trata de un modelo experimental de razonamiento orientado a ejecucion local en cuantizacion Q6_K (9,35 GB), lo que lo situa en el rango de GPUs de consumo con 12-16 GB de VRAM. La ausencia de descargas, likes y de una model card detallada limita la evaluacion reproducible, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | luna-recursive (variante de Gemma 4 con puertas de transicion aprendidas, decodificador de 66 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q6_K |
| Idiomas soportados | no disponible (la model card incluye texto en ingles y coreano, sin declarar idiomas oficiales) |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16: 22,64 GB; Q6_K: 9,35 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura luna-recursive, una modificacion de la familia Gemma 4 que incorpora un decodificador de 66 capas y dos puertas de transicion aprendidas (learned transition gates). Segun la model card, el export GGUF preserva tanto las 66 capas como ambas puertas, lo que confirma que estos componentes son parte integral del grafo computacional y no artefactos de entrenamiento descartables. No se especifica si la arquitectura es un transformer denso modificado, un hibrido con componentes de estado recurrente o una variante MoE; el nombre luna-recursive sugiere componentes de recurrencia, pero no hay documentacion tecnica que lo confirme.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El sufijo Reasoning en el nombre indica un fine-tuning orientado a razonamiento, pero no se detalla la metodologia. La unica innovacion tecnica documentada es la arquitectura luna-recursive con puertas de transicion, que requiere un fork especifico de llama.cpp mantenido por 10kseason para su ejecucion.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta afinado para tareas de razonamiento, segun indica su nombre y el ejemplo de la model card (aritmetica simple con temperatura 0).
- Razonamiento aritmetico basico: el ejemplo oficial muestra una consulta de suma con instruccion de responder solo el numero.
- Generacion de texto general: pipeline declarado como text-generation.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el nombre sugiere razonamiento, pero no hay documentacion de capacidades agenticas).
- Capacidades multilingues: no disponible; la model card esta redactada en ingles y coreano, pero no se declaran idiomas soportados.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Modo single-turn: el ejemplo oficial usa el flag `--single-turn`, lo que sugiere que el modelo esta optimizado o probado para interacciones de un solo turno.

## Casos de uso

- Razonamiento aritmetico y logico local: el modelo puede resolver consultas de calculo simple y problemas de logica en local, como demuestra el ejemplo oficial de suma con temperatura 0 y respuesta numerica directa.
- Experimentacion con arquitecturas no estandar: investigadores interesados en variantes de transformer con puertas de transicion aprendidas pueden usar este GGUF para estudiar el comportamiento de la arquitectura luna-recursive sin necesidad de pesos completos en F16.
- Evaluacion de fine-tunings de razonamiento sobre Gemma 4: el modelo sirve como caso de estudio de como un fine-tuning de razonamiento se comporta en cuantizacion Q6_K frente al checkpoint merged en precision completa.
- Despliegue en estaciones de trabajo con GPU de consumo: con 9,35 GB en Q6_K, cabe en GPUs de 12 GB o mas, lo que permite ejecutar un modelo de 66 capas en hardware asequible para pruebas de concepto.
- Generacion de texto offline y privada: al ejecutarse via llama.cpp local, es adecuado para entornos sin conectividad o con requisitos de privacidad donde no se puede enviar datos a APIs externas.
- Pruebas de compatibilidad de tooling: desarrolladores que mantienen forks de llama.cpp o integraciones de inferencia pueden usar este modelo para validar el soporte de la arquitectura luna-recursive y de las puertas de transicion en sus pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-10,5 GB para Q6_K (pesos de 9,35 GB mas overhead de contexto y KV cache); aproximadamente 23-24 GB para F16 (pesos de 22,64 GB mas overhead).
- GPU recomendadas: RTX 4090 (24 GB) para F16; RTX 3060 12 GB, RTX 4070, RTX 4080 o superiores para Q6_K.
- Cabe en GPU de consumo: si, Q6_K cabe en GPUs con 12 GB o mas de VRAM; F16 requiere 24 GB o mas.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de 10kseason (https://github.com/10kseason/llama.cpp), que soporta la arquitectura luna-recursive. No es compatible con llama.cpp upstream, vLLM, TGI, Ollama ni otros runtimes sin soporte explicito de la arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (arquitectura luna-recursive o fine-tunings de razonamiento sobre Gemma 4 E4B con export GGUF), ni se dispone de datos de rendimiento para establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse la licencia, no se puede garantizar el uso comercial; es imprescindible verificar los terminos del modelo base Gemma 4 y del checkpoint original antes de cualquier despliegue en produccion.
- Compatibilidad restringida: requiere un fork especifico de llama.cpp; no funciona con llama.cpp upstream, Ollama, vLLM ni la mayoria de herramientas estandar, lo que limita su integracion en pipelines existentes.
- Documentacion minima: la model card no detalla datos de entrenamiento, contexto, idiomas ni metodologia de razonamiento, lo que impide evaluar su calidad de forma reproducible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de razonamiento sin benchmarks publicados, no hay evidencia sobre su fiabilidad en tareas complejas.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- Contexto e idiomas desconocidos: no se puede planificar su uso en escenarios que requieran ventanas largas o cobertura multilingue concreta.
- Naturaleza experimental: la arquitectura luna-recursive y las puertas de transicion aprendidas no cuentan con documentacion tecnica publica que permita auditar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-GGUF
- Modelo base (checkpoint original): https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning
- Revision fijada del checkpoint merged: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning/tree/effa21f9428c6e52f24509b7ab8cc00faf4b914e
- Fork de llama.cpp para arquitectura luna-recursive: https://github.com/10kseason/llama.cpp

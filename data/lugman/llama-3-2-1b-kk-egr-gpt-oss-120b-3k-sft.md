# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT

## Resumen

Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT es un ajuste fino (SFT) del modelo Llama 3.2 1B Instruct de Meta, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la version Instruct de la familia Llama 3.2 y ha sido entrenado mediante la libreria Unsloth junto con TRL de Hugging Face, lo que segun el autor permite un entrenamiento aproximadamente dos veces mas rapido que el flujo estandar.

El nombre del repositorio sugiere que el ajuste se ha realizado sobre un conjunto de datos de aproximadamente 3.000 ejemplos (el sufijo "3K-SFT") y que estos podrian haber sido generados o destilados a partir de un modelo mayor, presumiblemente GPT-OSS-120B, aunque la model card no documenta ni el dataset ni el procedimiento de destilacion. Se trata, por tanto, de un modelo pequeno de 1.235.814.400 parametros orientado a generacion de texto conversacional en ingles.

Su relevancia practica es limitada pero concreta: al ser un modelo de 1B de parametros con licencia permisiva, es adecuado para experimentacion rapida, despliegue en hardware modesto y como caso de estudio de pipelines de ajuste fino con Unsloth. No obstante, la ausencia de documentacion tecnica detallada en la model card obliga a tratar sus capacidades con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 1B Instruct, 128K segun el modelo base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 1B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con aproximadamente 1.236 millones de parametros. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) utilizando Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card.

La informacion sobre el proceso de entrenamiento es muy escasa. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni la naturaleza exacta del conjunto "3K". El nombre del repositorio sugiere una destilacion desde GPT-OSS-120B sobre unos 3.000 ejemplos, pero esta hipotesis no esta confirmada por el autor. Tampoco se detallan hiperparametros, semillas ni estrategia de evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a instrucciones simples; el ajuste fino adicional puede haber especializado el comportamiento hacia el estilo del dataset de entrenamiento.
- Capacidad de seguir formatos de chat multi-turno (heredada de Llama 3.2 Instruct).
- Soporte de tool calling: no documentado de forma explicita en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el tamano de 1B limita estas funciones en la practica.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en una GPU de consumo y permite iterar sobre prompts y flujos de chat sin coste de infraestructura elevado.
- Experimentacion academica con tecnicas de ajuste fino: sirve como ejemplo reproducible de pipeline Unsloth + TRL sobre un modelo Llama 3.2 1B.
- Clasificacion y etiquetado de texto ligero: tareas de extraccion de entidades o categorizacion donde la latencia y el coste importan mas que la precision maxima.
- Generacion de respuestas en entornos con recursos limitados: despliegue en CPU o GPU de gama baja para demos y pruebas internas.
- Filtrado y preprocesado de datos: generacion de resumenes cortos o reformateo de texto en pipelines de datos.
- Base para destilacion adicional: punto de partida para ajustes especificos de dominio cuando no se dispone de GPU de gran capacidad.
- Educacion y divulgacion: ejemplo practico de como un modelo de 1B puede adaptarse con pocos miles de ejemplos mediante SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,3-2 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 0,7-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversion a GGUF), Unsloth para ajuste fino.
- Latencia y throughput: no disponibles; al ser un modelo de 1B, el throughput esperado es alto en GPU modernas (cientos de tokens por segundo en A100), pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT | 1,24B | no disponible (base: 128K) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct (Meta) | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente soportado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71B | 8K | Apache 2.0 | Hugging Face |

El modelo de lugman se diferencia del Llama 3.2 1B Instruct original principalmente por el ajuste fino adicional, del que no se conocen metricas. Frente a Qwen2.5-1.5B y SmolLM2-1.7B, ofrece un tamano ligeramente menor pero carece de la documentacion y evaluaciones publicas de estos.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta dataset, hiperparametros ni evaluacion, lo que impide verificar la calidad del ajuste.
- Riesgo elevado de alucinacion, comun en modelos de 1B de parametros.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o ideologicos.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Llama 3.2 y el dataset de destilacion (si proviene de GPT-OSS-120B) no impongan condiciones adicionales.
- El nombre del repositorio sugiere destilacion desde GPT-OSS-120B; si es asi, habria que revisar los terminos de uso del modelo profesor.
- No recomendado para produccion sin una evaluacion propia previa: la falta de benchmarks y de documentacion hace arriesgado su uso en entornos criticos.
- Contexto efectivo no confirmado: aunque el modelo base soporta 128K tokens, el ajuste fino puede haber degradado esta capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo original Llama 3.2 1B Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

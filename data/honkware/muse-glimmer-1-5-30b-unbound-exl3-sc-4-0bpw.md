# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw es una cuantizacion EXL3 de 4,0 bits por peso (receta SC, self-calibrated) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por Honkware mediante la herramienta pack-llama. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 30.000 millones de parametros nominales, orientado a conversacion multimodal y generacion de texto con imagenes como entrada. Esta version reduce el repositorio a 17,8 GB y el uso estimado de VRAM a 12,7 GiB, lo que permite ejecutarlo en GPU de consumo de gama alta.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local de un modelo multimodal de 30B en hardware de 12-16 GB de VRAM, con soporte de decodificacion especulativa DFlash-2 mediante drafters especificos del mismo autor. La cuantizacion esta calibrada con una traza autogenerada (217x2048) y mantiene una degradacion de perplejidad del +1,13 % frente a BF16 en el conjunto wiki2.

La arquitectura interna del modelo base (tipo de atencion, numero de capas, ventana de contexto) no se detalla en la informacion disponible; los metadatos del Hub indican 8.873.384.320 parametros en los pesos almacenados, cifra que no coincide con la denominacion comercial de 30B y que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; la receta de cuantizacion menciona atencion full-attn NoPE y sliding-attn) |
| Parametros totales | 30B nominales segun el nombre del modelo; metadatos del Hub: 8.873.384.320 parametros en los pesos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4,0 bpw (receta SC), codebook mul1, head bits 6, vision tower 6 bits, out-scales yaqa |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La receta de cuantizacion revela que la red contiene bloques de atencion completa sin codificacion posicional rotatoria (full-attn NoPE) y bloques de atencion deslizante (sliding-attn), ademas de capas MLP con proyecciones gate/up y down, y una torre de vision independiente cuantizada a 6 bits. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, datos de entrenamiento, numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion SC (self-calibrated) realizada con pack-llama en modo effort=max sobre ExLlamaV3 1.7.5. La asignacion de bits por grupo de modulos es heterogenea: atencion completa NoPE a 4,89 bpw de media (rango 4-5), atencion deslizante a 4,20 bpw (rango 3,5-5), MLP gate/up a 3,83 bpw (rango 3-5) y MLP down a 4,10 bpw (rango 3,5-5). La calibracion se hizo con una traza autogenerada de 217x2048. El modelo soporta decodificacion especulativa DFlash-2 emparejandolo con drafters assistant del mismo autor en exllamav3 >= 1.7.5 o TabbyAPI.

## Capacidades

- Generacion de texto conversacional multi-turno con entrada de imagenes (pipeline image-text-to-text).
- Comprension de imagenes y respuesta en lenguaje natural sobre el contenido visual.
- Razonamiento y generacion de texto general (capacidades inferidas de la categoria del modelo base; no se detallan en la informacion disponible).
- Soporte de decodificacion especulativa DFlash-2 con drafters dedicados (aceleracion de inferencia).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 12,7 GiB de VRAM estimados, el modelo puede ejecutarse en una GPU de consumo de 16 GB (por ejemplo, RTX 4080/4090 o similar) mediante TabbyAPI o text-generation-webui, ofreciendo un endpoint compatible con OpenAI para consultas sobre imagenes sin depender de la nube.
- Analisis de capturas y documentos escaneados: el pipeline image-text-to-text permite extraer y resumir informacion de imagenes en flujos internos donde no se pueden enviar datos a servicios externos, gracias a que la licencia apache-2.0 no impone restricciones adicionales.
- Prototipado de aplicaciones de vision-lenguaje: la API Python de ExLlamaV3 permite integrar el modelo en pipelines propios para experimentar con preguntas y respuestas sobre imagenes antes de escalar a modelos mayores.
- Servidor de chat local con clientes OpenAI: TabbyAPI expone un servidor HTTP compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar a este modelo sin cambios de codigo, usando el formato EXL3 de 4,0 bpw.
- Aceleracion de inferencia en produccion local: combinando el modelo con un drafter assistant EXL3 de 1,7 GB (4,0 bpw) o 2,4 GB (6,0 bpw) en exllamav3 >= 1.7.5, se reduce la latencia por token mediante decodificacion especulativa DFlash-2 en GPUs de 16-24 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas qbench (KL y perplejidad frente a BF16) que permiten a investigadores medir el impacto de la cuantizacion SC frente a la receta estandar de 4,0 bpw antes de decidir el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion medidas con qbench frente a BF16:

| Suite | med KL | mean KL | p90 KL | p99 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| wiki2 (32x2048) | 0,0055 | 0,0160 | 0,0309 | 0,1960 | 6,59 | +1,13 % |
| wiki2_long (8x4096) | 0,0050 | 0,0151 | 0,0288 | 0,1852 | 6,16 | +1,24 % |
| self-gen (20k) | 0,0018 | 0,0122 | 0,0306 | 0,1480 | 1,63 | +1,08 % |

Referencia BF16 en wiki2: PPL 6,51. Comparativa con la receta estandar de 4,0 bpw del mismo autor: KL wiki2 0,0106 y PPL 6,55 (+0,60 %) frente a 0,0160 y 6,59 (+1,13 %) de esta version SC.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,7 GiB segun la model card (tamano del repositorio 17,8 GB).
- GPU recomendadas: GPUs de 16 GB o mas para el modelo principal; los drafters DFlash-2 estan pensados para GPUs de 12-16 GB (drafter de 3,0 bpw, 1,4 GB), 16 GB (4,0 bpw, 1,7 GB), 24-32 GB (8,0 bpw, 3,0 GB) y el drafter de 6,0 bpw (2,4 GB) como opcion por defecto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en 12 GB el margen es muy ajustado dado el uso de 12,7 GiB solo para los pesos.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (cargador ExLlamaV3) y la API Python directa de ExLlamaV3; requiere exllamav3 >= 1.7.5 para decodificacion especulativa.
- Latencia y throughput: no disponibles; la model card solo indica que el drafter de 6,0 bpw iguala la tasa de aceptacion de BF16 con menos de la mitad de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw (este) | 30B nominales | no disponible | EXL3, 4,0 bpw SC, 17,8 GB | apache-2.0 | KL wiki2 0,0160, PPL 6,59 (+1,13 %) |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw | 30B nominales | no disponible | EXL3, 4,0 bpw estandar, 17,8 GB | apache-2.0 | KL wiki2 0,0106, PPL 6,55 (+0,60 %) |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B nominales | no disponible | BF16 (referencia) | apache-2.0 | PPL wiki2 6,51; requiere mas VRAM |
| Muse-Glimmer-1.5-30B-assistant (drafters) | no disponible | no disponible | EXL3 3,0-8,0 bpw, 1,4-3,0 GB | no disponible | Drafters DFlash-2, no modelos autonomos |

No se dispone de informacion sobre otros modelos de la misma categoria (vision-lenguaje de 30B) para una comparativa externa.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bpw introduce una degradacion medible: +1,13 % de perplejidad en wiki2 y KL medio de 0,0160 frente a BF16; en tareas sensibles puede ser preferible la receta estandar de 4,0 bpw (+0,60 %) o un bpw mayor.
- La receta SC muestra peor KL en wiki2 (0,0160) que la receta estandar (0,0106), aunque mejora en self-gen (0,0122 frente a 0,0162); la eleccion depende del dominio de uso.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana concreta sin consultar el repositorio del modelo base.
- El modelo requiere la libreria exllamav3 y no es compatible con llama.cpp, Ollama ni TGI; el despliegue esta limitado al ecosistema ExLlamaV3/TabbyAPI/text-generation-webui.
- La licencia apache-2.0 se hereda del modelo base y la cuantizacion no anade restricciones, pero debe verificarse el repositorio upstream para condiciones adicionales de uso.
- Los metadatos del Hub indican 8.873.384.320 parametros en los pesos, en contradiccion con la denominacion de 30B; conviene validar el tamano real antes de planificar recursos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Cuantizacion estandar 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui

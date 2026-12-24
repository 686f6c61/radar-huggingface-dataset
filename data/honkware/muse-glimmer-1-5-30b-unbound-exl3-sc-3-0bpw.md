# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,0 bits por peso del modelo nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware con la herramienta pack-llama. El modelo base es un modelo multimodal de generacion de texto a partir de imagen y texto (pipeline image-text-to-text), y esta cuantizacion reduce su huella a 14,6 GB (9,7 GiB de VRAM) para permitir su despliegue en GPUs de consumo y estaciones de trabajo con 12-16 GB de memoria.

La cuantizacion emplea una receta "self-calibrated + probe-allocated" (SC/P) con asignacion de escalas de dos caras (YAQA) y mezcla de calibracion 85/15 entre datos generales y autogenerados, orientada a minimizar la deriva en dominios de chat. Frente a la referencia BF16, el build de 3,0 bpw presenta una perplexidad de 6,81 en wiki2 (+4,54 %) y de 1,68 en self-gen (+3,95 %), con una divergencia KL de 0,0583 y 0,0439 respectivamente.

Su relevancia actual reside en que ofrece una via practica para ejecutar un modelo de 30B con vision en hardware modesto mediante ExLlamaV3, con soporte de decodificacion especulativa (DFlash-2) y servidores compatibles con la API de OpenAI como TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; la cuantizacion es EXL3) |
| Parametros totales | 7.299.373.440 (segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (H6), con escalas de dos caras YAQA |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. La model card de esta cuantizacion no detalla esos aspectos.

La innovacion tecnica documentada corresponde al proceso de cuantizacion: Honkware aplica pack-llama con escalas de dos caras (YAQA), parametros `--out_scales auto -hreg 0.10` y `-ks 0.5 -mink 2 -maxk 5`, bajo una receta SC/P que combina un 85 % de datos generales y un 15 % de datos autogenerados, con asignacion de sondas (probe allocation) para reducir la deriva en el dominio de chat. La evaluacion se realiza con `qbench` frente a la referencia BF16, midiendo KL y perplexidad en wiki2 (32x2048) y en una traza self-gen.

## Capacidades

- Generacion de texto conversacional con soporte de entrada multimodal (image-text-to-text).
- Capacidad de vision derivada del modelo base, segun el pipeline declarado en el Hub.
- Decodificacion especulativa mediante drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI.
- Servido mediante API compatible con OpenAI a traves de TabbyAPI.
- Integracion directa en Python con la API de ExLlamaV3.
- No se dispone de informacion sobre tool calling, razonamiento multi-paso, capacidades de agente o modo de pensamiento.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede procesar imagenes acompanadas de texto en entornos sin conexion, con un consumo de 9,7 GiB de VRAM que cabe en GPUs de 12-16 GB.
- Servidor compatible con OpenAI para prototipado de aplicaciones: mediante TabbyAPI se expone un endpoint HTTP que permite sustituir llamadas a OpenAI en clientes existentes sin cambios de codigo.
- Analisis de documentos con imagenes en estaciones de trabajo: capturas de pantalla, diagramas o fotografias pueden acompanar las consultas en flujos de extraccion y resumen.
- Experimentacion en investigacion de cuantizacion: el modelo sirve como referencia practica para comparar recetas SC/P frente a cuantizaciones estandar a 4,0 bpw.
- Despliegue en pipelines de generacion de texto acelerada: con un drafter DFlash-2 de 1,4-2,4 GB se reduce la latencia en GPUs de 12-24 GB.
- Chat local integrado en interfaces web: text-generation-webui con el loader ExLlamaV3 permite uso interactivo sin infraestructura en la nube.
- Evaluacion de deriva de cuantizacion: los datos de KL y perplexidad publicados permiten validar el impacto de la cuantizacion a 3 bits en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K. La model card unicamente reporta metricas de fidelidad de la cuantizacion frente a BF16:

| Build | Huella | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---|---|---|---|---|
| Standard 4.0 bpw | 17,8 GB (12,7 GiB) | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC 2.5 bpw | 13,0 GB (8,3 GiB) | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3.0 bpw (este) | 14,6 GB (9,7 GiB) | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 4.0 bpw | 17,8 GB (12,7 GiB) | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |
| SC 4.0 bpw H5 | 17,6 GB (12,5 GiB) | 0,0158 | 6,58 (+1,04 %) | 0,0118 | 1,63 (+1,12 %) |

Referencia BF16: wiki2 PPL 6,51 y self-gen PPL 1,61.

## Requisitos de hardware

- VRAM estimada: 9,7 GiB para los pesos del modelo, sin contar la cache KV.
- GPUs objetivo segun la model card: 12-16 GB para ejecucion con drafter DFlash-2 de 3,0 bpw; 16 GB con drafter de 4,0 bpw; 16-24 GB con drafter de 6,0 bpw.
- Compatible con GPUs de consumo de 12-16 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti o RTX 4080/4090 con margen para contexto).
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3.
- Decodificacion especulativa disponible con drafters DFlash-2 en exllamav3 >= 1.7.5: 3,0 bpw (1,4 GB), 4,0 bpw (1,7 GB) y 6,0 bpw (2,4 GB, recomendado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / bpw | Huella | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (BF16) | Safetensors | No disponible | No disponible | Referencia (PPL 6,51 wiki2) | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw (Standard) | EXL3 4,0 bpw | 17,8 GB | No disponible | KL 0,0096 wiki2 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw | EXL3 4,0 bpw | 17,8 GB | No disponible | KL 0,0149 wiki2 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw (este) | EXL3 3,0 bpw | 14,6 GB | No disponible | KL 0,0583 wiki2 | Apache-2.0 |

No se dispone de informacion sobre modelos alternativos de terceros comparables en la busqueda realizada; la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bits introduce una perdida medible respecto a BF16: +4,54 % de perplexidad en wiki2 y +3,95 % en self-gen, con KL de 0,0583 y 0,0439.
- El build Standard a 4,0 bpw presenta una fidelidad sustancialmente mejor (KL 0,0096 en wiki2) a cambio de 3,2 GB adicionales de huella; si la calidad es prioritaria, conviene considerar esa variante.
- La cuantizacion esta optimizada para el dominio self-gen y chat; el comportamiento en otros dominios puede degradarse mas de lo que indican las metricas publicadas.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base conserva su propia licencia y condiciones.
- Requiere ExLlamaV3 o TabbyAPI; no es compatible con llama.cpp, Ollama ni vLLM.
- La model card declara `inference: false` en los metadatos, por lo que la carga requiere los loaders mencionados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La discrepancia entre el nombre (30B) y los parametros declarados en el Hub (7.299.373.440) no esta aclarada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variante SC 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante SC 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante SC 4.0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Variante Standard 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui

# Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.5bpw es una cuantizacion en formato EXL3 de 3,5 bits por peso (esquema H8) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 18 de diciembre de 2026. El modelo base es un vision-language de 30.000 millones de parametros nominales orientado a tareas image-text-to-text, y esta version comprimida reduce el peso en disco a 16,5 GB con un requisito estimado de 11,5 GiB de VRAM, lo que permite ejecutarlo en GPUs de consumo de 24 GB.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue local para un modelo de 30B con vision a un coste de memoria propio de un modelo de 8B: los metadatos del Hub declaran 8.255.388.032 parametros de pesos completos, coherentes con un empaquetado agresivo a 3,5 bpw. La cuantizacion se ha generado con la herramienta pack-llama empleando asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para inferencia con ExLlamaV3 (>= 1.7.6) y TabbyAPI, con soporte de decodificacion especulativa mediante los drafters DFlash-2 del mismo autor. No se dispone de informacion sobre arquitectura interna, longitud de contexto, idiomas soportados ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible); modelo multimodal vision-language |
| Parametros totales | 30B nominales (modelo base); 8.255.388.032 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,5 bpw (H8); la coleccion del autor incluye variantes de 2,5, 3,0, 3,25, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

Datos adicionales de despliegue: tamano del repositorio 16,5 GB; huella estimada en VRAM 11,5 GiB; pipeline image-text-to-text; inferencia no soportada en el Hub (`inference: false`).

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas, mecanismo de fusion vision-lenguaje ni datos de entrenamiento). Los metadatos unicamente indican que se trata de un modelo multimodal de tipo image-text-to-text etiquetado como `muse_glimmer`, con 30B de parametros nominales y 8.255.388.032 parametros de pesos completos.

Lo que si esta documentado es el proceso de cuantizacion. La build EXL3 a 3,5 bpw (H8) se genero con pack-llama aplicando asignacion de bits sensible a la sensibilidad por capa y un pulido posterior a la cuantizacion. El autor reporta metricas de fidelidad frente a la referencia BF16: divergencia KL de 0,0187 y perplejidad de 6,65 (+1,32%) en el conjunto general `wiki2` (32x2048 sin plantilla, referencia 6,56), y KL de 0,0334 con perplejidad 1,59 (+2,97%) en el conjunto in-domain `self-gen` (referencia 1,55). Estas cifras sitúan la perdida de calidad en torno al 1,3% de perplejidad en dominio general, un compromiso favorable frente a builds mas agresivas como 2,5 bpw (+4,98%) o 3,0 bpw (+2,38%).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Procesamiento de imagenes junto con texto: el modelo base y los tags incluyen `vision`, y la build mantiene la modalidad de entrada imagen + texto.
- Razonamiento y generacion de codigo: capacidad esperable en un modelo de 30B de la familia, aunque no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Decodificacion especulativa: compatible con drafters DFlash-2 del mismo autor para acelerar la generacion (por ejemplo, drafter de 2,8 bpw de 1,3 GB, con tasas de aceptacion reportadas alrededor de 4,13 tokens por paso en modo greedy).
- Modo thinking y capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas de pantalla, facturas o fotos de producto, combinando comprension de imagen y generacion de texto en un unico endpoint con 11,5 GiB de VRAM, lo que abarata el despliegue on-premise frente a un 30B en BF16.
- Analisis documental y extraccion de datos: procesamiento de formularios, tickets o documentos escaneados para extraer campos estructurados, ejecutable en una unica RTX 4090 o A6000 sin necesidad de infraestructura de centro de datos.
- Asistentes de accesibilidad: descripcion automatica de imagenes y generacion de respuestas en lenguaje natural sobre contenido visual, con latencia reducida gracias a la decodificacion especulativa con drafters DFlash-2.
- Clasificacion y moderacion de contenido visual: etiquetado de imagenes subidas por usuarios con justificacion textual, integrable en pipelines de moderacion que requieran baja latencia y coste contenido.
- Prototipado de agentes visuales en local: desarrollo y evaluacion de flujos multi-turno con entrada de imagen antes de migrar a despliegues mayores, aprovechando que el modelo cabe en GPUs de consumo.
- Generacion asistida en entornos con presupuesto de memoria limitado: sustitucion de un 30B en BF16 (que requeriria mas de 60 GB) por una build de 16,5 GB en disco cuando se dispone de una sola GPU de 24 GB.
- Evaluacion comparativa de cuantizaciones: uso de esta build como referencia intermedia (3,5 bpw) en estudios de degradacion por cuantizacion, dado que el autor publica la curva completa de 2,5 a 6,0 bpw con metricas KL y perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Unicamente se proporcionan metricas de fidelidad de la cuantizacion frente a la referencia BF16, evaluadas con ExLlamaV3 `qbench`.

| Metrica | Referencia BF16 | 3,5 bpw (H8) | Variacion |
|---|---|---|---|
| Perplejidad general (`wiki2`, 32x2048) | 6,56 | 6,65 | +1,32% |
| KL general (`wiki2`) | 0 | 0,0187 | no aplica |
| Perplejidad in-domain (`self-gen`) | 1,55 | 1,59 | +2,97% |
| KL in-domain (`self-gen`) | 0 | 0,0334 | no aplica |

Comparativa de builds de la misma familia (metricas del autor):

| Build | Huella | VRAM | PPL general (delta) | PPL in-domain (delta) |
|---|---|---|---|---|
| 2,5 bpw (H6) | 13,1 GB | 8,3 GiB | 6,89 (+4,98%) | 1,75 (+12,99%) |
| 3,0 bpw (H6) | 14,6 GB | 9,7 GiB | 6,72 (+2,38%) | 1,64 (+5,95%) |
| 3,25 bpw (H6) | 15,4 GB | 10,5 GiB | 6,71 (+2,17%) | 1,63 (+5,32%) |
| 3,5 bpw (H8) | 16,5 GB | 11,5 GiB | 6,65 (+1,32%) | 1,59 (+2,97%) |
| 4,0 bpw (H8) | 18,1 GB | 13,0 GiB | 6,61 (+0,69%) | 1,53 (-1,44%) |
| 4,5 bpw (H6) | 19,3 GB | 14,1 GiB | 6,60 (+0,48%) | 1,57 (+1,55%) |
| 5,0 bpw (H6) | 20,9 GB | 15,6 GiB | 6,58 (+0,22%) | 1,56 (+0,73%) |
| 6,0 bpw (H6) | 24,1 GB | 18,5 GiB | 6,57 (+0,09%) | 1,55 (+0,14%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,5 GiB para la build de 3,5 bpw segun el autor, sin contar el espacio adicional para la cache KV, que dependera de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM; encajan con holgura RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A6000 (48 GB) y A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 4080 de 16 GB (esta ultima con margen ajustado para cache KV). En GPUs de 12 GB no cabe la build de 3,5 bpw; seria necesario bajar a 2,5 bpw (8,3 GiB) o 3,0 bpw (9,7 GiB).
- Opciones de despliegue: ExLlamaV3 (>= 1.7.6) y TabbyAPI como servidores principales; al ser un formato EXL3 propietario de ExLlamaV3, no es compatible con llama.cpp, Ollama ni vLLM sin reconversion.
- Decodificacion especulativa: soportada con drafters DFlash-2 de Honkware (por ejemplo, drafter de 2,8 bpw con 1,3 GB de tamano), configurable como `draft_model` en ExLlamaV3 >= 1.7.6 o TabbyAPI. El autor reporta alrededor de 4,13 tokens aceptados por paso en modo greedy, lo que se traduce en aceleracion proporcional.
- Latencia y throughput estimados: no disponibles de forma explicita en la informacion proporcionada; dependen de la GPU y del uso de drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-3.5bpw (esta build) | 30B nominales / 8,26B en pesos empaquetados | no disponible | PPL general 6,65 (+1,32% vs BF16) | Apache 2.0 | Hugging Face, requiere ExLlamaV3 |
| Muse-Glimmer-1.5-30B-exl3-5.0bpw | 30B nominales | no disponible | PPL general 6,58 (+0,22% vs BF16) | Apache 2.0 | Hugging Face, 20,9 GB |
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | 30B nominales | no disponible | PPL general 6,89 (+4,98% vs BF16) | Apache 2.0 | Hugging Face, 13,1 GB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | Referencia (PPL 6,56) | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las distintas builds de la misma familia.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce una degradacion medible: +1,32% de perplejidad en dominio general y +2,97% en dominio in-domain, con divergencia KL de 0,0187 y 0,0334 respectivamente. En tareas sensibles a precision (matematicas, codigo, generacion larga) la degradacion puede ser mayor que la reflejada por la perplejidad.
- El formato EXL3 solo es compatible con ExLlamaV3 (>= 1.7.6) y TabbyAPI; no funciona con llama.cpp, Ollama, vLLM ni TensorRT-LLM, lo que restringe las opciones de despliegue y obliga a disponer de GPU.
- No se ha documentado la longitud de contexto del modelo base, dato critico para dimensionar la cache KV y para decidir si admite casos de uso de contexto largo.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento en dominios no ingleses; se recomienda evaluar antes de un uso en produccion multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible, especialmente en tareas de descripcion de imagenes y extraccion de datos, donde los modelos vision-language tienden a inventar detalles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento subyacentes pueden tener condiciones adicionales no recogidas en la model card; conviene revisar la ficha del modelo base.
- La model card declara `inference: false`, por lo que la inferencia no esta soportada en la infraestructura del Hub y debe ejecutarse en hardware propio.
- Las metricas de calidad reportadas son responsabilidad del autor de la cuantizacion (Honkware) y no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (self-calibrated): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Build de 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Build de 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Build de 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Build de 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Build de 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Build de 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Build de 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw

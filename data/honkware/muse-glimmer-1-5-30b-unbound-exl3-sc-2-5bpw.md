# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw es una version cuantizada en formato EXL3 (ExLlamaV3) del modelo multimodal `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, publicada por Honkware con una tasa efectiva de 2.5 bits por peso (variante SC, self-calibrated con asignacion por sondas). El pipeline declarado es image-text-to-text, es decir, un modelo de vision-lenguaje conversacional que acepta imagenes y texto como entrada. La cuantizacion reduce el peso del checkpoint a 13,0 GB (8,3 GiB de VRAM en el propio build), lo que permite ejecutar un modelo de la familia de 30B en tarjetas graficas de consumo de gama alta.

El modelo base es de tipo `muse_glimmer`, una arquitectura de la que no se publican detalles en la informacion disponible. El checkpoint cuantizado se ha generado con la herramienta `pack-llama` del propio autor, empleando una mezcla de calibracion auto-generada en proporcion 85/15 y YAQA de doble cara. La relevancia actual radica en que ofrece una alternativa de muy baja huella de memoria para inferencia local de un VLM de 30B, con metricas de deriva (KL y perplejidad) medidas frente a la referencia BF16 en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`muse_glimmer`, tipo exacto no disponible) |
| Parametros totales | ~30B nominales (6.514.391.424 parametros reportados en metadatos del Hub; no disponibles los totales sin cuantizar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2.5 bpw (variante SC, H6); en la coleccion del autor tambien 3.0, 3.5 y 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3), repo de 13,1 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. Se genera a partir de `nokeepai/Muse-Glimmer-1.5-30B-Unbound` mediante EXL3 con `pack-llama`, aplicando una asignacion de bits por capa basada en sondas (probe-allocated) y calibracion self-gen al 85/15. El formato H6 se refiere al esquema de empaquetado de pesos propio de ExLlamaV3. La arquitectura subyacente es de tipo `muse_glimmer` con capacidad de vision, segun los tags del repositorio; no se proporcionan parametros de atencion, capas ni datos de preentrenamiento del modelo original en la informacion disponible.

Las metricas de calidad del proceso de cuantizacion se miden frente a BF16 sin plantilla en `wiki2` (32x2048, perplejidad de referencia 6,51) y en trazas `self-gen` (perplejidad de referencia 1,61). Para el build de 2,5 bpw SC, la deriva general es KL 0,1214 y perplejidad 7,17 (+9,99 %), y la derivada en dominio es KL 0,0971 y perplejidad 1,78 (+10,06 %).

## Capacidades

- Generacion de conversacion multimodal image-text-to-text (pipeline declarado).
- Vision: procesamiento de imagenes combinadas con texto segun el tag `vision`.
- Conversacion multi-turno (tag `conversational`).
- Capacidades de razonamiento y codigo: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking (etiquetas think): no disponible.

## Casos de uso

- Asistencia visual en escritorio o portatil con GPU de 8-12 GB: el checkpoint ocupa 8,3 GiB en VRAM, por lo que puede cargarse en una RTX 4070/4080 y responder a consultas sobre imagenes localmente sin conexion.
- Prototipado rapido de aplicaciones VLM: la cuantizacion a 2,5 bpw reduce la huella en disco a 13 GB y el tiempo de carga, lo que acelera iteraciones en entornos de desarrollo con presupuesto de memoria limitado.
- Analisis de capturas y documentos escaneados en pipelines internos: el modelo acepta entradas imagen+texto y puede extraer informacion descriptiva en entornos donde no se permite enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye curvas de KL y perplejidad frente a BF16, utiles para decidir entre 2,5 y 3,5 bpw segun tolerancia al error.
- Inferencia de baja latencia con ExLlamaV3: al estar en formato EXL3 nativo, se integra con el motor de ExLlamaV3, pensado para decodificacion rapida en GPUs de consumo.
- Experimentacion academica con modelos de ~30B: permite estudiar comportamiento de modelos grandes en hardware modesto, a costa de una deriva medible (+9,99 % de PPL general en este build).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son metricas de deriva de cuantizacion frente a BF16:

| Build | Huella | KL (wiki2) | PPL wiki2 (Δ) | KL (self-gen) | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| Standard 2.5 bpw H5 | 12,9 GB / 8,1 GiB | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| Standard 3.0 bpw H5 | 14,5 GB / 9,6 GiB | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| Standard 4.0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC 2.5 bpw H6 (este) | 13,0 GB / 8,3 GiB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3.0 bpw H6 | 14,6 GB / 9,7 GiB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 3.5 bpw H6 | 16,2 GB / 11,2 GiB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| SC 4.0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |

Referencia BF16: PPL wiki2 6,51; PPL self-gen 1,61. Medido con `qbench`.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,3 GiB solo para pesos segun la model card; hay que anadir cache KV y overhead del runtime, por lo que en la practica se recomienda al menos 12 GB.
- GPU recomendadas: RTX 3090/4080/4090 (24 GB o 16 GB) para contextos largos y margen; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas; en 8 GB es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: motor ExLlamaV3 (`exllamav3`), descarga via `huggingface_hub`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para el formato EXL3 en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Muse-Glimmer 1.5 30B Unbound exl3 SC 2.5 bpw) | ~30B nominales | no disponible | PPL wiki2 7,17 (+9,99 % vs BF16) | Apache 2.0 | Hugging Face |
| Honkware SC 3.5 bpw | ~30B nominales | no disponible | PPL wiki2 6,63 (+1,80 %) | Apache 2.0 | Hugging Face |
| Honkware Standard 2.5 bpw H5 | ~30B nominales | no disponible | PPL wiki2 6,87 (+5,40 %) | Apache 2.0 | Hugging Face |
| Modelo base `nokeepai/Muse-Glimmer-1.5-30B-Unbound` | ~30B | no disponible | referencia BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva de cuantizacion notable: en este build de 2,5 bpw SC la perplejidad en wiki2 empeora un +9,99 % respecto a BF16; si la calidad es critica, el autor ofrece builds de 3,5 o 4,0 bpw con menor deriva.
- La variante SC prioriza el dominio self-gen (chat) frente al modelo general; su deriva en wiki2 es mayor que la del build Standard de 2,5 bpw.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se recomienda validar en el dominio concreto de uso.
- El campo `inference: false` en la model card indica que no es ejecutable mediante la Inference API de Hugging Face; requiere runtime local con ExLlamaV3.
- Idiomas soportados y contexto maximo no estan documentados, lo que limita su uso en aplicaciones multilingues sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el estado y los terminos del modelo base no se detallan aqui.
- Este checkpoint es una cuantizacion de terceros (Honkware) no verificada oficialmente por el autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2

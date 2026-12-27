# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5 es una cuantización EXL3 en 4,0 bits por peso (bpw) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por el usuario Honkware con la herramienta pack-llama sobre el motor de inferencia ExLlamaV3. El modelo original es un modelo de vision-lenguaje de la familia Muse-Glimmer 1.5 (etiquetado como 30B en el nombre), orientado a tareas image-text-to-text y conversacionales.

La relevancia de esta build concreta reside en la metodología de cuantización: se trata de una variante "Self-Calibrated" con asignación por sondas (SC/P), calibrada con una mezcla 85/15 de generación propia y datos generales, y evaluada con cuantización bidireccional YAQA. Según la model card, reduce la deriva en dominio (self-gen) hasta una KL de 0,0118 y un incremento de perplejidad del 1,12 % frente al modelo BF16 de referencia, con una huella de 17,6 GB (12,5 GiB) que permite ejecutarlo en GPUs de consumo de gama alta.

El paquete está pensado exclusivamente para inferencia con EXL3/exllamav3; no incluye pesos en otros formatos ni documentación sobre entrenamiento, idiomas o benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text de la familia Muse-Glimmer; no se detalla el tipo de transformer) |
| Parametros totales | 30B nominales segun el nombre del modelo; 8.788.134.272 parametros en los metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 4,0 bits por peso (variante SC/P, formato H5); el autor publica variantes de 2,5, 3,0, 3,5 y 4,0 bpw en formatos H5 y H6 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizado en EXL3 (exllamav3); tamano del repositorio 17,6 GB |

## Arquitectura y entrenamiento

La informacion disponible solo describe el proceso de cuantizacion, no la arquitectura ni el entrenamiento del modelo base. El modelo original es nokeepai/Muse-Glimmer-1.5-30B-Unbound, un checkpoint multimodal con pipeline image-text-to-text. Esta build aplica cuantizacion EXL3 a 4,0 bpw con pack-llama, usando una mezcla de calibracion autogenerada al 85 % y general al 15 %, y cuantizacion YAQA bilateral completa. La variante SC/P prioriza minimizar la deriva en conversaciones generadas por el propio modelo frente a la variante Standard, que optimiza la perplejidad general sobre wiki2.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline: conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text, vision).
- Inferencia con el motor ExLlamaV3 (formato EXL3).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multilingues ni idiomas concretos.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto como entrada, por lo que puede usarse para describir, resumir o responder preguntas sobre imagenes en un despliegue privado con ExLlamaV3.
- Chat conversacional con imagenes en GPU de consumo: con 12,5 GiB de huella, cabe en GPUs de 16 GB o 24 GB y permite dialogos con contexto visual sin depender de APIs externas.
- Prototipado de aplicaciones image-text-to-text: al estar en formato EXL3, se integra directamente en el runtime exllamav3 para pruebas rapidas antes de pasar a un modelo mayor.
- Evaluacion de tecnicas de cuantizacion: la model card compara sistematicamente variantes SC/P y Standard con metricas KL y PPL, lo que permite usar esta build como referencia para estudios de compresion.
- Despliegue en entornos con licencia permisiva: bajo Apache 2.0, puede incorporarse a productos comerciales o internos siempre que se respete la licencia del modelo base.
- Servicio de generacion multimodal de baja latencia en una sola GPU: el formato H5 con 4,0 bpw reduce el ancho de banda de memoria frente a BF16, lo que favorece el throughput en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de cuantizacion frente a BF16 (medidas con qbench):

| Build | Huella | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|
| SC 2,5 bpw H6 | 13,0 GB / 8,3 GiB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3,0 bpw H6 | 14,6 GB / 9,7 GiB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 3,5 bpw H6 | 16,2 GB / 11,2 GiB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| SC 4,0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |
| **SC 4,0 bpw H5 (este)** | **17,6 GB / 12,5 GiB** | **0,0158** | **6,58 (+1,04 %)** | **0,0118** | **1,63 (+1,12 %)** |
| Standard 4,0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |

Referencias BF16: wiki2 PPL 6,51 (32x2048, sin plantilla) y self-gen PPL 1,61.

## Requisitos de hardware

- VRAM estimada: 12,5 GiB segun la model card para los pesos en EXL3 4,0 bpw; habria que sumar memoria adicional para contexto KV y descargas si no se usa caché de atencion.
- GPUs recomendadas: no se especifica ninguna; por tamano, encaja en GPUs de 16 GB o 24 GB (RTX 4080, RTX 4090, RTX 3090) y en aceleradores de centro de datos (A100, H100) si se requiere mas contexto o concurrencia.
- GPU de consumo: si, siempre que disponga de al menos ~13-14 GiB libres para pesos mas contexto.
- Opciones de despliegue: ExLlamaV3 (exllamav3) es el unico runtime compatible indicado; no se ofrece GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables de la misma familia ni de otras cuantizaciones de terceros.

| Modelo | Tamano/parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5 | 30B nominales (8,79B en metadatos) | No disponible | Apache 2.0 | EXL3 4,0 bpw | Esta build, 17,6 GB |
| Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw (Standard H6) | Mismo base | No disponible | Apache 2.0 | EXL3 4,0 bpw | Mejor PPL general (0,51 % delta), peor en dominio (1,49 % delta) |
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw | Mismo base | No disponible | Apache 2.0 | EXL3 3,5 bpw | 16,2 GB, 1,80 % delta en wiki2 y 2,14 % en self-gen |
| Modelos generales image-text-to-text de ~30B | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos del modelo base; deben evaluarse directamente con el checkpoint original.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad multimodal para esta build.
- Contexto, idiomas y capacidades exactas no estan documentados; la ficha no puede confirmar la ventana de contexto efectiva.
- La cuantizacion a 4,0 bpw introduce un incremento de perplejidad del 1,04 % en wiki2 y del 1,12 % en self-gen respecto a BF16; para tareas sensibles puede ser preferible el modelo original.
- La licencia Apache 2.0 se aplica a esta cuantizacion, pero conviene verificar que el modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound tiene la misma licencia y no impone restricciones adicionales.
- No hay soporte para otros formatos de pesos: no se puede usar en llama.cpp, Ollama, vLLM o TGI sin reconversion.
- Solo hay 128 descargas y 0 likes en el momento de la ficha; el modelo es muy reciente (creado el 23 de diciembre de 2026) y no tiene validacion comunitaria.
- Los parametros del nombre (30B) no coinciden con los metadatos del Hub (8.788.134.272); conviene confirmar el tamano real antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio pack-llama: https://github.com/Honkware/pack-llama

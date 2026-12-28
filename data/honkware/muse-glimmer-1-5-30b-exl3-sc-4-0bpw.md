# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw es una cuantizacion de 4 bits por peso (4.0 bpw, configuracion H6) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 20 de diciembre de 2026. El modelo base es un modelo de vision-lenguaje de la familia Muse-Glimmer de meta-models, disenado para tareas de imagen-texto-a-texto y conversacion multimodal. La cuantizacion emplea el formato EXL3 de ExLlamaV3 con calibracion automatica ("self-calibrated", SC) sobre las propias salidas del modelo.

El objetivo de esta ficha es evaluar una version cuantizada lista para inferencia en GPUs de consumo y profesionales con ExLlamaV3 o TabbyAPI. El repositorio ocupa 17,8 GB y requiere aproximadamente 12,7 GiB de VRAM para el modelo, lo que lo hace viable en tarjetas de 16 GB o superiores con margen para el contexto.

La relevancia practica esta en que permite ejecutar un modelo de 30.000 millones de parametros (8.875.407.744 parametros segun los metadatos del Hub, lo que sugiere un modelo compactado o con pesos compartidos) en local con una perdida de perplejidad medida del 0,97 % frente a la referencia en BF16, un compromiso muy favorable para despliegues en produccion con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de vision-lenguaje; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | 8.875.407.744 (metadatos del Hub); denominacion comercial 30B |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-SC a 4.0 bpw (configuracion H6); familia completa disponible de 2.0 a 6.0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible sobre la arquitectura del modelo base es limitada. Los metadatos indican que se trata de un modelo de la familia Muse-Glimmer orientado a imagen-texto-a-texto, con capacidades de vision, y que la cuantizacion utiliza el formato EXL3 de ExLlamaV3. No se especifica si el transformer es denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion.

En cuanto a la cuantizacion, el autor aplica un procedimiento de calibracion automatica con su herramienta pack-llama, que realiza una asignacion de bits sensible a la sensibilidad del modelo ("sensitivity-aware bit allocation"). La calibracion se hace sobre las propias salidas generadas por el modelo (self-gen), lo que el autor presenta como especialmente adecuado para tareas en dominio. La configuracion H6 corresponde a 4.0 bits por peso. El autor informa de una perdida de perplejidad del 0,97 % en el conjunto general `wiki2` (perplejidad 6,63 frente a 6,56 en BF16) y del 1,12 % en el conjunto en dominio `self-gen` (1,56 frente a 1,55), con una divergencia KL de 0,0151 en el primero y 0,0127 en el segundo. No se ha publicado informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes como entrada junto con texto y genera respuestas textuales.
- Generacion de texto conversacional en formato de chat ("conversational" en los tags).
- Cuantizacion optimizada para inferencia con ExLlamaV3 (implementacion en GPU con kernels especificos para EXL3).
- Compatibilidad con decodificacion especulativa mediante los drafters DFlash-2 del mismo autor (tamanos de 1,3 a 1,6 GB, con tasas de aceptacion de aceptacion tau de 4,11 a 4,13 segmentos, entre el 97,9 % y el 100,3 % respecto a BF16).
- No hay informacion disponible sobre soporte de tool calling, razonamiento multi-paso, agentes, capacidades multilingues, modo de pensamiento o audio.

## Casos de uso

- Asistentes multimodal de uso local: el modelo responde a preguntas sobre imagenes (capturas de pantalla, documentos escaneados, diagramas) con una huella de 12,7 GiB de VRAM, apto para estaciones de trabajo con RTX 4090/5090 o GPUs de 24 GB.
- Atencion al cliente con imagenes: permite que el cliente adjunte fotos de un producto o de un error en pantalla y recibir una respuesta descriptiva, aprovechando la licencia Apache 2.0 para uso comercial.
- Extraccion de informacion de documentos escaneados en un pipeline interno: combinando entrada de imagen y salida textual, es util para digitalizar formularios, facturas o albaranes en entornos con requisitos de soberania de datos.
- Investigacion en vision-lenguaje con presupuesto limitado: la cuantizacion a 4.0 bpw reduce el coste de experimentacion y permite iterar con resultados muy cercanos al modelo en BF16 (perdida de perplejidad inferior al 1 %).
- Despliegue en aplicaciones de escritorio o embebidas con TabbyAPI / ExLlamaV3: el modelo puede servirse como API local OpenAI-compatible con el drafter especulativo para reducir la latencia de generacion.
- Evaluacion comparativa de cuantizaciones: al existir variantes de 2.0 a 6.0 bpw en la misma coleccion, permite medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). El autor unicamente reporta metricas de calidad de la cuantizacion comparadas con la referencia en BF16:

| Metrica | Valor (4.0 bpw) | Referencia BF16 |
|---|---|---|
| Perplejidad `wiki2` (general) | 6,63 (+0,97 %) | 6,56 |
| Perplejidad `self-gen` (en dominio) | 1,56 (+1,12 %) | 1,55 |
| Divergencia KL `wiki2` | 0,0151 | - |
| Divergencia KL `self-gen` | 0,0127 | - |

Evaluacion realizada con ExLlamaV3 `qbench`; el conjunto `wiki2` se calcula con 32 secuencias de 2048 tokens sin plantilla y `self-gen` corresponde a una traza multidominio generada por el propio modelo.

## Requisitos de hardware

- VRAM estimada: 12,7 GiB para los pesos a 4.0 bpw, mas el coste de la cache KV y overhead, por lo que se recomienda una GPU de 16 GB o mas.
- GPUs recomendadas: NVIDIA RTX 4090 (24 GB), RTX 5090 (32 GB), A100 (40/80 GB), H100 (80 GB); tambien GPUs de 16 GB como RTX 5070 Ti o RTX 4060 Ti 16 GB, con contexto reducido.
- Cabe en GPU de consumo: si, en cualquier GPU con 16 GB o mas de VRAM; no cabe en GPUs de 12 GB salvo con cuantizaciones de 2.0 bpw del mismo autor (6,7 GiB de VRAM).
- Opciones de despliegue: ExLlamaV3 (libreria nativa) y TabbyAPI como servidor OpenAI-compatible. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3 y el autor marca `inference: false` en la model card.
- Latencia y throughput: no disponible; el autor sugiere el uso de drafters DFlash-2 para acelerar la decodificacion especulativa, con tasas de aceptacion cercanas al 100 % respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | VRAM | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw (este) | 8.875.407.744 (metadatos) | EXL3, 4.0 bpw | 12,7 GiB | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 8.875.407.744 (metadatos) | EXL3, 3.0 bpw | 9,7 GiB | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw | 8.875.407.744 (metadatos) | EXL3, 5.0 bpw | 15,6 GiB | Apache 2.0 |
| muse-glimmer-1.5-30b (modelo base no cuantizado) | No disponible | safetensors (BF16) | No disponible | Apache 2.0 |

No se dispone de datos de comparacion con modelos de otros autores de la misma categoria (vision-lenguaje de aproximadamente 30B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible; al tratarse de un modelo de vision-lenguaje, es previsible que herede sesgos del entrenamiento del modelo base, pero no se documentan.
- Riesgo de alucinacion: no hay evaluacion publicada; el riesgo en tareas de descripcion de imagenes es inherente al tipo de modelo y debe mitigarse con validacion externa en produccion.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados, por lo que no debe asumirse un rendimiento multilingue sin evaluacion previa.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero conviene verificar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) para confirmar obligaciones adicionales.
- Formato exclusivo: el modelo solo es ejecutable con ExLlamaV3 (o TabbyAPI), lo que ata el despliegue a GPUs NVIDIA CUDA; no funciona en CPU ni en entornos sin CUDA.
- Calibracion en dominio: la cuantizacion esta calibrada sobre las salidas del propio modelo (self-gen); en tareas muy alejadas de su distribucion de generacion puede degradarse mas de lo que indican las metricas reportadas.
- Precision: la perdida de perplejidad inferior al 1 % es un buen indicador, pero no sustituye a la evaluacion en tarea; deben medirse metricas concretas antes de usar en produccion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion de cuantizaciones estandar EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Variante 2.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante 5.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Variante 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafter DFlash-2 (2.8 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash-2 (3.0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 (4.0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw

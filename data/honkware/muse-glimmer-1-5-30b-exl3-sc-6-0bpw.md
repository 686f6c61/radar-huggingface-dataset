# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw es una cuantización de 6 bits por peso (6.0 bpw) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 20 de diciembre de 2026. Utiliza el formato EXL3 de ExLlamaV3 con calibración propia (EXL3-SC), un procedimiento en el que la cuantización se ajusta sobre las salidas generadas por el propio modelo mediante la herramienta pack-llama y una asignación de bits sensible a la sensibilidad de cada capa.

El resultado ocupa 24,1 GB en disco (unos 18,5 GiB de VRAM) y conserva un rendimiento muy cercano al modelo en BF16: la divergencia KL frente a la referencia es de 0,0013 tanto en el conjunto general (wiki2) como en el dominio propio (self-gen), con incrementos de perplejidad de solo el +0,20 % y el +0,10 % respectivamente. Frente a las variantes de menor precisión de la misma colección (desde 2,0 bpw), el salto de calidad es sustancial, lo que convierte a esta versión en la opción recomendada cuando el objetivo es preservar fidelidad al modelo original.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B (pipeline image-text-to-text) en GPUs de consumo de gama alta y en GPUs de servidor con una sola tarjeta de 24 GB, manteniendo la licencia Apache 2.0 del modelo base y con soporte para decodificación especulativa mediante borradores DFlash-2 del mismo autor. La model card no detalla la arquitectura interna, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | 12.019.063.168 segun metadatos del Hub (modelo nominal de 30B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 6.0 bpw (H6); la coleccion del autor incluye 2.0, 2.5, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere ExLlamaV3) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base meta-models/Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, atencion o dimensiones. Tampoco se documentan los datos de entrenamiento (tokens, composicion del corpus, RLHF/DPO) ni innovaciones tecnicas del modelo original. Lo unico verificable es su naturaleza multimodal: el pipeline declarado es image-text-to-text y las etiquetas incluyen vision.

La innovacion de esta publicacion reside en la cuantizacion. Honkware aplica EXL3-SC, un esquema de bits por peso variable calibrado con las propias salidas del modelo (self-gen) en lugar de con un corpus generico, junto con asignacion de bits sensible a la sensibilidad de las capas. El proceso se realiza con pack-llama, que genera los pesos cuantizados en el formato EXL3 de ExLlamaV3. La tabela comparativa del autor muestra el efecto del bpw en la calidad: a 6.0 bpw la KL frente a BF16 es 0,0013 (PPL 6,58 frente a 6,56 de referencia en wiki2, +0,20 %), mientras que a 2.0 bpw la KL sube a 0,2161 y la PPL a 7,78 (+18,47 %). El modelo se distribuye con un borrador de decodificacion especulativa DFlash-2 opcional de 1,3-1,6 GB que logra una tasa de aceptacion tau cercana al 100 % respecto a BF16.

## Capacidades

- Generacion de texto conversacional en formato multiturno, segun las etiquetas «conversational» y el pipeline declarado.
- Procesamiento conjunto de imagen y texto (image-text-to-text): el modelo acepta imagenes como entrada, aunque la model card no detalla tareas concretas como VQA, grounding o OCR.
- Generacion de codigo, matematicas y razonamiento: no documentada en la model card, por lo que no se puede confirmar.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el campo de idiomas del Hub esta vacio).
- Modo thinking o etiquetas think: no documentado.
- Decodificacion especulativa acelerada mediante borradores DFlash-2 de Honkware, compatibles con ExLlamaV3 >= 1.7.6 y TabbyAPI.

## Casos de uso

- Inferencia multimodal en local con una sola GPU de 24 GB: el modelo en 6.0 bpw ocupa unos 18,5 GiB de VRAM, de modo que puede ejecutarse con una RTX 4090, RTX 5090 o L40S junto con la cache KV. Se usaria como asistente de imagen y texto en escritorio o estacion de trabajo, sin depender de APIs externas.
- Analisis de imagenes en entornos con requisitos de privacidad: la licencia Apache 2.0 permite desplegar el modelo on-premise para tareas de descripcion o extraccion de contenido de imagenes en sectores regulados, donde el envio de datos a servicios en la nube no es aceptable.
- Servicio de inferencia con vLLM/ExLlamaV3 y TabbyAPI: el formato EXL3 y la compatibilidad con TabbyAPI permiten exponer el modelo como servidor compatible con OpenAI en una unica GPU, aprovechando los borradores DFlash-2 para decodificacion especulativa y aumentar el throughput.
- Prototipado rapido de aplicaciones image-text-to-text: al conservar una KL de 0,0013 respecto a BF16, los desarrolladores pueden validar prompts, plantillas y cadenas conversacionales sobre esta version cuantizada sin que los resultados difieran del modelo de referencia.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran medir el impacto de la precision (2,0 a 6,0 bpw) sobre tareas multimodales disponen de la coleccion completa de variantes del autor con metricas KL y PPL publicadas, lo que permite replicar el analisis con el mismo conjunto de calibracion.
- Despliegue en pipelines de generacion de contenido asistida: al soportar conversacion multiturno y vision, puede integrarse en flujos de edicion de contenido donde se combinen imagenes y texto; la model card no documenta capacidades agenticas ni tool calling, de modo que el pipeline deberia limitarse a tareas generativas supervisadas.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16 (evaluadas con ExLlamaV3 qbench sobre wiki2, 32x2048 sin plantilla, PPL de referencia 6,56, y sobre una traza self-gen multidominio, PPL de referencia 1,55).

| Build | Huella | VRAM | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| SC 2.0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4.0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5.0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Decodificacion especulativa con borradores DFlash-2 (tau greedy y tau con temperatura 0,6, porcentaje respecto a BF16):

| Drafter | Tamano | Tau greedy | Tau t=0,6 |
|---|---|---|---|
| 2.8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3.0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4.0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,5 GiB con el modelo en 6.0 bpw segun la model card; hay que anadir la cache KV, cuyo tamano depende de la longitud de contexto (no disponible), y el borrador DFlash-2 si se usa decodificacion especulativa (1,3-1,6 GB adicionales).
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM, como RTX 4090, RTX 3090 Ti o L40S; en servidor, A100 40/80 GB, H100 o L40. Con 24 GB el margen para cache KV queda en torno a 5 GiB, suficiente para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB); en tarjetas de 16 GB no cabe a 6.0 bpw y habria que bajar a variantes de 3.5-4.0 bpw (11,2-12,7 GiB de VRAM).
- Opciones de despliegue: ExLlamaV3 (libreria declarada), TabbyAPI (servidor compatible con OpenAI) y borradores DFlash-2 como draft_model en ExLlamaV3 >= 1.7.6. No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponibles; la unica referencia es la tasa de aceptacion de la decodificacion especulativa (tau 4,11-4,13 respecto a BF16 con los borradores DFlash-2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw (esta) | 12.019.063.168 segun Hub (nominal 30B) | no disponible | KL 0,0013; PPL wiki2 6,58 vs 6,56 BF16 | Apache 2.0 | Hugging Face, 119 descargas |
| Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw | no disponible | no disponible | KL 0,0263; PPL wiki2 6,68 (+1,82 %) | Apache 2.0 | Hugging Face, 11,2 GiB VRAM |
| Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw | no disponible | no disponible | KL 0,2161; PPL wiki2 7,78 (+18,47 %) | Apache 2.0 | Hugging Face, 6,7 GiB VRAM |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | no disponible | no disponible | Referencia PPL wiki2 6,56 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria (30B multimodal en formato EXL3); los unicos datos de comparacion son las variantes de la coleccion de Honkware y el modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del entrenamiento ni evaluaciones de seguridad del modelo base; no hay informacion para valorarlos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es generativo multimodal y conserva el comportamiento del base BF16 (KL 0,0013), pero no se publican tasas de error.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto maxima.
- La cifra de parametros de los metadatos del Hub (12.019.063.168) no coincide con el nombre nominal de 30B; se recomienda verificar el modelo base antes de dimensionar el despliegue.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el aviso de licencia debe conservarse. El formato EXL3 requiere atribucion a ExLlamaV3 y pack-llama segun las licencias de esas herramientas (no detalladas en la model card).
- Requiere ExLlamaV3 o TabbyAPI: no es directamente utilizable en otros motores de inferencia sin reconvertir los pesos, lo que limita la portabilidad.
- El borrador DFlash-2 para decodificacion especulativa es opcional y anade 1,3-1,6 GB de VRAM; su uso con contextos largos puede reducir el margen de memoria en GPUs de 24 GB.
- `inference: false` aparece en el frontmatter de la model card, lo que indica que el Hub no ofrece inferencia gestionada para este repositorio; hay que ejecutarlo localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3-SC de Muse-Glimmer-1.5-30B: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Variante 2.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante 5.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Borrador DFlash-2 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Borrador DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama

# bert-ka/BK-Bilge-9B-Vision

## Resumen

BK-Bilge-9B-Vision es un modelo vision-lenguaje (VLM) de 9.000 millones de parametros orientado al turco, desarrollado por Berat (`bert-ka`) como proyecto comunitario independiente no respaldado oficialmente por TUBITAK BILGEM. Combina el LLM `BILGEM-AI/Bilge-9B-base` (arquitectura Qwen3) con el codificador visual `google/siglip2-so400m-patch14-384` y un proyector MLP que reduce la imagen a 81 tokens visuales, permitiendo tareas de image-text-to-text con foco en turco y soporte secundario de ingles.

Su relevancia radica en que cubre un nicho poco servido: la comprension visual en turco. Segun el autor, obtiene un 32,8 % de ROUGE-L en su benchmark propio Turkish-VLM-Mix frente al 16,8 % de LLaVA-1.5-7B y el 21,5 % de Qwen2.5-VL-3B-Instruct, a costa de un rendimiento inferior en la deteccion de objetos inexistentes (POPE Adversarial F1 del 62,5 %).

El repositorio ocupa 1,7 GB, la licencia del LLM base es `bilge-community-1.0` y los datos visuales empleados tienen restricciones de uso no comercial, por lo que no es apto tal cual para produccion comercial sin revisar las licencias de los datasets de LLaVA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: LLM Qwen3 (Bilge-9B-base) + vision encoder SigLIP2-SO400M-384 + proyector MLP de 2 capas con GELU + PixelShuffle 3x3 |
| Parametros totales | no disponible (LLM base de ~9B, mas SigLIP2-SO400M y adaptadores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, epoca de `lm_head` en FP32) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License v1.0); datos visuales LLaVA solo para investigacion / no comercial |
| Formato de pesos | safetensors, con LoRA (r=32, alpha=64) y codigo de modelado propio (`modeling_bilge_vl.py`) |

## Arquitectura y entrenamiento

El modelo empalma tres bloques: un LLM base `BILGEM-AI/Bilge-9B-base` derivado de Qwen3 (~9B), un codificador visual `SigLIP2-SO400M-384` con las cuatro ultimas capas afinadas, y un proyector que a partir de un PixelShuffle 3x3 obtiene 81 tokens visuales que se inyectan al LLM mediante un MLP de dos capas con activacion GELU. Alrededor del LLM se aplican dos adaptadores LoRA: uno de SFT en turco y otro multimodal con rango 32 y alpha 64, mientras la capa `lm_head` se mantiene en FP32.

El entrenamiento se dividio en dos fases. En la fase 1 de alineacion se entrena solo el proyector durante 1.200 pasos con datos LLaVA-EN y Flickr30K-TR. En la fase 2, de SFT, se ejecutan 2.500 pasos con una mezcla del 75 % de turco (`bert-ka/llava-tr-50k-annotations`) y 25 % de ingles (`HuggingFaceH4/llava-instruct-mix-vsft`), complementada con replay de texto en turco (`serhatkagans/turkish-chat-sft-v3`); la eval loss descendio de 1,895 a 1,334. No se documenta uso de RLHF ni DPO en la version 1, aunque el autor lo plantea para la v2.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) con respuestas conversacionales en turco e ingles.
- Descripcion de escenas, reconocimiento de objetos y anotaciones visuales.
- Razonamiento multimodal de un solo turno y soporte para plantillas de chat (`apply_chat_template`).
- Capacidad OCR limitada: la resolucion efectiva de 384x384 y los 81 tokens visuales restringen la lectura de texto pequeno.
- No se documenta vision de alta resolucion, audio, tool calling ni function calling.
- No se documenta modo de razonamiento explicito con etiquetas think.
- Multilingue limitado a turco e ingles.

## Casos de uso

- Etiquetado visual en turco a escala: el modelo puede generar descripciones y anotaciones en turco para imagenes de un catalogo o dataset, aprovechando su entrenamiento mayoritariamente turco (75 % de la mezcla SFT).
- Asistentes de accesibilidad para usuarios hispanohablantes de turco: generar descripciones textuales en turco de imagenes enviadas por el usuario en una aplicacion conversacional.
- Moderacion de contenido con criterio linguistico turco: clasificar imagenes acompanadas de texto turco, con supervision humana por las limitaciones de POPE.
- Educacion y estudio del turco: apoyo a estudiantes que necesitan descripciones visuales en turco con vocabulario correcto en ese idioma.
- Investigacion academica comparativa de VLMs multilingues: punto de referencia para evaluar rendimiento turco frente a modelos genericos como LLaVA-1.5-7B o Qwen2.5-VL.
- Prototipado de buscadores de imagenes con consultas en turco: generacion de descripciones indexables en turco para catalogo interno.
- Soporte a ONGs o administraciones turcas por su enfoque linguistico local, siempre que las licencias de los datasets visuales se respeten en uso no comercial.

## Benchmarks y rendimiento

Los datos son del autor, evaluados con n=200 y decodificacion greedy en su propio conjunto Turkish-VLM-Mix.

| Modelo | POPE Adversarial F1 (%) | Turkish-VLM-Mix TR ROUGE-L (%) |
|---|---:|---:|
| BK-Bilge-9B-Vision (v1) | 62,5 | 32,8 |
| LLaVA-1.5-7B | 80,0 | 16,8 |
| Qwen2.5-VL-3B-Instruct | 86,5 | 21,5 |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9B parametros del LLM mas SigLIP2-SO400M y LoRA, en BF16 son aproximadamente 20-22 GB; en cuantizacion 8 bits alrededor de 12-14 GB; en 4 bits alrededor de 8-10 GB (estimacion propia, no detallada por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para ejecucion comoda en BF16 con contextos amplios.
- Cabe en GPU consumer de gama alta: RTX 4090 24 GB en BF16, y RTX 4080/3090 16 GB o superiores solo si se cuantiza.
- Opciones de despliegue: la model card solo documenta `transformers >=5.0.0` con `peft >=0.20.0` y codigo de carga propio `load_bilge_vl`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota importante del autor: usar `repetition_penalty=1.0` y `add_special_tokens=False`, y dejar que `load_bilge_vl` mantenga `lm_head` en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BK-Bilge-9B-Vision | ~9B LLM + SigLIP2-SO400M | no disponible | tr, en | bilge-community-1.0 | Hugging Face (`bert-ka/BK-Bilge-9B-Vision`) |
| LLaVA-1.5-7B | 7B | 4K tokens tipicos (no detallado aqui) | en principalmente | LLaMA-based | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | multilingue | Apache 2.0 | Hugging Face |

En el cherry propio turco el modelo de `bert-ka` supera a los dos comparadores; en evaluacion estandar de alucinacion de objetos (POPE Adversarial) queda 17,5 puntos por debajo de LLaVA-1.5-7B y 24 puntos por debajo de Qwen2.5-VL-3B-Instruct.

## Limitaciones y advertencias

- Sesgo de confirmacion positivo (yes-bias) en POPE Adversarial: se debe a que la v1 se entreno con datos de descripcion mayoritariamente positivos; el autor lo reconoce.
- OCR limitado: 384x384 y 81 tokens visuales reducen la lectura de texto pequeno, documentos y tablas densas.
- Riesgo de halucinacion en descripciones de objetos inexistentes, tanto en turco como en ingles.
- Disponibilidad linguistica acotada a turco e ingles; el rendimiento en castellano no esta medido.
- Licencia `bilge-community-1.0` con enlace `https://bilge.gov.tr/license`, no estandar; revisar condiciones antes de produccion.
- Los datasets de LLaVA (`llava-instruct-mix-vsft` y derivados) son de uso solo para investigacion o no comercial, lo que puede condicionar productos derivados.
- Proyecto comunitario no oficial: el propio autor advierte que no es un producto de TUBITAK BILGEM.
- No hay informes de tool calling, agentes, ni verificacion en entornos de produccion maduros.
- Requiere `transformers >=5.0.0` y `peft >=0.20.0`, y codigo de carga propio, lo que complica integraciones estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bert-ka/BK-Bilge-9B-Vision
- LLM base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Licencia: https://bilge.gov.tr/license
- Dataset de anotaciones turcas: https://huggingface.co/datasets/bert-ka/llava-tr-50k-annotations
- Dataset LLaVA instruct mix: https://huggingface.co/datasets/HuggingFaceH4/llava-instruct-mix-vsft
- Dataset chat SFT en turco: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3

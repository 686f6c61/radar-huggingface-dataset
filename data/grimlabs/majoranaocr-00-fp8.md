# Grimlabs/MajoranaOCR-00-FP8

## Resumen

MajoranaOCR-00-FP8 es la variante cuantizada en FP8 (formato E4M3) de MajoranaOCR-00, un modelo vision-language especializado en OCR y parseo de documentos desarrollado por Grimlabs. Se distribuye como derivado del modelo base ATH-MaaS/OvisOCR3 (licencia Apache-2.0) y mantiene la misma arquitectura, prompts y superficie de capacidades que la versión original, pero con los pesos comprimidos para reducir huella de memoria y aumentar el rendimiento en inferencia.

El modelo cuenta con 852.985.920 parámetros (aproximadamente 853 millones), lo que lo sitúa en la categoría de modelos compactos de visión-lenguaje. Su propósito principal es convertir imágenes de páginas de documentos en Markdown estructurado, una tarea crítica para pipelines de digitalización, extracción de información y procesamiento documental automatizado.

La relevancia de esta versión FP8 radica en su eficiencia: reduce el tamaño de los pesos de 1,7 GB (bf16) a aproximadamente 1,1 GB, con una pérdida de calidad medida muy pequeña (96,33 frente a 96,75 en OmniDocBench v1.6) y una mejora de throughput de 1,84x en páginas por segundo. Esto permite desplegar el modelo en GPUs de consumo como la RTX 4070 de 12 GB con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (hereda la arquitectura de ATH-MaaS/OvisOCR3; detalles internos no disponibles) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) per-tensor en 236 capas Linear con escalas de activacion dinamicas; `lm_head`/embedding atados en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MajoranaOCR-00-FP8 es una build cuantizada de MajoranaOCR-00, que a su vez deriva de ATH-MaaS/OvisOCR3. La cuantizacion aplica FP8 E4M3 con escalas por tensor a las 236 capas Linear del modelo, manteniendo las dinamicas de activacion y dejando el `lm_head` y el embedding atados en bf16. El resultado son unos 1,0 GB de pesos (un 36 % menos que bf16). La configuracion de cuantizacion es auto-detectada por vLLM a partir del config del modelo, sin necesidad de flags adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los corpus de benchmark (OmniDocBench) se usan solo para evaluacion y nunca para entrenamiento. El modelo base ATH-MaaS/OvisOCR3 es el origen de la arquitectura y las capacidades; los detalles de su entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (image-text-to-text).
- OCR y parseo de documentos: conversion de paginas a Markdown estructurado.
- Vision-language: procesamiento conjunto de imagen y texto.
- Soporte de prompts con plantilla de chat (`apply_chat_template`).
- Capacidad de procesar multiples imagenes por prompt (el ejemplo de inferencia configura `limit_mm_per_prompt={"image": 2}`).
- Compatible con vLLM para inferencia de alto rendimiento.
- Incluye archivos de prompts congelados en el directorio `prompts/` del repositorio.
- No se dispone de informacion sobre tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues especificas.

## Casos de uso

- Digitalizacion masiva de documentos: el modelo convierte paginas escaneadas a Markdown estructurado, adecuado para pipelines de archivo y bibliotecas digitales gracias a su throughput de 0,56 paginas/s en batch 8 sobre RTX 4070.
- Extraccion de informacion en facturas y recibos: al generar Markdown estructurado, facilita el posterior parseo de campos (importes, fechas, lineas de detalle) en sistemas de contabilidad automatizada.
- Procesamiento de documentos en produccion con vLLM: la cuantizacion FP8 y la auto-deteccion de configuracion permiten desplegar el modelo sin flags adicionales, integrandolo en servicios de inferencia existentes.
- Pipelines de CI/CD para validacion documental: el modelo puede ejecutarse en GPUs de consumo (RTX 4070 de 12 GB) para pruebas y validacion de conversiones documentales antes de desplegar a produccion.
- Digitalizacion en entornos con VRAM limitada: con 1,17 GiB de pesos y 7,12 GiB de KV cache en el motor vLLM (utilizacion 0,85), cabe en GPUs de 12 GB, lo que permite desplegarlo en infraestructura de consumo.
- Evaluacion y benchmarking de OCR: el modelo esta disenado para el protocolo OmniDocBench v1.6 (331 paginas), lo que lo hace util como referencia en investigacion sobre parseo documental.
- Integracion con el Grimlabs Harness: el harness del autor rodea el modelo de forma identica a la version bf16, facilitando pipelines de evaluacion y procesamiento documental completos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en una RTX 4070 (12 GB), vLLM 0.22.1, decodificacion greedy, batch 8 y pixeles de pagina limitados a 8.294.400.

| Medicion | FP8 (este repo) | bf16 (referencia) |
|---|---|---|
| Throughput Markdown en batch | 0,56 paginas/s (714 tok/s de salida) | 0,30 paginas/s (469 tok/s de salida) |
| Pasada Markdown, protocolo de 331 paginas | 2,00 s/pagina | 2,07 s/pagina |
| OmniDocBench v1.6 subset (331 paginas) | 96,33 overall | 96,75 overall |
| Con Grimlabs Harness | 97,47 overall | 97,87 overall |
| Pesos | 1,1 GB (per-tensor E4M3) | 1,7 GB (bf16) |
| VRAM (motor, utilizacion 0,85) | 1,17 GiB pesos, 7,12 GiB KV cache | 1,72 GiB pesos, 6,68 GiB KV cache |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,17 GiB de pesos en FP8; con KV cache, el motor vLLM ocupa 7,12 GiB a utilizacion 0,85.
- GPU recomendadas: RTX 4070 (12 GB) es la hardware de referencia donde se midieron los benchmarks. GPUs Ada-class (SM89) o superiores se benefician del computo W8A8.
- Cabe en GPU de consumo: si, en RTX 4070 de 12 GB y GPUs con al menos 8-12 GB de VRAM.
- Opciones de despliegue: vLLM (auto-detecta la configuracion fp8), transformers. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Ajustes en Ada-class (SM89): si los workspaces de activacion dan OOM a utilizacion 0,85, usar `gpu_memory_utilization=0.80` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- Latencia y throughput: 0,56 paginas/s (714 tok/s de salida) en batch 8; 2,00 s/pagina en el protocolo de 331 paginas.
- Decodificacion greedy (temperatura 0) es el protocolo de referencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MajoranaOCR-00-FP8 | 853 M | No disponible | 96,33 OmniDocBench v1.6 (331 paginas) | Apache-2.0 | Hugging Face (Grimlabs) |
| MajoranaOCR-00 (bf16) | 853 M | No disponible | 96,75 OmniDocBench v1.6 (331 paginas) | Apache-2.0 | Hugging Face (Grimlabs) |
| ATH-MaaS/OvisOCR3 (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (ATH-MaaS) |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de benchmarks de modelos alternativos de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una perdida de calidad medida de 0,42 puntos en OmniDocBench v1.6 (96,33 frente a 96,75) y de 0,40 puntos con el Grimlabs Harness (97,47 frente a 97,87).
- Los beneficios de computo W8A8 requieren hardware SM89 (Ada-class) o superior; en GPUs anteriores el rendimiento puede no mejorar.
- En GPUs Ada-class puede ser necesario reducir `gpu_memory_utilization` a 0,80 y activar `expandable_segments` para evitar OOM en los workspaces de activacion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un derivado de ATH-MaaS/OvisOCR3 (Apache-2.0) y el aviso upstream debe conservarse en el repositorio.
- Los corpus de benchmark (OmniDocBench) se usan solo para evaluacion y nunca para entrenamiento.
- No se dispone de informacion sobre el numero de descargas significativo (37 descargas, 0 likes en el momento de la consulta), lo que indica un modelo reciente con poca validacion comunitaria.
- La fecha de creacion del repositorio es 2026-12-15, lo que sugiere un modelo muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/Grimlabs/MajoranaOCR-00-FP8
- Modelo base MajoranaOCR-00: https://huggingface.co/Grimlabs/MajoranaOCR-00
- Modelo upstream ATH-MaaS/OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Technical Report (PDF): https://huggingface.co/Grimlabs/MajoranaOCR-00/blob/main/MajoranaOCR-00_Technical_Report.pdf
- Grimlabs Harness (repositorio): https://github.com/grimlabs-llc/ocr-harness

# flintglass/Gemma-4-26B-A4B-PrismParse

## Resumen
Gemma-4-26B-A4B-PrismParse es un ajuste fino (fine-tune) de tipo LoRA SFT, fusionado en BF16, sobre el modelo multimodal `google/gemma-4-26b-a4b-it`. Lo desarrolla Flintglass Labs y esta especializado en OCR de documentos y parsing estructurado: extraccion de recibos, facturas, tablas HTML, formulas LaTeX y respuesta a preguntas sobre documentos (DocVQA). El modelo conserva la arquitectura MoE de su base (26B parametros totales, 4B activos) y el encoder de vision original, por lo que mantiene velocidad de inferencia de un modelo de 4B activos.

Su relevancia radica en la mejora drastica sobre el modelo base en tareas de extraccion estructurada: pasa de 1,19% a 81,54% en Field F1 sobre CORD-v2 y de 1,75% a 67,34% en facturas complejas, segun la model card. Con licencia Apache-2.0 y pesos en safetensors (mas una version GGUF con mmproj), esta pensado para desplegarse en pipelines de digitalizacion documental, tanto en servidor como en local con llama.cpp.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Gemma-4, `Gemma4ForConditionalGeneration`), encoder de vision nativo |
| Parametros totales | 25.805.933.872 (~26B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M (16 GB) y Q5_K_M (18 GB) en el repo companion |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF + mmproj BF16 (repo companion) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `google/gemma-4-26b-a4b-it`: un transformer con mezcla de expertos (MoE) de 26B parametros totales y 4B activos, con capacidad multimodal nativa image-text-to-text. El ajuste se realizo mediante LoRA SFT en BF16 con DDP (`r=32`, `alpha=64`), sin saltos por NaN, y se fusiono limpiamente en el modelo nativo `Gemma4ForConditionalGeneration`, preservando exactamente la configuracion del encoder de vision y del procesador del modelo base.

El dataset de entrenamiento consta de 16.000 imagenes de documentos de parsing, declaradas como estrictamente sin fuga de datos (zero-leakage) y de procedencia comercial segura: recibos, facturas, tablas HTML, matematicas LaTeX y DocVQA. No hay solapamiento con las 2.244 imagenes del conjunto de evaluacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades
- Generacion de texto y razonamiento multimodal sobre imagenes de documentos.
- OCR de documentos: extraccion de texto de recibos, facturas, tablas y formulas.
- Parsing estructurado a JSON estricto (lineas de factura, subtotal, impuestos, total).
- Extraccion de tablas HTML complejas (formato PubTabNet, metrica Cell F1).
- OCR de matematicas impresas y manuscritas en LaTeX (metrica Norm. Edit Sim).
- Document Visual Question Answering (DocVQA).
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues segun los tags del modelo (en, multilingual).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de facturas en cuentas a pagar: el modelo extrae lineas de pedido, subtotal, impuestos y total como JSON estricto, con un Field F1 de 67,34% en facturas complejas, lo que permite alimentar sistemas ERP con validacion posterior.
- Procesamiento de tickets de gasto: conversion de recibos a JSON estructurado (81,54% Field F1 en CORD-v2) para herramientas de gestion de gastos y reembolsos.
- Extraccion de tablas de informes financieros y cientificos: genera HTML de tablas complejas con 87,85% Cell F1, util para pipelines de analisis de datos que necesitan tablas machine-readable.
- Conversion de formulas matematicas a LaTeX: 91,77% de similitud de edicion normalizada, aplicable a digitalizacion de apuntes, papers y libros de texto con notacion matematica.
- Busqueda documental y RAG sobre documentos escaneados: combinando DocVQA (93,25% ANLS) con el stack Prism Agent & RAG del autor para responder preguntas sobre documentos sin OCR previo separado.
- Despliegue en local o en el borde: con el GGUF Q4_K_M (16 GB) y el mmproj de 1,2 GB se puede servir con llama.cpp en hardware de gama alta de consumo, util para entornos con requisitos de privacidad de datos.
- Automatizacion de back-office con agentes: el modelo puede integrarse como herramienta de extraccion dentro de flujos multi-paso, dado su formato de salida JSON y su compatibilidad con plantillas de chat.

## Benchmarks y rendimiento
Resultados publicados en la model card, evaluados en BF16 con `temperature=0`, mismos prompts, misma resolucion de imagen y scripts deterministas, sobre 2.244 imagenes estrictamente reservadas:

| Benchmark | Metrica | Imagenes | Base (gemma-4-26b-a4b-it) | PrismParse | Delta |
|---|---|---:|---:|---:|---:|
| Macro media de 5 benchmarks | Macro primaria | 2.244 | 51,97% | 84,35% | +32,38 pts |
| DocVQA | ANLS | 1.000 | 89,11% (7,0 tok) | 93,25% (5,9 tok) | +4,14 pts |
| LaTeX-OCR | Norm. Edit Sim | 568 | 81,93% | 91,77% | +9,84 pts |
| PubTabNet | Cell F1 | 500 | 85,88% | 87,85% | +1,97 pts |
| CORD-v2 | Field F1 | 100 | 1,19% | 81,54% | +80,35 pts |
| Facturas complejas | Field F1 | 76 | 1,75% | 67,34% | +65,59 pts |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 52 GB en BF16 (el repo pesa 51,6 GB); unos 16 GB con GGUF Q4_K_M y unos 18 GB con Q5_K_M, mas 1,2 GB del mmproj.
- GPU recomendadas: A100 80 GB o H100 para BF16; una RTX 4090 (24 GB) o similar para las versiones GGUF cuantizadas.
- Cabe en GPU de consumo: si, en formato GGUF Q4_K_M o Q5_K_M con al menos 18-20 GB de VRAM; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText`), llama.cpp (`llama-server` con `--jinja` y mmproj), y repositorio GGUF companion. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo destaca la velocidad de inferencia de 4B activos por su naturaleza MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismParse | 26B totales / 4B activos | no disponible | Macro 84,35% en 5 benchmarks; DocVQA 93,25% | Apache-2.0 | safetensors + GGUF |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | Macro 51,97%; DocVQA 89,11% | Apache-2.0 | safetensors |
| Otros VLM especializados en OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables en la informacion proporcionada es frente al modelo base. No se dispone de datos de benchmarks de terceros para establecer una comparativa adicional.

## Limitaciones y advertencias
- El modelo es un fine-tune especializado en parsing documental; su rendimiento en tareas generales de texto o razonamiento puede diferir del modelo base y no se ha evaluado en la informacion disponible.
- Riesgo de alucinacion en la extraccion: en facturas complejas el Field F1 es 67,34%, lo que implica que una parte relevante de campos puede extraerse de forma incorrecta; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma-4, puede heredar los sesgos del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas declarados son en y multilingual sin detalle por idioma; el entrenamiento se centra en documentos en ingles.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base de Google para confirmar compatibilidad.
- El repo es reciente (creado el 2026-12-06) y sin descargas ni likes, por lo que no hay evidencia de uso en produccion ni validacion independiente de los resultados.
- El despliegue en BF16 requiere hardware de clase servidor; las versiones cuantizadas pueden degradar ligeramente la precision de extraccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismParse
- Repositorio GGUF companion: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismParse-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11

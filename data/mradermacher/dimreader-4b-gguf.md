# mradermacher/DimReader-4B-GGUF

## Resumen

DimReader-4B es un modelo de lenguaje y vision (vision-language model) de 4.022.468.096 parametros, desarrollado por deep1024 y destinado a la lectura e interpretacion de planos de ingenieria y documentacion tecnica de fabricacion. La version documentada aqui es la cuantizacion GGUF publicada por mradermacher, que mantiene los pesos originales en formato transformers y anade ficheros listos para llama.cpp con distintos niveles de compresion.

El modelo esta construido sobre Qwen3-VL y se ha afinado mediante GRPO (reinforcement learning) sobre el dataset deep1024/dimbench-rfq, orientado a peticiones de oferta (RFQ), cajetines de plano (title blocks), OCR, extraccion de informacion y comprension de documentacion CAD. Su proposito es automatizar tareas de extraccion estructurada a partir de imagenes de planos y documentos tecnicos.

La relevancia inmediata reside en que permite ejecutar localmente, en una unica GPU de consumo, un modelo multimodal especializado en un dominio industrial muy concreto, con licencia Apache 2.0 y pesos GGUF desde 1,8 GB en Q2_K hasta 8,2 GB en f16. El repositorio ocupa 37,7 GB por incluir todas las variantes de cuantizacion y el proyector multimodal (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3-VL (transformers) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en transformers) |

## Arquitectura y entrenamiento

El modelo deriva de la familia Qwen3-VL, una arquitectura multimodal de tipo transformer con codificador visual y decodificador de lenguaje. Sobre esa base, deep1024 aplica un ajuste con GRPO, una tecnica de aprendizaje por refuerzo que optimiza respuestas frente a una funcion de recompensa, orientada a tareas de extraccion de informacion en planos tecnicos. El dataset declarado es deep1024/dimbench-rfq, centrado en RFQ, cajetines de planos, CAD, OCR y comprension documental.

Las etiquetas del modelo confirman el pipeline de reinforcement-learning y las capacidades de document understanding e information extraction. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de SFT o DPO. Tampoco se documenta en esta model card la presencia de decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Comprension de imagenes: lectura de planos de ingenieria, documentacion tecnica y ficheros relacionados con CAD.
- OCR y document understanding aplicado a titulos y cajetines de planos (title blocks).
- Extraccion estructurada de informacion para peticiones de oferta (RFQ).
- Generacion de texto conversacional (etiqueta conversational).
- Razonamiento guiado por refuerzo (GRPO) para tareas del dominio de fabricacion.
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking ni audio.

## Casos de uso

- Extraccion de cajetines de plano: el modelo procesa la imagen del plano y devuelve los campos del title block (referencia, material, tolerancias, autor) en formato estructurado, aprovechando su afinado especifico sobre dimbench-rfq.
- Automatizacion de respuestas a RFQ: dado un paquete de planos recibido en una peticion de oferta, el modelo identifica dimensiones y especificaciones clave para precargar el formulario de cotizacion.
- Digitalizacion de archivo tecnico heredado: conversion de planos escaneados en fichas de datos explotables, reduciendo la revision manual en departamentos de ingenieria.
- Control de calidad documental en fabricacion: comprobacion automatica de que los planos recibidos contienen los campos obligatorios antes de pasar a produccion.
- Asistente local para operarios de taller: despliegue en GGUF sobre una estacion de trabajo para consultar dimensiones y notas de planos sin enviar propiedad intelectual a la nube.
- Integracion en pipelines de ingestion documental: uso del modelo como etapa de extraccion previa a un ERP o PLM, con el formato GGUF para ejecucion en CPU o GPU de gama media.
- Clasificacion de documentacion CAD por tipo de pieza o proceso, a partir de la lectura conjunta de imagen y texto del plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,8 GB en Q2_K, 2,5-2,6 GB en Q4_K_S/Q4_K_M (recomendados por el cuantizador), 3,4 GB en Q6_K, 4,4 GB en Q8_0 y 8,2 GB en f16, a los que se suma el proyector multimodal mmproj (0,6 GB en Q8_0 o 0,9 GB en f16).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas en cuantizaciones Q4_K_M o inferiores con el mmproj incluido.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para mayor margen y contexto; A100/H100 no son necesarias para este tamano.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; el modelo base en transformers para vLLM o TGI.
- Latencia y throughput: no disponible. El cuantizador solo indica que Q4_K_S y Q4_K_M son "rapidos, recomendados" y Q8_0 "rapido, mejor calidad".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-4B (este) | 4,02 B | No disponible | Planos tecnicos, RFQ, OCR | Apache 2.0 | HF (GGUF y base) |
| Qwen3-VL (base) | No disponible | No disponible | Vision-lenguaje general | No disponible en esta ficha | Uso como base del modelo |
| Modelos OCR/document understanding generalistas | No disponible | No disponible | Documentos, imagenes | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de otros modelos especificos de la misma categoria en la informacion proporcionada; la comparativa queda limitada al modelo base Qwen3-VL.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Dominio especializado: el afinado con GRPO sobre dimbench-rfq puede degradar el comportamiento en tareas generales fuera de planos tecnicos y RFQ.
- Riesgo de alucinacion: como modelo de extraccion documental, puede inventar campos o dimensiones no presentes en la imagen; conviene validar la salida de forma programatica.
- Sesgos: no se documentan sesgos conocidos, pero el modelo hereda los de Qwen3-VL y del dataset de fabricacion usado.
- Contexto: no se publica la longitud de contexto, por lo que hay que verificarla antes de disenos que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y los datasets empleados.
- Cuantizacion: Q2_K y Q3_K_M degradan la calidad; para produccion se recomienda Q4_K_M o superior. Los quants ponderados/imatrix no estan disponibles por el momento.
- Repositorio: las cuantizaciones son estaticas del original; no se han publicado benchmarks de calidad por nivel de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/DimReader-4B-GGUF
- Modelo base: https://huggingface.co/deep1024/DimReader-4B
- Dataset: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DimReader-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# nakamura196/tonggu-ocr-gguf

## Resumen

TongGuOCR GGUF es la conversion a formato GGUF de `jzzh2004/TongGuOCR`, un modelo vision-lenguaje especializado en OCR de documentos historicos chinos, adaptado a su vez de `zai-org/GLM-OCR`. Lo publica el usuario nakamura196 y esta pensado para ejecutarse localmente con llama.cpp y `llama-server` mediante su soporte multimodal (`mtmd`), siendo el motor del reconocimiento en la aplicacion de escritorio local-ocr.

La arquitectura es un transformer vision-lenguaje de 16 capas con un vocabulario expandido de 84.083 tokens que incluye 24 tokens especiales de relacion espacial (por ejemplo, marcadores de salto de linea y anotaciones interlineales). El checkpoint pesa aproximadamente 749 millones de parametros y se distribuye en dos ficheros GGUF: el modelo de lenguaje cuantizado a Q8_0 (unos 800 MB) y el codificador visual con su proyector multimodal en F16 (unos 869 MB).

Su relevancia radica en que permite desplegar OCR de documentos historicos chinos en hardware modesto sin GPU dedicada, manteniendo la estructura de layout mediante tokens especiales. Es un modelo de nicho, orientado a investigacion y digitalizacion de archivos, no a proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (adaptado de GLM-OCR), 16 capas principales |
| Parametros totales | 749.136.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje) y F16 (mmproj) |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de GLM-OCR: un codificador visual acoplado a un modelo de lenguaje mediante un proyector multimodal. El checkpoint liberado contiene 16 capas (`blk.0` a `blk.15`); el `config.json` original conservaba `num_nextn_predict_layers: 1` de GLM-OCR, pero los pesos no incluian la capa MTP (`blk.16`), por lo que la conversion fijo ese valor a 0 para reproducir el grafo exacto de 16 capas sin modificar pesos ni el comportamiento en inferencia.

La innovacion principal es el vocabulario expandido a 84.083 tokens con 24 tokens especiales de relacion espacial (del tipo `<left|far_up>` o `<right|down>`) que codifican saltos de linea y anotaciones interlineales dentro de la salida de reconocimiento. El modelo base fue adaptado de GLM-OCR para documentos historicos chinos con un enfoque "layout-aware" y "token-augmented". No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres sobre documentos historicos en chino.
- Codificacion explicita de estructura de layout mediante 24 tokens especiales de relacion espacial.
- Manejo de saltos de linea y anotaciones interlineales en la transcripcion.
- Procesamiento multimodal imagen-texto a traves del codificador visual y el proyector (`--mmproj`).
- Generacion de texto conversacional (tag `conversational` en metadatos).
- No soporta tool calling, agentes ni razonamiento multi-paso documentado.
- Capacidad multilingue limitada al chino (zh).

## Casos de uso

- Digitalizacion de archivos historicos chinos: transcripcion de manuscritos y documentos antiguos manteniendo la estructura de lineas mediante los tokens de relacion espacial, que el consumidor convierte en saltos de linea.
- Aplicacion de escritorio de OCR local: integracion directa en local-ocr para procesar imagenes sin conexion a la nube ni GPU dedicada.
- Extraccion de texto para proyectos de humanidades digitales: conversion de corpus historicos a texto plano estructurado para analisis posterior.
- Procesamiento por lotes en servidor: despliegue con `llama-server` y peticiones `/v1/chat/completions` con prompt `"Text Recognition:"` para automatizar transcripciones masivas.
- Archivado y busqueda documental: generacion de transcripciones indexables a partir de escaneos de documentos antiguos.
- Investigacion academica sobre OCR de baja latencia: ejecucion en CPU con llama.cpp para experimentar con el modelo sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7 GB en total para los dos ficheros GGUF (Q8_0 + mmproj F16), mas el overhead de contexto y activaciones.
- GPU recomendadas: no disponible; al ser GGUF con llama.cpp puede ejecutarse en GPU consumer (RTX 3060 o superiores) o incluso en CPU.
- Cabe en GPU consumer: si, con margen amplio en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp y `llama-server` con `--mmproj` y `--special`; Ollama y vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TongGuOCR GGUF (este) | 749 M | no disponible | Apache-2.0 | GGUF | Hugging Face |
| jzzh2004/TongGuOCR | no disponible | no disponible | Apache-2.0 | safetensors | Hugging Face |
| zai-org/GLM-OCR | no disponible | no disponible | MIT | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma cadena de derivacion: GLM-OCR es la base original, TongGuOCR la adaptacion a documentos historicos chinos y esta ficha la conversion GGUF. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene la etapa de reconocimiento VLM; el detector de layout del proyecto original (`layout/finetune_infer.pth`) no esta incluido.
- Soporte linguistico limitado al chino; no hay capacidades multilingues documentadas.
- Requiere iniciar `llama-server` con `--special` para preservar los 24 tokens de relacion espacial en las respuestas; sin ellos la estructura de layout se pierde.
- El consumidor debe postprocesar la salida sustituyendo los tokens de relacion (`<[a-z_]+\|[a-z_]+>`) por saltos de linea.
- La conversion exigio ajustar `num_nextn_predict_layers` de 1 a 0 en `config.json`; el modelo no incluye la capa MTP.
- Riesgo de alucinacion en caracteres poco frecuentes o imagenes de baja calidad no cuantificado en la informacion disponible.
- Licencia Apache-2.0 heredada de TongGuOCR; el modelo base GLM-OCR es MIT, ambas permisivas para uso comercial.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria ni pruebas de produccion documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nakamura196/tonggu-ocr-gguf
- Modelo base: https://huggingface.co/jzzh2004/TongGuOCR
- Modelo original GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
- Paper: https://arxiv.org/abs/2608.07917
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicacion local-ocr: https://github.com/nakamura196/local-ocr

# ctxlab-c/mt_slm_doc_parse-4b-general-v1

## Resumen
`mt_slm_doc_parse-4b-general-v1` es un ajuste fino (finetune) del modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario `ctxlab-c` en Hugging Face. Se distribuye como modelo multimodal de tipo imagen-texto-a-texto (`image-text-to-text`) dentro de la librería `transformers` y con pesos en formato `safetensors`, lo que sugiere un uso orientado al parseo o extracción de información a partir de documentos con contenido visual (por ejemplo, OCR estructurado o comprensión de documentos). El nombre del repositorio (`mt_slm_doc_parse`) apunta a un small language model especializado en *document parsing*.

El modelo se publica bajo licencia Apache 2.0 y declara explícitamente ser un derivado modificado de Qwen/Qwen3.5-4B, manteniendo la licencia upstream. Es relevante ahora porque los SLM multimodales de rango 4B permiten desplegar tareas de comprensión documental en hardware modesto, aunque la información pública disponible sobre este ajuste concreto es muy limitada: la model card no incluye detalles de entrenamiento, datos, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; tipo `image-text-to-text`) |
| Parametros totales | no disponible (el nombre del repo indica "4b", pero no se ha verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
No se ha publicado información detallada sobre la arquitectura en la model card. El modelo es un ajuste fino de `Qwen/Qwen3.5-4B`, por lo que hereda la arquitectura del modelo base, pero la ficha no describe ni el tipo de transformer, ni si incorpora mecanismos de atención lineal o decodificación especulativa. Dado el pipeline declarado (`image-text-to-text`), se trata de un modelo multimodal capaz de procesar imágenes junto con texto.

Tampoco se especifican los datos de entrenamiento: no hay número de tokens, composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación. La única información explícita es que se trata de un derivado modificado de Qwen/Qwen3.5-4B distribuido bajo la licencia upstream.

## Capacidades
- Procesamiento multimodal imagen-texto-a-texto (`image-text-to-text`), orientado por el nombre del repositorio al parseo de documentos.
- Generación de texto conversacional (tag `conversational`).
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso
- Extracción estructurada de documentos: el modelo puede recibir una imagen de factura, contrato o formulario y devolver campos en texto o JSON, aprovechando su pipeline `image-text-to-text`.
- Digitalización de documentos escaneados: integrado en un pipeline de OCR asistido donde la imagen se envía al modelo y este produce texto limpio o tablas.
- Clasificación y enrutado de documentos: usar el modelo para identificar el tipo de documento (factura, recibo, albarán) antes de enviarlo a un sistema posterior.
- Asistente conversacional sobre documentos: el tag `conversational` permite mantener diálogos multi-turno sobre el contenido de una imagen o documento cargado.
- Validación de formularios: comprobar que los campos de un formulario cumplen un formato esperado a partir de la imagen del documento.
- Prototipado en local: al ser un ajuste de un modelo de rango 4B, es adecuado para pruebas en entornos con GPU de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma fiable. El tamaño del repositorio es de 37,3 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del tamaño real de los pesos y de la cuantización, no especificados).
- Opciones de despliegue: `transformers` (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ctxlab-c/mt_slm_doc_parse-4b-general-v1 | no disponible (nombre sugiere 4B) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros SLM de parseo documental | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- La model card es mínima: no hay información sobre datos de entrenamiento, idiomas, sesgos ni evaluación, lo que dificulta validar su comportamiento en producción.
- Riesgo de alucinación: no evaluado; en tareas de extracción documental conviene validar la salida con reglas o esquemas.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen/Qwen3.5-4B conviene revisar las condiciones de la licencia upstream.
- El recuento de parámetros no está verificado y el tamaño del repositorio (37,3 GB) no debe usarse para inferir requisitos de VRAM.
- El modelo tiene muy pocas descargas (14) y ningún like, por lo que carece de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/ctxlab-c/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

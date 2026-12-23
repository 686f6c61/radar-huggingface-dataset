# lm-kit/muse-glimmer-1.5-30b-lmk

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por meta-models y redistribuido por lm-kit en formato GGUF/`.lmk` para su uso con el runtime LM-Kit. El modelo combina un modelo de lenguaje de aproximadamente 27,85 mil millones de parámetros con un proyector de visión y un borrador (drafter) DFlash-2 de 2,8B para decodificación especulativa. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de contexto largo.

La relevancia de esta ficha radica en que lm-kit empaqueta los ficheros INT4 originales de Meta sin recuantizar, incluyendo el modelo de lenguaje, el proyector de visión y el drafter en un único archivo `.lmk` de 19,2 GB. Esto facilita el despliegue en entornos con recursos limitados, ya que el drafter se carga automáticamente cuando el runtime lo soporta y cada propuesta se verifica contra el modelo objetivo. El modelo está orientado a conversación, tool calling y razonamiento multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal imagen-texto-a-texto con proyector de vision y drafter DFlash-2) |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | INT4 Q4_K (archivo principal), BF16 (ficheros separados de ggml-org) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, .lmk (archivo todo-en-uno), safetensors no indicado |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que se trata de un modelo de pipeline `image-text-to-text`, con un proyector de vision acoplado al modelo de lenguaje. El componente de decodificacion especulativa DFlash-2 (2,8B parametros) actua como drafter: genera propuestas de tokens que el modelo objetivo verifica, lo que puede reducir la latencia de generacion cuando la tasa de aceptacion es alta. El rendimiento depende del dispositivo, la carga de trabajo y la tasa de aceptacion.

El empaquetado de lm-kit no recuantiza los pesos: utiliza los ficheros INT4 originales de Meta. Se ofrecen tambien ficheros BF16 separados procedentes de ggml-org para quienes necesiten precision completa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante proyector de vision.
- Tool calling y function calling (etiqueta `tool-calling`).
- Decodificacion especulativa con drafter DFlash-2 integrado, activable o desactivable en carga.
- Contexto largo de hasta 1.048.576 tokens.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion, aunque el soporte de tool calling lo habilita parcialmente.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens), lo que permite mantener historiales extensos de cliente sin truncar informacion relevante.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en una misma conversacion.
- Asistentes con tool calling: la etiqueta `tool-calling` indica soporte para invocar funciones externas, lo que permite integrarlo en flujos de automatizacion que consultan APIs o bases de datos.
- Generacion de codigo asistida: puede integrarse en entornos de desarrollo que requieran razonamiento sobre fragmentos de codigo e imagenes de errores o diagramas de arquitectura.
- Procesamiento de contexto largo en investigacion: con 1M de tokens de ventana, es adecuado para tareas de resumen o preguntas sobre corpus extensos, siempre que el hardware permita manejar el contexto.
- Despliegue en aplicaciones .NET: el ejemplo de la model card muestra integracion directa con LM-Kit en C#, lo que facilita su uso en aplicaciones de escritorio o servicios backend en ese ecosistema.
- Aceleracion de inferencia en dispositivos limitados: el drafter DFlash-2 integrado permite reducir latencia en GPUs consumer cuando la tasa de aceptacion es favorable, sin necesidad de descargas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo INT4 Q4_K todo-en-uno ocupa 19.234.548.756 bytes (aprox. 19,2 GB), por lo que se necesita al menos esa cantidad de memoria mas overhead del runtime y del contexto KV. Con contexto largo (hasta 1M tokens) el consumo de KV cache crece de forma significativa; la model card recomienda empezar con un contexto de trabajo menor.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, una GPU con 24 GB (por ejemplo RTX 4090) puede alojar el archivo INT4 con contexto moderado; para contexto largo o BF16 se requieren GPUs de datacenter (A100, H100) con 40-80 GB.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas usando la cuantizacion INT4 Q4_K y contexto reducido.
- Opciones de despliegue: LM-Kit (runtime nativo con carga por `ModelID`), GGUF compatible con llama.cpp y derivados; los ficheros BF16 separados de ggml-org permiten otros runners GGUF. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del dispositivo, la carga y la tasa de aceptacion del drafter.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base `meta-models/Muse-Glimmer-1.5-30B`, del que esta ficha es una redistribucion cuantizada en INT4 con drafter integrado. No se han identificado alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo base de Meta, se recomienda consultar su model card original y su politica de uso.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contexto muy largo.
- Limitaciones de contexto o idioma: la ventana de 1.048.576 tokens es amplia, pero la model card advierte de que hay que empezar con un contexto de trabajo menor para ajustarse al hardware. No se listan idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se remite a la licencia y politica de uso del modelo original de Meta, que pueden imponer condiciones adicionales.
- Caveats para produccion: el drafter DFlash-2 requiere un runtime compatible (build de LM-Kit con soporte DFlash-2); el archivo todo-en-uno necesita LM-Kit, y los ficheros GGUF del drafter requieren un modelo objetivo compatible. La decodificacion especulativa puede desactivarse si el placement no la soporta. El rendimiento depende de la tasa de aceptacion del drafter.
- El archivo `.lmk` tiene un SHA-256 publicado (`bc086125023ee0f91dfafc734b2b1c3ec6a1423ba0f3ae418b5f2c83f2d453f7`) que conviene verificar tras la descarga.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/lm-kit/muse-glimmer-1.5-30b-lmk
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ficheros INT4 originales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Ficheros BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa

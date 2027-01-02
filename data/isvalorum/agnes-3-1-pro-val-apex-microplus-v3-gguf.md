# IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF es una cuantización GGUF del modelo multimodal Agnes-3.1-Pro (desarrollado por Agnes-AI), publicada por IsValorum dentro de la serie APEX. Se trata de un modelo mixto de tipo image-text-to-text pensado para ejecutarse localmente con llama.cpp y otros motores compatibles con GGUF, en lugar de requerir la versión BF16 completa (~321 GiB).

La cuantización reduce la huella a 51,77 GiB en el tier MicroPlus (de una familia que va de 49,20 GiB a 64,48 GiB), aplicando una asignación de precisión por tensor auditada y calibrada con imatrix. La ficha del repositorio menciona arquitectura MoE (mixture of experts) con componentes PLE y n-gram en el modelo base, además de un adaptador multimodal `mmproj` para entrada de imagen y texto, y una licencia Apache 2.0 que facilita el uso comercial.

Su relevancia radica en permitir inferencia local de un modelo multimodal de gran tamaño con una huella que cabe en estaciones de trabajo con múltiples GPU, aunque sigue estando muy por encima de lo que admite una GPU de consumo individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes PLE y n-gram (según etiquetas del repositorio); multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; conjunto APEX (MicroPlus, PicoPlus, NanoPlus, MiniPlus, BF16); precisión por tensor (p. ej. `Q6_K`, `Q4_K`, `Q8_0`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con adaptador multimodal `mmproj` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base Agnes-3.1-Pro utiliza una arquitectura MoE con componentes etiquetados como PLE y n-gram, aunque no se detallan el número de parámetros totales ni los activos, ni el mecanismo exacto de esos componentes. El pipeline es image-text-to-text, por lo que dispone de un adaptador multimodal (`mmproj`) que procesa imágenes junto con texto. No se han publicado datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La cuantización MicroPlus ha sido auditada a partir del GGUF físico y aplica una asignación de precisión por capa y tensor: por ejemplo, `output.weight` en `Q6_K`, `token_embd.weight` en `Q4_K` y determinadas proyecciones de atención (capas 3 a 55 en pasos de 4) en `Q8_0`. El repositorio incluye un mapa completo por tensor (`tensor-map.tsv`) y menciona el uso de imatrix para calibrar la cuantización.

## Capacidades

- Generación de texto y razonamiento (sin benchmarks publicados que lo cuantifiquen).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text con `mmproj`).
- Compatible con tool calling / function calling a nivel de formato de chat (no detallado en la información disponible).
- Ejecución local mediante llama.cpp (CUDA, Vulkan, CPU) y motores compatibles con GGUF.
- Integración con V-Agent, agente de escritorio para Windows del mismo autor, con servidores MCP para ficheros, comandos, búsqueda web, navegador y descargas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un modelo multimodal grande en estación de trabajo: con 51,77 GiB en MicroPlus, puede cargarse en equipos con 2-4 GPU de 24-48 GB para tareas de descripción de imágenes, extracción de información de documentos escaneados o diálogo sobre capturas.
- Automatización documental con imágenes: combinación de entrada de imagen y texto para clasificar, resumir o extraer campos de facturas y formularios dentro de un pipeline local sin enviar datos a la nube.
- Agente local con herramientas: integrado en V-Agent o en un bucle propio con llama.cpp para ejecutar tareas multi-paso (búsqueda web, lectura de ficheros, descarga de modelos) con aprobación por acción.
- Desarrollo y evaluación de cuantizaciones: el mapa por tensor y las variantes de la familia APEX permiten comparar calidad frente a tamaño en un mismo modelo base.
- Prototipado de asistentes de código en local: uso con llama.cpp como backend de un asistente de programación sin dependencia de API externa, siempre que el hardware lo permita.
- Investigación en eficiencia de cuantización: el uso de imatrix y precisión selectiva por tensor sirve como caso de estudio reproducible para medir el impacto de cada decisión de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al menos ~52 GiB solo para los pesos en MicroPlus; con caché KV y el adaptador `mmproj`, se recomienda margen adicional (orientativamente 60-70 GiB según contexto).
- GPU recomendadas: configuraciones multi-GPU con 2×A100 40 GB, 2×L40S, 4×RTX 4090 (24 GB) o una H100 80 GB. No cabe en una GPU de consumo individual.
- Consumer GPU: no es viable en una sola RTX 4090/3090 por tamaño; solo mediante reparto entre varias GPU o descarga parcial a RAM (con caída fuerte de rendimiento).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows), y otros motores compatibles con GGUF; el repositorio no menciona configuraciones para vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Huella | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agnes-3.1-Pro VAL-APEX MicroPlus V3 (este) | 51,77 GiB | no disponible | Apache 2.0 | Cuantización GGUF auditada con imatrix |
| Agnes-3.1-Pro VAL-APEX PicoPlus V3 | 49,20 GiB | no disponible | Apache 2.0 | Menor huella, misma familia |
| Agnes-3.1-Pro VAL-APEX NanoPlus V3 | 55,77 GiB | no disponible | Apache 2.0 | Mayor huella, misma familia |
| Agnes-3.1-Pro VAL-APEX MiniPlus V3 | 64,48 GiB | no disponible | Apache 2.0 | Mayor huella, misma familia |
| Agnes-3.1-Pro BF16 | ~321,0 GiB | no disponible | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar la degradación de calidad frente al BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria documentada.
- Los datos de parámetros, contexto e idiomas no están disponibles, lo que dificulta planificar el despliegue.
- La cuantización reduce precisión de forma selectiva; tareas sensibles (matemáticas, código largo) pueden degradarse más que en BF16.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Agnes-AI/Agnes-3.1-Pro antes de producción.
- El tamaño de 281,5 GB del repositorio incluye múltiples variantes; descargar solo los ficheros necesarios.
- La mención de V-Agent y del soporte en Ko-fi procede de la model card del autor y no constituye una recomendación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Familia APEX: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF, https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF, https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF
- Variante abliterada: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- BF16 abliterado: https://huggingface.co/IsValorum/Agnes-3.1-Pro-Abliterated-BF16-GGUF
- V-Agent: https://github.com/IsValorum/V-Agent y https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum

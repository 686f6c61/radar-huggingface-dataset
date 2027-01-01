# IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF

## Resumen
Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF del modelo multimodal Agnes-3.1-Flash, publicada por IsValorum dentro de su serie APEX. El modelo base, Agnes-AI/Agnes-3.1-Flash, es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de imagen y texto (pipeline image-text-to-text) y arquitectura con componentes PLE, n-gram y MTP según las etiquetas de la model card.

La cuantizacion emplea una estrategia selectiva de precisión por tensor (imatrix), manteniendo tensores críticos en Q6_K y Q8_0 y reduciendo el resto, con un footprint de aproximadamente 17,08 GiB para la variante MiniPlus. El repositorio incluye proyección multimodal (mmproj) para inferencia de visión con llama.cpp.

Es relevante porque permite ejecutar localmente un modelo multimodal MoE de gran tamaño en hardware de consumo o estaciones de trabajo, con soporte nativo en llama.cpp y en el agente de escritorio V-Agent del mismo autor, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con componentes PLE, n-gram y MTP según etiquetas de la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, número no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion selectiva por tensor: Q6_K en `output.weight` y `token_embd.weight`, Q8_0 en capas de atención y gates (según mapa auditado); resto de tensores con precisión variada; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyección multimodal mmproj |

## Arquitectura y entrenamiento
El modelo base Agnes-3.1-Flash es un transformer MoE multimodal desarrollado por Agnes-AI, orientado a tareas de imagen-texto (image-text-to-text). Las etiquetas del repositorio indican componentes técnicos como PLE (probablemente Per-Layer Embeddings o mecanismo equivalente), módulos de n-gram y MTP (Multi-Token Prediction). No se dispone de detalles sobre número total de parámetros, parámetros activos por token, número de capas ni longitud de contexto.

Respecto al entrenamiento, no se ha publicado información sobre número de tokens, composición del dataset, fases de RLHF/DPO ni otros detalles del proceso de entrenamiento en la información disponible. La cuantización APEX de IsValorum aplica una asignación de precisión auditada tensor por tensor: los tensores globales (`output.weight`, `token_embd.weight`) en Q6_K y las capas de atención y gates en Q8_0, con el resto reducido para minimizar el footprint manteniendo la calidad en componentes sensibles. El repo incluye además un mapa completo por tensor (`tensor-map.tsv`).

## Capacidades
- Generación de texto multimodal: entrada combinada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y comprensión de imágenes, con soporte de proyección multimodal (mmproj) para llama.cpp.
- Generación de texto y respuesta a instrucciones (capacidad base inferida del tipo de modelo; no detallada en la información disponible).
- Soporte multi-token prediction (MTP), lo que puede habilitar decodificación especulativa en llama.cpp cuando el runtime lo soporta.
- Componentes n-gram para mejorar la coherencia en secuencias locales (según etiquetas).
- No se confirma en la información disponible soporte de tool calling, function calling, agentes o capacidades de audio.

## Casos de uso
- Inferencia multimodal local en escritorio: ejecutar el modelo GGUF con llama.cpp (CUDA, Vulkan o CPU) para describir, resumir o analizar imágenes sin enviar datos a la nube, gracias al footprint de ~17 GiB en la variante MiniPlus.
- Agente de escritorio con herramientas: integrar el modelo en V-Agent (agente Windows del mismo autor) con sus 7 servidores MCP para tareas de ficheros, búsqueda web, navegador y descargas, combinando visión y texto en flujos autónomos supervisados.
- Procesamiento de documentos con imágenes: extraer información de capturas, diagramas o formularios combinando el modelo con tuberías de OCR externas y el proyector mmproj.
- Asistencia de código con contexto visual: depurar interfaces o errores de UI a partir de capturas de pantalla en entornos de desarrollo sin conexión.
- Prototipado e investigación: evaluar un modelo MoE multimodal cuantizado en estaciones de trabajo con una sola GPU de 24 GiB, sin necesidad de infraestructura de centros de datos.
- Aplicaciones aisladas con requisitos de privacidad: despliegues en entornos sin acceso a internet (factory floor, laboratorios, sanidad) donde la inferencia debe ser 100 % local y bajo licencia permisiva Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 17,08 GiB para el fichero MiniPlus; el contexto y los buffers KV de llama.cpp añaden memoria adicional no especificada.
- GPU recomendadas: tarjetas con 24 GiB o más (RTX 3090, RTX 4090, RTX 5090, A6000, L40S, A100, H100) para cargar el modelo completo en VRAM con margen para contexto.
- Cabe en GPU de consumo: sí, en GPU de 24 GiB o superiores; en tarjetas de 16 GiB o menos será necesario recurrir a variantes de menor footprint de la familia (MicroPlus 11,78 GiB, PicoPlus 10,77 GiB) o a offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), el agente V-Agent con motor llama.cpp/Strata/PolyStrata, y otros runtimes compatibles con GGUF que soporten mmproj (LM Studio, por ejemplo); TGI y vLLM no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye datos de benchmarks ni comparativas con modelos equivalentes. Dentro de la propia familia APEX existen variantes con distinto footprint:

| Variante | Footprint | Relación con el modelo base |
|---|---|---|
| MiniPlus (este repo) | 17,08 GiB | Base y Abliterated disponibles |
| NanoPlus | 13,74 GiB | Base y Abliterated disponibles |
| MicroPlus | 11,78 GiB | Base y Abliterated disponibles |
| PicoPlus | 10,77 GiB | Base y Abliterated disponibles |
| BF16 (finetune) | 78,0 GiB | Upstream BF16 y Abliterated BF16 |

## Limitaciones y advertencias
- No se dispone de información sobre sesgos, idiomas soportados ni calidad en tareas específicas del modelo base; conviene evaluar antes de producción.
- Riesgo de alucinación inherente a modelos de lenguaje y multimodales; las aluciones sobre contenido de imágenes no están cuantificadas en la información disponible.
- La cuantización selectiva introduce pérdida de precisión en tensores no protegidos; el autor advierte que es una cuantización independiente, no oficial.
- La variante "Abliterated" (sin refusals) se publica por separado; este repositorio corresponde a la variante base.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base Agnes-AI/Agnes-3.1-Flash en la información disponible.
- El soporte de visión requiere cargar además el archivo mmproj compatible con llama.cpp; sin él, el modelo funciona solo en modo texto.
- Repositorio recién creado (0 descargas en la fecha de consulta), sin validación comunitaria extensa; el peso de 110,7 GB del repo corresponde a todos los ficheros y variantes incluidas.
- Los componentes PLE/n-gram/MTP solo son aprovechables si el runtime de llama.cpp los soporta en la versión utilizada.

## Enlaces
- Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Variante Abliterated MiniPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-GGUF
- Herramienta V-Agent: https://github.com/IsValorum/V-Agent
- Donaciones del autor: https://ko-fi.com/isvalorum

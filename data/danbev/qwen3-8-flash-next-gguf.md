# danbev/Qwen3.8-Flash-Next-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba). Esta ficha concreta, publicada por el usuario danbev, es una conversión a formato GGUF del modelo original, pensada para su ejecución en llama.cpp y en el ecosistema de herramientas compatibles (Llama app, llama serve). El modelo base cuenta con aproximadamente 176.944 millones de parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de gran escala con arquitectura presumiblemente MoE (mezcla de expertos), a juzgar por las referencias a "routed experts", "shared experts" y tensores PLE en las notas de cuantización.

La relevancia de esta publicación radica en que ofrece cuantizaciones GGUF listas para usar (Q8_0, IQ4_NL, Q2_K), un proyector multimodal mmproj en Q8_0 para el codificador de visión, sidecars MTP y un sidecar de borrador DFlash2 para decodificación especulativa. Esto permite desplegar un modelo de gran tamaño en entornos con recursos limitados, algo que con los pesos originales en BF16 sería inviable en hardware de consumo.

No obstante, la información disponible es escasa: la model card es mínima, no se detallan idiomas, no hay benchmarks publicados y la licencia figura como "other" sin especificar términos. Esta ficha refleja únicamente lo que puede verificarse en los datos proporcionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) según las referencias a routed/shared experts; detalles exactos no disponibles |
| Parámetros totales | 176.944.046.977 (≈176,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, IQ4_NL, Q2_K (con mezcla interna: Q2_K en gate/up de expertos enrutados, IQ4_NL en down de expertos enrutados, Q8_0 en tensores no expertos, Q4_0 en embedding PLE) |
| Idiomas soportados | no disponible |
| Licencia | other (términos no especificados) |
| Formato de pesos | GGUF (incluye mmproj Q8_0 para visión, sidecars MTP Q8_0/Q4_0 y sidecar DFlash2 BF16/Q8_0/Q4_0) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de las referencias implícitas en las notas de cuantización: existen "routed experts" (expertos enrutados) y "shared experts" (expertos compartidos), lo que confirma una arquitectura de mezcla de expertos. También se mencionan tensores PLE (probablemente *per-layer embeddings* o similar) y un codificador de visión independiente empaquetado en el mmproj. El modelo base es Qwen/Qwen3.8-Flash-Next, y existen variantes derivadas de terceros (incoai/Qwen3.8-Flash-Next-DFlash2 y nvidia/Qwen3.8-Flash-Next-NVFP4) que sugieren un ecosistema activo de optimización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card tampoco describe innovaciones técnicas del modelo original. Lo único verificable es que la conversión GGUF se realizó automáticamente con la herramienta ggml-org/convert, que incorpora decodificación especulativa mediante un sidecar DFlash2 y sidecars MTP (multi-token prediction), lo que indica que el modelo base soporta predicción multi-token.

## Capacidades

- Generación de texto y conversación multi-turno (tag "conversational").
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con codificador de visión incluido en el mmproj.
- Decodificación especulativa mediante sidecar DFlash2, que acelera la generación.
- Predicción multi-token (MTP) mediante sidecars dedicados.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de razonamiento, código o matemáticas: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Despliegue local de un modelo multimodal de gran escala: gracias a las cuantizaciones Q2_K e IQ4_NL, es posible ejecutar un modelo de ~177 mil millones de parámetros en hardware con VRAM limitada, algo imposible con los pesos BF16 originales.
- Análisis de documentos con imagen y texto: el mmproj Q8_0 permite procesar capturas, diagramas o formularios junto con instrucciones textuales en un mismo flujo conversacional.
- Aceleración de inferencia en producción: el sidecar DFlash2 y los sidecars MTP habilitan decodificación especulativa, reduciendo la latencia por token en servidores compatibles con llama.cpp.
- Integración en la Llama app: la model card indica que puede ejecutarse directamente con `llama serve -hf`, lo que facilita prototipado rápido y pruebas de concepto sin infraestructura propia.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0, IQ4_NL y Q2_K, permite medir el compromiso entre calidad y tamaño en un mismo modelo, útil para investigación sobre cuantización.
- Servicio conversacional con contexto multimodal: el tag "conversational" y el pipeline image-text-to-text lo hacen adecuado para asistentes que reciben imágenes del usuario y mantienen diálogo.
- Investigación en decodificación especulativa: los sidecars BF16/Q8_0/Q4_0 permiten estudiar el impacto del borrador en la velocidad y fidelidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repo (128,6 GB para el conjunto de cuantizaciones), la variante Q8_0 rondaría los 180 GB, IQ4_NL en torno a 90-100 GB y Q2_K alrededor de 50-60 GB; estas cifras son estimaciones y no datos confirmados.
- GPU recomendadas: no especificadas. Por tamaño, las variantes de menor cuantización podrían requerir múltiples GPU (A100 80 GB, H100 80 GB) o configuraciones con memoria unificada.
- ¿Cabe en GPU de consumo? No disponible; con Q2_K podría ser posible en configuraciones de memoria unificada de gama alta, pero no hay confirmación.
- Opciones de despliegue: llama.cpp, Llama app (`llama serve`), y cualquier runtime compatible con GGUF que soporte mmproj y sidecars MTP/DFlash2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia "other" sin términos especificados: es imprescindible consultar la licencia del modelo base (Qwen/Qwen3.8-Flash-Next) antes de cualquier uso comercial.
- La model card es mínima: no documenta sesgos, riesgos de alucinación ni limitaciones de idioma.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- La cuantización Q2_K mezcla tipos (Q2_K en gate/up, IQ4_NL en down) y puede degradar la calidad respecto a Q8_0; no hay evaluaciones publicadas del impacto.
- El modelo fue convertido automáticamente con ggml-org/convert; no se documenta validación manual de la conversión.
- Es una conversión de terceros (danbev), no una publicación oficial de Qwen; la responsabilidad sobre la fidelidad de los pesos recae en el conversor.
- No hay información sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/danbev/Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Variante NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Herramienta de conversión: https://github.com/ggml-org/convert
- Llama app: https://llama.app
- Imatrix de referencia: https://huggingface.co/AesSedai/Qwen3.8-Flash-Next-GGUF

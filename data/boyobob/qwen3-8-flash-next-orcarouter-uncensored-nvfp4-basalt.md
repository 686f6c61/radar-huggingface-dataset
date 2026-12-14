# boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt

## Resumen

Qwen3.8-Flash-Next OrcaRouter-Uncensored NVFP4 Basalt es una conversión al motor de inferencia Basalt del checkpoint abliterado de OrcaRouter, que a su vez deriva del modelo multimodal Qwen3.8-Flash-Next. El resultado es un único fichero `.basalt` autocontenido de 122,6 GiB que incluye pesos, tokenizador, plantilla de chat, drafter MTP para decodificación especulativa, proyector de visión y perfil de expertos. Lo publica el usuario boyobob, no el equipo de Qwen, y su interés práctico reside en que empaqueta un MoE multimodal de 262.144 tokens de contexto en un formato listo para servir sin conversión adicional.

El modelo conserva la arquitectura Mixture-of-Experts del original, con expertos enrutados en NVFP4 (códigos de 4 bits con escalas UE4M3) y proyecciones densas cuantizadas a Q8_0, un formato más cercano al FP8 E4M3 del checkpoint de origen que el Q6_K del pack oficial. La consecuencia medible es una pérdida de velocidad de decodificación de entre el 4 y el 6 % respecto al pack NVFP4 oficial, compensada por una mayor fidelidad numérica en las capas densas.

La característica diferencial es la abliteración aplicada por OrcaRouter: se ha eliminado el comportamiento de rechazo, de modo que el modelo responde a peticiones que el Qwen3.8-Flash-Next original declina. Esto lo hace inadecuado para despliegues sin capas propias de moderación y exige revisar la licencia qwen-community-1.0 antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con atención dispersa estilo qwen_sparse_attention, hyper-connections e indexer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (UE4M3 scales); proyecciones densas, cabeza de salida, embeddings y tabla n-gram en Q8_0; router, norms, hyper-connections, indexer, PLE en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.basalt` (fichero único, 131.656.814.809 bytes / 122,6 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con atención dispersa (`qwen_sparse_attention`), hyper-connections, un indexer y una tabla n-gram asociada a PLE (probablemente positional learned embeddings o componente similar). Incluye un proyector de visión que habilita la entrada de imágenes, coherente con el pipeline `image-text-to-text`, y un drafter MTP (multi-token prediction) que actúa como modelo especulativo para acelerar la decodificación. No se dispone de datos sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esa información no aparece en la model card ni en los metadatos.

El proceso de conversión, documentado en la model card, es el aspecto técnico más relevante. Los expertos enrutados se copian bit a bit desde el checkpoint NVFP4 de OrcaRouter, reubicando los códigos y escalas en los bloques de Basalt con un tail por experto de `1 / weight_global_scale`. Las proyecciones de atención, GDN y expertos compartidos, que en origen son FP8 E4M3 con escala BF16 por fila, se decodifican a f32 y se recuantizan una sola vez a Q8_0. Router, norms, hyper-connections, indexer, PLE, embeddings y cabeza de salida se mantienen en BF16, con norms en F32 y cabeza/embeddings en Q8_0. El drafter MTP, el proyector de visión y el perfil de expertos se copian byte a byte desde el pack oficial de Basalt con verificación SHA-256.

La verificación reportada compara 16 expertos (tres proyecciones cada uno), 24 proyecciones FP8 y 25 filas n-gram contra el checkpoint original decodificado con la fórmula de compressed-tensors: los expertos coinciden dentro de un redondeo float32 (diferencia relativa máxima 5,8e-8), las proyecciones densas dentro del redondeo Q8_0 y las filas n-gram de forma exacta. El conversor requirió un parche local no incluido en Basalt upstream para leer el layout de llm-compressor, por lo que el comando documentado no funciona sobre un checkout estándar.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Entrada de imágenes mediante proyector de visión (pipeline image-text-to-text).
- Decodificación especulativa con drafter MTP, con tasas de aceptación de borradores del 67-72 % en prosa y conversación y del 96-97 % en salida estructurada.
- Modo de respuesta sin rechazo (abliterated): responde a peticiones que el modelo original declina.
- Salida estructurada de alta velocidad, adecuada para JSON, SQL y formatos con gramática fija.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.

## Casos de uso

- Procesamiento de documentos largos con imágenes: informes, contratos o expedientes de cientos de páginas que combinan texto y figuras caben en la ventana de 262.144 tokens, evitando troceado y pérdida de contexto entre fragmentos.
- Extracción estructurada a gran escala: la tasa de aceptación de borradores del 96-97 % en salida estructurada y los 564 t/s de decodificación en ese régimen lo hacen adecuado para generar JSON o registros tabulares en pipelines de ingestión.
- Análisis de capturas y diagramas técnicos: el proyector de visión permite describir interfaces, leer gráficos o interpretar diagramas de arquitectura junto con texto de contexto extenso.
- Asistencia conversacional de dominio con contexto acumulado: los 288 t/s en conversación y la ventana larga permiten mantener sesiones prolongadas con historial completo sin resumen intermedio.
- Investigación sobre alineación y abliteración: sirve como referencia para estudiar qué comportamientos cambian al eliminar el rechazo, comparando respuestas contra el pack oficial de Basalt en prompts fijos.
- Despliegue en una sola GPU Blackwell de 32 GB: la configuración documentada mantiene los expertos residentes en RAM y el resto en VRAM, lo que permite servir el modelo en estaciones de trabajo con RTX 5090.
- Generación de código y texto técnico extenso: no hay benchmarks publicados que respalden esta capacidad, por lo que debe validarse empíricamente antes de adoptarla en producción.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de velocidad de `basalt-bench` con semilla 7 y KV int8, sobre RTX 5090 a 600 W, Ryzen Threadripper PRO 7965WX, 64 GB de RAM y build `7d516ee073`, comparando este fichero con el pack NVFP4 oficial:

| Prueba | NVFP4 oficial (denso Q6_K) | Este fichero (denso Q8_0) | Borradores aceptados (oficial / este) |
|---|---:|---:|---|
| Lectura de prompt, 16K tokens | 7.250 t/s | 7.130 t/s | — |
| Decodificación, conversación | 299 t/s | 288 t/s | 70,5 % / 71,9 % |
| Decodificación, estructurada | 593 t/s | 564 t/s | 97,3 % / 96,8 % |
| Decodificación, prosa | 306 t/s | 288 t/s | 69,5 % / 67,3 % |

El autor califica estas cifras como medición de desarrollo, no como número de titular. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y la propia model card indica que la puerta de calidad PPL/KLD de Basalt no se midió.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: el motor Basalt y el formato NVFP4 requieren esta generación; no funciona en Ampere, Ada ni arquitecturas anteriores.
- VRAM: la configuración documentada apunta a una GPU de 32 GB con el resto de expertos en RAM del sistema.
- RAM: 64 GB en la máquina de referencia; el fichero completo ocupa 122,6 GiB en disco.
- GPU recomendadas: RTX 5090 (32 GB) según la configuración del autor; otras Blackwell de mayor VRAM (B200, RTX PRO 6000) no están documentadas pero serían compatibles en principio.
- Despliegue: exclusivamente mediante `bin/basalt serve` con un `basalt_config.json`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: 288 t/s en conversación y prosa, 564 t/s en salida estructurada, 7.130 t/s de lectura de prompt a 16K tokens.
- KV cache en int8 según la configuración de ejemplo, con `max-context` a 262144 y `resident-experts` activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (OrcaRouter Uncensored NVFP4 Basalt) | no disponible | 262.144 | `.basalt` | qwen-community-1.0 | Denso Q8_0, abliterado, solo Basalt |
| jesdga/Qwen3.8-Flash-Next-Basalt (pack oficial NVFP4) | no disponible | 262.144 | `.basalt` | qwen-community-1.0 | Denso Q6_K, sin abliterar, 4-6 % más rápido |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | no disponible | no disponible | compressed-tensors | no disponible | Checkpoint de origen, abliterado, requiere conversión |
| Qwen3.8-Flash-Next original | no disponible | no disponible | no disponible | qwen-community-1.0 | Modelo base con rechazo intacto |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a estas alternativas; la comparación se limita a formato, licencia y velocidad.

## Limitaciones y advertencias

- Modelo abliterado: responde a peticiones que el original rechaza. Requiere capas propias de moderación y revisión legal antes de cualquier despliegue público.
- Licencia qwen-community-1.0: debe revisarse el texto completo para uso comercial; la etiqueta de Hugging Face figura como "other" y el autor no aclara restricciones adicionales.
- Dependencia total de Basalt y de GPU Blackwell: no hay rutas de despliegue alternativas, lo que limita portabilidad y opciones de escalado.
- El conversor empleado no está en Basalt upstream: reproducir la conversión exige un parche local no publicado.
- No se ha medido la puerta de calidad PPL/KLD de Basalt, por lo que se desconoce la degradación de perlingüidad frente al checkpoint original.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de seguimiento de instrucciones.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin evaluación.
- Soporte de tool calling y razonamiento agéntico no documentado en la información disponible.
- Solo 1 like y 26.924 descargas en Hugging Face: modelo de nicho con validación comunitaria escasa.
- Throughput medido en una única máquina y con una sola ejecución por prueba; la variabilidad no está caracterizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt
- Modelo base (checkpoint abliterado): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Pack oficial NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/features.md

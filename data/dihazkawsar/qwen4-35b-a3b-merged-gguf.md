# dihazkawsar/Qwen4-35B-A3B-Merged-GGUF

## Resumen

Qwen4-35B-A3B-Merged-GGUF es un conjunto de cuantizaciones GGUF publicadas por el usuario dihazkawsar a partir del merge Qwen4-35B-A3B-Merged, un modelo multimodal de tipo mixture-of-experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El paquete incluye builds de 1, 2 y 4 bits cuantizadas con `llama.cpp` y una matriz de importancia proporcionada por ThinkingCap, además del proyector de visión BF16 (`mmproj`) necesario para entrada de imagen y vídeo.

El modelo está etiquetado con rasgos de modelo híbrido con módulo Engram, cabeza MTP (multi-token prediction) y una variante «abliterated/uncensored» según los tags del repositorio. Resuelve el problema de ejecutar un modelo MoE multimodal de gran contexto en hardware local con memoria limitada, ofreciendo desde una versión de 19,01 GiB hasta 33,60 GiB. Es relevante ahora por la combinación de soporte multimodal (imagen-texto), ventana gestionada de hasta 32.768 tokens en el ejemplo de ejecución, y disponibilidad directa en ecosistemas como Ollama y LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con módulo Engram y cabeza MTP (según descripción del autor) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub, incluye pesos de visión); el nombre del modelo indica 35B |
| Parámetros activos | No disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de ejecución con `llama.cpp` (`-c 32768`); máximo de entrenamiento no disponible |
| Tipos de cuantización | IQ1_M (1 bit), IQ2_XS (2 bits), Q4_K_M (4 bits), todas con imatrix |
| Idiomas soportados | en, zh, de, fr, es, pt, it, nl, pl, ru, ja, ko, ar, hi, bn, vi, th, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizaciones) y mmproj BF16 para el proyector de visión |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) orientada a inferencia local, con un módulo mencionado en los tags como «engram» y una cabeza de predicción multitoken (MTP). El repositorio GGUF integra en un único archivo los pesos MoE de 35B, la tabla Engram y la cabeza MTP de 2B, lo que simplifica el despliegue sin necesidad de ficheros auxiliares. La modalidad principal es image-text-to-text, con un proyector de visión separado en BF16 de 861 MiB.

No se han publicado en la información disponible detalles del proceso de entrenamiento: número de tokens consumidos, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. Los tags indican rasgos «abliterated» y «uncensored», lo que sugiere ajustes posteriores para reducir rechazos, pero no hay documentación técnica que lo respalde. La cuantización se realizó con `llama.cpp` usando la imatrix de ThinkingCap de bartowski.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking, con parámetros de muestreo diferenciados.
- Comprensión de imagen y vídeo mediante el proyector `mmproj` en BF16.
- Capacidad multimodal de entrada (image-text-to-text) en canal conversacional.
- Soporte multilingüe en 20 idiomas, incluyendo castellano, árabe, hindi, bengalí, vietnamita, tailandés, indonesio y turco.
- Cabeza MTP que permite decodificación especulativa integrada para acelerar la generación.
- Módulo Engram documentado en los tags, sin más detalles técnicos disponibles.
- Coste de cómputo reducido gracias al diseño MoE (parámetros activos inferiores a los totales).
- Variante «uncensored» según los tags del autor.

## Casos de uso

- Asistente local multimodal en escritorio: con Q4_K_M (33,60 GiB) cabe en GPUs profesionales o en sistemas con 64 GB de RAM, permitiendo describir imágenes y mantener diálogo en 20 idiomas.
- Redacción y traducción multilingüe de documentos: la cobertura de idiomas (es, fr, de, ru, zh, ar, bn, etc.) permite pipelines de traducción sin depender de APIs externas.
- Análisis de capturas de pantalla o fotografías en entornos sin conexión: el `mmproj` BF16 añade entrada de imagen directamente en `llama.cpp` mediante `llama-mtmd-cli`.
- Prototipado de agentes con contexto largo: los 32.768 tokens de contexto permiten mantener conversaciones multirronda con historial extenso en máquinas de gama alta.
- Generación de código y consultas técnicas en entornos aislados: se puede ejecutar vía `llama.cpp` o Ollama en estaciones sin acceso a internet corporativo.
- Evaluación de variantes de cuantización: el paquete ofrece IQ1_M, IQ2_XS y Q4_K_M para medir el compromiso calidad-memoria en un mismo modelo, útil en estudios de despliegue.
- Uso embebido con Ollama: `ollama run hf.co/dihazkawsar/Qwen4-35B-A3B-Merged-GGUF:Q4_K_M` simplifica la instalación en portátiles con suficiente memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~33,60 GiB con Q4_K_M, ~21,15 GiB con IQ2_XS y ~19,01 GiB con IQ1_M; añadir ~861 MiB si se usa entrada de imagen.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB, RTX 6000 Ada para Q4_K_M; GPUs con 24 GB pueden alojar IQ1_M o IQ2_XS solos o con offload parcial a CPU.
- En GPUs de consumo: RTX 4090 24 GB consume IQ1_M (19 GB) o IQ2_XS (21 GB) ajustada; Q4_K_M requiere múltiples GPU o descarga de capas a RAM.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-mtmd-cli para multimodal), Ollama y LM Studio; también es compatible con endpoints estándar según los tags del Hub.
- Latencia y throughput: no disponibles; el diseño MoE y la cabeza MTP permiten mayor velocidad que un modelo denso de tamaño equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Merged-GGUF | 35B (~3B activos según nombre) | 32.768 en ejemplo | Sí (mmproj) | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-30B-A3B (referencia de la familia Qwen MoE) | 30B (~3B activos) | hasta 128K en variantes | No en el GGUF base | Apache 2.0 | Hugging Face, Ollama |
| Mixtral 8x7B | 46,7B (~12,9B activos) | 32K | No | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.1 70B | 70B denso | 128K | No | Llama 3.1 | Hugging Face |

La comparación se ofrece solo como referencia estructural; no se han proporcionado datos de rendimiento comparativos en la información disponible.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (IQ1_M, IQ2_XS) degradan sustancialmente la calidad respecto a Q4_K_M y pueden producir razonamiento errático o alucinaciones.
- La variante «abliterated/uncensored» puede generar contenido que incumpla políticas de uso organizacionales; conviene filtrar y validar antes de exponerla a usuarios.
- Riesgo de alucinación estándar en modelos de este tamaño, agravado por la cuantización 1-bit y 2-bit.
- El modelo se distribuye como merge de terceros (dihazkawsar) sobre la familia Qwen; no hay auditoría pública del proceso de merge ni de los modelos fuente empleados.
- La longitud de contexto efectiva depende del backend: 32.768 es el valor del ejemplo, pero el máximo real entrenado no está indicado.
- No hay benchmarks oficiales publicados; cualquier decisión en producción debe basarse en mediciones propias.
- El modelo consume ~19 GiB como mínimo, por lo que no encaja en GPUs de consumo de 16 GB.
- Los idiomas están listados en la model card sin indicación de niveles de calidad por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/dihazkawsar/Qwen4-35B-A3B-Merged-GGUF
- Modelo base (merge): https://huggingface.co/dihazkawsar/Qwen4-35B-A3B-Merged
- GGUF de referencia para la imatrix (bartowski, ThinkingCap Qwen4-35B-A3B): https://huggingface.co/bartowski/bottlecapai_ThinkingCap-Qwen4-35B-A3B-GGUF
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp (referencia citada en la model card)

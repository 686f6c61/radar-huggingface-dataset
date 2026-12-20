# 1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF

## Resumen

Este repositorio es un espejo (re-host) del fichero GGUF Q4_K_M publicado por NVIDIA para su modelo Nemotron-3-Nano-4B, mantenido por el usuario 1bit-MONSTER para su uso con el motor de inferencia "1bit engine" sobre hardware Strix Halo. No se ha recuantizado ni reconvertido el fichero: se redistribuyen los bytes originales de NVIDIA correspondientes a la revisión `ba223d14e45525f7fae81db77ea8cabeb2fc6c25` del repositorio oficial `nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF`.

El modelo base es NVIDIA Nemotron-3 Nano 4B, un modelo conversacional de aproximadamente 3.973.556.832 parámetros (≈4B) en formato GGUF cuantizado a 4 bits (Q4_K_M), con un tamaño de repositorio de 2,8 GB. Está pensado para despliegue en entornos con recursos limitados, incluyendo GPUs de consumo y aceleradores integrados como Strix Halo.

La relevancia de este repositorio es doble: por un lado, ofrece una copia verificable del GGUF oficial de NVIDIA con mediciones de rendimiento publicadas por el mantenedor; por otro, advierte explícitamente de que la calidad de esta cuantización Q4_K_M queda por debajo de su umbral interno (94,2 % de coincidencia top-1 frente al GGUF de precisión completa), recomendando Q8_0 o superior para usos donde la calidad sea crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.973.556.832 (≈4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible en este repositorio no describe la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, uso de RLHF/DPO u otras técnicas). El repositorio es únicamente un espejo del fichero cuantizado Q4_K_M generado por NVIDIA, por lo que no aporta detalles sobre el proceso de entrenamiento ni innovaciones técnicas del modelo original.

El único dato técnico relevante sobre el proceso de cuantización es la medición de fidelidad publicada por el mantenedor: el fichero `NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf` alcanza un 94,2 % de coincidencia top-1 (KLD media de 0,0122) frente al GGUF de precisión completa (BF16) de `unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF`, evaluado sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (fecha de medición: 2026-11-29). El propio mantenedor indica que su umbral de calidad para una cuantización publicitada es del 95 %, por lo que este fichero queda por debajo de ese listón.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere soporte para despliegue como servicio de inferencia.
- Ejecución mediante llama.cpp / motores compatibles con GGUF (el repositorio se usa con el "1bit engine" sobre la ruta GGUF de llama.cpp).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el fichero Q4_K_M de 2,8 GB cabe en GPUs con 4-6 GB de VRAM, permitiendo ejecutar un modelo de 4B en equipos domésticos mediante llama.cpp u Ollama.
- Despliegue en aceleradores integrados (Strix Halo): el mantenedor publica mediciones específicas para esta plataforma (pp512: 1638 tok/s, tg128: 57,6 tok/s con backend Vulkan), lo que lo hace adecuado para prototipos en hardware AMD de gama integrada.
- Chat conversacional de bajo coste: al estar etiquetado como `conversational` y ser compatible con endpoints, puede servir como backend de un asistente conversacional en entornos con restricciones de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de fidelidad (top-1 y KLD) que permiten comparar Q4_K_M frente a Q8_0 o BF16 antes de decidir qué fichero desplegar.
- Pruebas de integración con el motor 1bit: sirve como caso de prueba reproducible para validar la ruta GGUF de llama.cpp en el motor 1bit sobre HRX GPU.
- Entornos de investigación con presupuesto de memoria ajustado: para experimentos donde la huella de memoria importa más que la fidelidad máxima, el Q4_K_M ofrece un equilibrio razonable (94,2 % top-1) a un coste de 2,8 GB en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones del mantenedor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 94,2 % | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0122 | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| pp512 (prefill) | 1638 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| tg128 (generación) | 57,6 tok/s | Strix Halo, backend Vulkan, 2026-09 |

Nota del mantenedor: las mediciones de Strix Halo se tomaron con un backend Vulkan que ya ha sido eliminado del motor; las cifras con la ruta HRX GPU están pendientes de volver a medirse.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 2,8 GB en disco; en inferencia se requiere aproximadamente esa cantidad más overhead de contexto (no disponible cifra exacta).
- GPU recomendadas: no disponible en la información proporcionada. El mantenedor lo ejecuta en Strix Halo (APU AMD) con la ruta HRX GPU del motor 1bit.
- Cabe en GPU de consumo: sí, por tamaño (2,8 GB) es compatible con GPUs de 4-6 GB de VRAM o superiores, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf --device hrx`), y presumiblemente cualquier runtime compatible con GGUF (Ollama, etc., no confirmado en la información).
- Latencia y throughput: pp512 de 1638 tok/s y tg128 de 57,6 tok/s en Strix Halo con Vulkan (medición de 2026-09, backend ya retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-GGUF (Q4_K_M, este repo) | ≈4B | no disponible | GGUF Q4_K_M | nvidia-nemotron-open-model-license | Hugging Face (espejo) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF (oficial) | ≈4B | no disponible | GGUF | nvidia-nemotron-open-model-license | Hugging Face (oficial) |
| unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF | ≈4B | no disponible | GGUF (BF16 y cuantizaciones) | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ≈4B | no disponible | safetensors/BF16 | nvidia-nemotron-open-model-license | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos alternativos de otros fabricantes. La diferencia principal entre este repositorio y el oficial es que este añade mediciones de fidelidad y rendimiento, y advierte de que la calidad Q4_K_M queda por debajo de su umbral del 95 %.

## Limitaciones y advertencias

- Calidad por debajo del umbral del mantenedor: 94,2 % de coincidencia top-1 frente al BF16, por debajo del 95 % que el propio mantenedor exige para una cuantización publicitada. Recomienda usar Q8_0 o superior si la calidad es prioritaria.
- Licencia restrictiva: NVIDIA Nemotron Open Model License; es necesario revisar los términos antes de cualquier uso comercial. El fichero LICENSE del repositorio upstream está vacío (0 bytes) y el texto solo está disponible en el enlace externo de NVIDIA.
- El repositorio no incluye fichero LICENSE propio; solo declara la licencia upstream.
- Sin información sobre sesgos, idiomas soportados, riesgo de alucinación ni limitaciones de contexto: no disponibles en la información proporcionada.
- Las mediciones de rendimiento en Strix Halo corresponden a un backend Vulkan ya eliminado del motor; las cifras actuales con HRX GPU están pendientes de re-medición, por lo que no deben tomarse como representativas del estado actual.
- El repositorio tiene 0 likes y 922 descargas, lo que indica una adopción muy limitada; no hay validación comunitaria extensa.
- Al ser un espejo de bytes sin reconvertir, cualquier problema del GGUF oficial de NVIDIA se hereda sin cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF
- GGUF de referencia para comparación de calidad: https://huggingface.co/unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Familia de modelos del mantenedor: https://huggingface.co/1bit-MONSTER#families

# agkoodanga/glm-4-9b-chat-abliterated-q4_k_m-imatrix

## Resumen

Este repositorio contiene una cuantización Q4_K_M con matriz de importancia (imatrix) del modelo GLM-4-9B-Chat en su variante "abliterated", es decir, con las capas de rechazo eliminadas mediante la técnica de abliteración. El modelo original GLM-4-9B-Chat fue desarrollado por Zhipu AI (THUDM), y la cadena de derivación pasa por `byroneverson/glm-4-9b-chat-abliterated` y la distribución GGUF de `bartowski`, hasta llegar a esta recuantización publicada por `agkoodanga` (AG Koodanga / Genesis Augustine).

El interés de esta release es doble: por un lado, ofrece una versión de 9.400 millones de parámetros en formato GGUF Q4_K_M (unos 6,3 GB de repositorio) apta para GPUs de consumo; por otro, aplica una matriz de importancia calculada con un corpus mixto para reducir la pérdida de perplejidad respecto a la cuantización Q4_K_M estándar. El modelo está orientado a conversación y soporta inglés y chino.

Conviene señalar que el modelo base GLM-4-9B-Chat emplea una arquitectura transformer de 9.400 millones de parámetros con una ventana de contexto de 128.000 tokens (según la documentación pública de Zhipu AI), aunque este repositorio no detalla esos datos en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (GLM-4-9B-Chat de Zhipu AI); detalles de capas no disponibles en la model card de esta release |
| Parametros totales | 9.399.951.360 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card de esta release (el GLM-4-9B-Chat original declara 128.000 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M con matriz de importancia (imatrix); el modelo base abliterated se distribuye también en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (licencia personalizada del GLM-4-9B-Chat original; esta recuantizacion se publica bajo los mismos terminos para uso en investigacion) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una recuantización del GLM-4-9B-Chat abliterated. La arquitectura subyacente es la del GLM-4-9B-Chat de Zhipu AI, un transformer denso de 9.400 millones de parámetros; la model card de esta release no aporta detalles adicionales sobre número de capas, cabezas de atención ni datos de entrenamiento del modelo original.

El proceso de construcción documentado es el siguiente: se parte del GGUF Q8_0 de `bartowski` (9,99 GB) derivado de `byroneverson/glm-4-9b-chat-abliterated`, y se recuantiza a Q4_K_M con una matriz de importancia calculada a partir de un corpus de calibración mixto (split de test de wikitext-2 más código de la biblioteca estándar de Python, aproximadamente 2 MB, 64 fragmentos de 512 tokens). La cuantización se realizó en Kaggle con llama.cpp b13304. La técnica de abliteración elimina la dirección de rechazo del modelo, de modo que este deja de negarse a peticiones que el modelo original rechazaría.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat).
- Generación de código (la model card menciona una prueba de código superada sobre los pesos cuantizados).
- Comportamiento "abliterated": no presenta rechazo ante peticiones que el modelo original rechazaría (la model card indica que la ablación sobrevive a la cuantización Q4_K_M).
- Compatibilidad con `llama-server` y plantilla de chat embebida en los metadatos del GGUF (requiere `--jinja`).
- Soporte de tool calling / function calling: no disponible en la información de esta release (el GLM-4-9B-Chat original sí lo soporta, pero no se documenta aquí).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información de esta release.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo, comparando sus respuestas con las del GLM-4-9B-Chat original en experimentos controlados de evaluación de sesgos y negativas.
- Despliegue local en GPU de consumo: con Q4_K_M (unos 6,3 GB) el modelo cabe en GPUs de 8-12 GB de VRAM, lo que permite ejecutar un chat de 9.400 millones de parámetros en equipos domésticos mediante llama.cpp u Ollama.
- Generación de código en local: la model card documenta que una prueba de código pasa sobre los pesos cuantizados; puede usarse como asistente de programación offline en entornos sin conexión.
- Experimentos de calibración de cuantización: el repositorio sirve como referencia reproducible de cómo una imatrix con corpus mixto (texto + código) mejora la perplejidad frente a una cuantización Q4_K_M estándar.
- Evaluación de plantillas de chat y samplers: la model card recomienda temperatura 0,7-1,0 y `repeat_penalty` 1,10 porque GLM-4-9B es propenso a repeticiones en decodificación greedy; útil para probar configuraciones de muestreo en llama.cpp.
- Chat conversacional en inglés y chino: el modelo conserva el soporte bilingüe del GLM-4-9B-Chat original, adecuado para prototipos de asistente en esos dos idiomas.
- Pruebas de robustez de cuantizaciones: la model card incluye sondas de repetición (160 tokens), de código y de "de-refusal" (con marcos de SSH autorizado y no autorizado) que pueden reutilizarse como batería de pruebas para otras cuantizaciones.

## Benchmarks y rendimiento

La model card incluye una medición de perplejidad sobre un fragmento de wikitext-2 (12.000 caracteres, contexto 1024, llama.cpp b13304):

| Modelo | Perplejidad |
|---|---|
| Q8_0 fuente (abliterated) | 9,709 |
| Q4_K_M publicado por bartowski (abliterated) | 9,851 |
| Esta Q4_K_M con imatrix | 9,618 |

La propia model card advierte que la muestra es pequeña (σ ≈ 0,95) y que la diferencia debe tratarse como un empate con una ligera ventaja para esta build. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para Q4_K_M (el repositorio ocupa 6,3 GB), más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; funcionan RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100. La model card indica `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más (Q4_K_M). En GPUs de 6 GB habría que reducir contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (formato GGUF), y cualquier runtime compatible con GGUF. La model card solo prueba llama.cpp b13304 con CUDA 12.8; advierte que builds más antiguas pueden manejar mal la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GLM-4-9B-Chat abliterated Q4_K_M imatrix) | 9.400 M | No disponible en la model card | other (uso en investigación) | GGUF | Perplejidad 9,618 en wikitext-2 (muestra pequeña) |
| bartowski/glm-4-9b-chat-abliterated-GGUF (Q4_K_M) | 9.400 M | No disponible | other | GGUF | Perplejidad 9,851 en la misma prueba |
| GLM-4-9B-Chat original (zai-org/glm-4-9b-chat) | 9.400 M | 128.000 tokens (según documentación pública) | other | safetensors / GGUF | Modelo base con capas de rechazo intactas |
| Q8_0 abliterated (fuente de esta recuantización) | 9.400 M | No disponible | other | GGUF (9,99 GB) | Perplejidad 9,709; mayor tamaño y calidad de pesos |

## Limitaciones y advertencias

- La abliteración elimina las capas de rechazo del modelo: puede generar contenido que el modelo original rechazaría, con implicaciones éticas y legales según el uso.
- La licencia es "other" (personalizada del GLM-4-9B-Chat original) y esta recuantización se publica solo para investigación bajo los mismos términos; verificar los términos exactos antes de cualquier uso comercial.
- La model card recomienda temperatura 0,7-1,0 y `repeat_penalty` 1,10 porque el modelo es propenso a repeticiones en decodificación greedy o con temperatura baja.
- La evaluación de perplejidad se hizo sobre una muestra pequeña (12.000 caracteres, σ ≈ 0,95), por lo que la ventaja frente al Q4_K_M de bartowski no es estadísticamente concluyente.
- Requiere llama.cpp b13304 o superior con `--jinja` para manejar correctamente la plantilla de chat embebida en el GGUF.
- Solo se documentan capacidades en inglés y chino; el rendimiento en otros idiomas no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la release.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agkoodanga/glm-4-9b-chat-abliterated-q4_k_m-imatrix
- Modelo base abliterated: https://huggingface.co/byroneverson/glm-4-9b-chat-abliterated
- Distribución GGUF de bartowski: https://huggingface.co/bartowski/glm-4-9b-chat-abliterated-GGUF
- GLM-4-9B-Chat original: https://huggingface.co/zai-org/glm-4-9b-chat

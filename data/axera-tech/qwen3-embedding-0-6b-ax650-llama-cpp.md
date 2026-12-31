# AXERA-TECH/Qwen3-Embedding-0.6B-AX650-llama.cpp

## Resumen

AXERA-TECH/Qwen3-Embedding-0.6B-AX650-llama.cpp es un paquete de despliegue del modelo de embeddings Qwen3-Embedding-0.6B (desarrollado originalmente por Qwen) adaptado por AXERA-TECH para ejecutarse íntegramente en la NPU de los SoC AX650 y AX650N mediante el backend ggml-axera integrado en llama.cpp. El paquete incluye los pesos en formato GGUF de 8 bits (`q8_0`) y los binarios ARM64 de llama.cpp (entre ellos `llama-embedding` y `llama-server`) ya compilados para la placa.

El modelo resuelve la vectorización de texto multilingüe (chino, inglés y multilingüe) con salida de 1024 dimensiones normalizadas, pensado para búsqueda semántica y recuperación en dispositivos de borde (edge) sin acceso a GPU ni a la nube. Su relevancia reside en demostrar ejecución 100 % en NPU con llama.cpp sin retorno a CPU, con latencias de 63,10 ms para entradas de 8 tokens y un rendimiento de 1 273 tokens/s en entradas de 314 tokens, manteniendo una similitud coseno media de 0,9986 respecto a la referencia en precisión completa.

El paquete ocupa unos 720 MiB en disco (610 MiB de pesos GGUF más binarios) y consume 968,9 MiB de CMM en la placa, por lo que cabe holgadamente en configuraciones con 4 GiB de CMM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-Embedding, 28 capas, pooling `last`, salida de 1024 dimensiones normalizadas) |
| Parámetros totales | 595 776 512 (~0,6 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración de referencia (`-c 2048 -b 2048 -ub 2048`) |
| Tipos de cuantización | GGUF `q8_0` (8 bits) |
| Idiomas soportados | chino (zh), inglés (en), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no aporta información sobre el entrenamiento del modelo base: se trata de una adaptación de despliegue de Qwen/Qwen3-Embedding-0.6B, un modelo de extracción de características (feature extraction) de 595,8 millones de parámetros con 28 capas que produce vectores de 1024 dimensiones mediante pooling tipo `last` y normalización L2 (`--embd-normalize 2`). El paquete proporciona los pesos convertidos a GGUF `q8_0` y los binarios de llama.cpp (build `28d927588`) compilados para ARM64 con el backend ggml-axera, que permite ejecutar todas las operaciones en la NPU del SoC.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO, ya que no figuran en la información proporcionada. La innovación técnica destacable del repositorio es la adaptación Day-0 del backend ggml-axera al formato GGUF estándar de la comunidad, sin fallback a CPU y con soporte de los modos `llama-embedding` (CLI) y `llama-server --embeddings` (API compatible con OpenAI).

## Capacidades

- Generación de embeddings de texto con salida de 1024 dimensiones normalizadas.
- Extracción de características (pipeline `feature-extraction`) orientada a búsqueda semántica y similitud entre frases.
- Soporte multilingüe (chino, inglés y otros idiomas incluidos en la etiqueta multilingüe del modelo base).
- Pooling configurable (`--pooling last`) y normalización de embeddings (`--embd-normalize 2`).
- Exposición de una API HTTP compatible con OpenAI (`/v1/embeddings`) mediante `llama-server --embeddings`.
- Ejecución en modo CLI mediante `llama-embedding` con control explícito de concurrencia (`-np 2` recomendado en AX650N).
- Ejecución 100 % en NPU sin retorno a CPU, con liberación de recursos al recibir SIGINT.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: desplegar `llama-server --embeddings` en una placa AX650N para indexar y consultar documentos locales (p. ej. manuales técnicos) mediante vectores de 1024 dimensiones con 63,10 ms de latencia en consultas cortas.
- Clasificación y agrupación de textos sin conexión: calcular embeddings con `llama-embedding` y aplicar clustering o similarity search local en entornos industriales donde no se permite salida a la nube.
- Aplicaciones multilingües de FAQ: usar el soporte zh/en/multilingüe para emparejar preguntas de usuario con respuestas predefinidas a partir de similitud coseno (el modelo discrimina sinónimos con coseno 0,9588 frente a 0,2859 en frases no relacionadas).
- Deduplicación de contenidos en pipelines de ingesta: vectorizar lotes de 314 tokens a 1 273 tok/s para detectar documentos duplicados o muy similares antes de almacenarlos.
- Recomendación de contenido embebido: generar embeddings de artículos o productos y servir búsquedas por similitud desde la propia placa AX650N (0,84 QPS en entradas de 1 250 tokens).
- Asistentes de recuperación aumentada (RAG) en red local: usar `llama-server --embeddings` como servicio de embeddings en una placa con 4 GiB de CMM, dejando más de 2,8 GiB libres para el resto del stack.
- Sistemas de seguridad y monitorización en borde: vectorizar registros de texto para detectar anomalías o contenidos similares en tiempo real sin enviar datos fuera del dispositivo.

## Benchmarks y rendimiento

| Prueba | Entrada | Latencia mediana | QPS | Tok/s |
|---|---:|---:|---:|---:|
| Short sentence | 8 tokens | 63,10 ms | 15,85 | — |
| Medium sentence | 314 tokens | 246,37 ms | 4,05 | 1 273 |
| Long sentence | 1 250 tokens | 1 195,0 ms | 0,84 | 1 047 |

| Métrica de precisión | Valor |
|---|---|
| Similitud coseno media frente a referencia en precisión completa (6 frases zh/en) | 0,9986 |
| Similitud coseno mínima | 0,9982 |
| Similitud coseno máxima | 0,9990 |
| Consistencia CLI vs servidor (`llama-embedding -np 2` vs `llama-server -np 1`) | 0,999999 |
| Consumo CMM (`llama-server --embeddings -c 2048 -b 2048 -ub 2048 -np 1`) | 968,9 MiB |
| Memoria del sistema anfitrión (VmRSS / VmHWM) | 415,2 MiB / 415,2 MiB |

## Requisitos de hardware

- Plataforma objetivo: SoC AX650 / AX650N de AXERA (ARM64), con 4 GiB de CMM recomendados (2,8 GiB libres tras cargar el modelo).
- Memoria del sistema anfitrión: 2 GiB de RAM suficientes (415,2 MiB de RSS en ejecución).
- Almacenamiento: 720 MiB para pesos y binarios; recomendado ≥ 1,2 GiB libres.
- No se indican GPU externas ni requisitos de VRAM; la inferencia se realiza en la NPU del SoC.
- Opciones de despliegue: binarios `llama-embedding`, `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity` (build 28d927588), scripts `run.sh` y `bench.sh`, y API `/v1/embeddings` compatible con OpenAI.
- Concurrencia: máximo 2 slots en AX650N; usar `-np 2` en CLI y `-np 1` en modo servidor.
- Latencia y rendimiento: 63,10 ms / 15,85 QPS en entradas de 8 tokens; 246,37 ms / 4,05 QPS en 314 tokens; 1 195,0 ms / 0,84 QPS en 1 250 tokens.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros modelos de embeddings en la información disponible. Las únicas referencias internas son el modelo base Qwen/Qwen3-Embedding-0.6B en precisión completa (similitud coseno media 0,9986 frente a la versión q8_0 en NPU) y la consistencia entre modos CLI y servidor (0,999999).

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos; al ser una adaptación de Qwen3-Embedding-0.6B, hereda las posibles limitaciones del modelo base, no disponibles en esta ficha.
- La cuantización `q8_0` introduce una pequeña degradación frente a la precisión completa (similitud media 0,9986), aceptable para recuperación pero a tener en cuenta en aplicaciones sensibles.
- La ventana de contexto está configurada en 2048 tokens en los ejemplos; no se documentan ventanas mayores ni su impacto en rendimiento o memoria.
- El máximo de concurrencia es 2 slots en AX650N; usar los valores de `-np` documentados para evitar errores.
- Licencia Apache-2.0 (heredada del modelo base), permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- El despliegue está restringido a plataformas AX650 / AX650N; los binarios son ARM64 específicos y requieren las librerías del sistema en `/soc/lib`.
- Es un modelo de embeddings (feature extraction), no un modelo generativo: no admite generación de texto, tool calling ni razonamiento multi-paso.
- Al detener el servidor conviene usar SIGINT (Ctrl+C) para liberar correctamente los recursos de NPU y CMM.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-Embedding-0.6B-AX650-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Licencia Apache-2.0 (incluida en el repositorio): `LICENSE`

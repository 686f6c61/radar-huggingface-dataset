# AtomicChat/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo de lenguaje de 220.000 millones de parámetros (218.938.353.741 pesos totales según los metadatos del Hub) desarrollado por Tencent, con arquitectura MoE (mixture of experts) y una capa de memoria denominada Engram. Esta ficha corresponde a la versión cuantizada en GGUF publicada por AtomicChat, una colección de builds en precisión mixta con tablas imatrix pensadas para ejecutarse en llama.cpp.

La cuantización resuelve un problema práctico: el modelo original ocupa varios cientos de gigabytes y no cabe en hardware de consumo ni en servidores modestos. AtomicChat publica cuatro builds (Q4_K_M, Q3_K_M, IQ2_XXS e IQ1_S) que reducen el peso a entre 74,96 GB y 133,42 GB, repartidos en dos ficheros por build, con la tabla Engram separada del bloque de pesos principales.

Es relevante ahora porque permite ejecutar un MoE de 220B en configuraciones locales con GPU para los pesos y RAM del sistema para la tabla Engram, algo inviable con el checkpoint BF16 original. La versión publicada es solo de texto: omite el proyector de visión y el decodificador especulativo del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla Engram; detalles internos no disponibles |
| Parámetros totales | 218.938.353.741 (unos 220.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama-server usan -c 4096) |
| Tipos de cuantización | Q4_K_M (AD-Q5_K-Q4_K, 4,875 bits/peso), Q3_K_M (experimental GSQ-RCO, 3,941 bits/peso), IQ2_XXS (experimental GSQ-RCO, 3,103 bits/peso), IQ1_S (experimental GSQ-RCO, 2,739 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otros, con enlace a LICENSE en el repositorio) |
| Formato de pesos | GGUF en dos shards por build (parte 1: pesos; parte 2: tabla Engram) |

Tamaños en disco por build:

| Build | Método | Parte 1 (pesos) | Parte 2 (Engram) | Total | Bits/peso |
|---|---|---|---|---|---|
| Q4 · Q4_K_M | AD-Q5_K-Q4_K | 97,78 GB | 35,64 GB (IQ4_NL) | 133,42 GB | 4,875 |
| Q3 · Q3_K_M | GSQ-RCO experimental | 72,21 GB | 35,64 GB (IQ4_NL) | 107,85 GB | 3,941 |
| Q2 · IQ2_XXS | GSQ-RCO experimental | 49,28 GB | 35,64 GB (Q4_0) | 84,92 GB | 3,103 |
| Q1 · IQ1_S | GSQ-RCO experimental | 39,32 GB | 35,64 GB (Q4_0) | 74,96 GB | 2,739 |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash` (revisión `e08355106a4203e212bc512c809912a28d2509ff`). Por los metadatos y la model card se confirma que es un transformer de tipo MoE con aproximadamente 220.000 millones de parámetros totales. La model card de la cuantización menciona un mecanismo llamado Engram, cargado en RAM del sistema mediante `-ot 'per_layer_token_embd[.]weight=CPU'`, que corresponde a una tabla de embeddings por capa de token. No se han proporcionado detalles fechados sobre el número de expertos, el router, el tamaño de la capa, los tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantización de AtomicChat emplea técnicas de precisión mixta: el build Q4 combina cinco bits y cuatro bits (AD-Q5_K-Q4_K) con tablas imatrix; los builds Q3, Q2 y Q1 usan un método propio denominado GSQ-RCO experimental, con la tabla Engram cuantizada aparte (IQ4_NL para Q4 y Q3, Q4_0 para Q2 y Q1). Según la model card, Q3 obtuvo la mayor concordancia Top-1 con BF16 entre los tres builds pequeños sobre dos textos de diagnóstico, y Q2 ahorra 22,94 GB respecto a Q3. Los datos de Q4 y de los builds GSQ-RCO no son comparables directamente porque se evaluaron con textos y posiciones de puntuación distintos.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`).
- Razonamiento extendido con plantilla nativa que usa por defecto el nivel `high` y formato de razonamiento `deepseek` (etiquetas think gestionadas por llama.cpp mediante `--reasoning-format deepseek`).
- Soporte de chat con plantilla Jinja (`--jinja`), incluido el manejo de turnos de sistema y plantilla conversacional.
- Tool calling y function calling: la model card indica que el build Q4 tiene las comprobaciones más extensas de chat y herramientas entre los publicados.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente en la información; el soporte de tools y el modo de razonamiento lo permiten, pero no se documenta con detalle.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub aparece vacío y la model card no los lista).
- Sin visión: los builds omiten expresamente el proyector de visión del modelo base.
- Sin decodificación especulativa: los builds omiten el decodificador especulativo del modelo base.

## Casos de uso

- Asistente técnico local con razonamiento largo: se puede desplegar en un servidor con llama-server y `--jinja --reasoning-format deepseek` para obtener respuestas razonadas con el nivel `high` por defecto; es adecuado porque un MoE de 220B aporta capacidad de razonamiento muy superior a modelos densos de menor tamaño, a costa de exigir un nodo bien dotado.
- Integración de tool calling en un backend de automatización: el build Q4 está validado para chat y herramientas y se sirve como endpoint compatible con la API de chat de llama-server (puerto 8080 en el ejemplo), lo que permite conectar frameworks de agentes sin adaptaciones.
- Servidor interno de chat conversacional para equipos: con contexto de 4096 tokens (`-c 4096 -np 1`) y un único slot de concurrencia, sirve para uso interactivo con baja concurrencia y datos que no deben salir a una API externa.
- Evaluación de calidad bajo compresión extrema: los builds IQ2_XXS e IQ1_S (2,739 bits/peso) permiten estudiar cómo degrada un MoE grande al reducir pesos a 1-2 bits, usando el Top-1 frente a BF16 sobre textos de diagnóstico como métrica.
- Clasificación y extracción de estructura con un modelo muy grande en un nodo con poca memoria: el build IQ1_S (74,96 GB totales) es la única opción de la familia para nodos con menos de 100 GB de almacenamiento y margen ajustado de RAM.
- Inferencia en hardware híbrido GPU+CPU: la arquitectura permite cargar todas las capas en GPU (`-ngl 99`) y dejar la tabla Engram y `per_layer_token_embd` en RAM del sistema, lo que hace viable ejecutar el modelo en estaciones con GPU de gran capacidad de VRAM y mucha RAM.
- Investigación y benchmarking de cuantizaciones imatrix: las cuatro variantes, con checksums SHA-256 por build y notas de cambios (`CHANGES.md`), sirven como referencia reproducible para comparar métodos de cuantización con y sin GSQ-RCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones relativas internas: concordancia Top-1 con BF16 de los tres builds pequeños (Q3 el mejor) sobre dos textos de diagnóstico, y una diferencia de tamaño de 22,94 GB entre Q2 y Q3. No hay MMLU, HumanEval, GSM8K ni ningún otro resultado absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, los pesos en disco van de 39,32 GB (parte 1 de IQ1_S) a 97,78 GB (parte 1 de Q4); la tabla Engram suma 35,64 GB que el ejemplo oficial coloca en RAM del sistema.
- Reparto oficial sugerido: GPU para todos los pesos (`-ngl 99`) y CPU/RAM para `per_layer_token_embd[.]weight` mediante `-ot`, más 35,64 GB de RAM para el fichero parte 2.
- Memoria adicional: la model card advierte de que hay que reservar memoria extra para la caché KV y los buffers en tiempo de ejecución, además de los GB de disco indicados (cifras decimales).
- GPU recomendadas: no disponible en la información. Por volumen de pesos, los builds Q4 y Q3 requieren GPUs con decenas de GB de VRAM y agregación de varias unidades, además de RAM del sistema; los builds Q1 y Q2 reducen la exigencia pero siguen muy por encima de una GPU de consumo con 24 GB.
- ¿Cabe en GPU de consumo? No con un solo acelerador: ni el build más pequeño (74,96 GB totales) cabe en tarjetas de 24 GB o 48 GB. Requiere múltiples GPU o, como mínimo, un escenario híbrido GPU+CPU.
- Opciones de despliegue: llama.cpp (probado con la versión b13681), `llama-server` con API HTTP y plantilla Jinja; los tags incluyen `endpoints_compatible`. El repositorio está orientado a llama.cpp y GGUF, no a vLLM ni TGI.
- Latencia y throughput: no disponibles. Los parámetros de muestreo del ejemplo oficial son `--temp 0.9 --top-p 1.0 --top-k 0`, con `-c 4096 -np 1` (un solo slot).
- Descarga e integridad: usar la CLI de Hugging Face (`hf download`) y verificar con `sha256sum -c SHA256SUMS` dentro del directorio del build.
- Restricción operativa: hay que descargar las dos partes de la misma fila y abrir la parte 1; nunca mezclar ficheros de builds distintos aunque coincidan en tamaño, y conservar los nombres de fichero originales.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la información proporcionada, por lo que la comparación se limita a disponibilidad y formato.

| Modelo / build | Parámetros | Longitud de contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash GGUF (AtomicChat, Q4_K_M) | 218.938.353.741 totales | no disponible | tencent-hy-license | GGUF, 133,42 GB en 2 shards | publicada, 17.098 descargas |
| Hy4.1-flash GGUF (AtomicChat, IQ1_S) | 218.938.353.741 totales | no disponible | tencent-hy-license | GGUF, 74,96 GB en 2 shards | publicada |
| tencent/Hy4.1-flash (base BF16) | 218.938.353.741 totales | no disponible | tencent-hy-license | checkpoint original del Hub | publicada |
| Other 220B class models (no indicados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta análisis de sesgos.
- Riesgo de alucinación: no cuantificado en la información; se trata de un modelo de texto de gran escala sin evaluación publicada.
- Sin visión ni decodificación especulativa: los builds omiten el proyector de visión y el decodificador especulativo del modelo base, por lo que ninguna capacidad multimodal ni aceleración especulativa del original está disponible aquí.
- Idioma y contexto: sin lista de idiomas y con 4096 tokens de contexto en el ejemplo oficial; el límite real del modelo no se indica.
- Licencia: `tencent-hy-license` con `license_type: other`; las condiciones exactas (incluido si se permite uso comercial sin restricciones) están en el fichero LICENSE del repositorio y deben revisarse antes de producción. No se asume permiso comercial por defecto.
- Riesgo de degradación en los builds experimentales: Q3, Q2 y Q1 usan GSQ-RCO experimental, con muy pocas comprobaciones de chat y herramientas documentadas; la model card indica que el build Q4 concentra las verificaciones extensas.
- No comparabilidad de métricas internas: las puntuaciones de Q4 y de los builds GSQ-RCO proceden de textos y posiciones de puntuación distintos y no se pueden compararse directamente.
- Luz de alerta de evaluación: las pruebas de concordancia Top-1 se realizaron sobre solo dos textos de diagnóstico, una muestra muy pequeña.
- Integridad de la descarga: mezclar shards de builds distintos o renombrarlos rompe la carga en llama.cpp. Omitir la verificación de `SHA256SUMS` impide detectar ficheros corruptos.
- Memoria presupuestada a la baja: los tamaños son en GB decimales y sin caché KV ni buffers, de modo que los requisitos reales de RAM y VRAM son mayores que los totales de la tabla.
- Especificidad del backend: el despliegue se demuestra con llama.cpp b13681; versiones anteriores pueden no cargar correctamente la tabla Engram.
- Concurrencia limitada: el ejemplo oficial usa `-np 1`, por lo que el despliegue documentado es de un único slot y no está pensado para alto rendimiento concurrente.
- Datos ausentes en esta ficha: parámetros activos, longitud de contexto oficial, idiomas, benchmarks, requisitos de VRAM y latencias; ninguno está confirmado por la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Perfil del autor en Hugging Face: https://huggingface.co/AtomicChat
- Lista de checksums (build Q4): https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/resolve/main/SHA256SUMS?download=true
- Lista de checksums (build Q3): https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/resolve/main/Q3_K_M/SHA256SUMS?download=true
- Lista de checksums (build Q2): https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/resolve/main/IQ2_XXS/SHA256SUMS?download=true
- Lista de checksums (build Q1): https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/resolve/main/IQ1_S/SHA256SUMS?download=true
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Sitio de Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_hy4_1_flash&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Comunidad Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq

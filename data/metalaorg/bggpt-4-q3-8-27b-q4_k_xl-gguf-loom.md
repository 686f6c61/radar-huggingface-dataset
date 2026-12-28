# metalaorg/BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom

## Resumen

BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom es un paquete de despliegue para AMD Loom del modelo BgGPT-4-Q3.8-27B, un ajuste fino en búlgaro realizado por INSAIT-Institute sobre la arquitectura Qwen3.8-27B. El paquete, publicado por el usuario metalaorg, no es un modelo nuevo: contiene el GGUF cuantizado Q4_K_XL del modelo base reempaquetado como programas `.loom` y una tarjeta `model.json` para servir el modelo en el SoC AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante `loom-serve` o Gufo.

El interés del paquete reside en dos decisiones tecnicas concretas: los tensores fusionados de Gated DeltaNet del GGUF original (`attn_qkv_gate`, `ssm_beta_alpha`) se han renombrado y dividido en 96 tensores sin recuantizar, y se ha aportado el proyector de vision del modelo base (`mmproj-Qwen3.8-27B-bf16.gguf`), ausente en el GGUF publicado por INSAIT. Con ello se habilitan entrada de texto e imagen, contexto de 262144 tokens, canal de razonamiento, llamadas a herramientas nativas y decodificacion especulativa MTP.

El modelo tiene 27.320.697.856 parametros (27,3 B) en 866 tensores, con 64 capas transformer mas un bloque MTP, y esta distribuido bajo licencia Apache 2.0. Su relevancia actual es practica: demuestra que un modelo de 27 B en cuantizacion mixta de unos 17,5 GB de pesos puede ejecutarse en un equipo con memoria unificada, siempre que se cuente con unos 26 GiB para pesos y hasta 16 GiB adicionales de cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (`qwen35`), hibrida: 48 capas Gated DeltaNet recurrentes y 16 capas de atencion completa (capas 3, 7, 11 ... 63), mas bloque MTP en la capa 64 |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q4_K_XL (file_type 17): mezcla ponderada por importancia con 44,3 % Q5_K, 27,0 % IQ4_XS, 16,6 % Q4_K, 11,0 % Q6_K, 0,7 % Q8_0, 0,3 % IQ3_S |
| Idiomas soportados | no disponible en metadatos; la model card menciona búlgaro como idioma de ajuste fino y la arquitectura base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_XL) empaquetado como programas `.loom` + `model.json`; proyector de vision en GGUF BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, con 866 tensores, dimension oculta de 5120 y vocabulario de 248320 tokens. El diseno es hibrido: de las 64 capas transformer, solo 16 son de atencion completa, siguiendo la regla de que la capa `i` usa atencion completa cuando `(i+1) % 4 == 0`; las otras 48 son capas recurrentes Gated DeltaNet con key heads 16, value heads 48, head_k/head_v 128, dimension interna 6144 y kernel de convolucion 4. Las capas de atencion completa usan 24 cabezas de consulta y 4 de clave/valor, head_dim 256, QK RMSNorm por cabeza, puerta de salida en el tensor `attn_gate` y NeXt-RoPE con theta 1e7 aplicado a 64 de las 256 dimensiones por cabeza.

El estado recurrente ocupa 149,6 MiB por fila de peticion, repartidos entre las 48 capas recurrentes, y la cache KV solo se dimensiona por las 16 capas de atencion completa. El FFN es SwiGLU de anchura 17408. Los embeddings no estan atados y no hay tabla de n-gramas posicionales, hyper-connections ni softcap de logits. Para las posiciones de imagen se emplea M-RoPE con secciones [11, 11, 10, 0] intercaladas. La torre de vision tiene 27 capas, hidden 1152, patch 16 y merger 2x2 a 5120 (`qwen3vl_merger`); no viene incluida en el GGUF de INSAIT y este paquete aporta la del modelo base, verificada como bit-identica (diferencia absoluta maxima 0,0 en los 333 tensores de vision).

Respecto al entrenamiento, no se dispone de informacion sobre volumen de tokens, composicion del dataset ni fases de RLHF o DPO; la model card solo indica que el modelo fue ajustado fino por INSAIT para búlgaro. Sobre el reempaquetado, los 96 tensores fusionados de Gated DeltaNet se dividieron en byte, sin recuantizar, manteniendo el tipo de cada tensor y el total de bytes de pesos (17.518.690.304 en ambos sentidos). La equivalencia funcional se verifico con 10 de 10 respuestas greedies identicas byte a byte frente al archivo fusionado original.

## Capacidades

- Generacion de texto conversacional en un marco de chat con etiquetas `<|im_start|>` y `<|im_end|>`, y canal de razonamiento activable mediante `chat_template_kwargs.enable_thinking` (etiquetas think con apertura `<think>\n` y cierre `\n</think>\n\n`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), gracias al proyector de vision aportado, no presente en el GGUF publicado por INSAIT.
- Llamadas a herramientas y funciones nativas; la model card lo declara adecuado para programas agente.
- Decodificacion especulativa mediante MTP integrada en el bloque de la capa 64.
- Contexto largo de 262144 tokens, con estado recurrente de 149,6 MiB por fila y cache KV dimensionada por las 16 capas de atencion completa.
- Multilingue por herencia de la arquitectura Qwen3.8-27B; el ajuste fino documentado es de búlgaro.

## Casos de uso

- Atencion al cliente en búlgaro: el modelo esta ajustado por INSAIT para este idioma y soporta conversaciones multi-turno con 262144 tokens de contexto, lo que permite mantener historicos largos de ticket sin truncar.
- Asistentes de documentos con imagenes: al aceptar entrada de imagen y texto, puede usarse para extraer informacion de capturas, formularios escaneados o figuras de informes y responder preguntas sobre ellas.
- Agentes de automatizacion: las llamadas a herramientas nativas permiten conectar el modelo a APIs internas y encadenar pasos de razonamiento con el canal think activado.
- Despliegue local en estacion de trabajo Strix Halo: el paquete esta construido especificamente para gfx1151 con `loom-serve`, lo que facilita ejecutar un modelo de 27 B en un equipo de sobremesa sin GPU dedicada de datacenter.
- Prototipado de pipelines multimodal en entornos ROCm sobre hardware AMD: los programas `.loom` y `model.json` sirven como referencia para portar otros GGUF con tensores de Gated DeltaNet fusionados.
- Sistemas de codigo asistido con contexto amplio: el modelo hereda la mezcla de capacidades de Qwen3.8-27B y puede recibir repositorios extensos dentro de la ventana de 262144 tokens, aunque no hay datos de rendimiento en tareas de codigo en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de despliegue en Strix Halo obtenidas el 2026-12-26, pero la informacion proporcionada no detalla cifras de throughput o latencia; solo consta la verificacion de equivalencia funcional de 10 de 10 respuestas identicas byte a byte en modo greedy respecto al GGUF original.

## Requisitos de hardware

- VRAM/VRAM unificada: minimo 26 GiB para los pesos estaticos, unos 3 GiB adicionales para el bloque MTP y hasta 16 GiB para la cache KV con FP16 a la longitud maxima de 262144 tokens (64 KiB por token de contexto). En la practica, el formato esta orientado a configuraciones de memoria unificada de alto ancho de banda.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta compatibilidad con NVIDIA ni con otras gamas AMD en la informacion proporcionada.
- Cabida en GPU de consumo: el paquete busca ejecutarse en hardware de consumo de gama alta con memoria unificada; encaja en Strix Halo con 128 GiB asignables, pero no hay datos de su ejecucion en GPUs de consumo con 16 o 24 GB.
- Opciones de despliegue: `loom-serve` y el motor nativo `Gufo` sobre ROCm; el archivo GGUF original podria usarse con otras herramientas GGUF, aunque los tensores de Gated DeltaNet van fusionados y la cache KV del paquete esta configurada por programa `.loom`.
- Latencia y throughput: no disponibles para esta version; la model card indica que el paquete es adecuado para un servidor sin carga con peticiones relativamente pequenas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom (este) | 27,3 B | 262144 | Si (proyector externo BF16) | Apache 2.0 | Paquete Loom para Strix Halo |
| INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF | 27,3 B | 262144 | No (sin tensores de vision) | Apache 2.0 | GGUF original, tensores fusionados |
| loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL | no disponible | no disponible | no disponible | no disponible | Paquete Loom para la misma arquitectura, cuantizacion propia de Unsloth |

## Limitaciones y advertencias

- El GGUF publicado por INSAIT no incluye la torre de vision; quien use ese archivo por separado no tendra entrada de imagen salvo que aporte el proyector del modelo base.
- La cache KV en FP16 limita el contexto practico: 262144 tokens implican hasta 16 GiB adicionales y el total puede acercarse a 42 GiB con pesos, MTP y cache.
- El estado recurrente de 149,6 MiB por fila de peticion hace que el coste de concurrencia crezca por solicitud, no solo por el tamaño del contexto.
- El renombrado de 96 tensores es un cambio de nombres y no esta soportado por el paquete de Unsloth para la misma arquitectura, que valida longitudes de tensor contra su propia mezcla de cuantizacion; portar el modelo a otras pilas exige repetir la division.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones en tareas concretas en la informacion disponible.
- La licencia Apache 2.0 se declara en metadatos y en la model card; el uso comercial es posible, pero conviene revisar las condiciones del modelo base INSAIT-Institute/BgGPT-4-Q3.8-27B.
- El idioma principal documentado es el bulgaro; el rendimiento en castellano no esta verificado en la informacion proporcionada.
- Las mediciones declaradas se realizaron unicamente en Strix Halo; el comportamiento en otras plataformas ROCm no se describe.

## Enlaces

- https://huggingface.co/metalaorg/BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom
- https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- https://huggingface.co/loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL
- https://github.com/ROCm/hrx-system
- https://github.com/loom-fun/loom-skills

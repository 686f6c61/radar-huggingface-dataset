# 4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2

## Resumen

`llm-jp-4.2-8b-thinking-noesis-halo-v2` es un retrofit del modelo de razonamiento japonés-inglés `llm-jp/llm-jp-4.2-8b-thinking`, desarrollado por Altena Works (publicado bajo el usuario `4ltena`). El modelo aplica la arquitectura de memoria jerárquica de KV cache estricta O(1) denominada Noesis-Halo v2 sobre un backbone dense Llama congelado (0-bit), manteniendo los pesos originales bit a bit idénticos y añadiendo un adaptador de gist temático de 1,3 millones de parámetros.

El modelo resuelve el problema del crecimiento continuo de memoria en inferencia de contexto largo: mantiene un uso constante de 208,28 MiB de VRAM y 2.454,4 MiB de RAM de sistema para ventanas de 4K a 64K, sin derrames a disco y con paridad de perplejidad respecto al modelo base con KV completo. Es relevante para despliegues en GPU de consumo (verificado en una RTX 5070 Ti de 16 GB) que necesiten procesar contextos de 65.536 tokens con memoria acotada.

El bundle incluye el template de chat Harmony de OpenAI con aislación del canal `analysis` y purga de etiquetas think al final de cada turno, de modo que solo las respuestas `final` permanecen en la memoria de largo plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense Llama Causal Transformer (32 capas, d_model = 4096) con memoria KV jerárquica Noesis-Halo v2 |
| Parametros totales | 8,59 mil millones (backbone); adaptador de gist adicional de 1.327.105 parámetros |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 65.536 tokens nativos (con memoria O(1) verificada de 4K a 64K) |
| Tipos de cuantizacion | BF16 en el repositorio principal; GGUF Q4_K_M y Q8_0 en repositorio separado |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT para las adiciones y el bundle derivado; Apache-2.0 para los pesos base originales |
| Formato de pesos | safetensors (17,18 GB de backbone + 5,33 MB de adaptador `noesis_halo.safetensors`); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte del backbone dense Llama de `llm-jp/llm-jp-4.2-8b-thinking`: 32 capas, dimensión de modelo 4096, atención GQA con 32 cabezas Q y 8 cabezas KV (d_h = 128), `rope_theta = 500000` y tokenizador Unigram con fallback de bytes de 196.608 entradas (`llm-jp-tokenizer v4.0`). Noesis-Halo v2 añade una memoria KV jerárquica de uso constante con dos niveles: un "GPU Working Desk" fijo de `[Sink(4) | Recall(512) | RecentRing(1024)]` que ocupa 208,28 MiB, y un banco en RAM del sistema de 2.048 bloques (`384R / 512M / 768L / 384D`), diccionario de 16.384 claves y 256 episodios, fijado en 2.454,4 MiB.

El adaptador auxiliar `noesis_halo.safetensors` (1.327.105 parámetros, `d_gist = 256`, `d_mid = 64`) es un codificador de gist temático entrenado con blanqueamiento isotrópico (`alpha=0.55, drop_top_k=4`) sobre 896 pares de entrenamiento y 224 de validación procedentes de WikiText-2 train y texto general limpio no-Claude, sin datos de benchmarks de QA o diálogo. Se reporta una mejora en recuperación de tema: Top-1 de 14,29% a 16,52% y Top-5 de 33,93% a 42,86% frente a estados ocultos al 70% de profundidad. El template de chat OpenAI Harmony está configurado para aislar el canal `analysis` y purgar las etiquetas think al final de cada turno.

## Capacidades

- Generación de texto conversacional multilingüe en japonés e inglés.
- Modo de razonamiento con trace de pensamiento (thinking) canalizado mediante el template Harmony.
- Memoria de contexto largo con uso constante de VRAM y RAM (0 B de crecimiento de 4K a 64K tokens).
- Recuperación de información en flujos de streaming de 64K (798,5 tok/s reportados en la verificación).
- Aislación de etiquetas think para que solo los mensajes `final` persistan en la memoria de largo plazo.
- Recuperación temática mediante el adaptador de gist con recuperación Top-5 verificada del 42,86%.
- Compatibilidad con `transformers` y endpoints compatibles con TGI.
- Motor de inferencia C++17/CUDA propio (`llama.cpp-noesis`) y cuantizaciones GGUF Q4_K_M y Q8_0.

## Casos de uso

- Documentación técnica en japonés con contexto extenso: el modelo mantiene 64K tokens nativos con memoria fija de 208 MiB en GPU, lo que permite procesar manuales o bases de código completas sin crecimiento de VRAM en producción.
- Sistemas de atención al cliente bilingües: la combinación de razonamiento con purga de etiquetas think y memoria episódica de 256 episodios permite mantener coherencia entre turnos largos sin exponer el canal `analysis` al usuario final.
- Aplicaciones embebidas o de escritorio con GPU de 16 GB: la verificación completa se realizó en una RTX 5070 Ti, lo que indica viabilidad de despliegue en hardware de consumo con cuantización Q4_K_M.
- Análisis de logs o informes de streaming largo: el recall en streaming a 798,5 tok/s y la recuperación de memoria revocada sin fugas (`revoked_zero_leak = true`) son adecuados para procesar flujos de datos continuos.
- Investigación en inferencia con memoria jerárquica: el repositorio incluye métricas de verificación de invariantes (causalidad sin lookahead, identidad en corto contexto, paridad de perplejidad) que permiten reproducir los experimentos.
- Integración en pipelines de agentes con tool calling heredado del modelo base: la compatibilidad con el template Harmony y el endpoint type de TGI facilita el despliegue en entornos existentes que ya usan el base `llm-jp-4.2-8b-thinking`.

## Benchmarks y rendimiento

Los datos publicados corresponden a la verificación del retrofit, no a benchmarks estándar de razonamiento o código:

| Configuracion | PPL completas (full-KV) | PPL (modelo) | ΔPPL (todo) | ΔPPL (tardio) | KL | Top-1 |
|---|---|---|---|---|---|---|
| Noesis-Halo v2 (O1-Std, Chunk=8, K=512) | 8,9431 | 8,9282 | -0,167% | -0,301% | 0,00183 | 98,19% |
| Línea base sliding-window (K=0) | 8,9431 | 9,1145 | +1,917% | +3,923% | 0,07276 | 92,18% |

| Invariante | Resultado | Medicion |
|---|---|---|
| Integridad del backbone | PASS | 0-bit diff, SHA-256 verificado |
| Identidad en contexto corto (T=1024) | PASS | diff_bits = 0, max_abs = 0,0 |
| Causalidad sin lookahead | PASS | diff_bits = 0, max_abs = 0,0 (delta futuro 30,0469) |
| Crecimiento GPU/RAM/disco de 4K a 64K | PASS | 0 B GPU / 0 B RAM / 0 B disco |
| Zero-leak en memoria revocada y abstención | PASS | revoked_zero_leak = true, foil_abstained = true, valid_entity_hit = true |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 17,2 GB en BF16 para los pesos del backbone más 208,28 MiB fijos de KV en GPU; el banco de memoria en RAM del sistema ocupa 2.454,4 MiB.
- Con cuantización Q4_K_M (GGUF separado) el backbone puede reducirse a una fracción del peso BF16, aunque no se publica el tamaño exacto del archivo.
- GPU de referencia de la verificación: una RTX 5070 Ti de 16 GB.
- GPU recomendadas para despliegue en BF16: A100, H100 o RTX 4090 para pesos sin cuantizar; en GPU de consumo de 16 GB conviene usar GGUF Q4_K_M.
- Opciones de despliegue: `transformers`, Text Generation Inference (endpoints compatibles), `llama.cpp-noesis` (C++17/CUDA17) y los GGUF Q4_K_M/Q8_0 del repositorio hermano.
- Rendimiento en streaming: 798,5 tok/s reportados en la verificación de recuperación a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2` | 8,59 B dense | 65.536 | 208,28 MiB GPU fijos (4K–64K) | MIT + Apache-2.0 | Hugging Face, GGUF |
| `llm-jp/llm-jp-4.2-8b-thinking` (base) | 8,59 B dense | 65.536 | KV completo creciente con la longitud | Apache-2.0 | Hugging Face |
| Línea base sliding-window (K=0, verificación) | 8,59 B dense | no disponible | sin memoria de largo plazo | no disponible | solo en la verificación del paper |

## Limitaciones y advertencias

- Solo se ha evaluado en japonés e inglés; el rendimiento en otros idiomas no está documentado.
- El adaptador de gist se entrenó exclusivamente con datos de WikiText-2 y texto general limpio, sin datos de QA ni diálogo, por lo que su generalización a dominios conversacionales puede ser limitada.
- La purga de etiquetas think al final de turno implica que el razonamiento intermedio no persiste; si una tarea requiere encadenar razonamientos entre turnos, hay que forzarlo explícitamente.
- La licencia MIT cubre las adiciones y el bundle derivado, pero los pesos base originales siguen bajo Apache-2.0; es necesario cumplir ambas licencias en producción.
- El repositorio principal incluye pesos BF16 de 17,18 GB por lo que no cabe en GPU de consumidor de 16 GB sin cuantizar.
- El modelo no dispone todavía de hábitos de likes estrechos (0 likes) y 155 descargas en el momento de la ficha, por lo que la validación comunitaria es limitada.
- Las métricas de verificación se obtuvieron en un único entorno (RTX 5070 Ti); no se reportan pruebas en otros aceleradores o stacks de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2
- Versión GGUF: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Repositorio de implementación: https://github.com/Altena-Works/Noesis-Halo
- Motor C++17/CUDA: https://github.com/Altena-Works/llama.cpp-noesis
- Verificación de pesos: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/noesis_halo_verification.json
- Métricas: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/noesis_halo_metrics.json
- Licencia MIT: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/LICENSE
- Licencia Apache-2.0 del upstream: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/LICENSE-APACHE-2.0

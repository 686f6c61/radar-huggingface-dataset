# 4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2

## Resumen

`llm-jp-4.2-8b-thinking-noesis-halo-v2` es un retrofit del modelo de razonamiento japones-ingles `llm-jp/llm-jp-4.2-8b-thinking` desarrollado por LLM-jp/NII, publicado por el usuario 4ltena (Altena Works). El modelo añade la arquitectura de memoria jerarquica Noesis-Halo v2, que implementa una memoria KV de coste O(1) estricto: el consumo de GPU y RAM de host permanece constante entre 4K y 64K tokens de contexto, sin crecimiento ni volcado a disco.

La arquitectura subyacente es un transformer causal denso de tipo Llama con 32 capas, `hidden_size = 4096`, atencion GQA (32 cabezas Q / 8 KV), contexto nativo de 65.536 tokens y tokenizador unigram byte-fallback con vocabulario de 196.608 entradas. Los pesos del backbone se mantienen sin modificar (0-bit) respecto al modelo base. Adicionalmente se incluye un adaptador codificador de giro tematico (`noesis_halo.safetensors`, 5,33 MB) y una configuracion Harmony para aislar el canal de razonamiento entre turnos.

El modelo es relevante porque demuestra que es posible mantener recall de contexto largo en un modelo de 8,59B de parametros con solo 208,28 MiB de KV en GPU y 2.454,4 MiB en RAM de host, lo que abre la puerta al despliegue de contexto de 64K en GPUs de consumo como una RTX 5070 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso tipo Llama (32 capas, `hidden_size = 4096`, GQA 32Q/8KV, `rope_theta = 500000`) + memoria Noesis-Halo v2 |
| Parametros totales | 8,59 mil millones (backbone 0-bit sin cambios respecto al base); 1.327.105 parametros adicionales en el adaptador de giro tematico |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens nativos; memoria KV constante de 4K a 64K |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M y Q8_0 disponibles en el repositorio derivado `noesis-halo-v2-GGUF` |
| Idiomas soportados | japones (`ja`) e ingles (`en`) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`) para las adiciones Noesis-Halo v2 y el paquete derivado; los pesos base subyacentes permanecen bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 17,18 GB; `noesis_halo.safetensors`, 5,33 MB); GGUF en repo derivado |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso de tipo Llama con 32 capas, `d_model = 4096`, atencion GQA con 32 cabezas de consulta y 8 de clave/valor (`d_h = 128`) y `rope_theta = 500000`. El tokenizador es unigram byte-fallback de `llm-jp-tokenizer v4.0` con 196.608 entradas y plantilla de chat OpenAI Harmony (`openai_harmony_llm_jp_4`). Los pesos de `model.safetensors` son bit-identicos a los del modelo base `llm-jp/llm-jp-4.2-8b-thinking` (SHA-256 verificado), es decir, no hubo reentrenamiento del backbone.

La innovacion tecnica reside en la capa de memoria Noesis-Halo v2, que sustituye la KV cache completa por una jerarquia de dos niveles: un "escritorio" fijo en GPU de 208,28 MiB (`Sink(4) | Recall(512) | RecentRing(1024)`) y un "banco" en RAM de host de 2.454,4 MiB con 2.048 bloques (`384R/512M/768L/384D`), un diccionario de 16.384 claves y 256 episodios. El codificador de giro tematico (`d_gist = 256`, `d_mid = 64`) aplica un blanqueado isotropico descontaminado (`alpha=0.55`, `drop_top_k=4`) y un residual de bajo rango; se entreno sobre WikiText-2 train y texto general limpio no-Claude (896 pares de entrenamiento, 224 de validacion), sin datos de benchmarks de QA ni dialogo. La validacion de recuperacion tematica muestra un aumento de Top-1 del 14,29% al 16,52% y de Top-5 del 33,93% al 42,86% respecto a los estados ocultos al 70% de profundidad. La configuracion Harmony garantiza el aislamiento del canal `analysis` y la purga del razonamiento al final del turno (`purge_seq_exact = true`, `zero_analysis_in_ring = true`).

## Capacidades

- Generacion de texto en japones e ingles con razonamiento de tipo thinking.
- Modo de razonamiento con etiquetas think, aislando el canal `analysis` del canal `final` mediante la configuracion Harmony.
- Memoria de contexto largo de hasta 65.536 tokens con consumo KV constante (208,28 MiB en GPU, 2.454,4 MiB en RAM de host).
- Recuperacion de entidades y abstenccion ante entidades inexistentes (verificado: `valid_entity_hit = true`, `foil_abstained = true`).
- Purga de memoria revocada sin fugas (`revoked_zero_leak = true`).
- Conversacion multi-turno con memoria episodica en el banco de host.
- Codigo, matematicas: no se han documentado capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados.

## Casos de uso

- Atencion al cliente en japones con historial largo: el modelo gestiona conversaciones multi-turno de hasta 64K tokens con consumo KV constante de 208,28 MiB en GPU, lo que permite mantener sesiones extensas en una sola GPU de consumo.
- Procesamiento de documentos extensos en japones: analisis de informes o contratos de decenas de miles de tokens gracias al contexto nativo de 65.536 tokens y al banco de memoria de host con 2.048 bloques.
- Razonamiento con etiquetas think aislado para aplicaciones sensibles: el canal `analysis` se purga al final del turno y no se persiste en el anillo de memoria, evitando filtrar el razonamiento interno en los outputs.
- Despliegue en GPU de consumo: con el formato GGUF Q4_K_M disponible, el modelo cabe en GPUs de 16 GB como la RTX 5070 Ti empleada en la verificacion del autor, manteniendo recall a 64K.
- Revision de codigo o asistencia tecnica bilingue japones-ingles: el modelo soporta ambos idiomas y la memoria jerarquica permite mantener el contexto de repositorios o conversaciones tecnicas largas.
- Sistemas de recuperacion con abstenccion: la verificacion de "foil abstention" indica que el modelo puede rechazar entidades inexistentes en lugar de alucinarlas, útil en sistemas de QA sobre bases de conocimiento.

## Benchmarks y rendimiento

| Configuracion | PPL completo-KV | PPL modelo | ΔPPL total | ΔPPL tardio | KL | Top-1 |
|---|---|---|---|---|---|---|
| Noesis-Halo v2 (O1-Std, Chunk=8, K=512) | 8,9431 | 8,9282 | -0,167% | -0,301% | 0,00183 | 98,19% |
| Ventana deslizante (K=0) | 8,9431 | 9,1145 | +1,917% | +3,923% | 0,07276 | 92,18% |

Perplejidad medida sobre WikiText-2 TEST con `T = 2048`. El modelo Noesis-Halo v2 mantiene paridad de perplejidad con la KV completa (-0,167%) mientras la ventana deslizante degrada un 1,917%.

| Invariante | Resultado | Medicion |
|---|---|---|
| Integridad de pesos del backbone | PASS | diff 0-bit (SHA-256 de `model.safetensors`) |
| Identidad en contexto corto (`T = 1024`) | PASS | `diff_bits = 0`, `max_abs = 0.0` |
| Causalidad sin lookahead | PASS | `diff_bits = 0`, delta futuro 30,0469 |
| Crecimiento GPU/RAM/disco de 4K a 64K | PASS | 0 B GPU / 0 B RAM / 0 B disco |
| Purga de memoria revocada y abstenccion | PASS | `revoked_zero_leak = true`, `foil_abstained = true` |

Recall en streaming a 64K con velocidad de 798,5 tok/s (resultados detallados truncados en la informacion disponible).

## Requisitos de hardware

- VRAM para inferencia: el escenario verificado por el autor utiliza una GPU de 16 GB (RTX 5070 Ti) con el backbone en BF16 y el escritorio KV de 208,28 MiB en GPU. Los pesos BF16 ocupan 17,18 GB, por lo que en 16 GB la inferencia requiere la variante cuantizada GGUF Q4_K_M o Q8_0 del repositorio derivado.
- RAM de host: 2.454,4 MiB fijos para el banco de memoria jerarquica, independientemente de la longitud del contexto (4K a 64K).
- GPU recomendadas: RTX 5070 Ti 16 GB (verificada por el autor); para BF16 completo se necesitan GPUs con al menos 20 GB (A100 40GB, H100, RTX 4090 24GB).
- Cabe en GPU de consumo: si, con cuantizacion GGUF Q4_K_M/Q8_0 en GPUs de 16 GB o superiores.
- Opciones de despliegue: transformers, text-generation-inference (endpoints compatibles), motor C++17/CUDA `Altena-Works/llama.cpp-noesis`, GGUF para llama.cpp.
- Latencia y throughput: 798,5 tok/s en streaming a 64K segun la verificacion del autor en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llm-jp-4.2-8b-thinking-noesis-halo-v2` | 8,59B | 65.536 | O(1): 208,28 MiB GPU + 2.454,4 MiB RAM | MITNC-1.0 + Apache-2.0 (base) | Hugging Face, GGUF, llama.cpp-noesis |
| `llm-jp/llm-jp-4.2-8b-thinking` (base) | 8,59B | 65.536 | KV completa, crece con el contexto | Apache-2.0 | Hugging Face, transformers |
| Ventana deslizante (K=0) sobre el mismo backbone | 8,59B | 65.536 | Fija, sin memoria episodica | Apache-2.0 | Configuracion interna de Noesis-Halo |

Frente al modelo base, Noesis-Halo v2 conserva el contexto de 65.536 tokens con memoria constante y paridad de perplejidad (-0,167%), mientras que la KV completa escala linealmente con la longitud. Frente a la ventana deslizante, mejora la perplejidad tardia en 4,2 puntos porcentuales y el Top-1 en 6,01 puntos.

## Limitaciones y advertencias

- El modelo solo soporta japones e ingles; el rendimiento en otras lenguas no esta documentado.
- El backbone no fue reentrenado: las capacidades de codigo, matematicas y tool calling heredan las del modelo base y no se han verificado de forma independiente en esta ficha.
- El adaptador de giro tematico se entreno con datos de WikiText-2 y texto general limpio; su recall tematico es limitado (Top-1 del 16,52%, Top-5 del 42,86%), por lo que la recuperacion de informacion muy especifica en contexto largo puede fallar.
- Licencia MITNC-1.0 con clausulas no estandar: revisar el archivo LICENSE antes de uso comercial; los pesos base siguen bajo Apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion externa de la comunidad.
- La verificacion se realizo en una sola GPU (RTX 5070 Ti) por el autor; no hay datos de latencia en otros hardware.
- El recuento de parametros del modelo no esta verificado por la plataforma; las cifras de VRAM derivadas de pesos BF16 pueden variar segun la implementacion.
- La memoria episodica en RAM de host (2.454,4 MiB) debe presupuestarse en servidores multiusuario, ya que se asigna por instancia.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- GGUF cuantizado: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF
- Repositorio Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Motor llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Verificacion de integridad: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/noesis_halo_verification.json
- Metricas: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/noesis_halo_metrics.json
- Licencia MITNC-1.0: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/LICENSE
- Licencia Apache-2.0 base: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2/blob/main/LICENSE-APACHE-2.0

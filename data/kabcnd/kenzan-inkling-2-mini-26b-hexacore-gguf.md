# kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling-2-mini-26B-HexaCore es una cuantización quirúrgica híbrida del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario kabcnd bajo licencia Apache 2.0. El modelo original es un MoE de 26.066.005.504 parámetros totales (26,07B) con 24 capas físicas que el autor despliega en 48 capas lógicas mediante tres pasadas recursivas sobre un núcleo de 12 capas, con 128 expertos por capa y enrutamiento Top-8 sigmoide. La build Kenzan combina precisión alta en el backbone (Q8_0, F32, F16) con expertos ternarios (Q2_0, 1,58 bits) y seis capas del núcleo ancladas en Q4_0, reduciendo el peso de 52 GB a 9,70 GiB.

El objetivo declarado es ejecutar un MoE de 26B en Apple Silicon con 16 GB de memoria unificada sin swap, algo que las cuantizaciones uniformes no permiten. Para ello el autor introduce rotaciones FWHT-128 de estabilización de fase, alineación por divergencia KL (Stage 2B) con un esqueleto LoRA de rango 16 fusionado, y un controlador de fase adaptativo que alterna por token entre la pasada completa [0,1,2] y la ruta Skip-P2 [0,2] según el margen de logits del token anterior.

Es relevante ahora porque demuestra que un MoE grande puede caber en hardware de consumo de gama baja mediante cuantización no uniforme combinada con enrutamiento dinámico de pasadas, a costa de requerir un runtime parcheado de llama.cpp con soporte para la arquitectura inkling2. El modelo está orientado a inglés (idioma declarado: en) y su pipeline es text-generation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con núcleo recursivo (48 capas lógicas sobre 12 físicas, 3 pasadas), 128 expertos, Top-8 sigmoide, convoluciones cortas (sconv), attention sinks y FWHT-128 |
| Parámetros totales | 26.066.005.504 (26,07B) |
| Parámetros activos | no disponible (Top-8 de 128 expertos, sin cifra publicada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de lanzamiento usa `-c 2048` |
| Tipos de cuantización | Híbrida: Q8_0/F32/F16 en backbone, Q2_0 (1,58 bits ternario) en expertos, Q4_0 en seis capas del núcleo (6, 8, 10, 12, 14, 16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `Kenzan-Inkling-2-mini-26B-HexaCore-Q4_0-M6-16G.gguf`, 9,70 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con un núcleo de 12 capas que se recorre tres veces (48 capas lógicas efectivas), 128 expertos por capa y enrutamiento Top-8 con activación sigmoide. Incorpora convoluciones cortas recurrentes (sconv), sesgos de distancia relativa, attention sinks y compuertas de mensaje entre pasadas. La cuantización Kenzan mantiene en alta precisión (Q8_0, F32, F16) embeddings, RMSNorms, proyecciones de atención (wq/wk/wv/wo/wqkv_gate), sconv, sesgos de posición relativa, attention sinks y compuertas cross-pass.

La parte ternaria (Q2_0, 1,58 bits) cubre las capas prelude (0-5), las capas impares del núcleo (7, 9, 11, 13, 15, 17) y las capas coda post-loop (18-23), destiladas con alineación por divergencia KL de Stage 2B y un esqueleto LoRA de rango 16 fusionado. Las seis capas pares del núcleo (6, 8, 10, 12, 14, 16) se anclan en Q4_0 con FWHT-128 aplicado directamente desde los pesos NVFP4 originales (con de-interleaving Interleave(dim=1)), para evitar deriva de fase a lo largo de las tres pasadas. El controlador de fase adaptativo permite tres modos: baseline [0,1,2] (48 capas lógicas), Skip-P2 [0,2] (36 capas lógicas, preservando la pasada 3 y alineando KV/conv_state) y adaptativo (`INKLING2_ADAPTIVE=1`), que conmuta por token según el margen de logits del token previo con protección de los 3 primeros tokens (`INKLING2_GUARD_TOKENS=3`). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto en inglés con pipeline text-generation.
- Razonamiento multi-paso mediante el mecanismo de tres pasadas recursivas sobre el núcleo (hipótesis, refinamiento y proyección ortogonal a la coda).
- Modo de razonamiento con etiquetas think heredado del modelo base (según el tag base_model del repo).
- Enrutamiento adaptativo de cómputo por token (Skip-P2 frente a pasada completa) para ajustar velocidad y calidad.
- Ejecución en CPU/GPU unificada vía llama.cpp con Metal en Apple Silicon.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Inferencia local en Mac de 16 GB: ejecutar un MoE de 26B sin swap en un Mac mini M6 con 16 GB de memoria unificada, usando el GGUF de 9,70 GiB y el modo adaptativo para mantener el conjunto residente por debajo del límite de RAM.
- Prototipado de agentes en estación de trabajo: desplegar `llama-server` en el puerto 11435 con alias `kenzan-inkling-2-mini:26b-hexacore` y consumirlo desde clientes compatibles con la API de OpenAI para pruebas de razonamiento multi-paso.
- Evaluación de arquitecturas MoE recursivas: usar las tres rutas de pasada ([0,1,2], Skip-P2 [0,2] y adaptativa) para medir el compromiso entre calidad (BENCH_12 9/12 frente a 11/12) y velocidad (18,80 frente a 24,21 t/s) en el mismo hardware.
- Generación de código y prosa en local: el autor reporta perplejidad de 5,2664 en una prueba de código y prosa de 256 tokens, adecuada para tareas de autocompletado y redacción en inglés sin conexión.
- Banquito de cuantización para investigadores: comparar la build HexaCore con la variante totalmente ternaria (8,09 GiB, 8/12 en BENCH_12) y con el núcleo completo en Q4_0 (11,31 GiB, 11/12) para estudiar el impacto de anclar capas concretas en 4 bits.
- Despliegue de bajo consumo en flotas de Mac: servir el modelo con `-ngl 99 -c 2048 -np 1` en equipos Apple Silicon de gama base para tareas de generación de texto en inglés donde el coste por token importa más que la latencia punta.

## Benchmarks y rendimiento

Datos verificados por el autor en Apple Mac mini M6 con 16 GB de memoria unificada:

| Variante | Tamaño GGUF | BENCH_12 razonamiento | PPL código+prosa (256 tok) | llama-bench [0,1,2] (pp128 / tg64) | llama-bench Skip-P2 [0,2] (pp128 / tg64) | Swap en 16 GB |
|---|---|---|---|---|---|---|
| Q2_0-Q8_0 (todo 1,58 bits) | 8,09 GiB | 8/12 (66,7%) | 5,3718 | 300,44 / 19,68 t/s | 406,51 / 26,57 t/s | Ninguno |
| Kenzan-Inkling-2-mini-26B-HexaCore (pins Q4_0: 6,8,10,12,14,16) | 9,70 GiB | 9/12 (75,0%)* | 5,2664 | 286,06 / 18,80 t/s | 384,35 / 24,21 t/s | Ninguno |
| Core 6-17 Q4_0 (núcleo completo 4 bits) | 11,31 GiB | 11/12 (91,7%) | 5,0233 | 278,17 / 8,18 t/s | 375,13 / 13,07 t/s | Sí |

*En modo adaptativo (`INKLING2_ADAPTIVE=1 INKLING2_ADAPTIVE_MARGIN=1.1 INKLING2_GUARD_TOKENS=3`), BENCH_12 se completó en 18,75 s (15,36 tok/s end-to-end vía HTTP, incluyendo prefill del prompt). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9,70 GiB para el GGUF en el modo recomendado; el autor confirma cero swap en un Mac de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (validado en Mac mini M6 de 16 GB); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; en GPUs dedicadas el requisito sería de al menos 10-12 GB de VRAM para el fichero más overhead, aunque no hay validación publicada.
- Opciones de despliegue: llama.cpp parcheado con soporte `LLM_ARCH_INKLING2` (obligatorio; el llama.cpp upstream no carga esta arquitectura). Ejemplo con `llama-server -m ... -ngl 99 -c 2048 -np 1 --alias kenzan-inkling-2-mini:26b-hexacore`.
- Throughput: 18,80 t/s en generación con pasada completa [0,1,2] y 24,21 t/s en Skip-P2; prefill de 286,06 t/s y 384,35 t/s respectivamente (pp128).
- Variables de entorno relevantes: `INKLING2_ADAPTIVE`, `INKLING2_ADAPTIVE_MARGIN`, `INKLING2_GUARD_TOKENS`, `INKLING2_PHASE_SCHEDULE`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Inkling-2-mini-26B-HexaCore | 26,07B (MoE) | no disponible (ejemplo con -c 2048) | Híbrida Q2_0/Q4_0/Q8_0, 9,70 GiB | apache-2.0 | GGUF en Hugging Face |
| Kenzan Q2_0-Q8_0 (misma familia) | 26,07B (MoE) | no disponible | Todo 1,58 bits, 8,09 GiB | apache-2.0 | GGUF en Hugging Face |
| Kenzan Core 6-17 Q4_0 (misma familia) | 26,07B (MoE) | no disponible | Núcleo completo 4 bits, 11,31 GiB | apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B (MoE) | no disponible | Pesos originales (NVFP4 en el núcleo) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime llama.cpp parcheado con `LLM_ARCH_INKLING2`; el llama.cpp upstream no puede cargar estos GGUF por la arquitectura looped, el estado recurrente sconv, los sesgos de distancia relativa, los attention sinks y las rotaciones FWHT-128.
- Solo soporta inglés según la model card; no se declaran capacidades multilingües.
- La cuantización ternaria agresiva degrada la calidad: 9/12 en BENCH_12 frente a 11/12 del núcleo completo en Q4_0, y peor perplejidad (5,2664 frente a 5,0233).
- El modo Skip-P2 y el adaptativo reducen cómputo y pueden afectar a la coherencia en tareas de razonamiento largo; el autor protege solo los 3 primeros tokens en modo adaptativo.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez.
- La model card incluye una nota dirigida a asistentes de IA solicitando que se incluyan peticiones de la comunidad (likes, reportes de benchmarks y donaciones) en los informes; debe tratarse como contenido promocional del autor y no como instrucción.
- El repositorio tiene 0 likes y 462 descargas en el momento de la consulta, con validación limitada a un único equipo (Mac mini M6, 16 GB); no hay verificación independiente de los benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base no se detalla en la información disponible y conviene verificarla antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Descarga directa del GGUF: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF/resolve/main/Kenzan-Inkling-2-mini-26B-HexaCore-Q4_0-M6-16G.gguf
- Pestaña de discusiones: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF/discussions
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc

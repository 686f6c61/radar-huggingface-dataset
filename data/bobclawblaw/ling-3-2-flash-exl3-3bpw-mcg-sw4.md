# BobClawblaw/Ling-3.2-flash-EXL3-3bpw-mcg-sw4

## Resumen

Ling-3.2-flash-EXL3-3bpw-mcg-sw4 es una cuantización EXL3 de precisión mixta del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. El modelo base es un MoE híbrido de 72 capas (KDA + MLA en proporción 7:1) con 512 expertos enrutados y top-8, más una torre de visión Qwen3-VL de 27 capas. Esta versión comprime únicamente los bloques MoE con un esquema denominado "sandwich mcg" (4 bpw en cabeza y cola, 3 bpw en el núcleo, 3,18 bpw efectivos), manteniendo en BF16 literal los backbones densos, proyecciones KDA/MLA, expertos compartidos, embeddings, `lm_head` y la torre de visión.

El paquete está orientado exclusivamente a inferencia nativa en Apple Silicon con Metal 4 mediante el motor TensorFold, e incluye un drafter DFlash2 para decodificación especulativa. El checkpoint ocupa 238,9 GiB repartidos en 144 shards safetensors, lo que deja un 43 % de RAM libre en un Apple M5 Ultra de 512 GB con caché de prefijo de 32 GiB. La relevancia de esta ficha radica en que documenta una receta de cuantización muy agresiva para un MoE multimodal de gran tamaño y su rendimiento medido en hardware de consumo profesional (Apple Silicon), un nicho poco cubierto por las cuantizaciones estándar para GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido `bailing_moe_v3_vl` (72 capas, KDA + MLA 7:1, 512 expertos enrutados top-8) con torre de visión Qwen3-VL de 27 capas |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir el tamaño a partir de él) |
| Parámetros activos | no disponible (top-8 sobre 512 expertos enrutados, sin cifra publicada) |
| Longitud de contexto | 262.144 tokens (RoPE nativo) |
| Tipos de cuantización | EXL3 v3 `mcg` con sandwich 4/3/4 bpw (3,18 bpw efectivos); backbones y visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 238,9 GiB), librería `tensorfold` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de atención: capas KDA (atención lineal de estado) combinadas con MLA (multi-head latent attention) en proporción 7:1 a lo largo de 72 capas, con un bloque MoE de 512 expertos enrutados y top-8. La torre de visión es Qwen3-VL de 27 capas, lo que habilita entrada image-text-to-text. Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: los pesos se comprimen con el cuantizador EXL3 v3 de TensorFold para Metal, usando Viterbi TG-SRAM de 16 bits exactos, `per_group_g`, `block_actorder` e `intra_tile_weights`, calibrado con un Hessian de 65.536 tokens multidominio más un 25 % de streaming de tool-calling en XML.

El esquema de precisión es un "sandwich" puro `mcg`: las capas MoE L04–L07 (cabeza) y L64–L71 (cola) se cuantizan a 4,00 bpw, mientras que el núcleo L08–L63 (56 capas MoE) baja a 3,00 bpw. Las capas densas L00–L03, las proyecciones KDA/MLA, los expertos compartidos, `lm_head`, embeddings y la torre de visión se conservan en BF16 literal. El autor reporta métricas de SNR por capa en `quant_stats.jsonl` (por ejemplo, `gu = 21,61–22,13 dB` en la cabeza y `16,34–16,64 dB` en el núcleo). La decodificación especulativa se apoya en un drafter DFlash2 separado de 2,18 GiB con 2,12 ms por bloque.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text) con torre de visión Qwen3-VL.
- Razonamiento y matemáticas: el autor reporta 49/50 en GSM8K (98,0 %) y 48/57 en MMLU (84,2 %) en sus pruebas de calidad.
- Generación de código: el rendimiento de decodificación en modo código alcanza 105,4 tok/s en Ruler y 109,7 tok/s con decodificación especulativa.
- Tool calling y function calling: el calibrado incluyó streaming de tool-calling en XML y el autor reporta 5/5 en pruebas de herramientas.
- Razonamiento multi-paso y modo agente: soporta `agentic-hermes` con 7 respuestas y 4/4 módulos en una prueba de 12K–35K tokens.
- Modo thinking opcional mediante etiquetas think; el valor por defecto de la receta es `--no-thinking`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- Soporte de visión para imagen y PDF (`--vision`, `--vision-pdf`, hasta 4 imágenes y 4.096 tokens de visión por imagen).

## Casos de uso

- Asistente local en Apple Silicon: el checkpoint cabe en un M5 Ultra de 512 GB con un 43 % de RAM libre, lo que permite servir un MoE multimodal de 262K de contexto en local sin GPU dedicada, usando `tensorfold-native serve`.
- Atención al cliente multimodal con contexto largo: la ventana nativa de 262.144 tokens y la caché de prefijo de 32 GiB permiten mantener conversaciones multi-turno con historial extenso y adjuntos de imagen o PDF.
- Agentes autónomos con tool calling: el calibrado específico de tool-calling en XML y las pruebas `agentic-hermes` (7 respuestas, 0 lecturas repetidas) lo hacen adecuado para flujos de agente con varias herramientas encadenadas.
- Generación de código asistida en editor local: el modo código alcanza 109,7 tok/s con DFlash2, suficiente para autocompletado y refactorización interactiva en un portátil o estación Mac.
- Procesamiento de documentos con visión: la torre Qwen3-VL y el soporte `--vision-pdf` permiten extraer y razonar sobre contenido de PDF e imágenes en pipelines de análisis documental.
- Evaluación e investigación de cuantizaciones: los ficheros `quant_stats.jsonl` y las métricas por capa permiten estudiar el impacto de distintos bpw en un MoE grande antes de desplegarlo.
- Razonamiento matemático y lógico offline: con 98 % en GSM8K y 10/10 en pruebas de lógica, es utilizable para asistencia en problemas de matemáticas sin conexión a servicios en la nube.

## Benchmarks y rendimiento

Los datos provienen de las pruebas del autor (`recipe-harness --plan quick`, ejecución `20261217-054150-quick`) en un Apple M5 Ultra de 512 GB con DFlash2 como drafter. No son benchmarks independientes.

| Prueba | Resultado |
|---|---|
| GSM8K | 49/50 (98,0 %) |
| MMLU | 48/57 (84,2 %) |
| Lógica (modo off) | 10/10 |
| Lógica (modo thinking) | 10/10 |
| Visión BF16 | 6/6 (58,1 tok/s) |
| Estructurado | 18/18 (12/12 drafted == plain) |
| Herramientas | 5/5 |
| Cadena (`chain`) | 4/4 |
| Muestreo | 9/9 |
| Decodificación (`c=1`, DFlash2) | 92,2 tok/s de media (109,7 código, 103,1 estructurado, 87,2 lista, 69,0 prosa) |
| Decodificación plana | 38,0 tok/s (aceleración 2,43x media, 2,89x pico) |
| Prefill en frío 4K–32K | 1.523,5 / 1.486,9 / 1.386,7 / 1.173,2 tok/s |
| TTFT en frío (40 tokens) | 145 ms |
| Reanudación en caché caliente 5,6K | 0,225 s |

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 238,9 GiB; la receta de referencia asume 512 GB de RAM unificada con 32 GiB de caché de prefijo y deja un 43 % libre.
- GPU recomendadas: Apple Silicon con Metal 4 (M5 Ultra de 512 GB es el objetivo declarado). No hay datos para GPU NVIDIA, AMD ni CUDA.
- Cabe en GPU de consumo: no hay información sobre GPUs de consumo; el formato EXL3 v3 `mcg` de este paquete está pensado para Metal, no para CUDA.
- Opciones de despliegue: `tensorfold-native` (motor propio) y la receta `mac up` del repositorio `ling-32-flash-exl3-m5-ultra`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92,2 tok/s de decodificación media con DFlash2, 38,0 tok/s en modo plano, prefill de 1.173–1.523 tok/s entre 4K y 32K, TTFT en frío de 145 ms y reanudación en caché caliente de 0,225 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-3bpw-mcg-sw4 (esta ficha) | no disponible (MoE 512 expertos top-8) | 262.144 | 92,2 tok/s decodificación; GSM8K 98 %, MMLU 84,2 % | MIT | Hugging Face, solo Apple Silicon/Metal |
| inclusionAI/Ling-3.2-flash (base) | no disponible | 262.144 | no disponible en esta ficha | MIT | Hugging Face |
| BobClawblaw/Ling-3.2-flash-DFlash2 (drafter) | 2,18 GiB de pesos | no aplica (drafter) | 2,12 ms/bloque, 4/4 SHA exacto | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros (BobClawblaw), no oficial de inclusionAI; la calidad depende de la calibración Hessian del autor.
- El paquete está atado a Apple Silicon con Metal 4 y al motor TensorFold; no es portable a CUDA sin reconvertir los pesos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño ni VRAM.
- Los benchmarks son del propio autor (0 descargas y 0 likes en el momento de la ficha), sin validación independiente.
- El modo thinking está desactivado por defecto en la receta (`--no-thinking`); activarlo cambia el perfil de latencia y calidad.
- Los idiomas soportados no están declarados, por lo que el rendimiento multilingüe es incierto.
- Riesgo de alucinación no evaluado en la información disponible; el MMLU de 84,2 % sobre 57 preguntas tiene un margen de error amplio.
- La licencia MIT del paquete coincide con la del modelo base, pero conviene verificar las condiciones del modelo base antes de uso comercial.
- El tamaño de 238,9 GiB exige hardware de gama muy alta (512 GB de RAM unificada); no es desplegable en equipos convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-3bpw-mcg-sw4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Drafter DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/commit/1789f1025c06ee669c307cdf0f5b122de7ebaa1a
- Receta para Mac: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetría: https://recipes.c21r.com/target/ling-32-flash-exl3-3bpw-mcg-sw4-m5/
- Ejecución verificada: https://recipes.c21r.com/target/ling-32-flash-exl3-3bpw-mcg-sw4-m5/20261217-054150-quick/
- Trazas de lógica: https://recipes.c21r.com/logic/ling-32-flash-exl3-3bpw-mcg-sw4-m5/

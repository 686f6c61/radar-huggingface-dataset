# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg es una cuantización de alta precisión del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario BobClawblaw. Emplea el formato EXL3 con codebook `mcg` y `halves=7` para reducir el peso del modelo aproximadamente a la mitad (239,0 GiB frente a los 475,3 GiB del checkpoint nativo FP8+FP4), manteniendo una divergencia mínima respecto a los pesos originales: +0,239 % de perplejidad global y 0,0348 de KL en FP64 sobre un vocabulario completo de 129.280 tokens.

El objetivo declarado es la ejecución local en Apple Silicon de 512 GB (M3 Ultra y M5 Ultra) con una ventana de contexto de 1.048.576 tokens bajo TensorFold con backend Metal (`dsv41_metal`, NAX v6). La cuantización es mixta: 3,5 bpw para los expertos MoE enrutados (384 expertos, top-6), 6,0 bpw para las proyecciones densas, 8,0 bpw para el LM head y pesos nativos sin modificar para embeddings, normas, routers, torre de visión y módulos DSpark.

Su relevancia radica en que demuestra que es posible servir un modelo MoE de gran tamaño con contexto de un millón de tokens en hardware de consumo de gama alta (Apple Silicon), con decodificación especulativa activada y un rendimiento medido de hasta 272,7 tok/s en código con concurrencia 8. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados, top-6) con proyecciones densas, torre de visión y módulos DSpark de decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 mixta: 3,5 bpw en expertos MoE (`mcg_7`, `halves=7`), 6,0 bpw en proyecciones densas (`mcg_12`, `halves=12`), 8,0 bpw en LM head (`mul1_16`, `halves=16`), pesos nativos BF16/FP8 en embeddings, normas, routers, torre de visión y `mtp.0..2` |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram externas empaquetadas en SSD |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados y selección top-6. La cuantización EXL3 se aplica de forma diferenciada por componente: los expertos MoE reciben 3,5 bpw, las proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`) 6,0 bpw y el LM head 8,0 bpw. Los embeddings, normas, routers, la torre de visión (259 tensores consolidados en el shard 1) y los módulos `mtp.0..2` de DSpark permanecen en su precisión nativa BF16/FP8. Las tablas Engram externas (`L1`, `L14`, aproximadamente 188 GiB) se mantienen sin modificar y se cargan desde SSD, sin ocupar RAM cableada.

La calibración se realizó con Hessianas en cascada completas sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento. El proceso de cuantización busca minimizar la divergencia respecto a los pesos nativos FP8+FP4, y los resultados publicados muestran una perplejidad global de 7,213 frente a 7,196 del modelo nativo. La decodificación especulativa DSpark, con `copies`, duplica el rendimiento de decodificación (99,0 frente a 49,4 tok/s, 2,92 tokens por ronda, 61 % de aceptación).

## Capacidades

- Generación de texto en prosa abierta, ensayos técnicos y narrativa.
- Razonamiento con modo de pensamiento activable y desactivable (thinking on/off), con etiquetas think.
- Generación de código, incluyendo código en modo thinking, con 96,97 % de Top-1 en el split de código frente a los pesos nativos.
- Matemáticas: 50/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Visión integrada: 6/6 en la prueba de visión publicada.
- Soporte de tool calling y function calling (prueba `tools` 1/1 PASS).
- Capacidades agénticas: prueba Hermes de 12K a 22K con 4/4 módulos superados, 0 relecturas repetidas y 88,8 % de acierto en caché caliente.
- Decodificación especulativa mediante DSpark con `copies`.
- Contexto largo de hasta 1M tokens con caché KV de 27,1 GiB en 8 instancias de 1M.

## Casos de uso

- Asistente de código en local: con 123,3 tok/s en código y 119,4 tok/s en código con razonamiento, el modelo puede integrarse en un IDE o en un pipeline de revisión de código sobre Apple Silicon de 512 GB, manteniendo contexto de 1M tokens para repositorios completos.
- Atención al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta, con TTFT de 53 ms en frío y 4 ms en caliente.
- Agentes autónomos multi-paso: el soporte de tool calling y las capacidades agénticas verificadas (Hermes 12K→22K, 4/4 módulos) lo hacen adecuado para flujos de razonamiento encadenado con llamadas a herramientas.
- Análisis de documentos extensos y técnicos: el split técnico mantiene +0,025 % de ΔPPL frente al nativo, lo que permite resumir y responder preguntas sobre documentación técnica de gran volumen sin degradación apreciable.
- Generación de JSON estructurado a alta velocidad: 180,7 tok/s en modo JSON lo hace viable para extracción de datos estructurados en pipelines de ingesta.
- Razonamiento matemático y resolución de problemas: 50/50 en GSM8K-50 con pensamiento desactivado y 10/10 en la compuerta lógica de 10 preguntas en ambos modos.
- Procesamiento multimodal: la torre de visión nativa sin modificar permite tareas de descripción y análisis de imágenes con 31,1 tok/s y 5,4 s totales en la prueba publicada.
- Servicio concurrente en producción: con concurrencia 8 en código alcanza 272,7 tok/s agregados (34,1 tok/s por stream) y TTFT máximo de 491 ms.

## Benchmarks y rendimiento

Evaluación de logits en FP64 sobre 65.472 tokens y vocabulario completo de 129.280 tokens, comparando la cuantización 3,5 bpw mcg con el modelo nativo 1214 FP8+FP4:

| Split | PPL nativo | PPL 3,5 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Global | 7,196 | 7,213 | +0,239 % | 0,0348 | 93,64 % | 99,70 % |
| Código | 2,230 | 2,227 | -0,138 % | 0,0271 | 96,97 % | 99,76 % |
| Técnico | 12,538 | 12,542 | +0,025 % | 0,0339 | 92,55 % | 99,73 % |
| Wiki | 7,120 | 7,130 | +0,144 % | 0,0390 | 93,05 % | 99,71 % |
| C4 | 13,469 | 13,594 | +0,930 % | 0,0392 | 92,00 % | 99,60 % |

Pruebas de cualificación en Apple M5 Ultra de 512 GB con contexto de 1M y DSpark activado:

| Prueba | Resultado |
|---|---|
| Compuerta lógica de 10 preguntas (thinking off) | 10/10 PASS, 53,0 tok/s |
| Compuerta lógica de 10 preguntas (thinking on) | 10/10 PASS, 41,5 tok/s |
| GSM8K-50 (thinking off) | 50/50 (100,0 %), 49,0 tok/s |
| MMLU-57 estratificado (thinking off) | 48/57 (84,2 %) |
| Visión integrada | 6/6 (100,0 %), 31,1 tok/s |
| Hermes agéntico (12K→22K) | PASS, 4/4 módulos, 14,3 s |
| ASM | 4/4 PASS, 110,5 tok/s |
| Chain | 4/4 PASS, 104,8 tok/s |
| Sampling | 9/9 PASS |
| Tools | 1/1 PASS |
| TTFT hello | 53 ms en frío, 4 ms en caliente |
| Decodificación especulativa | 99,0 vs 49,4 tok/s (2,00×), 61 % aceptación |

Rendimiento con `bench_dsv41.py` (concurrencia 1): 65,3/70,0 tok/s en prosa narrativa, 79,1 tok/s en ensayo técnico, 123,3 tok/s en código, 180,7 tok/s en JSON y 119,4 tok/s en código con pensamiento. Con concurrencia 4 en código: 241,8 tok/s; con concurrencia 8: 272,7 tok/s. Prefill en frío: 2.163 tok/s (4K), 2.567 (8K), 2.762 (16K), 2.859 (32K) y 2.599 tok/s (51,5K).

## Requisitos de hardware

- VRAM/RAM cableada estimada: 230,6 GiB de pesos + 5,4 GiB de NAX + 27,1 GiB de caché KV (8 × 1M) + 8,1 GiB de DSpark, para un total de aproximadamente 271,2 GiB en residencia Metal.
- Hardware objetivo declarado: Apple Silicon de 512 GB (M3 Ultra o M5 Ultra). Las tablas Engram externas (unos 188 GiB) se cargan desde SSD sin ocupar RAM cableada.
- No cabe en GPU de consumo con 24 GB ni en configuraciones de 128 GB; requiere una máquina con al menos 512 GB de memoria unificada.
- Opciones de despliegue: TensorFold `dsv41-metal-serve` con backend Metal (`dsv41_metal`, NAX v6), variable de entorno `TF_EXPERIMENTAL=deepseek` y `TF_DSV41_ENGRAM_DIR` para las tablas Engram. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 53 ms en frío y 4 ms en caliente; decodificación de 41,5 a 180,7 tok/s según tarea y modo; hasta 272,7 tok/s agregados con concurrencia 8.
- Existen versiones hermanas a 3,0 bpw (512 GB) y 2,5 bpw (256 GB) para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw (este) | no disponible | 1.048.576 | +0,239 % ΔPPL vs nativo | MIT | Hugging Face, 101 descargas |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw | no disponible | 1.048.576 | no disponible | MIT | Hugging Face (sibling) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw | no disponible | 1.048.576 | no disponible | MIT | Hugging Face (sibling) |
| DeepSeek-V4.1-Flash-1214 nativo FP8+FP4 | no disponible | 1.048.576 | referencia (PPL global 7,196) | MIT | Hugging Face (base) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado y cualificado exclusivamente para Apple Silicon con backend Metal; no hay evidencia de funcionamiento en GPU NVIDIA u otras plataformas.
- Requiere una máquina con 512 GB de memoria unificada para la configuración completa con contexto de 1M; en equipos menores habría que recurrir a las versiones de 3,0 o 2,5 bpw.
- Las tablas Engram externas (unos 188 GiB) deben residir en SSD, lo que introduce dependencia de almacenamiento y posibles cuellos de botella de E/S.
- La cuantización introduce una degradación medible en el split C4 (+0,930 % ΔPPL), superior a la de los splits de código y técnico.
- El modelo base es una versión "Flash" de la familia DeepSeek-V4.1; no se dispone de información sobre sesgos, datos de entrenamiento ni composición del dataset.
- No se han publicado datos sobre idiomas soportados; la ficha del modelo no los especifica.
- Riesgo de alucinación no cuantificado en la información disponible; las pruebas publicadas se limitan a conjuntos pequeños (GSM8K-50, MMLU-57, 10 preguntas lógicas).
- La licencia MIT permite uso comercial, pero el modelo base y las tablas Engram pueden estar sujetos a condiciones adicionales no detalladas en la model card.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión hermana 3,0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Versión hermana 2,5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Recipe turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier de telemetría: https://recipes.c21r.com/target/dsv41-1214-exl3-3p5bpw-mcg-m5-ultra/20261215-060945-quick/
- Compuerta lógica de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-exl3-3p5bpw-mcg-m5-ultra/
- Repositorio GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Mirror de recetas: https://recipes.c21r.com/

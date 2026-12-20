# BobClawblaw/Ling-3.2-flash-EXL3-3bpw-mcg-sw4

## Resumen

Ling-3.2-flash-EXL3-3bpw-mcg-sw4 es una cuantización EXL3 de 3,18 bits efectivos por peso del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. El modelo base es un MoE híbrido de 72 capas que combina atención KDA y MLA en proporción 7:1, con 512 expertos enrutados y top-8 activos, más una torre de visión Qwen3-VL de 27 capas. La cuantización emplea un esquema "sándwich" mcg: las 4 capas MoE de cabeza (L04–L07) y las 8 de cola (L64–L71) se mantienen a 4,00 bpw, mientras que las 56 capas centrales (L08–L63) bajan a 3,00 bpw; los backbones compartidos, proyecciones KDA/MLA, embeddings, lm_head y la torre de visión permanecen en BF16 sin cuantizar.

El objetivo de esta release es ejecutar el modelo en Apple Silicon con Metal 4 NAX mediante el motor TensorFold, empaquetado en 144 shards safetensors que suman 238,9 GiB y dejan un 43 % de RAM libre en un Apple M5 Ultra de 512 GB con caché de prefijo de 32 GiB. El autor reporta velocidad de decodificación de 95,3 tok/s de media con decodificación especulativa DFlash2 (2,53x frente a 37,7 tok/s en modo plano) y prefill en frío de 1.157–1.338 tok/s entre 4K y 32K tokens.

Su relevancia radica en que demuestra que un MoE multimodal de gran tamaño puede servirse en hardware de consumo profesional Apple con calidad verificada en pruebas de lógica, matemáticas y visión, algo poco habitual en cuantizaciones de 3 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido 7:1 KDA + MLA (bailing_moe_v3_vl), 72 capas, 512 expertos enrutados top-8, torre de visión Qwen3-VL de 27 capas |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (RoPE nativo) |
| Tipos de cuantizacion | EXL3 v3 mcg: 4,00 bpw en L04–L07 y L64–L71, 3,00 bpw en L08–L63, BF16 en backbones compartidos y visión; 3,18 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 238,9 GiB), librería tensorfold |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE híbrida de 72 capas con atención KDA (kernelized linear attention) y MLA (multi-head latent attention) en proporción 7:1, 512 expertos enrutados con top-8 activos por token y una torre de visión Qwen3-VL de 27 capas para entrada image-text-to-text. La cuantización se realizó con el cuantizador EXL3 v3 de TensorFold para Metal, usando Viterbi exacto de 16 bits en TG-SRAM, `per_group_g`, `block_actorder` e `intra_tile_weights`. La calibración de Hessian combinó 65.536 tokens multidominio con un 25 % de streaming XML de tool calling.

El esquema de cuantización es un sándwich mcg puro: las capas MoE de cabeza y cola se mantienen a 4,00 bpw (gu ≈ 21,6–22,5 dB, dn ≈ 20,0–20,4 dB) y el núcleo central a 3,00 bpw (gu ≈ 16,3–16,6 dB, dn ≈ 14,0–14,3 dB). Los backbones compartidos, proyecciones KDA/MLA, expertos compartidos, embeddings, lm_head y la torre de visión se conservan en BF16 verbatim. El autor no detalla el número de tokens de entrenamiento ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multirrondo con ventana de 262.144 tokens.
- Razonamiento y matemáticas: el autor reporta 49/50 en GSM8K (98,0 %) y 48/57 en MMLU (84,2 %) en sus pruebas.
- Generación de código y salida estructurada (JSON, listas, XML).
- Tool calling y function calling, con calibración específica para streaming XML de herramientas.
- Capacidades de agente y razonamiento multi-paso: el autor reporta PASS en `agentic-hermes` entre 12K y 35K tokens.
- Modalidad visión: entrada image-text-to-text con torre Qwen3-VL en BF16, soporte de PDF e imágenes (hasta 4 imágenes, 4096 tokens de imagen).
- Modo de razonamiento opcional (etiquetas think), desactivado por defecto con `--no-thinking`.
- Decodificación especulativa mediante drafter DFlash2 externo, con 59 % de aceptación y 4/4 coincidencia exacta de SHA.
- Multilingüe: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de código en local sobre Mac: con 107,8 tok/s en decodificación especulativa para código y 1.268 tok/s de prefill, es adecuado para autocompletado y refactorización en un M5 Ultra sin salir del equipo.
- Agentes con tool calling: la calibración con XML de herramientas y el PASS en `agentic-hermes` (7 respuestas, 4/4 módulos, 0 relecturas) lo hacen apto para orquestación de agentes con contexto de 12K–35K tokens.
- Análisis de documentos e imágenes: la torre Qwen3-VL en BF16 permite extraer información de PDF e imágenes con hasta 4 imágenes por petición y 4096 tokens de imagen.
- Atención al cliente automatizada: la ventana de 262.144 tokens y la caché de prefijo de 32 GiB permiten conversaciones largas con historial extenso y TTFT de 50 ms en caliente.
- Procesamiento por lotes de código y listas: el autor reporta 102,9 tok/s en listas y 112,5 tok/s en salida estructurada, útil para generación masiva de JSON o ficheros de configuración.
- Razonamiento matemático asistido: GSM8K al 98,0 % con modo thinking activado (56,5 tok/s) lo hace viable para tutoría o verificación de cálculos.
- Servicio concurrente de dos flujos: el autor reporta 98,2 tok/s agregados con `--parallel 2`, adecuado para un pequeño equipo interno.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks oficiales del modelo base):

| Prueba | Resultado | Velocidad |
|---|---|---|
| GSM8K | 49/50 (98,0 %) | 60,0 tok/s |
| MMLU | 48/57 (84,2 %) | 49,7 tok/s |
| Lógica (sin thinking) | 10/10 | 56,8 tok/s |
| Lógica (con thinking) | 10/10 | 56,5 tok/s |
| Visión BF16 | 6/6 | no disponible |
| Estructurado | 18/18 (12/12 drafted == plain) | no disponible |
| Tool calling | 5/5 | no disponible |
| Cadena | 4/4 | no disponible |
| Story | 2/2 | 57,4 / 82,0 tok/s |
| Muestreo | 9/9 | no disponible |
| Ruler (c=1) | media 88,5 tok/s | 63,4 prosa / 107,8 código / 80,0 estructurado / 102,9 listas |
| Decodificación especulativa | 95,3 tok/s vs 37,7 plana (2,53x) | pico 2,98x, 112,5 estructurado |
| Prefill en frío 4K–32K | 1.268,1 / 1.338,3 / 1.322,2 / 1.157,1 tok/s | 3,27 s / 6,16 s / 12,43 s / 28,36 s |
| TTFT interactivo | 50 ms caliente / 54 ms directo / 151 ms frío (40 tokens) | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: 238,9 GiB de checkpoint; el autor indica un 43 % de RAM libre en un Apple M5 Ultra de 512 GB con caché de prefijo de 32 GiB.
- GPU recomendadas: Apple M5 Ultra de 512 GB con Metal 4 NAX. No se reportan pruebas en NVIDIA (A100, H100, RTX 4090).
- GPU de consumo: no cabe en tarjetas de consumo convencionales por el tamaño del checkpoint; el escenario objetivo es Apple Silicon de gama alta.
- Opciones de despliegue: `tensorfold-native` (librería tensorfold) y el repositorio de receta `ling-32-flash-exl3-m5-ultra`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 95,3 tok/s de media con DFlash2 (37,7 tok/s en plano), prefill de 1.157–1.338 tok/s entre 4K y 32K, TTFT en caliente de 50 ms.
- Drafter externo: `BobClawblaw/Ling-3.2-flash-DFlash2` (2,18 GiB, 2,06 ms por bloque).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash-EXL3-3bpw-mcg-sw4 (este) | no disponible (238,9 GiB en disco) | 262.144 | MIT | Hugging Face, motor TensorFold |
| inclusionAI/Ling-3.2-flash (base BF16) | no disponible | 262.144 | MIT | Hugging Face |
| BobClawblaw/Ling-3.2-flash-DFlash2 (drafter) | no disponible (2,18 GiB) | no disponible | no disponible | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 3,00 bpw en 56 capas centrales: la pérdida de calidad frente al BF16 no está cuantificada con evaluaciones exhaustivas; los benchmarks del autor son de conjuntos reducidos (50–57 preguntas).
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño ni VRAM a partir de él.
- Los benchmarks y velocidades proceden del autor y de su propio harness; no son mediciones independientes.
- Dependencia de hardware específico: el motor TensorFold y el formato EXL3 están orientados a Apple Silicon con Metal 4 NAX; no hay soporte documentado para CUDA.
- Requiere un drafter externo (DFlash2) para alcanzar las velocidades de decodificación especulativa reportadas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia MIT heredada del modelo base, sin restricciones comerciales conocidas, pero conviene verificar la licencia del modelo base inclusionAI/Ling-3.2-flash.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.
- El modo thinking está desactivado por defecto en la configuración recomendada (`--no-thinking`), lo que puede afectar a tareas de razonamiento complejo si no se activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-3bpw-mcg-sw4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Drafter DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Motor TensorFold (commit): https://github.com/BobClawblaw/TensorFold/commit/0587ea66b8f71930d3cb3b839ee2c063e0de5143
- Receta para Mac: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetría: https://recipes.c21r.com/target/ling-32-flash-exl3-3bpw-mcg-sw4-m5/
- Ejecución verificada: https://recipes.c21r.com/target/ling-32-flash-exl3-3bpw-mcg-sw4-m5/20261218-031544-quick/
- Trazas de lógica: https://recipes.c21r.com/logic/ling-32-flash-exl3-3bpw-mcg-sw4-m5/

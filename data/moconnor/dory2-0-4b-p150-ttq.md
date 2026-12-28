# moconnor/Dory2.0-4B-P150-ttq

## Resumen

Dory2.0-4B-P150-ttq es un paquete de pesos cuantizados para hardware Tenstorrent Blackhole P150, derivado del modelo NVIDIA Nemotron-Labs-Dory2.0-4B-BF16. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base de NVIDIA a un formato propietario `.ttq` optimizado para la aceleradora Blackhole P150, acompañado del tokenizador, la configuración y la plantilla de chat originales.

El modelo subyacente es un transformer híbrido de 4,12 mil millones de parámetros que combina capas GDP-linear (Gated Delta Product) con un bloque transformer "looped" con NoPE-GQA. El mecanismo de bucle recurrente (`K=1..4`) permite ejecutar entre 52 y 124 capas efectivas según el número de iteraciones configurado por petición, con una ventana de contexto máxima de 262.144 tokens.

Su relevancia radica en que demuestra que un modelo de razonamiento y agentes de 4B puede ejecutarse en una tarjeta Blackhole P150 con cuantización mixta BFP4/BFP8 y plegado selectivo de bucles, manteniendo una calidad certificada frente a la referencia BF16 de NVIDIA en benchmarks como AIME 2025, GPQA Diamond y SWE-bench Verified.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDP-linear + NoPE-GQA con bucles recurrentes (K=1..4) |
| Parametros totales | 4,12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (máximo por stream); pool KV agregado de 433,8K tokens |
| Tipos de cuantizacion | Mixta BFP4/BFP8 (formato `.ttq` propietario de Tenstorrent); SmoothQuant RMS equalization |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.ttq` (Blackhole P150); fichero de 8.955.660.736 bytes (~8,96 GB / 8,34 GiB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas GDP-linear (Gated Delta Product) con un transformer con atención NoPE-GQA (Grouped Query Attention sin codificación posicional) que se ejecuta en bucle. Con `K=1..4` iteraciones recurrentes, el modelo efectivo oscila entre 52 y 124 capas. El paquete cuantizado aplica plegado selectivo de bucles (`--fold-loops`, `k4k1`): los adaptadores de `K=4` (t=0..3) se almacenan en BFP8 y los de `K=1` (draft) en BFP4, eliminando 302 MB por paso de lecturas de adaptadores desde DRAM sin perder la capacidad de sobrescribir `K` dinámicamente por petición.

La cuantización emplea precisión mixta `P*` (`Pstar_C4g_nobf16`) con bloques MLP/Linear en BFP4/BFP8 sobre teselas de 32×32, mientras que atención Q/K/V/O, GDP, Conv1D, embeddings y LM Head permanecen en BFP8 para preservar precisión numérica entre 1K y 256K de contexto. El LM Head de draft especulativo (`loop_draft`, K=1→K=4) usa BFP4 con muestreo de rechazo de Leviathan sin pérdida. El pool KV unificado ocupa 32 GiB de GDDR6 en páginas de 128 tokens (3.389 páginas). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento de tipo matemático y científico (evaluado en AIME 2025 y GPQA Diamond).
- Resolución de tareas de ingeniería de software y agentes de terminal (evaluado con `mini-swe-agent` y Harbor).
- Decodificación especulativa mediante borrador `loop_draft` con `d=4` (B=1) o `d=3` (B>=2).
- Control dinámico de profundidad efectiva por petición (`K=1..4`) sin recargar pesos.
- Soporte de conversación multi-turno mediante plantilla de chat incluida (`chat_template.jinja`).
- Ventana de contexto de hasta 262.144 tokens por stream.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia de razonamiento matemático en Blackhole P150: el modelo alcanza 96,67% en AIME 2025 con K=4, lo que permite desplegar resolución de problemas matemáticos complejos en una sola tarjeta sin depender de GPUs de NVIDIA.
- Agentes de ingeniería de software: con 59% en SWE-100* usando `mini-swe-agent` en modo bare-bash, es adecuado para tareas de edición de repositorios y ejecución de comandos dentro de un bucle agente.
- Evaluación científica asistida: 78,79% en GPQA Diamond con K=4 lo hace viable para responder preguntas de nivel doctorado en física, química y biología en un entorno local.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens y el pool KV de 433,8K tokens permiten gestionar conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Control de profundidad adaptativo por petición: casos donde el coste computacional importa (por ejemplo, consultas simples) pueden servirse con K=1 o K=2 (90% en AIME 2025 con K=2), reservando K=4 para consultas difíciles.
- Sustitución de referencia BF16 en pipelines existentes: el paquete incluye tokenizador, configuración y plantilla de chat verbatim del modelo NVIDIA, lo que permite integrarlo en flujos que ya consumen el modelo base sin cambios en la capa de tokenización.
- Despliegue bare-metal autocontenido: el bundle `moconnor/dory2.0-4b-p150-regen` con `tt-model-manager` permite servir el modelo en hosts Linux x86_64 con una tarjeta Blackhole P150 sin infraestructura de GPU.

## Benchmarks y rendimiento

Evaluación certificada frente a la referencia BF16 publicada por NVIDIA (`K=4 per_loop`, `T=1.0`, `top_p=0.95`, `top_k=0`):

| Benchmark | Dory2.0-4B-P150-ttq (K=4) | Referencia BF16 NVIDIA | Diferencia |
|---|---|---|---|
| AIME 2025 (N=30) | 96,67% (29/30) | 94,6% | +2,07 pp (+0,50σ) |
| AIME 2025 (K=2, N=30) | 90,00% (27/30) | 91,4% | -0,27σ |
| GPQA Diamond (N=198) | 78,79% (156/198) | 75,6% | +3,19 pp (+1,05σ) |
| GPQA Diamond (K=2, N=198) | 75,76% (150/198) | 72,5% | +1,03σ |
| SWE-100* (N=100) | 59,00% (59/100) | 65,5%* (ref. full-500) | - |
| Terminal-Bench 2.1 (N=89) | 26,97% (24/89) | 30,1% | -3,13 pp (-0,64σ) |
| Terminal-Bench 2.1 Harbor-scored (N=87) | 27,59% (24/87) | - | -0,52σ |

A/B pareado sobre los mismos 100 instancias de SWE-100*: `P*` 59/100 frente a `All-BFP8` 56/100 (+3,0 pp, McNemar exacto p=0,5811), lo que confirma ausencia de pérdida de precisión frente a la cuantización BFP8 completa.

## Requisitos de hardware

- Tarjeta objetivo: Tenstorrent Blackhole P150 con 32 GiB de GDDR6 (huella en dispositivo de 7,75 GiB, de los cuales 7,57 GiB son pesos).
- Host: Linux x86_64 con `tt-model-manager` instalado.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato `.ttq` es específico de Blackhole P150; para GPUs NVIDIA habría que usar el modelo base BF16 o una cuantización GGUF/safetensors independiente.
- Despliegue: `tt-model pull moconnor/dory2.0-4b-p150-regen --with-weights`, `tt-model serve moconnor/dory2.0-4b-p150-regen`, `tt-model check`.
- vLLM, llama.cpp, Ollama o TGI: no disponible para este paquete `.ttq`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria KV: pool unificado de 3.389 páginas × 128 tokens = 433,8K tokens agregados en 32 GiB GDDR6; 72 slots de snapshot GDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---|---|---|---|---|
| Dory2.0-4B-P150-ttq | 4,12B | 262.144 | OpenMDW-1.1 | Pesos `.ttq` para Blackhole P150 | AIME 2025 96,67%, GPQA 78,79% |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12B | 262.144 | OpenMDW-1.1 | Pesos BF16 en Hugging Face | AIME 2025 94,6%, GPQA 75,6% |
| Alternativas de 4B en formato GGUF/safetensors | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base BF16 de NVIDIA, del cual este paquete deriva. No se han identificado en la información proporcionada otros modelos de la misma categoría (4B con contexto de 256K y capacidad de agentes) para comparar.

## Limitaciones y advertencias

- El paquete `.ttq` solo es ejecutable en hardware Tenstorrent Blackhole P150; no es portable a GPUs NVIDIA, AMD u otras plataformas sin reconversión.
- El rendimiento en Terminal-Bench 2.1 cae 3,13 pp respecto a la referencia BF16 (-0,64σ), lo que indica cierta degradación en tareas agénticas de terminal.
- SWE-100* se evalúa sobre un subconjunto determinista de 100 instancias, no sobre el conjunto completo de 500 de SWE-bench Verified; la comparación con la referencia full-500 (65,5%) no es directamente equivalente.
- La licencia OpenMDW-1.1 impone condiciones específicas de atribución y uso; es necesario revisar el texto completo en `https://openmdw.ai/license/1-1/` antes de uso comercial.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá del inglés sin verificación.
- Riesgo de alucinación no cuantificado en la documentación proporcionada; los benchmarks publicados son de razonamiento y agentes, no de factualidad.
- El modelo es una conversión de pesos, no un reentrenamiento; cualquier sesgo del modelo NVIDIA original se hereda.
- La disponibilidad de tool calling y function calling no está confirmada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/Dory2.0-4B-P150-ttq
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Bundle de serving: https://huggingface.co/moconnor/dory2.0-4b-p150-regen
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

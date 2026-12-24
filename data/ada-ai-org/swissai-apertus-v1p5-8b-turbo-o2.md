# ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2

## Resumen

swissai-apertus-v1p5-8b-turbo-o2 es un checkpoint cuantizado en 4 bits (W4A16 Marlin) del modelo suizo SwissAI Apertus-v1.5-8B, publicado por ada-ai-org bajo licencia Apache 2.0. Se trata de una variante "Minitron" que recorta el ancho de la capa FFN de 21504 a 18432 neuronas (-14,3 %), seguida de un proceso de curación por destilación (95K tokens, LoRA r=96, 2000 pasos) y de una cuantización GPTQ con grupo de 128 y simetría activada sobre 192 capas. El resultado es un modelo de 2,4 mil millones de parámetros en pesos (según los metadatos del Hub) que conserva una perplejidad cercana al modelo denso original (4,8013 frente a 4,5705 en BF16).

El paquete incluye además dos borradores EAGLE-3 HASS (`drafter/` y `drafter_final/`) para decodificación especulativa, lo que permite alcanzar velocidades de generación muy altas en una única GPU de consumo: hasta 335,8 tok/s en estado estacionario y 577,3 tok/s de pico en una RTX 3090 con lote 1. La ficha destaca por su enfoque en eficiencia de inferencia y despliegue en hardware asequible, más que en capacidades de razonamiento complejo o multimodalidad.

La relevancia actual radica en ser una alternativa práctica para servir modelos de 8B en entornos con VRAM limitada, combinando cuantización agresiva con decodificación especulativa optimizada para mantener una calidad de salida aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Apertus-v1.5-8B, con poda de ancho FFN Minitron) |
| Parametros totales | 2.401.775.680 (metadatos del Hub; pesos cuantizados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 GPTQ Marlin (group_size=128, sym=True, 192 capas cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (W4A16 Marlin), con borradores EAGLE-3 en subdirectorios |

## Arquitectura y entrenamiento

El modelo parte de SwissAI Apertus-v1.5-8B y aplica una poda de ancho Minitron sobre la capa FFN, reduciendo su dimensión de 21504 a 18432 (-14,3 %). Tras la poda, se realiza un proceso de "curación" mediante destilación de conocimiento (KD) con 95K tokens, usando LoRA de rango 96 y alpha 192 durante 2000 pasos. Posteriormente se cuantiza con GPTQ en modo `noact` a W4A16 con formato Marlin, grupo de 128 y simetría activada, abarcando 192 capas lineales.

La innovación técnica principal es la combinación de poda estructurada, curación por destilación y cuantización GPTQ con decodificación especulativa EAGLE-3. El paquete incluye dos borradores HASS (`drafter/` y `drafter_final/`) entrenados específicamente para este checkpoint: el primero optimizado para el "Ceiling 5p" (τ=3,768) y el segundo para "General 10p" (τ=2,409). La decodificación especulativa se configura con árboles de 16 nodos y reordenación global opcional (`RILL_FLOW_EAGLE3_GLOBAL_RERANK`), recomendada para código y matemáticas.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (no se especifican cuáles).
- Razonamiento de múltiples pasos y seguimiento de instrucciones (heredado del modelo base Apertus-v1.5-8B).
- Generación de código y matemáticas, con mejora de rendimiento mediante la reordenación global de EAGLE-3.
- Decodificación especulativa integrada con borradores EAGLE-3 HASS, que acelera la generación en hardware de consumo.
- Compatibilidad con el motor Rill Flow (`RillFlowEngine` / `ApertusV15PagedModel`).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Servicio de chat en una única GPU de consumo: el modelo cabe en una RTX 3090 con cuantización W4A16 y alcanza 276,6 tok/s end-to-end en pruebas de 10 prompts, lo que permite atender múltiples usuarios concurrentes con baja latencia.
- Generación de código asistida en IDE: la combinación de reordenación global de EAGLE-3 (`RILL_FLOW_EAGLE3_GLOBAL_RERANK=1`) y el borrador `drafter_final/` ofrece 306,9 tok/s estables, adecuado para autocompletado en tiempo real.
- Prototipado de agentes conversacionales: el modelo mantiene coherencia multi-turno (heredada de Apertus-v1.5-8B) y su bajo coste de inferencia permite iterar rápidamente en entornos de desarrollo.
- Evaluación de técnicas de cuantización y poda: el checkpoint sirve como referencia reproducible para comparar calidad (PPL 4,8013) frente al modelo denso original (4,5705) y frente a otras variantes de la familia (-o1, -o3, -o4).
- Despliegue en entornos con VRAM limitada (por ejemplo, estaciones de trabajo con 12-16 GB): el tamaño del repositorio es de 6,8 GB, lo que permite cargar el modelo completo en GPUs de gama media.
- Investigación en decodificación especulativa: los borradores EAGLE-3 incluidos permiten estudiar el impacto de distintas configuraciones de árbol (16:6:3:4 frente a 16:5:3:4) en el throughput y la tasa de aceptación (τ).
- Generación de texto en lote pequeño (B=1) para aplicaciones de baja concurrencia pero alta velocidad, como resúmenes o traducción automática en tiempo real.

## Benchmarks y rendimiento

Calidad (7.909 tokens de evaluación):

| Etapa | PPL | top1_agree vs Dense BF16 |
|---|---:|---:|
| Dense BF16 baseline | 4,5705 | 1,0000 |
| Pruned BF16 (step 0) | 5,2305 | 0,7792 |
| Healed BF16 (step 2000) | 4,7753 | 0,8315 |
| W4A16 GPTQ Marlin | 4,8013 | 0,7996 |

Comparación GPTQ frente a RTN: MSE medio de 0,0919 frente a 0,7423 (8,1× menor).

Rendimiento en 1× RTX 3090, B=1, `Rill-wt-spec-cg @ 439314eae`, head64:

| Suite | Config de árbol | Borrador | E2E tok/s | Steady tok/s | Peak tok/s | τ | decode_wall |
|---|---|---|---:|---:|---:|---:|---:|
| General 10p | 16:6:3:4 gr=0 | drafter_final/ | 276,6 | 306,9 | 521,7 | 2,409 | 7,785 ms |
| Ceiling 5p | 16:5:3:4 gr=1 | drafter/ | 392,6 | 454,7 | 577,3 | 3,768 | 8,241 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 mil millones de parámetros en W4A16, lo que supone unos 1,2-1,5 GB de pesos más overhead de activaciones y buffers; el repositorio completo ocupa 6,8 GB (incluye borradores y tokenizer).
- GPU recomendadas: RTX 3090 (medida de referencia en los benchmarks), RTX 4090, A100, H100. Cualquier GPU con al menos 8 GB de VRAM debería poder cargar el modelo cuantizado.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y previsiblemente en GPUs con 8 GB o más.
- Opciones de despliegue: motor Rill Flow (`RillFlowEngine` / `ApertusV15PagedModel`) con variables de entorno `RILL_FLOW_MARLIN_LM_HEAD=1`, `RILL_FLOW_SUFFIX_GRAFT=1`, `RILL_FLOW_EAGLE3_W4=head64` y `RILL_FLOW_EAGLE3_GLOBAL_RERANK`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 276,6 tok/s E2E y 306,9 tok/s estables en General 10p; 392,6 tok/s E2E y 454,7 tok/s estables en Ceiling 5p; picos de hasta 577,3 tok/s. `decode_wall` de 7,785 ms y 8,241 ms respectivamente.

## Comparativa con modelos similares

| Modelo | FFN Width | W4 PPL | Gen 10p Steady | Ceil 5p Steady (Peak) | Licencia |
|---|---:|---:|---:|---:|---|
| swissai-apertus-v1p5-8b-turbo-o1 | 21504 (lossless) | ~4,6 | 284,5 tok/s | 409,7 tok/s (550,2) | Apache 2.0 |
| swissai-apertus-v1p5-8b-turbo-o2 (este) | 18432 (-14,3 %) | 4,8013 | 306,9 tok/s | 454,7 tok/s (577,3) | Apache 2.0 |
| swissai-apertus-v1p5-8b-turbo-o3 | 16384 (-23,8 %) | 5,3347 | 330,7 tok/s | 454,7 tok/s (614,8) | Apache 2.0 |
| swissai-apertus-v1p5-8b-turbo-o4 | 14336 (-33,3 %) | 5,7981 | 335,8 tok/s | 502,2 tok/s (614,2) | Apache 2.0 |

La variante -o2 se sitúa en un punto intermedio de la familia: mejor calidad que -o3 y -o4 (PPL 4,8013 frente a 5,3347 y 5,7981) con un throughput ligeramente inferior en estado estacionario, pero con un pico más alto que -o1. No se dispone de comparativas con modelos externos a la familia en la información proporcionada.

## Limitaciones y advertencias

- La poda de la capa FFN (-14,3 %) introduce una pérdida de calidad medible: la perplejidad sube de 4,5705 (BF16 denso) a 4,8013, y la tasa de acuerdo top-1 con el modelo denso cae al 79,96 %.
- La cuantización W4A16 añade una degradación adicional de +0,026 en PPL respecto al modelo curado en BF16.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la evaluación de su idoneidad para tareas multilingües o de contexto largo.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; deben asumirse los del modelo base Apertus-v1.5-8B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original.
- El despliegue está orientado al motor Rill Flow; no se documenta compatibilidad con otros frameworks de inferencia estándar (vLLM, llama.cpp, etc.).
- El rendimiento medido corresponde a B=1 en una RTX 3090; el throughput en lotes mayores o en otras GPUs puede variar.
- La fecha de creación del repositorio (2026-12-24) y el número de descargas (0) indican que es un checkpoint reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Variante -o1: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1
- Variante -o3: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3
- Variante -o4: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4
- Borradores EAGLE-3: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B

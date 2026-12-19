# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus es una cuantización de precisión mixta del modelo MoE `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `hstolte` bajo el formato propietario HTR-W1.1 (`library_name: htr`, `generator="rdna24"`). El objetivo declarado es preservar la calidad del modelo original (cuantizado de forma "near-lossless") mientras se reduce el peso a una media efectiva de 3,125 bits por peso (bpw) en las capas MoE enrutadas, lo que permite servir el modelo en configuraciones de memoria unificada (AMD Strix Halo / DeepStrix) o en despliegues multi-GPU con SGLang.

La cuantización es asimétrica y guiada por el criterio de Fisher: las proyecciones `w13` (gate+up) de los 384 expertos en las 40 capas se cuantizan a K3.00 (`k4=12`), mientras que `w2` (down_proj) usa K4.00 (`k4=16`) en 15 capas consideradas "calientes" según Fisher y K3.00 en las 25 restantes. El tronco denso, los expertos compartidos y `lm_head` se mantienen en K4.00/K5.00, y las tablas de memoria Engram (`L01`, `L14`) se almacenan en formato `lm4` para streaming desde SSD/CPU.

El repositorio ocupa 376,6 GB e incluye además una cabeza de borrador DSpark (`draft/`) para decodificación especulativa, así como normas, routers y escalas sin cuantizar en BF16/FP32. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con memoria Engram y cabeza de borrador DSpark |
| Parametros totales | no disponible (el modelo base es un MoE de 40 capas x 384 expertos enrutados; el numero exacto de parametros no se indica en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1: K3.00 (`k4=12`) en `w13`; K4.00 (`k4=16`) en `w2` de 15 capas Fisher-hot y K3.00 en 25 capas; K4.00/K5.00 en tronco denso, expertos compartidos y `lm_head`; `lm4` en tablas Engram; media efectiva 3,125 bpw en MoE enrutado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | HTR-W1.1 (`library_name: htr`, `generator="rdna24"`, trellis-quantized con Hessian bilateral `H_out` + `scale_refit`); normas/routers/escalas en BF16/FP32; tablas Engram en `lm4`; el tag `fp8` aparece en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 40 capas y 384 expertos enrutados por capa, complementado por expertos compartidos y un tronco denso. La cuantización HTR-W1.1 emplea cuantización en formato trellis con descomposición de Hessian bilateral (`H_out`) y un paso de `scale_refit` aplicado a las capas MoE enrutadas. La asignación de bits es asimétrica: se aplica un refuerzo Fisher-guiado en `w2` de las capas `L00, L01, L23, L27, L29–L39` (15 capas), que pasan a K4.00, mientras que `w13` permanece uniforme en K3.00 en las 40 capas. El resultado es una media efectiva de 3,1250 bpw en el conjunto del MoE enrutado.

Además, el repositorio incluye dos componentes específicos: una cabeza de borrador DSpark bajo `draft/` (para decodificación especulativa) y tablas de memoria Engram en `L01` y `L14` almacenadas en formato `lm4` bajo `engram_ssd/`, diseñadas para streaming desde SSD o CPU con ~95 GiB en disco y cero VRAM. Las normas, routers y escalas se conservan sin cuantizar en BF16/FP32 bajo `unquantized/`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de tipo MoE con 384 expertos enrutados por capa (según la arquitectura del modelo base).
- Decodificación especulativa mediante la cabeza de borrador DSpark incluida en `draft/`.
- Streaming híbrido de tablas de memoria Engram desde SSD/CPU, pensado para despliegues con memoria unificada o VRAM limitada.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Servicio en memoria unificada (AMD Strix Halo / DeepStrix): el modelo está diseñado explícitamente para esta plataforma con `generator="rdna24"`, y el streaming de tablas Engram desde SSD permite ejecutar el modelo en equipos con memoria unificada de 128 GB o superior sin cargar todo el peso en VRAM.
- Despliegue multi-GPU con SGLang: la cuantización a 3,125 bpw efectivos reduce el peso total a 376,6 GB, lo que permite repartir el modelo en varios aceleradores y aprovechar la cabeza DSpark para decodificación especulativa y mayor throughput.
- Investigación en cuantización extrema: el repositorio sirve como referencia reproducible para evaluar el impacto de K3/K4 asimétrico con Hessian bilateral y `scale_refit` en un MoE de 40 capas x 384 expertos.
- Evaluación de calidad frente al profesor BF16/FP8: el autor prevé publicar KL divergence end-to-end en `float64`, Top-1, Top-5 y PPL sobre 16.368 tokens, lo que convierte este repo en un punto de comparación para estudiar degradación por capa.
- Streaming de memoria en entornos con VRAM limitada: las tablas Engram en `lm4` (~95 GiB en disco) permiten mantener el estado de memoria fuera de la GPU y cargarlo bajo demanda, útil en pipelines de inferencia con presupuesto de memoria ajustado.
- Base para cuantizaciones derivadas: al conservar normas, routers y escalas en BF16/FP32 y publicar una familia de tres niveles (1,55 bpw, 1,65 bpw y 3,125 bpw), el repo facilita generar variantes intermedias o adaptar el formato HTR-W1.1 a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación exacta de KL divergence en `float64`, Top-1, Top-5 y PPL (16.368 tokens frente a logits del profesor nativo BF16/FP8) se publicará tras completar la pasada de evaluación combinada de tres niveles en 8x A100.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 376,6 GB en disco; con cuantización efectiva de 3,125 bpw en MoE enrutado y K4/K5 en el tronco denso, el peso en memoria es del orden de cientos de GB, no apto para una sola GPU consumer.
- GPU recomendadas: el autor menciona AMD Strix Halo / DeepStrix (memoria unificada) y despliegues multi-GPU con SGLang; la evaluación de calidad se realiza en 8x A100.
- Cabe en GPU consumer: no, salvo configuraciones con memoria unificada de 128 GB o superior y streaming de tablas Engram desde SSD.
- Opciones de despliegue: SGLang (mencionado explícitamente), servidor HTR (`library_name: htr`) y streaming híbrido SSD/CPU para las tablas Engram; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus (este repo) | MoE 40 capas x 384 expertos (total no disponible) | no disponible | Sin benchmarks publicados | MIT | Hugging Face (hstolte) |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 (~1,55 bpw) | Mismo modelo base | no disponible | Sin benchmarks publicados | MIT | Hugging Face (hstolte) |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw | Mismo modelo base, 14 capas Fisher-hot reforzadas | no disponible | Sin benchmarks publicados | MIT | Hugging Face (hstolte) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | MoE 40 capas x 384 expertos | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- La cuantización a 3,125 bpw efectivos en el MoE enrutado implica pérdida de precisión frente al modelo base; aunque el autor la describe como "near-lossless", no hay benchmarks publicados que lo confirmen.
- El formato HTR-W1.1 es propietario (`library_name: htr`, `generator="rdna24"`) y no es compatible con ecosistemas estándar como GGUF, vLLM o llama.cpp; el despliegue requiere el servidor HTR o SGLang.
- El repositorio es de gran tamaño (376,6 GB) y las tablas Engram (~95 GiB) están pensadas para streaming desde SSD/CPU, lo que introduce dependencia de almacenamiento rápido y latencia adicional.
- La licencia MIT del repo de cuantización no garantiza que el modelo base tenga la misma licencia; conviene verificar las condiciones de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni longitud de contexto; estos aspectos deben evaluarse empíricamente antes de llevar el modelo a producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la evaluación de calidad está pendiente de publicación, por lo que su robustez en producción no está validada de forma pública.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante ~1,55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Variante ~1,65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw

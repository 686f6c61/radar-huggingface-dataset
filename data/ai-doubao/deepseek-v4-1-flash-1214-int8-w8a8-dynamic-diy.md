# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY es una cuantizacion W8A8 en INT8 del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario ai-doubao. El modelo base es un transformer multimodal (pipeline `image-text-to-text`) de aproximadamente 763.205 millones de parametros, con arquitectura Mixture-of-Experts (40 capas de backbone, 384 expertos enrutados por capa, 128 expertos MTP y tablas de memoria Engram), que ha sido ademas "abliterado" y desbloqueado (uncensored) para reducir rechazos en las respuestas.

La cuantizacion convierte todas las capas lineales (atencion, expertos compartidos, expertos enrutados y proyecciones MTP) a INT8 simetrico por canal con activaciones INT8 dinamicas por token, preservando en BF16/FP32 las embeddings, la cabeza LM, los modulos de indexado/compresion de atencion, el gate de la FFN, las normas y el modulo de vision. Las tablas Engram se mantienen sin perdida en FP8 nativo y se descargan a memoria DDR5 del host. El resultado ocupa 773,57 GB en total, de los cuales unos 570,8 GB residen en GPU y unos 202,8 GB en DRAM del host.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue para hardware con 8 GPUs de 80 o 96 GB (H100, H20, Kunlunxin P800) mediante vLLM, con una perdida de perplejidad inferior al 1 % respecto al checkpoint original en FP4/FP8 y una reduccion drastica de rechazos (de 98-99 % a 4-8 %) segun la evaluacion del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 384 expertos enrutados por capa, 128 expertos MTP, tablas Engram, Hyper-Connections) |
| Parametros totales | 763.205.315.794 (~763,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (per-channel simetrico + activaciones dinamicas per-token), GPTQ con MSE-clipped y Hessian-weighted, SmoothQuant (alpha=0), FP8 nativo en tablas Engram, BF16/FP32 en capas preservadas |
| Idiomas soportados | no disponible (la calibracion uso ingles, chino, codigo y matematicas) |
| Licencia | MIT |
| Formato de pesos | safetensors, formato `compressed-tensors` (`int-quantized`) |
| Tamano del repositorio | 773,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 40 capas de backbone, 384 expertos enrutados por capa, expertos compartidos, 128 expertos MTP (multi-token prediction) y tablas de memoria Engram en las capas 1 y 14. Incluye Hyper-Connections, un modulo de atencion con indexador y compresor, un gate de FFN (`ffn.gate`) y un modulo de vision con aligner, lo que confirma su naturaleza multimodal. El checkpoint cuantizado preserva en BF16/FP32 las embeddings, la cabeza LM, `attn.wo_a` (einsum block-diagonal de 8 grupos), `attn.indexer.*`, `attn.compressor.*`, `ffn.gate`, `hc_*`, las normas, `vision.*`, `aligner.*` y las cabezas DSpark.

La cuantizacion se realizo con GPTQ ponderado por Hessiano y MSE-clipped sobre 524.288 tokens de calibracion (512 x 1024) balanceados en cuatro dominios: WikiText-103 en ingles, Wikipedia en chino, codigo y matematicas de GSM8K. Se aplico una ablacion empirica de SmoothQuant en la capa 0 que confirmo alpha=0 como optimo sobre activaciones entrenadas originalmente en FP8/FP4. Las tablas Engram se mantienen sin perdida en FP8 + E8M0 y se descargan a DDR5 del host, lo que reduce la huella en GPU a unos 570,8 GB. El autor reporta que el modelo ha sido ademas "abliterado" y desbloqueado, lo que explica la reduccion de rechazos en la evaluacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento (thinking on/off), evaluado por el autor con dos jueces.
- Generacion de codigo y resolucion de problemas matematicos (dominios presentes en la calibracion).
- Capacidades multilingues en ingles y chino (segun la composicion de la calibracion; no se especifican idiomas oficiales).
- Compatibilidad con vLLM y con el formato `compressed-tensors`.
- Comportamiento "uncensored" y "abliterated": reduccion de rechazos segun la evaluacion del autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de pensamiento activable y un comportamiento desbloqueado que reduce rechazos, adecuado para entornos donde se requiere baja tasa de negativas injustificadas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraccion y resumen.
- Generacion de codigo en produccion: el modelo mantiene perplejidad baja en codigo (1,8625 frente a 1,8647 del original) y se puede servir con vLLM en un nodo de 8 GPUs para pipelines de asistencia de codigo.
- Razonamiento matematico asistido: el checkpoint conserva el rendimiento en dominios de matematicas (perplejidad 2,6166 frente a 2,6671) y soporta modo de pensamiento para problemas de varios pasos.
- Investigacion sobre cuantizacion y alineacion: sirve como referencia reproducible de cuantizacion W8A8 con GPTQ y SmoothQuant sobre un MoE multimodal de gran escala, con metricas de KL, acuerdo top-1 y SQNR publicadas.
- Despliegue en hardware no NVIDIA: el autor indica compatibilidad con 8x Kunlunxin P800 ademas de 8x H100/H20, lo que permite servir el modelo en aceleradores alternativos con 80-96 GB por dispositivo.
- Evaluacion comparativa de modelos abliterados: util para estudiar el efecto de la abliteracion en tasas de rechazo y calidad (MMLU 83,0 % frente a 83,7 % del base).

## Benchmarks y rendimiento

Evaluacion del autor frente al checkpoint original FP4/FP8 en 32 secuencias de 1024 tokens (32.768 tokens):

| Metrica | Original (DIY FP4/FP8) | W8A8 Dynamic | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16x1024) | 2,6945 | 2,6788 | -0,58 % |
| Code PPL (8x1024) | 1,8647 | 1,8625 | -0,12 % |
| Chinese PPL (4x1024) | 15,5830 | 15,3386 | -1,57 % |
| Math PPL (4x1024) | 2,6671 | 2,6166 | -1,89 % |
| Overall PPL (32x1024) | 3,0566 | 3,0334 | -0,76 % |
| KL Divergence (orig || quant) | 0,00000 | 0,02971 | +0,02971 |
| Top-1 Token Agreement | 100,00 % | 95,07 % | -4,93 % |
| Top-5 Token Overlap | 100,00 % | 89,93 % | -10,07 % |
| Mean Per-Layer Attention SQNR | infinito | 57,63 dB | — |
| Mean Per-Layer MoE SQNR | infinito | 30,54 dB | — |
| Final Layer-39 Hidden Cosine Sim | 1,00000 | 0,98139 | -1,861 % |

Evaluacion de comportamiento y calidad (base vs. este modelo):

| Metrica | Base | Este modelo |
|---|---:|---:|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, MMLU completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 570,8 GB de pesos residentes en GPU, mas unos 202,8 GB de tablas Engram en DDR5 del host (773,57 GB totales).
- GPU recomendadas: 8x H100 de 80 GB, 8x H20, 8x Kunlunxin P800 de 96 GB, o configuraciones equivalentes de 8x 80-96 GB.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una o dos GPUs de 80 GB.
- Opciones de despliegue: vLLM con formato `compressed-tensors`; el autor menciona offloading de tablas Engram a DDR5 del host. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~763,2 B | no disponible | no disponible | FP4/FP8 | Checkpoint original; mayor huella y rechazos elevados segun el autor |
| DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY (este) | ~763,2 B | no disponible | MIT | safetensors `compressed-tensors` | Cuantizado W8A8, abliterado, ~570,8 GB en GPU + ~202,8 GB en host |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia de KL de 0,02971 y reduce el acuerdo top-1 al 95,07 % y el top-5 al 89,93 %, con una similitud coseno de la capa 39 de 0,98139; para tareas sensibles a la fidelidad exacta conviene validar frente al checkpoint original.
- El modelo es "uncensored" y "abliterated": reduce rechazos de 98-99 % a 4-8 %, lo que implica una menor alineacion de seguridad y mayor riesgo de generar contenido inapropiado o danoso. No es adecuado para despliegues sin moderacion adicional.
- El autor reporta un aumento de respuestas incorrectas en preguntas sin respuesta de SQuAD 2.0 (de 14/100 a 18/100), indicando mayor tendencia a contestar cuando no se deberia.
- La calibracion cubre ingles, chino, codigo y matematicas; el rendimiento en otros idiomas no esta verificado.
- La licencia MIT se aplica al repositorio cuantizado; no se especifica la licencia del modelo base ni restricciones derivadas de la misma.
- Requiere infraestructura de 8 GPUs de 80-96 GB y offloading a DDR5; no es desplegable en hardware de consumo.
- No se proporcionan datos de contexto maximo, parametros activos ni soporte de tool calling, lo que limita la planificacion de despliegues agénticos.
- El repositorio tiene 287 descargas y 4 likes en el momento de la consulta; se trata de una publicacion reciente y de terceros, no oficial de DeepSeek.

## Enlaces

- Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Logo DeepSeek-V4.1 citado en la model card: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true
- Repositorio DeepSeek-V2 (referencia del logo): https://github.com/deepseek-ai/DeepSeek-V2

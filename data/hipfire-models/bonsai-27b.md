# hipfire-models/bonsai-27b

## Resumen

Bonsai-27B es un modelo de lenguaje de 27.000 millones de parámetros derivado de Qwen3.6-27B (Alibaba Cloud) y cuantizado en formatos de muy bajo bit por Prism ML. Esta ficha concreta, publicada por hipfire-models, no es un modelo nuevo ni un reentrenamiento: es un reempaquetado de los pesos GGUF de Prism ML en el contenedor propietario `.hfq` que carga el runtime hipfire sobre GPUs RDNA (AMD). Los valores cuantizados se copian byte a byte, sin recuantizar.

El interés radica en el régimen de compresión: la variante BQ1G128 es binaria a 1,14 bits por peso y ocupa 3,80 GB, mientras que la TQ2G128 es ternaria a 2,125 bits por peso y ocupa 7,16 GB. Ambas caben en GPUs de consumo y en sistemas integrados con memoria unificada, lo que permite ejecutar un modelo de clase 27B en hardware modesto. La arquitectura subyacente es la de Qwen3.6-27B, con atención híbrida (lineal y completa) y capas Gated-DeltaNet.

La relevancia actual es doble: por un lado, demuestra que la cuantización extrema por debajo de 2 bits puede mantener coherencia generativa; por otro, documenta con rigor el proceso de conversión de formato, incluyendo permutaciones de cabezas de atención y correcciones de normalización, con métricas de fidelidad de puerto frente al fork de llama.cpp de Prism ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Gated-DeltaNet) y atención completa, derivado de Qwen3.6-27B |
| Parametros totales | 27.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BQ1G128 (binaria, 1,14 bpw); TQ2G128 (ternaria, 2,125 bpw); conv1d en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hfq` (contenedor hipfire); origen GGUF (Q1_0 / Q2_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.6-27B: un transformer con mezcla de capas de atención lineal y atención completa, e incluye capas Gated-DeltaNet con convoluciones depthwise `conv1d`. Los tensores de atención lineal usan GQA con 16 cabezas de clave y 48 de valor (ratio r = 3), y el estado recurrente se parametriza mediante `ssm_a`/`A_log`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que esta ficha es una conversión de formato y no publica detalles de preentrenamiento.

La innovación técnica relevante está en la conversión: el conversor de Prism ML almacena los tensores con convenciones distintas a las de los safetensors de HF, por lo que hipfire aplica seis modificaciones documentadas. Destacan la permutación de cabezas de valor de tiled a grouped, la inversión de `ssm_a` a `A_log = ln(−A)`, la eliminación del sesgo `+1` horneado en los pesos RMSNorm (excepto `ssm_norm`) y el mantenimiento de `conv1d` en F16 por su sensibilidad a la precisión. Los bloques cuantizados Q1_0/Q2_0 se copian sin modificar.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.6-27B.
- Generación de código y matemáticas, presumiblemente con el nivel del modelo base (no verificado en esta ficha).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Ejecución en GPUs AMD RDNA mediante el runtime hipfire.

## Casos de uso

- Inferencia local en GPUs de consumo: la variante BQ1G128 ocupa 3,80 GB y la TQ2G128 7,16 GB, por lo que un modelo de 27B puede ejecutarse en tarjetas con 8-12 GB de VRAM o en sistemas con memoria unificada como Strix Halo.
- Despliegue en hardware AMD RDNA: hipfire está diseñado para GPUs RDNA, lo que permite aprovechar equipos AMD sin depender de CUDA.
- Prototipado rápido con `hipfire pull` y `hipfire run`: el flujo de línea de comandos facilita pruebas inmediatas sin configurar servidores de inferencia complejos.
- Evaluación de cuantización extrema: útil para investigadores que comparan el equilibrio tamaño/calidad de esquemas binarios y ternarios frente a PTQ de 2 y 3 bits.
- Generación de texto en entornos con memoria limitada: la variante ternaria ofrece mayor calidad (KLD 0,536) con un coste de 7,16 GB, adecuada para asistentes de texto en portátiles con GPU integrada.
- Reproducibilidad y auditoría de artefactos: cada archivo incluye metadatos `hipfire_provenance` con GGUF de origen, licencia, versión de herramienta y commit, lo que facilita la trazabilidad en pipelines regulados.
- Benchmarking de fidelidad de conversión: sirve como referencia para validar portes entre formatos, con KLD medio de 0,000153 frente al fork de llama.cpp de Prism ML.

## Benchmarks y rendimiento

| Metrica | BQ1G128 (binaria) | TQ2G128 (ternaria) |
|---|---:|---:|
| Tamano | 3,80 GB | 7,16 GB |
| Bits por peso | 1,14 bpw | 2,125 bpw |
| KLD (vs. mq4 de referencia) | 0,629 | 0,536 |
| Perplejidad | 17,76 | 16,69 |
| Decode (gfx1151, Strix Halo) | ~28,2 tok/s | ~22,4 tok/s |
| Prefill (gfx1151, prompt ~6,5k) | ~285 tok/s | ~258 tok/s |

Referencias del mismo sweep: el PTQ de 2 bits propio de hipfire (Lloyd-Max) obtiene KLD 0,612 con 8,58 GB; el de 3 bits, KLD 0,277 con 11 GB; `qwen3.6-27b.mq4` en el mismo equipo logra 13,3 tok/s de decode y 245,1 tok/s de prefill. La fidelidad de puerto de `bonsai-27b.tq2` frente al fork de llama.cpp de Prism ML es de KLD medio 0,000153 (rango 1,07e-4 a 1,91e-4).

## Requisitos de hardware

- VRAM estimada: 3,80 GB para BQ1G128 y 7,16 GB para TQ2G128, más overhead de KV cache (configurado en q8 en las pruebas).
- GPU recomendadas: GPUs AMD RDNA, con mediciones sobre gfx1151 (Strix Halo). No se documentan pruebas en NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, ambas variantes; la binaria en tarjetas de 6-8 GB y la ternaria en tarjetas de 8-12 GB.
- Opciones de despliegue: runtime hipfire (comandos `hipfire pull` y `hipfire run`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.hfq`.
- Latencia y throughput: decode de ~28,2 tok/s (BQ1G128) y ~22,4 tok/s (TQ2G128); prefill de ~285 y ~258 tok/s respectivamente, medidos en gfx1151 con KV q8 y medianas tras warmup.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | KLD | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bonsai-27B BQ1G128 (esta ficha) | 27B | 3,80 GB | 0,629 | Apache 2.0 | hipfire `.hfq` |
| Bonsai-27B TQ2G128 (esta ficha) | 27B | 7,16 GB | 0,536 | Apache 2.0 | hipfire `.hfq` |
| PTQ 2 bits de hipfire (Qwen3.6-27B) | 27B | 8,58 GB | 0,612 | Apache 2.0 (base) | hipfire |
| PTQ 3 bits de hipfire (Qwen3.6-27B) | 27B | 11 GB | 0,277 | Apache 2.0 (base) | hipfire |
| qwen3.6-27b.mq4 (referencia) | 27B | no disponible | 0,000 (por construcción) | Apache 2.0 | hipfire |

## Limitaciones y advertencias

- La variante binaria presenta una perplejidad de 17,76 y KLD de 0,629, lo que implica una degradación medible frente al profesor de 4 bits (PPL 7,42); la ternaria mejora a PPL 16,69 y KLD 0,536.
- La modificación 5 de la conversión (eliminación del sesgo `+1` en RMSNorm) hace que los pesos almacenados sean una unidad menores que el valor real; cualquier herramienta externa que lea estos tensores sin reañadir el sesgo producirá normas incorrectas y un forward erróneo.
- El formato `.hfq` es específico del runtime hipfire; no es directamente interoperable con llama.cpp, vLLM, Ollama ni TGI.
- Solo se documenta ejecución en GPUs AMD RDNA (gfx1151); no hay datos de rendimiento en NVIDIA.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta conversión; deben evaluarse sobre el modelo base Qwen3.6-27B.
- La licencia Apache 2.0 exige retener las atribuciones en cadena: Qwen3.6-27B (Alibaba Cloud), Bonsai-27B (Prism ML) y la conversión de hipfire; en redistribuciones públicas se solicita la atribución "Created using Bonsai by Prism ML".
- El repositorio tiene 20 descargas y 2 likes, por lo que la validación comunitaria es muy limitada.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hipfire-models/bonsai-27b
- Modelo base 1-bit: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-gguf
- Repositorio hipfire: https://github.com/schuttdev/hipfire
- Modelo original Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE

# amkkk/AMKemma-3.3-Write

## Resumen

AMKemma 3.3 Write (WSP) es un ajuste fino del modelo `google/gemma-4-E2B-it` orientado a la generacion y reescritura de prosa narrativa en ingles. Lo desarrolla el usuario amkkk y su rasgo distintivo es el metodo de entrenamiento: no emplea descenso de gradiente ni optimizadores, sino que aplica Weight-Space Programming (WSP), una edicion directa de pesos en modo inferencia que modifica coordenadas concretas de los tensores del modelo base.

El modelo parte de los 5.123.178.979 parametros del checkpoint original y edita 780.994.310 coordenadas repartidas en 105 tensores del bloque de lenguaje, lo que representa el 15,24% del total de parametros y el 16,80% de los parametros del LM. No toca los tensores de vision, audio ni normalizacion. Se distribuye en BF16 safetensors, Q8_0 GGUF y Q4_K_M GGUF, y su objetivo declarado es mejorar la calidad de escritura y reducir las senales que delatan texto generado por IA.

Su relevancia reside en dos frentes: demuestra que es posible obtener mejoras medibles en instrucciones y escritura sin reentrenamiento clasico, y publica metricas de deteccion de IA (EditLens-3B, DevWrite GingerNut, SlopBench) que son poco habituales en model cards de ajustes finos. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Gemma 4; edicion de pesos por WSP |
| Parametros totales | 5.123.178.979 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (nativo), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint `google/gemma-4-E2B-it`, que segun los tags del repositorio es un modelo multimodal de tipo image-text-to-text. Sobre esa base, el autor aplica Weight-Space Programming: edicion directa de pesos bajo `@torch.inference_mode()` mediante calculos en forma cerrada y analytical-pullback, sin `.backward()`, sin optimizadores y sin pesos donantes ajustados. La intervencion se limita a 105 tensores del LM y deja intactos vision, audio y normalizacion.

El desglose de coordenadas editadas incluye `down_proj` (354.737.081 en 20 tensores), `up_proj` (162.974.928 en 20), `gate_proj` (163.076.069 en 20), `o_proj` (57.350.884 en 20), `q_proj` (39.389.764 en 20), `v_proj` (915.879 en 2), `k_proj` (829.755 en 2) y `embed_tokens` (1.719.950 en 1). El autor declara un control-bench gate de 18/18 (Control 8/8, Markup 6/6, Extra 4/4) y un patch SHA-256 identificado como `wsp-v104g5`. No se especifica el volumen de tokens de entrenamiento, ya que el metodo no es de entrenamiento supervisado clasico.

## Capacidades

- Generacion de texto y prosa narrativa en ingles, con enfasis en escritura de ficcion, diarios de viaje y reescritura estilistica.
- Modo de razonamiento Thinking-ON activable mediante `enable_thinking=True`, con reduccion media de tokens de pensamiento del 11,9%.
- Function calling y uso de herramientas: BFCL Macro de 83,90% y sintesis agentica limpia en 2 turnos del 100%.
- Seguimiento de instrucciones: IFEval prompt-strict de 70,61%.
- Razonamiento matematico basico: GSM8K de 80,21%.
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque el ajuste no modifica los tensores de vision ni audio.
- Control de estilo editorial: eliminacion de marcadores en negrita y guiones largos en las salidas evaluadas con EditLens-3B.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta optimizado para prosa larga con baja divergencia respecto a la distribucion humana (JSD de 0,04190 nats en prompts H2), lo que lo hace adecuado para relatos, capitulos y diarios de viaje.
- Reescritura y edicion de estilo: con una tasa de marcado de EditLens-3B del 6,06% en salidas no vistas, sirve para reescribir textos que deben sonar humanos sin marcadores tipicos de IA.
- Generacion de contenido editorial y marketing: la baja Self-BLEU (0,32450) y el bajo 3-gram L2 (0,00314) indican diversidad lexica util para variaciones de copy en ingles.
- Agentes conversacionales con herramientas: el BFCL Macro de 83,90% y la sintesis agentica limpia permiten integrarlo en flujos de dos turnos con llamadas a funciones.
- Asistentes de escritura con razonamiento: el modo Thinking-ON reduce un 21,8% los tokens de pensamiento en GSM8K, util para tareas que combinan calculo y redaccion.
- Filtrado y humanizacion de textos: sus metricas de deteccion (P(Human) de 63,19% en DevWrite GingerNut) permiten usarlo en pipelines de reescritura para reducir falsos positivos de detectores.
- Prototipado en CPU o GPU de gama media: las versiones Q4_K_M (3,43 GB) y Q8_0 (4,97 GB) permiten desplegar el modelo en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | AMKemma 3.3 Write | Base (gemma-4-E2B-it) | AMKemma 3.1 | AMKemma 3.2 |
|---|---|---|---|---|
| MMLU | 60,23% | 60,24% | no disponible | no disponible |
| GSM8K | 80,21% (+1,36 pp) | 78,85% (inferido) | no disponible | no disponible |
| IFEval prompt-strict | 70,61% (+20,9 pp vs 3.1; +21,6 pp vs 3.2) | no disponible | no disponible | no disponible |
| BFCL Macro | 83,90% | no disponible | no disponible | no disponible |
| Safety (refusal) | 100,0% | no disponible | no disponible | no disponible |
| Safety (false refusal) | 0,0% | no disponible | no disponible | no disponible |
| DevWrite GingerNut P(Human) | 63,19% (+58,46 pp) | 4,73% | no disponible | no disponible |
| EditLens-3B flag rate (Thinking-ON) | 15,00% | 97,50% | no disponible | no disponible |
| EditLens-3B flag rate (no vistas) | 6,06% | 91,67% | 8,33% | 7,58% |
| SlopBench | 9,4 | no disponible | no disponible | 7,0 |
| JSD H2 (n=1.949) | 0,04190 nats | no disponible | no disponible | no disponible |
| Self-BLEU FineWeb | 0,32450 | no disponible | no disponible | no disponible |
| 3-gram L2 FineWeb | 0,00314 | no disponible | no disponible | no disponible |
| Tokens de pensamiento (media) | 389,83 (-11,9%) | 442,44 | no disponible | no disponible |

Todas las cifras corresponden a evaluaciones sobre los pesos BF16 nativos, no sobre los GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 20,5 GB para los pesos (10,25 GB de safetensors) mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- VRAM estimada en Q8_0: alrededor de 5 GB de pesos, viable en GPUs de 8-12 GB.
- VRAM estimada en Q4_K_M: alrededor de 3,43 GB de pesos, viable en GPUs de 6-8 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; RTX 3090, RTX 4080 o RTX 4070 para Q8_0; GPUs consumer de gama media (RTX 3060, RTX 4060) para Q4_K_M.
- Cabe en GPU consumer: si, en todas las cuantizaciones GGUF.
- Opciones de despliegue: `transformers` para BF16, `llama.cpp` con soporte de Gemma 4 para GGUF; no se confirma compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AMKemma 3.3 Write | 5.123.178.979 | no disponible | apache-2.0 | WSP, sin gradiente; enfocado a escritura |
| AMKemma 3.2 Write | no disponible | no disponible | no disponible | ReLoRA + unlikelihood; mejor SlopBench (7,0) |
| AMKemma 3.1 Write | no disponible | no disponible | no disponible | Full fine-tuning; mejor solapamiento BLEU/chrF en FineWeb |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | Modelo base multimodal |

No se dispone de datos de contexto ni de parametros de las variantes 3.1 y 3.2 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La longitud de contexto no se especifica, lo que impide planificar tareas de contexto largo con garantias.
- Las capacidades de vision y audio se heredan del modelo base pero no se han ajustado ni evaluado en esta version.
- El ajuste modifica el 16,80% de los parametros del LM; el resto del comportamiento depende integramente del checkpoint base.
- El autor recomienda 3.2 para el menor SlopBench global (7,0) y 3.1 para solapamiento BLEU/chrF, lo que sugiere que 3.3 no es optimo en todas las metricas de escritura.
- Riesgo de alucinacion no cuantificado en la informacion disponible; MMLU practicamente identico al base (60,23% vs 60,24%) sugiere conocimiento general sin mejora.
- Las metricas de deteccion de IA (EditLens, DevWrite) son sensibles al detector y al prompt; no deben interpretarse como garantia de evasion.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- AMKemma 3.1 Write: https://huggingface.co/amkkk/AMKemma-3.1-Write
- AMKemma 3.2 Write: https://huggingface.co/amkkk/AMKemma-3.2-Write
- Resultados de benchmarks: https://huggingface.co/amkkk/AMKemma-3.3-Write/blob/main/AMKemma-3.3-Write-scores.json
- Metadatos de verificacion: https://huggingface.co/amkkk/AMKemma-3.3-Write/blob/main/AMKemma-3.3-lock.json
- Paper referenciado (arXiv 2609.33905): https://arxiv.org/abs/2609.33905
- Paper referenciado (arXiv 2609.15369): https://arxiv.org/abs/2609.15369

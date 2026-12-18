# chnaaam/hyperweights-qwen4-35B-A3B-v0.1-preview

## Resumen

hyperweights-Qwen4-35B-A3B-v0.1-preview es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario chnaaam en Hugging Face. Comprime los pesos en BF16 del modelo original (112,75 GB) a un unico archivo de 14,69 GB, lo que equivale a 2,08 bits por peso y una reduccion de tamano de 7,68x. El modelo conserva la arquitectura MoE (mixture of experts) del original, incluyendo embeddings y el modulo de prediccion multi-token (MTP) nativo.

La relevancia de esta version radica en que permite ejecutar un modelo MoE de clase 35B en hardware con menos de 15 GB de memoria, algo impensable en BF16. Segun la model card, la retencion media de calidad es del 100,28% en benchmarks como GPQA Diamond, BFCL, LongBench v2 y LiveCodeBench, con mejoras incluso en tool calling e instruction following respecto al modelo original. Es una release independiente, no oficial de Qwen, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con modulo MTP nativo |
| Parametros totales | 35B (clase); 14.660.651.380 parametros en los pesos del repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,08 bits por peso (formato propietario hyperweights) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag del repo); archivo unico de 14,69 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de clase 35B, desarrollado por el equipo Qwen de Alibaba. Incluye un modulo de prediccion multi-token (MTP) nativo, que permite generar varios tokens por paso de decodificacion. Esta version hyperweights no reentrena el modelo: aplica una compresion post-entrenamiento que reduce todos los tensores almacenados (embeddings, capas MoE, MTP, escalas y metadatos) a 2,08 bits por peso en un unico archivo autocontenido.

La model card no detalla el metodo de cuantizacion empleado (no se especifica si es quantization-aware, GPTQ, AWQ u otro esquema), ni datos sobre el dataset de entrenamiento original, tokens vistos o si hubo RLHF/DPO. Lo que si se documenta es que la compresion mantiene el rendimiento del modelo BF16 en razonamiento, codigo y contexto largo, con una retencion media del 100,28% y un intervalo de confianza del 95% cuyo limite inferior es 97,84%.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Razonamiento avanzado: AIME 2025 con 92,50 puntos (ligeramente por encima del BF16).
- Generacion de codigo: LiveCodeBench con 63,78 puntos (99,65% de retencion).
- Tool calling / function calling: BFCL con 76,64 puntos, 3,39 puntos por encima del BF16.
- Seguimiento de instrucciones: IFEval con 84,84 puntos, 3,57 puntos por encima del BF16.
- Contexto largo: LongBench v2 con 70,71 puntos (100,64% de retencion).
- Razonamiento matematico de competicion: AIME 2025.
- Capacidades multilingues: KMMLU con 67,85 puntos (92,86% de retencion); la model card menciona trabajo futuro para mejorar coreano y japones.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue en hardware de gama consumer: al ocupar menos de 15 GB en un unico archivo, el modelo puede cargarse en GPUs con 16-24 GB de VRAM, algo inviable con los 112,75 GB del BF16. Adecuado para prototipado y desarrollo local.
- Atencion al cliente automatizada: el modelo mantiene el rendimiento en contexto largo (LongBench v2 al 100,64%) y en seguimiento de instrucciones (IFEval al 104,40%), lo que permite conversaciones multi-turno con historial extenso.
- Agentes con tool calling: BFCL supera al BF16 en 3,39 puntos, por lo que es adecuado para pipelines de agentes que invocan funciones, APIs o herramientas externas.
- Generacion de codigo en produccion: LiveCodeBench al 99,65% de retencion permite integrarlo en asistentes de codigo o pipelines de CI/CD, aunque con la cautela de que DeepSWE cae al 74,75%.
- Razonamiento matematico y competiciones: AIME 2025 con 92,50 puntos lo hace util para tutoria matematica o resolucion de problemas complejos.
- Evaluacion de modelos en entornos con memoria limitada: investigadores que necesitan comparar comportamiento de un MoE de clase 35B sin acceso a infraestructura de 100+ GB pueden usar esta version como proxy.
- Inferencia en servidores con multiples instancias: al reducir el peso a 14,69 GB, es posible desplegar varias instancias en una sola GPU de 80 GB (A100/H100) para servir a mas usuarios concurrentes.

## Benchmarks y rendimiento

| Benchmark | Qwen4 (BF16) | hyperweights | Retencion |
|---|---:|---:|---:|
| GPQA Diamond | 84,28 | 81,06 | 96,18% |
| BFCL | 73,25 | 76,64 | 104,63% |
| LongBench v2 | 70,26 | 70,71 | 100,64% |
| LiveCodeBench | 64,00 | 63,78 | 99,65% |
| AIME 2025 | 92,08 | 92,50 | 100,45% |
| IFEval | 81,27 | 84,84 | 104,40% |
| DeepSWE | 43,81 | 32,74 | 74,75% |
| KMMLU | 73,07 | 67,85 | 92,86% |

La retencion media en el primer bloque es del 100,28%, con un limite inferior del intervalo de confianza del 95% en 97,84%. El punto debil documentado es DeepSWE, con una caida del 74,75%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para los pesos (14,69 GB) mas overhead de contexto y KV cache; con contexto largo puede requerir 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son las opciones realistas.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 4090, RTX 3090). En GPUs de 16 GB puede ser ajustado segun el contexto.
- Opciones de despliegue: la model card indica que la compatibilidad con runtimes GGUF populares como llama.cpp esta en el trabajo futuro, y que se planea un servidor de serving dedicado. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hyperweights-Qwen4-35B-A3B-v0.1-preview | 35B clase MoE (2,08 bpw) | no disponible | Apache 2.0 | GGUF, archivo unico 14,69 GB | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B clase MoE | no disponible | Apache 2.0 | BF16, 112,75 GB | Hugging Face (oficial) |
| Alternativas de cuantizacion GGUF de Qwen4-35B-A3B | 35B clase MoE | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de otras cuantizaciones para comparar directamente. La comparativa principal es contra el modelo base BF16, donde hyperweights mantiene una retencion media del 100,28% con una reduccion de 7,68x en tamano.

## Limitaciones y advertencias

- La cuantizacion a 2,08 bits degrada tareas de coding agente de multiples pasos: DeepSWE cae al 74,75% de retencion, lo que supone 11,07 puntos por debajo del BF16.
- KMMLU cae al 92,86%, indicando perdida de calidad en tareas multilingues (coreano). La model card reconoce que la calidad multilingue, incluido japones, es trabajo futuro.
- La compatibilidad con runtimes GGUF populares como llama.cpp no esta confirmada; el despliegue puede requerir herramientas propias del proyecto.
- No hay servidor de serving dedicado todavia (en trabajo futuro), lo que complica el despliegue en produccion.
- Riesgo de alucinacion: no documentado en la model card; al ser una cuantizacion agresiva, puede aumentar en tareas no evaluadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto: no disponible; no se puede planificar el uso en escenarios de contexto muy largo sin verificar el limite real.
- Licencia Apache 2.0 permite uso comercial, pero es una release independiente no oficial de Qwen; el autor no ofrece garantias de soporte.
- El modelo esta en estado preview (v0.1), con solo 200 descargas y 0 likes en el momento de la consulta; madurez limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chnaaam/hyperweights-qwen4-35B-A3B-v0.1-preview
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

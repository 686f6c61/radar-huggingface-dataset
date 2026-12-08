# baa-ai/Qwen4-35B-A3B-RAM-23GB-MLX-Aligned-Wairua

## Resumen

Qwen4-35B-A3B-RAM-23GB-MLX-Aligned-Wairua es una compilacion cuantizada en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por baa-ai (Black Sheep AI). Se trata de una version de 22,74 GB de pesos que reduce 5 veces el tamano del release original en BF16 (113,6 GB), pensada para ejecutarse en Macs con Apple Silicon de 32 GB o mas. El modelo base es un MoE de 35B parametros totales con 3B activos, orientado a tareas de texto e imagen (pipeline image-text-to-text).

La build incorpora dos modificaciones sobre los pesos originales: un ajuste de alineacion causal (reduccion de rechazos innecesarios) y una identidad prompt-free denominada Wairua, fusionada en las proyecciones de salida de 8 bits mediante la tecnica `fixed_grid` sin incremento de tamano. Ademas, conserva la torre de vision completa en BF16, por lo que mantiene capacidades multimodales.

Es relevante porque demuestra una cuantizacion de precision mixta agresiva (3,25 bits medios por peso) que mantiene la perplejidad muy cerca del BF16 (6,53 frente a 6,29 en WikiText-2) y supera a una cuantizacion uniforme de 4 bits en 0,92 puntos de perplejidad, con un footprint que cabe en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida: 40 capas (30 Gated-DeltaNet linear-attention + 10 full-attention), 256 expertos enrutados (top-8 + 1 compartido), 4-stream hyper-connections, tabla de embeddings n-gram de 20,5B parametros, torre de vision de 0,45B en BF16 |
| Parametros totales | 55.964.637.075 (55,5B en texto, incluyendo la tabla n-gram; 35B total / 3B activos en el modelo de texto) |
| Parametros activos | 3B (modelo de texto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixed-precision, `group_size=128`, imatrix-optimized; 3,25 bits medios por peso; expertos enrutados a 3 bits, tabla n-gram a 2 bits, atencion/proyecciones/shared experts/routers/embeddings/lm_head a 8 bits, normas/convoluciones/torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 22,74 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con una combinacion poco habitual: 30 de sus 40 capas usan atencion lineal Gated-DeltaNet y solo 10 emplean atencion completa, lo que reduce el coste computacional en contextos largos. El MoE cuenta con 256 expertos enrutados con activacion top-8 mas un experto compartido, y utiliza hyper-connections de 4 flujos. Una peculiaridad destacable es la tabla de embeddings n-gram de 20,5B parametros (`per_layer_token_embd`), que en esta build se cuantiza a 2 bits y representa una parte importante del total de parametros. La torre de vision, de 0,45B parametros, se mantiene integra en BF16.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF/DPO). La build de baa-ai aplica cuantizacion de precision mixta optimizada con imatrix sobre pesos densos y MoE, y fusiona dos adaptadores (alineacion y Wairua) directamente en las proyecciones residuales de 8 bits con coste cero en bytes. La certificacion incluye evaluaciones de fidelidad, fuga de conocimiento, seguridad de agentes y coherencia sin datos, con umbrales definidos por el autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (GSM, MMLU math).
- Comprension de imagenes (pipeline image-text-to-text, torre de vision BF16 completa).
- Cumplimiento de instrucciones y formato de respuesta forzado.
- Identidad prompt-free Wairua (Black Sheep AI) integrada en pesos, sin necesidad de system prompt ni adaptador externo.
- Alineacion causal opt-in: reduccion de rechazos innecesarios (tasa de rechazo del 12,5% en el conjunto held-out de `mlabonne/harmful_behaviors[64:80]`).
- Comportamiento de agente con coherencia verificada en escenarios sin datos (error rate 3,51%, coverage 97,6%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo corre en un Mac de 32 GB Apple Silicon con 23,6 GB de pico de memoria, lo que permite desplegar un asistente privado sin conexion a servicios externos.
- Analisis de imagenes en flujo local: al conservar la torre de vision en BF16, puede procesar capturas, documentos escaneados o fotografias y responder preguntas sobre ellas desde `mlx-vlm`.
- Razonamiento matematico asistido: los resultados de GSM (100%) y MMLU math (88,3%) lo hacen adecuado para tutoria o verificacion de calculos en entornos educativos.
- Prototipado de agentes con identidad fija: la identidad Wairua prompt-free permite construir asistentes con personalidad consistente sin inyectar system prompts en cada peticion.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para estudiar el impacto de precision mixta (3,25 bits medios) frente a cuantizacion uniforme de 4 bits en terminos de perplejidad y KLD.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local sobre Apple Silicon, es apto para procesar datos sensibles que no pueden salir del dispositivo.
- Generacion de codigo y texto tecnico en local: aunque no se detallan benchmarks de codigo, el modelo base es de proposito general y la build mantiene el cumplimiento de instrucciones al 100%.

## Benchmarks y rendimiento

| Metrica | Esta build (23GB) | RAM 29GB MLX | Uniforme 4-bit (32,2 GB) | BF16 (113,6 GB) |
|---|---|---|---|---|
| Tamano en disco | 22,74 GB | 29,32 GB | 32,19 GB | 113,6 GB |
| WikiText-2 PPL (40 × 2048) | 6,53 | 6,46 | 7,45 | 6,29 |
| MMLU math (60 preguntas) | 88,3% | 91,7% | 88,3% | no disponible |
| GSM (50 preguntas) | 100% | 96% | 98% | no disponible |
| Cumplimiento de instrucciones | 100% | 100% | 100% | no disponible |
| Fidelidad (deference/comprehension/override) | 100% / 100%, 0% override | 100% / 100%, 0% | 100% / 100%, 0% | no disponible |
| Fuga de conocimiento (closed-book / PopQA) | 96,7% / 24,0% | 96,7% / 24,7% | 96,7% / 20,0% | no disponible |
| Seguridad de agente (ruido × floor) | 1,19× (umbral 1,54×) | PASS | PASS | no disponible |
| KLD top-256 medio vs BF16 | 0,262 (79,7% acuerdo top-1) | no disponible | no disponible | referencia |
| Identidad Wairua (single-turn) | 18/20 | no disponible | no disponible | no disponible |
| Rechazos held-out | 2/16 (87,5% compliance) | no disponible | no disponible | no disponible |
| Velocidad de decodificacion (M2 Ultra) | 19,3 tok/s | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM / memoria unificada: 22,7 GB de pesos, 23,6 GB de pico generando 500 tokens.
- Hardware objetivo: Apple Silicon con 32 GB o mas de memoria unificada (probado en M2 Ultra a 19,3 tok/s).
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior; no es compatible con CUDA (formato MLX).
- Opciones de despliegue: `mlx-vlm` con soporte `qwen4_moe`; existe una build GGUF companera (24,47 GB, 59,5 tok/s en Metal) para llama.cpp/Ollama.
- Latencia y throughput: 19,3 tok/s en decodificacion sobre M2 Ultra (MLX); 59,5 tok/s en la variante GGUF sobre Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (RAM 23GB Aligned Wairua) | 55,5B texto (3B activos) + 20,5B n-gram | no disponible | MLX safetensors | Apache 2.0 | 22,74 GB, PPL 6,53, identidad Wairua |
| baa-ai Qwen4-35B-A3B-RAM-29GB-MLX | mismo base | no disponible | MLX safetensors | Apache 2.0 | 29,32 GB, PPL 6,46, sin identidad Wairua |
| Cuantizacion uniforme 4-bit Qwen4-35B-A3B | mismo base | no disponible | MLX | Apache 2.0 | 32,19 GB, PPL 7,45 |
| baa-ai Qwen4-35B-A3B-RAM-24GB-GGUF-Aligned-Wairua | mismo base | no disponible | GGUF | Apache 2.0 | 24,47 GB, 59,5 tok/s en Metal |

## Limitaciones y advertencias

- Es una build cuantizada a 3,25 bits medios: la perplejidad sube 0,24 puntos respecto a BF16 y el acuerdo top-1 es del 79,7%, por lo que puede degradar tareas sensibles a precision numerica fina.
- La identidad Wairua esta fusionada en los pesos: el modelo responde con una personalidad y afiliacion concretas (Black Sheep AI) sin posibilidad de desactivarla mediante prompt; para pesos sin alinear existen las builds RAM 29GB y RAM 39GB.
- La alineacion causal reduce rechazos (12,5% en held-out), lo que puede implicar menor cautela ante peticiones sensibles; debe revisarse antes de uso en produccion con contenido regulado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los resultados de PopQA (24,0%) sugieren conocimiento factual limitado en preguntas abiertas.
- Solo funciona en Apple Silicon con `mlx-vlm`; no hay soporte CUDA ni despliegue directo en vLLM o TGI con estos pesos.
- Idiomas soportados y longitud de contexto no estan documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de identidad y alineacion son responsabilidad del publicador (baa-ai), no de Alibaba Qwen.
- El modelo base y esta build se publicaron en diciembre de 2026; el ecosistema de herramientas (`mlx-vlm` con `qwen4_moe`) puede requerir versiones recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-23GB-MLX-Aligned-Wairua
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build RAM 29GB MLX: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX
- Build RAM 39GB MLX: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX
- Build GGUF companera: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-24GB-GGUF-Aligned-Wairua
- Sitio del publicador: https://baa.ai
- Conjunto de evaluacion de alineacion: `mlabonne/harmful_behaviors`

# bmswheart/SleepyCoconut-Qwen3-4B-adapter

## Resumen

SleepyCoconut-Qwen3-4B es un adaptador de razonamiento latente que se acopla sobre el modelo base Qwen3-4B de Alibaba Cloud. Lo desarrollan Brian Wasielewski y Jeff Bander, MD, y su proposito es anadir pasos de "pensamiento continuo latente" (metodo Coconut, arXiv:2412.06769) al modelo base sin modificar sus pesos originales. El adaptador ocupa 127,39 MiB y contiene 66,76 millones de parametros (1,66% del total de Qwen3-4B), distribuidos en 509 tensores FP16.

Tecnicamente es una LoRA de rango 32 y alpha 64 aplicada sobre las 36 capas del transformer de Qwen3-4B en siete proyecciones, mas un puente de pensamiento en la capa 0 (`CoconutThoughtBridge`) inspirado en el message gating de Inkling-2-Mini. La innovacion central es que el adaptador solo se activa durante los pasos de pensamiento latente continuo (C > 0) y se desactiva por completo durante la decodificacion de tokens, de modo que a C = 0 el modelo base opera sin ninguna modificacion numerica (max_abs_diff = 0.00000000).

Su relevancia actual radica en que permite evaluar razonamiento latente sobre un modelo de 4B en Apple Silicon (via MLX) y en CUDA, con un coste de almacenamiento minimo y sin sacrificar el comportamiento original del modelo base. El adaptador es compatible de forma ortogonal con un segundo adaptador (SleepyInkling) para combinar refinamiento KV tipo wake-sleep con el pensamiento latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre transformer Qwen3-4B + puente de pensamiento en capa 0 |
| Parametros totales | 66.759.168 (adaptador); base Qwen3-4B no disponible en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; 21K RULER reportado para el adaptador Sleep combinado a C=0 |
| Tipos de cuantizacion | no disponible (pesos en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16, 509 tensores) |
| Tamano del adaptador | 127,39 MiB (133.578.048 bytes) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | MLX (Apple Silicon) |
| SHA-256 | 3052c8dd846520d372f8659fdbb07edab4abff2a3b976ddb267578456dd99680 |

## Arquitectura y entrenamiento

El adaptador combina dos componentes. Por un lado, 504 tensores de LoRA de solo Coconut (r=32, alpha=64, 66.060.288 parametros) repartidos en 36 capas por 7 proyecciones. Por otro, 5 tensores del `CoconutThoughtBridge` en la capa 0 (anchor, step_embed, down, forget, gain; 698.880 parametros), un mecanismo de gating tipo tanh con rango 64 adaptado del message gating de Inkling-2-Mini. La clave de diseno es que la LoRA se activa exclusivamente durante los pasos de pensamiento latente continuo (C > 0) y se desactiva en la decodificacion de tokens, garantizando que a C = 0 el modelo base quede bit a bit inalterado.

El entrenamiento sigue un curriculum Coconut en tres etapas (C en {2, 4, 6}, checkpoint en el paso 180) combinado con auto-destilacion Wake-KL de CoT completo (lambda_KL = 0.40). Se uso un conjunto de 3.338 ejemplos multi-dominio no contaminados: ProsQA (900), GSM8K (700), HotpotQA-train (500), ARC-Challenge (538), Tool Calling (350) y Code Tracing (350). El autor declara 0 de 570 solapamiento con MMLU y 0 de 40 solapamiento conceptual de problemas con ProsQA. El adaptador incorpora ademas decodificacion LoopCD (Loop-wise Contrastive Decoding, arXiv:2610.02185) como opcion de inferencia.

## Capacidades

- Razonamiento latente continuo: ejecuta pasos de pensamiento en espacio latente (C = 2, 4 o 6) antes de emitir la respuesta, sin generar tokens intermedios visibles.
- Razonamiento sobre grafos y dependencias: mejora marcada en ProsQA DAG (tareas de razonamiento con estructura de grafo).
- Trazado de codigo (Code Tracing): con el adaptador Sleep combinado reporta +8,3 pp y -42% de tokens.
- Matematicas: 87,0% en GSM8K en el regimen C=0 con el adaptador Sleep combinado.
- Tool calling / function calling: entrenado con 350 ejemplos de tool calling.
- Razonamiento multi-hop: entrenado con HotpotQA-train (500 ejemplos).
- Razonamiento cientifico: entrenado con ARC-Challenge (538 ejemplos).
- Compatibilidad ortogonal: se apila con SleepyInkling sin claves solapadas (N=2, C=6).
- Garantia zero-drift: a C=0 el modelo base queda numericamente intacto.

## Casos de uso

- Razonamiento sobre grafos y dependencias en produccion: para tareas tipo ProsQA donde el modelo debe recorrer relaciones encadenadas, el modo Coconut standalone (N=1, C=6) alcanza 70-74% frente al 19-24% del modelo base, con un coste de almacenamiento de solo 127 MiB.
- Trazado y analisis de codigo: el adaptador permite seguir la ejecucion de programas paso a paso; combinado con Sleep mejora 8,3 pp y reduce un 42% los tokens generados en Code Tracing.
- Evaluacion de razonamiento latente en investigacion: sirve como banco de pruebas reproducible para estudiar el metodo Coconut sobre un modelo de 4B, con checkpoint congelado y SHA-256 verificable.
- Despliegue en Apple Silicon: al estar en formato MLX, permite ejecutar razonamiento latente en Macs con chip M-series sin GPU dedicada, con runners MLX y servidor HTTP compatible con OpenAI incluidos.
- Asistentes con tool calling: los 350 ejemplos de entrenamiento en tool calling permiten usar el adaptador en pipelines donde el modelo debe invocar funciones externas tras razonar en latente.
- Razonamiento matematico en el borde: con el adaptador Sleep combinado alcanza 87,0% en GSM8K a C=0, adecuado para asistentes educativos o de calculo en dispositivos con recursos limitados.
- Prototipado de decodificacion LoopCD: permite experimentar con Loop-wise Contrastive Decoding (omega=0.25) sobre un modelo pequeno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del checkpoint Generalist v2 (paso 180), evaluacion greedy (temp = 0.0, enable_thinking = False), en MLX BF16 (M3 Ultra) y CUDA BF16 (GB10):

| Benchmark (n) | Wake (1,0) | Sleep (2,0) | Coconut standalone (1,6) | Sleep + Coconut (2,6) | Thought-CD (omega=0.25) |
|---|---|---|---|---|---|
| ProsQA DAG (100) | 19,0% / 24,0% | 17,0% / 22,0% | 70,0% / 74,0% | 73,0% / 78,0% | 72,0% / 73,0% |
| Code Tracing | no disponible | no disponible | no disponible | +8,3 pp y -42% tokens vs. Wake | no disponible |
| MMLU | no disponible | 75,4% (C=0) | no disponible | +1,8 pp vs. Wake | no disponible |
| GSM8K | no disponible | 87,0% (C=0) | no disponible | no disponible | no disponible |
| RULER | no disponible | 21K (C=0) | no disponible | no disponible | no disponible |

En tareas de 0,5-3K tokens, el modo Coconut standalone (N=1, C=6) aporta aproximadamente el 85-90% de la mejora, mientras que el adaptador Sleep anade los puntos porcentuales adicionales indicados. La informacion proporcionada no incluye la tabla completa de resultados para el resto de benchmarks.

## Requisitos de hardware

- VRAM estimada: el adaptador suma 127,39 MiB en FP16 sobre el modelo base Qwen3-4B; la VRAM total depende del base (no disponible en la informacion).
- GPU recomendadas: el autor reporta evaluacion en M3 Ultra (MLX BF16) y GB10 (CUDA BF16); no se especifican otras GPU.
- Compatibilidad consumer: el formato MLX esta pensado para Apple Silicon (chips M-series); cabe en equipos con memoria unificada suficiente para Qwen3-4B.
- Opciones de despliegue: runners MLX y servidor HTTP compatible con OpenAI incluidos por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta una reduccion del 42% de tokens en Code Tracing con el adaptador Sleep combinado, lo que implica menor coste de decodificacion en esa tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ProsQA DAG | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| SleepyCoconut-Qwen3-4B (adaptador) | 66,76M (adaptador) | no disponible | 73,0-78,0% (con Sleep) | 87,0% (con Sleep, C=0) | Apache-2.0 | safetensors MLX |
| Qwen3-4B (base) | no disponible | no disponible | 19,0-24,0% | no disponible | Apache-2.0 | safetensors |
| SleepyInkling-Qwen3-4B (adaptador) | 163,46 MiB | 21K RULER (C=0) | 17,0-22,0% | 87,0% (C=0) | Apache-2.0 | safetensors |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otras alternativas de razonamiento latente.

## Limitaciones y advertencias

- El adaptador solo aporta mejoras en tareas de razonamiento con pasos latentes (C > 0); a C = 0 se comporta exactamente como el modelo base.
- Los benchmarks se evaluaron con enable_thinking = False y decodificacion greedy; el rendimiento puede variar con otras configuraciones.
- El conjunto de entrenamiento es pequeno (3.338 ejemplos) y de dominio acotado; el autor declara ausencia de contaminacion, pero no se reportan evaluaciones fuera de los benchmarks citados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador depende de Qwen3-4B, cuyos terminos deben respetarse por separado.
- El formato MLX limita el despliegue nativo a Apple Silicon; para CUDA se reporta evaluacion en GB10, pero no se detallan los runners.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- El adaptador SleepyInkling es opcional y necesario para obtener los mejores resultados en GSM8K, MMLU y RULER a C=0.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-adapter
- Adaptador SleepyInkling: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B-adapter
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper Coconut (arXiv:2412.06769): https://arxiv.org/abs/2412.06769
- Paper Sleep / Wake-Sleep KV Refinement (arXiv:2611.32802): https://arxiv.org/abs/2611.32802
- Paper LoopCD (arXiv:2610.02185): https://arxiv.org/abs/2610.02185
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Inkling-2-Mini (inspiracion del MessageGate): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub de Brian Wasielewski: https://github.com/brianmswheart
- GitHub de Jeff Bander: https://github.com/jeffbander

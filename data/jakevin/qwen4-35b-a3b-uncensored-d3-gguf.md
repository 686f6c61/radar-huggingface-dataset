# Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-D3-GGUF es una cuantizacion GGUF de precision mixta del modelo abliterado Qwen4-35B-A3B, publicado por el usuario Jakevin. Se trata de una variante derivada de Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos) a la que se ha aplicado abliteration para reducir los rechazos de seguridad, y sobre la que se ha realizado una asignacion de bits por capas denominada D3, basada en la medicion de divergencia KL por capa mediante `llama-imatrix` y `llama-perplexity`.

El modelo esta orientado a generacion de texto conversacional en ingles y chino, con soporte de vision a traves de un proyector `mmproj-BF16.gguf` incluido. Su relevancia radica en que propone una metodologia reproducible de cuantizacion mixta (knapsack multiple-choice sobre KL por capa) que, segun el autor, mejora la fidelidad frente a una cuantizacion uniforme Q3_K al mismo presupuesto de bytes, aunque la propia model card reconoce que la ventaja no es estadisticamente concluyente.

El repositorio ocupa 40.5 GB y los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parametros. Requiere llama.cpp b12973 o posterior con arquitectura `qwen4exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos enrutados; arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF mixto: Q2_K/Q3_K/Q4_K para expertos enrutados, Q8_0 y F32/F16/BF16 en el resto; 5.6182 BPW; tamano de quant 37.757,51 MiB |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: `d3mckp-00001-of-00002.gguf` y `d3mckp-00002-of-00002.gguf`), mas `mmproj-BF16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos, segun la nomenclatura del propio nombre. La model card menciona que la arquitectura combina atencion con "Gated DeltaNet mixers" y expertos compartidos, ademas de un bloque MTP (`blk.40`) y tensores de hyper-connection (`hc_*`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Sobre el modelo base se aplico abliteration (Q8_0, capa 20, alpha 1.5) para reducir los rechazos de seguridad, y despues una cuantizacion mixta D3. El metodo D3 reasigna unicamente los 120 tensores de expertos enrutados de los bloques 0-39 (40 unidades agrupadas por capa): calcula una matriz de importancia con `llama-imatrix` sobre 100 fragmentos de 512 tokens de WikiText-2 raw test, mide la sensibilidad por capa y tipo candidato mediante divergencia KL frente al modelo Q8_0 con `llama-perplexity --kl-divergence`, y resuelve un knapsack multiple-choice para minimizar la KL sumada bajo el presupuesto exacto de bytes de "todos los expertos en Q3_K". El resultado asigna Q2_K a las capas L1, L2, L37 y L38; Q3_K a 33 capas; y Q4_K a L14, L15 y L19. Todo lo demas (atencion, mixers, expertos compartidos, embeddings, tabla n-gram, bloque MTP, normas) mantiene su tipo original.

La model card incluye ademas una tecnica de inferencia denominada "3-Gear Adaptive Solver" (`--auto-gear`) con permutacion ciclica de opciones en 4 vias y escalado a CoT conciso y etiquetas think en items inciertos, asi como un bloqueo de chino tradicional (`--tw-lock`).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos con modo adaptativo de tres marchas (`--auto-gear`), que escala a CoT conciso y etiquetas think en items inciertos.
- Capacidades de vision mediante el proyector `mmproj-BF16.gguf` incluido en el repositorio.
- Decodificacion especulativa con MTP nativo: segun la model card, activar `--spec-type draft-mtp --spec-draft-n-max 1` en `llama-server` eleva la decodificacion de 43,2 a 55,6 tok/s (+28,6%).
- Soporte de chino tradicional con bloqueo de fuga a simplificado (`--tw-lock`, 0,00% de fuga declarada).
- Reduccion de rechazos de seguridad por abliteration (uso orientado a investigacion).
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad en LLM: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la fidelidad y al comportamiento en dominios sensibles, comparando frente al Qwen4-35B-A3B original.
- Evaluacion de metodos de cuantizacion mixta: el repositorio incluye `d3_allocation.json` y `d3_tensor_types.txt`, lo que permite reproducir la asignacion de bits por capa y comparar la KL medida frente a cuantizaciones uniformes Q3_K.
- Despliegue local en equipos con menos de 16 GB de VRAM o memoria unificada: la variante Q1_0 PLE mas el solver adaptativo se evaluo en MMLU-570 con resultados de 81,23% a 88,95% segun la marcha, lo que la hace apta para entornos con recursos limitados.
- Generacion de texto en chino tradicional: el bloqueo `--tw-lock` con 0,00% de fuga a simplificado lo hace adecuado para aplicaciones que requieren variante tradicional consistente.
- Asistente conversacional multilingue (en/zh) en local mediante `llama-server` con decodificacion especulativa MTP para mejorar el throughput.
- Procesamiento de imagenes con el proyector de vision incluido, en escenarios donde se requiera descripcion o analisis visual junto con texto.

## Benchmarks y rendimiento

Fidelidad medida en WikiText-2 raw test, fragmentos 0-19, contexto de 512 tokens, en Apple M4 Pro con llama.cpp b12973 y todas las capas en GPU:

| Variante (mismo presupuesto de bytes) | Tamano quant (MiB) | KL media vs Q8_0 | PPL | Mismo top-1 | pp512 tok/s | tg128 tok/s |
|---|---|---|---|---|---|---|
| Este modelo (D3) | 37.757,51 | 0,131199 ± 0,004409 | 7,480167 | 86,255% | 564,94 | 43,34 |
| Expertos Q3_K uniforme | 37.763,51 | 0,133625 ± 0,004934 | 7,528991 | 86,098% | 543,90 | 43,41 |
| Regla depth-halves | 37.733,51 | 0,219499 ± 0,006986 | 7,681329 | 81,294% | 570,70 | 46,15 |
| Referencia Q8_0 | 57.203,51 | — | 7,2849 ± 0,27097 | — | 583,84 | 40,75 |

La model card advierte que la ventaja de D3 sobre Q3_K uniforme es pequena: el intervalo de confianza aproximado al 95% para la diferencia de KL media es de -0,00289 a +0,00774, que incluye cero. D3 se eligio como la mejor fidelidad observada a igual tamano, no como una victoria estadisticamente establecida.

Resultados de MMLU-570 citados en la model card para la variante Q1_0 PLE con solver adaptativo de tres marchas:

| Configuracion | MMLU-570 | Hard-8 STEM |
|---|---|---|
| Base (1-bit Q1_0 PLE) | 75,09% | no disponible |
| Permutacion ciclica 4 vias | 81,23% | no disponible |
| Escalado a CoT/think (6,3% de items) | 88,95% | 57,5% -> 93,8% |
| MLX v2 base | 78,60% | 62,5% |
| MLX v2 con solver | 87,02% | 92,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: el quant D3 ocupa 37.757,51 MiB (aproximadamente 36,9 GiB) mas el proyector de vision de 902.822.144 bytes (aproximadamente 0,84 GiB). La variante Q1_0 PLE mas Speed-D3 se indica como apta para menos de 16 GB.
- GPU recomendadas: no se especifican modelos concretos. Las mediciones publicadas se realizaron en Apple M4 Pro con todas las capas en GPU.
- Cabe en GPU de consumo: la variante D3 de 36,9 GiB no cabe en GPUs de consumo de 24 GB o menos; la variante Q1_0 PLE de menos de 16 GB si podria caber en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp b12973 o posterior (arquitectura `qwen4exp`), `llama-cli` y `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 1`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: pp512 de 564,94 tok/s y tg128 de 43,34 tok/s para D3 en Apple M4 Pro; con decodificacion especulativa MTP, 55,6 tok/s (+28,6% frente a 43,2 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (D3 GGUF) | 56.376.690.560 totales / 3B activos | no disponible | apache-2.0 | GGUF mixto 5,6182 BPW, 37.757,51 MiB, abliterado |
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF | no disponible | no disponible | apache-2.0 | Base abliterada Q8_0 del mismo autor |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | no disponible | no disponible | no disponible | 19,52 GB, Q1_0 PLE + Speed-D3 + MTP nativo + mmproj-BF16 |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | Modelo base original sin abliteration |

## Limitaciones y advertencias

- La abliteration reduce los rechazos de seguridad; el autor indica explicitamente "research use only", por lo que no es adecuado para produccion sin controles adicionales.
- La ventaja de fidelidad de D3 sobre Q3_K uniforme no es estadisticamente concluyente (el intervalo de confianza al 95% de la diferencia de KL incluye cero).
- El modelo solo declara soporte para ingles y chino; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los benchmarks de MMLU-570 y Hard-8 STEM corresponden a la variante Q1_0 PLE con solver adaptativo, no directamente al quant D3 de 36,9 GiB.
- Requiere llama.cpp b12973 o posterior con arquitectura `qwen4exp`; versiones anteriores no cargaran el modelo.
- Los dos shards GGUF deben estar en el mismo directorio.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base Qwen4-35B-A3B podria tener condiciones adicionales no reflejadas en la informacion disponible.
- El repositorio tiene 0 likes y 3.214 descargas, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF
- Modelo base abliterado: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Variante SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

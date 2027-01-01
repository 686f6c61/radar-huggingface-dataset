# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M-PR es un modelo de lenguaje causal de aproximadamente 100 millones de parametros desarrollado por FWKV (proyecto liderado por FlameF0X). Se trata de un modelo base preentrenado, no afinado para instrucciones ni para chat, orientado a investigacion sobre arquitecturas sin atencion y a generacion de texto bilingue en ingles y rumano. Su nombre proviene de "Smol Language Model" y el autor aclara explicitamente que no tiene relacion con Olmo (Ai2), RWKV ni BlinkDL.

La relevancia tecnica del modelo radica en su arquitectura: no es un transformer. Cada bloque combina una SSM recurrente diagonal causal (con estado por canal actualizado como `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`) con una red feed-forward SwiGLU, sin self-attention, sin cabezas de atencion y sin embeddings posicionales. Esto implica que no mantiene KV cache y que la memoria de inferencia no crece con la longitud de contexto como en los transformers.

El modelo se distribuye como una pre-release bajo licencia Apache-2.0, con un presupuesto de preentrenamiento objetivo de 5.000 millones de tokens (los pesos publicados corresponden a un checkpoint intermedio en torno a los 2.000 millones de tokens). La longitud de contexto es de 1.024 tokens y los pesos estan en formato safetensors con `custom_code`, lo que exige la definicion de arquitectura del autor para cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM recurrente diagonal causal + SwiGLU, decoder-only, sin atencion |
| Parametros totales | 99.617.792 (~100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles, rumano y codigo |
| Licencia | Apache-2.0 (pesos); terminos upstream de los datasets aplican por separado |
| Formato de pesos | safetensors (repo de 4,4 GB) |

Detalles adicionales de arquitectura: 29 capas, ancho de modelo 512, ancho de feed-forward 1.536, embeddings de entrada y salida atados (tied). Tokenizer basado en `IvmeLabs/Ivme-Conversate-v3.1-Base` extendido con tokens especiales de SoLMo. Objetivo de preentrenamiento: 5.000 millones de tokens de entrada.

## Arquitectura y entrenamiento

SoLMo no contiene self-attention, cabezas de atencion ni embeddings posicionales. Cada bloque esta formado por una SSM recurrente diagonal causal en la que cada canal mantiene un estado actualizado segun `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal; una red feed-forward SwiGLU; normalizacion RMSNorm pre-norm y conexiones residuales. Durante el entrenamiento se emplea una formulacion exacta de la recurrencia mediante convolucion FFT, mientras que en generacion se usa una ruta recurrente explicita paso a paso con memoria constante por token. Al ser recurrente, el modelo no tiene KV cache.

El preentrenamiento se hizo en streaming directo desde Hugging Face Datasets, sin copia local del corpus, con cuotas balanceadas por tokens: `HuggingFaceFW/fineweb` (sample-10BT) 1,30B tokens en ingles; `HuggingFaceFW/fineweb-edu` (sample-10BT) 0,55B; `HuggingFaceTB/finemath` (finemath-4plus) 0,40B; `HuggingFaceFW/fineweb-2` (ron_Latn) 2,25B en rumano; y `common-pile/stackv2_edu_filtered` 0,50B en codigo. El filtrado incluye heuristica de calidad a nivel de caracter, gestion de HTML y correos, score educativo minimo de 3 en FineWeb-Edu, licencias permisivas en registros de codigo (MIT, Apache-2.0, BSD, ISC, 0BSD, Zlib, CC0-1.0, Unlicense) y deduplicacion exacta en ventana acotada en memoria.

Procedimiento de entrenamiento: prediccion de siguiente token, secuencias de 1.024 tokens, optimizador AdamW (beta = 0,9 y 0,95), weight decay 0,10, learning rate pico 3e-4 con warmup lineal sobre 50M tokens y decaimiento coseno hasta el 10 % del pico, batch de 1 secuencia x 16 pasos de acumulacion de gradiente (~16K tokens por paso de optimizador), precision mixta FP16 con gradient scaler y FFT en FP32, gradient clipping MAI-2 y hardware objetivo de una unica NVIDIA T4. Checkpoints reanudables cada 1.000 pasos incluyendo el estado del flujo de datos. No hay RLHF, DPO ni alineamiento posterior al preentrenamiento.

## Capacidades

- Generacion de texto y continuacion/completado de texto en ingles y rumano.
- Generacion de codigo como capacidad secundaria (10 % del presupuesto de tokens proviene de codigo con licencia permisiva).
- Modelo base: no es un modelo de chat ni esta afinado para instrucciones, por lo que no se espera un comportamiento fiable de seguimiento de instrucciones sin afinamiento adicional.
- Capacidades multilingues limitadas a ingles y rumano.
- Sin soporte documentado de tool calling, function calling ni comportamiento de agente.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (no se menciona ningun modo thinking con etiquetas think en la model card).
- Memoria de inferencia constante por token al no existir KV cache, lo que hace atractiva la inferencia en contextos largos dentro de su ventana de 1.024 tokens.

## Casos de uso

- Investigacion sobre modelos de lenguaje sin atencion: SoLMo sirve como base experimental para comparar SSM recurrentes diagonales frente a transformers en tareas de continuacion de texto, midiendo estabilidad en entrenamiento y calidad de generacion a 29 capas y 512 de ancho.
- Investigacion bilingue ingles-rumano: con 2,25B tokens en cada idioma, el modelo permite estudiar transferencia entre ingles y rumano en un modelo de ~100M y evaluar tokenizacion conjunta con el tokenizer de IvmeLabs.
- Fine-tuning como punto de partida: sus 100M de parametros y licencia Apache-2.0 lo hacen adecuado como base economica para tareas downstream especificas (clasificacion de texto, etiquetado, resumen de dominio) tras un ajuste supervisado.
- Despliegue en hardware muy limitado: al caber en GPUs de gama baja o incluso CPU con cuantizacion (no se publican cuantizaciones, pero el tamano de pesos ~100M lo permite), se puede usar para generacion de texto en entornos de borde o dispositivos integrados.
- Generacion de codigo exploratoria en pipelines de investigacion: con 0,50B tokens de codigo permite estudiar la capacidad de completar codigo en un modelo de tamano muy reducido, aunque sin garantias de calidad para produccion.
- Reproduccion de experimentos de preentrenamiento: la model card documenta hiperparametros, hardware (una T4) y checkpoints reanudables, lo que facilita reproducir y extender el entrenamiento en entornos academicos.
- Evaluacion de tokenizadores multilingues: permite probar el comportamiento de `Ivme-Conversate-v3.1-Base` extendido en corpus reales de ingles y rumano.

## Benchmarks y rendimiento

Resultados publicados por el autor (tras 2.000.000.000 de 5.000.000.000 de tokens de entrenamiento, ~123.000 de 305.175 pasos; el autor indica que deben repetirse):

| Tarea | Version | Filtro | n-shot | Metrica | Valor | Stderr |
|---|---|---|---|---|---|---|
| arc_challenge | 1 | none | 0 | acc | 0,1988 | ± 0,0117 |
| arc_challenge | 1 | none | 0 | acc_norm | 0,2244 | ± 0,0122 |
| arc_easy | 1 | none | 0 | acc | 0,3354 | ± 0,0097 |
| arc_easy | 1 | none | 0 | acc_norm | 0,3342 | ± 0,0097 |
| hellaswag | 1 | none | 0 | acc | 0,2664 | ± 0,0044 |
| hellaswag | 1 | none | 0 | acc_norm | 0,2635 | ± 0,0044 |
| piqa | 1 | none | 0 | acc | 0,5734 | ± 0,0115 |
| piqa | 1 | none | 0 | acc_norm | 0,5724 | ± 0,0115 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~99,6M de parametros. En FP32 son aproximadamente 400 MB de pesos mas activaciones; en FP16/bf16, unos 200 MB de pesos. En int8, ~100 MB; en int4, ~50 MB. Al no haber KV cache, el coste de activaciones no escala con la longitud de contexto; el pico se debe al buffer de la SSM recurrente y a la activacion intermedia del SwiGLU (ancho 1.536), que es pequeno.
- GPU recomendadas: cualquiera con Volta o posterior. El propio autor entreno en una NVIDIA T4 (16 GB). No requiere A100, H100 ni RTX 4090; estas son sobredimensionadas para ~100M de parametros.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1-2 GB de VRAM, incluidas GTX 1050 Ti, GTX 1650, RTX 3060, RTX 4090 y GPUs integradas modernas. Tambien cabe en CPU con margen amplio.
- Opciones de despliegue: la model card indica `transformers==4.49.0` con `custom_code` y definicion de arquitectura del autor; no se documentan soportes oficiales de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de KV cache y el uso de SSM recurrente implican que los motores estandar de atencion pueden no soportar la arquitectura sin adaptaciones. El checkpoint se exporta como `model.safetensors` (o `model.pt`) junto a `config.json` y el tokenizer.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras. Cualitativamente, la ausencia de KV cache y la ruta recurrente constante en memoria por token deberian dar latencia lineal en la longitud de generacion y sin el crecimiento de memoria tipico de la atencion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| SoLMo-100M-PR | ~99,6M | 1.024 | SSM recurrente diagonal + SwiGLU, sin atencion | en, ro, code | Apache-2.0 | Pre-release, ~2B/5B tokens entrenados |
| Olmo-1B (Ai2) | ~1B | 2.048 | Transformer decoder-only | en | Apache-2.0 | No relacionado con SoLMo; autor aclara la confusion de nombre |
| Modelos base de ~100M en ingles (p. ej., GPT-2 124M) | ~124M | 1.024 | Transformer decoder-only | en | MIT/otros segun variante | Referencia comun de tamano; no disponible en la informacion proporcionada para comparar rendimiento |
| RWKV-4 (100M-169M) | 169M | no disponible | SSM/RNN lineal hibrida | en | Apache-2.0 | El autor aclara que SoLMo no esta afiliado a RWKV; no disponible para comparar metricas |

Las comparaciones de rendimiento frente a estos modelos no estan disponibles en la informacion proporcionada; los unicos datos numericos son los benchmarks de la tabla anterior.

## Limitaciones y advertencias

- Modelo en pre-release: la model card indica explicitamente que esta sub-entrenado y que puede comportarse mal; los pesos finales se publicaran al terminar el entrenamiento.
- Sin alineamiento: no ha recibido RLHF, DPO ni ajuste de instrucciones, por lo que puede generar texto dañino o inapropiado.
- No apto para preguntas de hechos sin verificacion ni para decisiones criticas o de alto riesgo.
- No usar como asistente de chat sin fine-tuning y evaluacion de seguridad adicionales.
- Contexto limitado a 1.024 tokens, insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Cobertura linguistica limitada a ingles y rumano (mas codigo); no cubre castellano ni otros idiomas.
- Riesgo de alucinacion propio de un modelo base de ~100M entrenado con ~2B-5B tokens; los benchmarks publicados (acc ~0,20-0,33 en ARC, 0,57 en PIQA) estan cerca del azar en varias tareas, lo que refleja un rendimiento muy limitado.
- Licencia de pesos Apache-2.0, pero los terminos de datos upstream (Common Crawl, FineWeb, FineMath con ODC-By-1.0) y las licencias de registros de codigo, que pueden ser inexactas, deben revisarse antes de redistribuir o usar comercialmente.
- Requiere `custom_code` y la definicion de arquitectura del autor para cargar; no es un modelo directamente compatible con transformadores estandar ni con motores de inferencia basados en atencion.
- El nombre puede confundirse con Olmo (Ai2), RWKV o Linformer/menciones a BlinkDL; el autor aclara que no existe relacion.
- Repo de 4,4 GB para un modelo de ~100M: el tamano desproporcionado puede indicar checkpoints o artefactos adicionales no documentados; revisar antes de descargar en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Perfil del proyecto FWKV: https://huggingface.co/FWKV
- Perfil del autor FlameF0X: https://huggingface.co/FlameF0X
- Tokenizer base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper referenciado (arxiv:2111.00396): https://arxiv.org/abs/2111.00396
- Paper referenciado (arxiv:2203.14343): https://arxiv.org/abs/2203.14343
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Stack v2 filtrado: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered

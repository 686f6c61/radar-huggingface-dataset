# bascilly-ai/Pebble-25M

## Resumen

Pebble-25M es un modelo de lenguaje autorregresivo de pequeno tamano desarrollado por bascilly-ai. Su caracteristica principal es una arquitectura hibrida que combina bloques de espacio de estados (Mamba2) con bloques de atencion tradicional, siguiendo un patron repetitivo de 3 bloques Mamba2 por cada bloque de atencion. Con aproximadamente 25,7 millones de parametros totales, 8 capas y una dimension oculta de 608, el modelo se posiciona como una alternativa compacta para experimentacion e investigacion en arquitecturas hibridas.

El modelo fue entrenado sobre aproximadamente 25.000 millones de tokens, una ratio de tokens por parametro extremadamente alta (cerca de 1.000 tokens por parametro), lo que sugiere un enfoque en eficiencia de datos y sobreentrenamiento de modelos pequenos. Utiliza un vocabulario reducido de 2.048 tokens mediante un tokenizador BPE a nivel de byte personalizado, y una longitud de contexto de 2.048 tokens.

Es relevante en el contexto actual de investigacion sobre arquitecturas alternativas a los transformers puros, donde los modelos de espacio de estados como Mamba2 buscan reducir el coste computacional de la atencion cuadratica. Pebble-25M sirve como banco de pruebas de bajo coste para estudiar el equilibrio entre capas de atencion y capas SSM en modelos de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | 25.731.894 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, carga recomendada en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere codigo personalizado y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 8 capas en total: 6 capas Mamba2 y 2 capas de atencion, siguiendo el patron repetitivo de 3 bloques Mamba2 por cada bloque de atencion. La dimension oculta es de 608 y el vocabulario de 2.048 tokens usa un tokenizador BPE a nivel de byte personalizado. La implementacion de Mamba2 depende de kernels CUDA/Triton (`causal-conv1d` y `mamba-ssm`), por lo que la inferencia esta pensada para GPUs CUDA de clase Ampere o superior.

El entrenamiento utilizo aproximadamente 25.000 millones de tokens extraidos de un subconjunto ponderado de datasets: FineWeb-Edu (30%, 7.500 millones), DCLM (20%, 5.000 millones), Cosmopedia-v2 (15%, 3.750 millones), FineMath-4+ (15%, 3.750 millones), FinePhrase (12%, 3.000 millones) y NPset (8%, 2.000 millones). El optimizador es una combinacion personalizada de Muon (para pesos ocultos 2D) y AdamW (para embeddings, normalizaciones y escalares), con pesos maestros en fp32 y autocast en bf16. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un modelo base.

## Capacidades

- Generacion de texto autorregresiva en ingles.
- Modelo base sin ajuste de instrucciones ni alineacion conversacional (la variante Chat existe como modelo separado segun los benchmarks).
- Razonamiento aritmetico basico y tareas de sentido comun a nivel elemental, con rendimiento cercano al azar en varias pruebas.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de pensamiento extendido.
- Adecuado para experimentacion con arquitecturas hibridas SSM/atencion mas que para tareas de produccion.

## Casos de uso

- Investigacion en arquitecturas hibridas: permite estudiar el equilibrio entre capas Mamba2 y capas de atencion en un modelo de 25M de parametros con bajo coste computacional, replicando el patron 3:1 en distintos dominios.
- Prototipado rapido de pipelines de generacion de texto: su tamano reducido (repo de 0,1 GB) permite iterar sobre tokenizadores, prompts y estrategias de muestreo en minutos en una sola GPU.
- Educacion y docencia: sirve para ilustrar el funcionamiento de modelos de espacio de estados y su integracion con transformers en cursos practicos, con requisitos de hardware minimos.
- Pruebas de infraestructura de inferencia: util para validar despliegues con kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`) antes de escalar a modelos mayores de la misma familia.
- Generacion de texto de dominio acotado: con un vocabulario de 2.048 tokens y contexto de 2.048, puede emplearse en tareas de completado simple sobre corpus especificos tras un ajuste fino.
- Baseline para comparativas academicas: su combinacion de datasets (FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase, NPset) lo convierte en una referencia reproducible para medir el efecto de cambios arquitectonicos.
- Experimentos de tokenizacion: el tokenizador BPE a nivel de byte personalizado de 2.048 tokens permite investigar el impacto de vocabularios reducidos en calidad y velocidad.

## Benchmarks y rendimiento

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | **59,63%** | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | **39,86%** | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | **25,68%** | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | **29,72%** | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | **27,64%** | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | **34,90%** | 25,00% |

Notas de evaluacion: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron sobre sus splits de test; ArithMark-2.0 y ArithMark-3.0 sobre sus splits de entrenamiento por falta de split de test adecuado. Los resultados son en modo zero-shot de eleccion multiple, sin ajuste fino especifico por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en fp32 para los pesos (25,7M de parametros), mas el consumo de activaciones y kernels; la propia model card muestra el uso de memoria CUDA en tiempo de ejecucion al cargar el modelo.
- GPU recomendadas: cualquier GPU CUDA de clase Ampere o superior (A100, H100, RTX 3090, RTX 4090). La implementacion de Mamba2 requiere kernels CUDA/Triton.
- Cabe holgadamente en cualquier GPU consumer moderna; tambien en GPUs de gama media con soporte CUDA.
- Opciones de despliegue: carga directa con `transformers` y `trust_remote_code=True`; requiere `causal-conv1d` y `mamba-ssm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M | 25,7M | 2.048 | Hibrida Mamba2/Transformer | Apache 2.0 | Hugging Face |
| Pebble-10M | No disponible | No disponible | Hibrida (familia Pebble) | No disponible | Hugging Face |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos comparativos de parametros, contexto y licencia de los modelos alternativos no estan disponibles en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks de la tabla anterior, donde BananaMind-2-Mini supera a Pebble-25M en PIQA, ARC-Easy, ARC-Challenge, HellaSwag y ArithMark-3.0.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado; requiere ajuste fino para uso conversacional.
- Riesgo elevado de alucinacion: con 25M de parametros y benchmarks cercanos al azar en varias tareas, la fiabilidad factual es muy limitada.
- Rendimiento linguistico restringido al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Ventana de contexto corta (2.048 tokens) y vocabulario muy reducido (2.048 tokens), lo que limita la cobertura lexica y la calidad en textos especializados.
- Resultados en ARC-Challenge y HellaSwag cercanos o por debajo del nivel aleatorio, lo que indica ausencia de conocimiento de sentido comun aprovechable.
- Dependencia de codigo personalizado (`trust_remote_code=True`) y de kernels CUDA/Triton: no funciona en CPU de forma directa ni en entornos sin soporte CUDA.
- La licencia Apache 2.0 permite uso comercial, pero la escasa calidad del modelo desaconseja su uso en produccion sin validacion exhaustiva.
- Las evaluaciones de ArithMark se realizaron sobre el split de entrenamiento, por lo que pueden estar sobreestimadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-ai/Pebble-25M
- Repositorio de kernels Mamba: https://github.com/state-spaces/mamba
- Repositorio de causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
- Paper de Mamba2: https://arxiv.org/abs/2405.21060
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus

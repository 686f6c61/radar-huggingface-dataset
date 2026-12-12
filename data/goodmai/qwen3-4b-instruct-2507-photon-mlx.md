# goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX

## Resumen

Qwen3-4B-Instruct-2507-PHOTON-MLX es un modelo derivado del Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicado por el usuario goodmai en Hugging Face. No se trata de un ajuste fino convencional, sino de un "upcycle" hacia una arquitectura jerarquica denominada PHOTON, seguido de un proceso de destilacion por divergencia KL en dos fases. El resultado es un modelo de 4.230.063.616 parametros totales, distribuidos en 18 capas que generan 36 bloques efectivos mediante un reparto 1:1 y factores de troceado `chunk_factors=[2]` con longitudes de condicionamiento de 2.

El interes tecnico del modelo reside en su enfoque experimental: parte de un modelo denso de Qwen y lo reestructura en una jerarquia de un solo nivel con decodificacion autorregresiva (`decoding_mode=rec_gen`), aplicando normalizacion QK (`qk_norm=True`). Las metricas de validacion publicadas muestran una mejora sustancial a lo largo del proceso: la perplejidad de validacion cae de 3.627.406,95 tras el upcycle inicial a 965,42 en la fase 1 y a 346,55 en la fase 2, con una KL de validacion que baja de 13,3156 a 4,2171.

Es relevante ahora porque documenta una via poco explorada de reutilizacion de modelos densos ya entrenados para producir arquitecturas jerarquicas con menos coste que un entrenamiento desde cero, y porque se distribuye en formato MLX, orientado a inferencia en hardware Apple Silicon. No obstante, se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre uso, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON jerarquica (transformer con 18 capas y 36 bloques, reparto 1:1, `chunk_factors=[2]`, `conditioning_lengths=[2]`, `qk_norm=True`, `decoding_mode=rec_gen`) |
| Parametros totales | 4.230.063.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 8,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se transforma mediante un proceso de "upcycle" a una arquitectura PHOTON de un solo nivel (`levels=1`). La estructura resultante tiene 18 capas que, con un reparto 1:1, dan lugar a 36 bloques totales. Incorpora factores de troceado (`chunk_factors=[2]`) y longitudes de condicionamiento (`conditioning_lengths=[2]`), junto con normalizacion QK y un modo de decodificacion autorregresiva recursiva (`rec_gen`). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset de destilacion.

El entrenamiento se articula en dos fases de destilacion por divergencia KL. La fase 1, de calentamiento del puente (bridge warmup), reduce la KL de validacion de 13,3156 a 5,2276 y la perplejidad de 3.627.406,95 a 965,42. La fase 2, de destilacion extremo a extremo, alcanza el mejor checkpoint con KL de validacion 4,2171, entropia cruzada de validacion 5,8480 y perplejidad de 346,55. La ganancia de frontera (`boundary_gain`) pasa de -4,2213 en el estado posterior al upcycle a +5,9059 en la fase 2, lo que indica que el modelo aprende a explotar la informacion de frontera entre bloques. La metrica `val_rec` se mantiene en 0,0000 en todas las fases.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3-4B-Instruct-2507.
- Instrucciones y dialogo multi-turno, segun la naturaleza "Instruct" del modelo de partida.
- Generacion de codigo y matematicas: capacidad esperable por herencia del base, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no documentadas; los idiomas no estan disponibles.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre arquitecturas jerarquicas: el modelo sirve como referencia reproducible para estudiar el upcycle de un transformer denso a una estructura PHOTON con destilacion KL en dos fases, comparando las metricas de validacion publicadas entre fases.
- Experimentacion en Apple Silicon: al distribuirse en formato MLX, permite probar inferencia local en Macs con chip Apple (M1/M2/M3/M4) mediante la libreria mlx, sin necesidad de GPU NVIDIA.
- Destilacion y compresion de modelos: las metricas de KL y perplejedad por fase permiten evaluar tecnicas de bridge warmup y destilacion extremo a extremo sobre un modelo base conocido.
- Prototipado de asistentes conversacionales en local: para desarrolladores que ya trabajan con Qwen3-4B y quieren comparar el comportamiento de una variante jerarquica frente al modelo denso original en tareas de instruccion.
- Estudio de decodificacion recursiva: el modo `rec_gen` y los factores de troceado permiten analizar el impacto de la decodificacion recursiva en la calidad de generacion frente a la decodificacion estandar.
- Evaluacion de normalizacion QK en arquitecturas jerarquicas: el modelo incorpora `qk_norm=True`, lo que lo hace util para medir el efecto de esta tecnica en un contexto de upcycle y destilacion.
- Base para experimentos de ajuste fino: al ser un modelo de 4,2 mil millones de parametros con pesos safetensors, puede servir como punto de partida para ajustes posteriores en entornos MLX.

## Benchmarks y rendimiento

La model card unicamente publica metricas de validacion internas del proceso de destilacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Post-upcycle | Fase 1 (bridge warmup) | Fase 2 (E2E, mejor ckpt) |
|---|---|---|---|
| val_kl | 13,3156 | 5,2276 | 4,2171 |
| val_ce | 15,1040 | 6,8726 | 5,8480 |
| val_ppl | 3.627.406,95 | 965,42 | 346,55 |
| val_rec | 0,0000 | 0,0000 | 0,0000 |
| ce_boundary | 16,1525 | 6,9332 | 6,0253 |
| ce_intra | 14,0597 | 6,8121 | 5,6715 |
| zeroU_boundary | 11,9312 | 11,9312 | 11,9312 |
| boundary_gain | -4,2213 | +4,9980 | +5,9059 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,23 mil millones de parametros, una estimacion orientativa en FP16 seria de unos 8,5 GB de pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV.
- GPU recomendadas: al estar en formato MLX, el destino principal es hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: no confirmado para CUDA; en Apple Silicon, un Mac con 16 GB de memoria unificada o superior deberia poder cargar los pesos en FP16, aunque no hay datos oficiales.
- Opciones de despliegue: libreria mlx (formato nativo del repo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX | 4,23 B | no disponible | no disponible | safetensors (MLX) | Variante jerarquica destilada de Qwen3-4B |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF (comunidad) | Modelo base denso del que deriva |
| Otros derivados de Qwen3-4B | variable | variable | variable | variable | No disponible comparativa detallada |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo base en benchmarks estandar, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier despliegue.
- Idiomas no documentados: no hay garantia de comportamiento multilingue mas alla de lo heredado del base.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion publicada de fidelidad factual.
- Sesgos: no documentados; se heredan potencialmente los del modelo base.
- `val_rec=0,0000` en todas las fases: la metrica de reconstruccion no mejora, lo que sugiere que el proceso de destilacion no optimiza esa dimension.
- Formato MLX: limita el despliegue a ecosistema Apple; no hay pesos GGUF ni compatibilidad documentada con stacks CUDA convencionales.
- Sin benchmarks estandar: no se puede comparar su calidad con el modelo base ni con alternativas en tareas reales.
- Proceso de upcycle y destilacion experimental: la arquitectura PHOTON no es estandar, lo que puede complicar la integracion con herramientas existentes.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.

# functionletere/FLFT

## Resumen

FLFT (Frozen-Local Fine-Tuning) es un framework ligero de ajuste fino publicado por el usuario functionletere en Hugging Face, con licencia MIT y version 0.4.0. No es un modelo de lenguaje en si, sino una herramienta de entrenamiento que reduce el coste de retropropagacion y la carga de memoria durante el ajuste fino de modelos grandes, y que ademas permite sustituir modulos internos como la atencion por arquitecturas alternativas.

El framework se apoya en tres mecanismos: reutilizacion de estados intermedios entre epocas (Epoch-Split Reuse), un router de congelacion local dinamico basado en reglas deterministas (Dynamic Local Freeze Router) y un sistema de sustitucion de arquitectura proyectada por configuracion (Config-Projected Swap). Los benchmarks publicados por el autor se realizaron sobre Qwen3.5-4B-Base con SFT en japones, en una GPU Radeon 8060S con ROCm 7.13.

Su relevancia actual radica en que propone una alternativa a LoRA con una reduccion de VRAM de hasta el 81,0 % y aceleraciones de 6,67x a 24,5x en el escenario medido, lo que facilita el ajuste fino en GPU de consumo y en hardware AMD con ROCm, un nicho poco cubierto por las herramientas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de ajuste fino (no es un modelo); soporta transformers con sustitucion opcional de atencion por LinearAttention o GatedSSMBlock |
| Parametros totales | No disponible (depende del modelo base; los benchmarks usan Qwen3.5-4B-Base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la CLI de ejemplo usa --max-seq-len 256) |
| Tipos de cuantizacion | Estados intermedios en int8_per_token, fp8_e4m3fn y bf16; exportacion GGUF con cuantizacion q8_0 |
| Idiomas soportados | Japones (ja) e ingles (en) segun los tags de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien store en torch); exportacion a Hugging Face y GGUF |

## Arquitectura y entrenamiento

FLFT no define una arquitectura de modelo propia, sino que envuelve modelos existentes. Su primer mecanismo, Epoch-Split Reuse, ejecuta en la epoca 1 solo el forward del modelo base y guarda las representaciones intermedias (hidden states) en los limites de bloque configurados, cuantizadas a int8_per_token, fp8_e4m3fn o bf16 en un store safetensors o torch. En las epocas 2 y sucesivas se omite el forward y backward del modelo base y se leen esas representaciones de la cache para actualizar unicamente los modulos objetivo, lo que elimina la mayor parte del coste de retropropagacion.

El segundo mecanismo, Dynamic Local Freeze Router, aplica reglas deterministas para decidir que capas se actualizan en cada paso: guarda de limite de VRAM, periodicidad de pasos, numero de estancamientos de la perdida y umbral de norma de gradiente, con histeresis y tiempo de espera para evitar oscilaciones. Las representaciones previas se recuperan de un ActivationRingBuffer con politica LRU y tamano acotado. El tercer mecanismo, Config-Projected Swap, permite sustituir bloques de atencion mediante AttentionSpec y CasterRegistry: copia de mismo tipo (GQA a GQA), compresion de cabezas (MHA a GQA) y conversion heterogenea a LinearAttention o GatedSSMBlock. Segun la model card, esta sustitucion se ha separado para una version posterior y la CLI actual se centra en V1 y V1-LowVRAM. El autor no detalla el volumen de tokens de entrenamiento ni el uso de RLHF o DPO, porque se trata de una herramienta y no de un modelo preentrenado.

## Capacidades

- Ajuste fino supervisado de modelos base con reutilizacion de estados intermedios entre epocas, sin ejecutar forward y backward completos en cada epoca.
- Ahorro de VRAM mediante el modo V1-LowVRAM y el router de congelacion local dinamico.
- Exportacion de adaptadores a formato Hugging Face y a GGUF, con cuantizacion configurable (por ejemplo q8_0).
- Inspeccion de metadatos de ficheros GGUF y entrenamiento sobre un GGUF indicando el modelo base.
- Soporte de ROCm y PyTorch, con benchmarks ejecutados en Radeon 8060S.
- Flujo de CLI con asistente interactivo y comandos de entrenamiento, inspeccion y exportacion.
- Sustitucion configurable de modulos de atencion (GQA, MHA, LinearAttention, GatedSSMBlock) como funcionalidad en desarrollo.
- No es un modelo generativo: no ofrece generacion de texto, vision, tool calling ni capacidades de agente por si mismo, sino que hereda las del modelo base.

## Casos de uso

- Ajuste fino en GPU de consumo: con V1-LowVRAM el pico de memoria medido baja a 1.768,1 MB en la epoca 2 (-81,0 % frente a la linea base LoRA bf16), lo que permite entrenar modelos de 4B en tarjetas de gama media.
- Ajuste fino en hardware AMD con ROCm: el autor ha publicado el benchmark sobre una Radeon 8060S con ROCm 7.13, por lo que es una alternativa comprobada en ese ecosistema frente a herramientas orientadas exclusivamente a CUDA.
- Iteracion rapida en investigacion: el escenario de 2.000 muestras completa el entrenamiento en 472,67 s (unos 7,9 minutos) a 6.074,3 tok/s, lo que reduce los ciclos de prueba y error sobre hiperparametros.
- Personalizacion de modelos para japones: el benchmark usa el dataset OysterCoreAI/SFT-General-Japanese-60K, orientado al ajuste en japones con 100 muestras de ejemplo.
- Exportacion e integracion con llama.cpp y Ollama: los adaptadores pueden exportarse a GGUF con cuantizacion q8_0 y desplegarse en entornos de inferencia local.
- Purga de sobreajuste en etapas intermedias: en el benchmark, la perplexity de evaluacion mejora (-0,067 y -0,232) frente al empeoramiento de +0,239 de la linea base LoRA bf16, util cuando el ajuste con muestras pequenas degrada la perdida de evaluacion.
- Investigacion sobre arquitecturas hibridas: Config-Projected Swap permite convertir atencion estandar en LinearAttention o GatedSSMBlock para experimentos de eficiencia sin reentrenar desde cero.

## Benchmarks y rendimiento

Datos publicados por el autor para Qwen3.5-4B-Base con SFT en japones en Radeon 8060S / ROCm 7.13:

| Condicion | Velocidad epoca 2 | Tiempo total | Pico VRAM | Cambio en PPL de evaluacion |
|---|---:|---:|---:|---:|
| Baseline (LoRA_bf16, 100 muestras) | 319,5 tok/s | 155,33 s | 9.317,3 MB | +0,239 (empeora) |
| FLFT V1 (100 muestras, persistente) | 5.933,5 tok/s (18,57x) | 23,29 s (6,67x) | 8.674,7 MB | -0,067 (mejora) |
| FLFT V1-LowVRAM (100 muestras) | 5.536,4 tok/s (epoca 3: 7.835,2 tok/s / 24,5x) | 21,57 s (7,20x) | 1.768,1 MB (epoca 2, -81,0 %) | No disponible |
| FLFT V1 (2.000 muestras, produccion) | 6.074,3 tok/s | 472,67 s (unos 7,9 min) | 8.675,9 MB (+1,2 MB) | -0,232 (mejora) |

No se han publicado resultados de benchmarks de calidad del modelo en tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden velocidad de entrenamiento, memoria y perplexity de evaluacion.

## Requisitos de hardware

- VRAM en inferencia: no aplica, porque FLFT es un framework de entrenamiento y no un modelo de inferencia. La memoria depende del modelo base elegido.
- VRAM en entrenamiento: entre 1.768,1 MB (V1-LowVRAM, epoca 2) y 9.317,3 MB (LoRA bf16, linea base) con Qwen3.5-4B-Base y 100 muestras.
- GPU comprobada: Radeon 8060S con ROCm 7.13.
- GPU de consumo: el modo LowVRAM mantiene el uso por debajo de 2 GB, compatible con tarjetas de 4-8 GB; el baseline de LoRA bf16 requiere unos 9,3 GB.
- Aceleradores recomendados para modelos mayores: no disponible en la informacion proporcionada.
- Opciones de despliegue: el framework exporta a Hugging Face y GGUF, de modo que la inferencia puede realizarse con transformers, llama.cpp o cualquier motor compatible con GGUF; la CLI admite --export hf y --format gguf.
- Latencia y rendimiento medidos: hasta 7.835,2 tok/s en epoca 3 con V1-LowVRAM y 6.074,3 tok/s en el escenario de 2.000 muestras.

## Comparativa con modelos similares

| Herramienta | Enfoque | VRAM pico (Qwen3.5-4B, 100 muestras) | Velocidad epoca 2 | Licencia |
|---|---|---:|---:|---|
| FLFT V1 | Reutilizacion de estados entre epocas | 8.674,7 MB | 5.933,5 tok/s | MIT |
| FLFT V1-LowVRAM | Reutilizacion + congelacion dinamica | 1.768,1 MB | 5.536,4 tok/s | MIT |
| LoRA bf16 (baseline) | Adapters de bajo rango | 9.317,3 MB | 319,5 tok/s | No disponible |
| Otras alternativas (QLoRA, Unsloth) | Cuantizacion y kernels optimizados | No disponible | No disponible | No disponible |

La comparativa se limita a la linea base publicada por el propio autor; no hay datos de terceros en la informacion proporcionada. La CLI declara seguir un flujo de trabajo al estilo de Unsloth, pero no se han publicado mediciones frente a esa herramienta.

## Limitaciones y advertencias

- La informacion de calidad se reduce a la perplexity de evaluacion en un dataset en japones con 100 y 2.000 muestras; no hay evaluaciones en tareas estandar ni en ingles.
- Los benchmarks se han realizado unicamente en una Radeon 8060S con ROCm 7.13 y sobre Qwen3.5-4B-Base; el rendimiento en otras GPU o modelos base no esta verificado.
- La sustitucion de arquitectura (Config-Projected Swap) puede implicar cambios funcionales en el modelo y no hay datos de calidad sobre modelos resultantes.
- El repositorio tiene 0 descargas y 0 likes, con creacion el 20 de diciembre de 2026 y actualizacion el mismo dia: se trata de un proyecto muy reciente y sin validacion externa.
- El campo de pipeline figura como no disponible y los idiomas solo se indican mediante tags (ja, en).
- El ajuste con pocas muestras puede inducir sobreajuste; el caso medido muestra mejora de PPL, pero con 100 muestras el margen estadistico es limitado.
- La licencia MIT permite uso comercial, aunque las restricciones derivadas del modelo base y del dataset de entrenamiento deben revisarse por separado.
- La version 0.4.0 y la advertencia de que el CLI se centra en V1/V1-LowVRAM indican que parte de las funcionalidades documentadas no estan disponibles todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/functionletere/FLFT
- Documento de diseno (referenciado en la model card): docs/design_v0.4.md
- Informe de benchmarks (referenciado en la model card): docs/benchmark_report.md
- Dataset usado en los benchmarks: OysterCoreAI/SFT-General-Japanese-60K
- Modelo base de los benchmarks: Qwen/Qwen3.5-4B-Base

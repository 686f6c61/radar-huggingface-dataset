# Daemonrat/Dory2-4B-SmolSwarm-LoRA

## Resumen

Dory2-4B-SmolSwarm-LoRA es un ajuste fino mediante LoRA del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, desarrollado por el usuario Daemonrat. Se trata de un experimento piloto que adapta el modelo de 4.000 millones de parametros de NVIDIA al dataset `HuggingFaceSwarms/FineSwarms-Math`, orientado a tareas de razonamiento matematico en un contexto de enjambre de agentes (SmolSwarm). El autor publica tambien una compilacion GGUF cuantizada en 3,5 bits por peso (GSQ-RCO) preparada para llama.cpp.

El entrenamiento es deliberadamente minimo: 27 transcripciones, 136.561 tokens en total (34.537 tokens de perdida), una epoca y 14 pasos de optimizacion, lo que lo convierte en una prueba de concepto mas que en un modelo listo para produccion. Aun asi resulta relevante porque documenta el primer port publico de Dory2 a PyTorch/Transformers (`dory2_model/`) y una via de cuantizacion mixta reproducible con imatrix y asignacion RCO, ademas de mediciones locales de rendimiento en GPUs de consumo y de datacenter (RTX 3060 12 GB y Tesla P40 24 GB).

La arquitectura heredada de Dory2 incorpora proyecciones GDP, condicionamiento de bucle (loop-conditioning) y actualizacion de estado, lo que sugiere un diseno hibrido con bucles recurrentes; el autor entrena con 2 bucles recurrentes. El modelo esta orientado exclusivamente al ingles y se distribuye bajo licencia AGPL-3.0 para la adaptacion, manteniendo la licencia OpenMDW-1.1 del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2 de NVIDIA (transformer con proyecciones GDP, condicionamiento de bucle y actualizacion de estado; bucles recurrentes) |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 327` truncado; el subconjunto de entrenamiento se filtro a <= 6.144 tokens) |
| Tipos de cuantizacion | GGUF mixto 3,5 bpw (GSQ-RCO); tipos presentes: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y F32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0 para la adaptacion; OpenMDW-1.1 retenida para el modelo base NVIDIA |
| Formato de pesos | GGUF (1.801 GB, 3,500 bpw), safetensors BF16 fusionados, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` y anade un adaptador LoRA con rango r=16, alpha=32 y dropout=0,05 aplicado a las proyecciones de atencion, GDP, MLP, condicionamiento de bucle y actualizacion de estado, sumando 38,49 millones de parametros entrenables. El entrenamiento uso perdida solo sobre turnos del asistente (los turnos de tool, system y user se enmascaran), sin empaquetado de secuencias y con el modo de pensamiento desactivado. Se optimizo con AdamW (lr=1e-4, cosine con 3% de warmup, weight decay 0,01, grad clip 1,0, batch efectivo 2) durante una epoca y 14 pasos de optimizacion sobre una Tesla P40 de 24 GB con base en fp16 y LoRA en fp32, con 2 bucles recurrentes durante el entrenamiento. La perdida final de entrenamiento fue 0,1479.

El subconjunto de datos son las 27 transcripciones mas cortas de `HuggingFaceSwarms/FineSwarms-Math` con longitud <= 6.144 tokens (136.561 tokens totales, 34.537 de perdida). La cuantizacion GGUF se genero con una rama PR de llama.cpp con soporte Dory2 (`shan18/llama.cpp:nemotron-academia`), usando una imatrix calculada sobre 64 fragmentos de 2.048 tokens extraidos de 60 transcripciones, una asignacion RCO sobre 468 tensores cuantizables con objetivo de 3,500 bpw (fijando `output >= Q4_K` y `token_embd >= IQ2_S`) y un refinamiento GSVQ/IQuant sobre 88 tensores IQ2_S/IQ3_XXS/IQ3_S mediante la rama `gsvq-iquant-qwen3-sweep-results`. La perplexidad de control sobre 4 fragmentos de 2.048 tokens fue 13,55 (cuantizado) frente a 13,12 (BF16).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento matematico basico, orientado por el dataset de ajuste (FineSwarms-Math).
- Soporte de llamadas a herramientas en agentes: los benchmarks usan agentes de codigo con herramientas write/read/bash.
- Razonamiento en multiples pasos dentro de arquitecturas de enjambre (varios agentes concurrentes compartiendo tareas).
- Operacion con bucles recurrentes configurables (1, 2 o 4 bucles en las pruebas del autor) que intercambian velocidad por profundidad de computo.
- Cuantizacion agresiva a 3,5 bpw manteniendo perplexidad cercana a BF16 (13,55 frente a 13,12 en una prueba acotada).
- Capacidad multilingue: no, el autor declara solo `en`.

## Casos de uso

- Experimentacion academica con arquitecturas SmolSwarm: el modelo permite reproducir a pequena escala flujos de varios agentes sobre tareas matematicas breves, gracias a la GGUF de 1,8 GB y a las mediciones de concurrencia publicadas.
- Pruebas de llama.cpp con soporte Dory2: sirve como modelo de referencia ligero para validar la rama experimental de llama.cpp (`nemotron-academia`) y el servidor `llama-server`.
- Despliegue en GPU de consumo: con 1,8 GB en GGUF 3,5 bpw cabe holgadamente en una RTX 3060 12 GB, permitiendo ejecutar de 4 a 8 agentes concurrentes a velocidades agregadas de 120 a 150 tok/s (1 bucle) segun las mediciones del autor.
- Evaluacion de tecnicas de cuantizacion RCO/GSQ: el repositorio incluye `quantization/` y `benchmarks/QUANTIZATION.md`, por lo que es util como caso de estudio reproducible de asignacion mixta de tipos GGUF con imatrix.
- Agentes de codigo sencillos con tool calling: los scripts `bench.py` y `bench_agents.py` demuestran agentes que escriben, leen y ejecutan comandos sobre 4 tareas cortas, con tasas de exito de 3/4 a 4/4 en las ejecuciones registradas.
- Base para fine-tunes orientados a matematicas en ingles: al ser un piloto con LoRA ligero sobre Dory2, puede servir como semilla para ampliar el numero de transcripciones o epocas en modelos de 4B.
- Analisis de escalado por bucles recurrentes: los datos de rendimiento con 1, 2 y 4 bucles permiten estudiar el compromiso latencia/profundidad en arquitecturas recurrentes hibridas.

## Benchmarks y rendimiento

El autor advierte explicitamente de que no ha realizado una evaluacion completa SmolSwarm (no hay resultados de AoPS-400 ni SmallMath-600 Team@4). Las cifras son mediciones locales de referencia sobre 4 tareas cortas de agentes de codigo.

### Enjambre de 4 agentes, 4 tareas (`bench.py --phase raw --solo`)

| GPU | Ejecucion | Solo | 4 agentes | Tiempo total | Media por tarea | Tokens salida | tok/s agregados |
|---|---|---:|---:|---:|---:|---:|---:|
| RTX 3060 12 GB | 1 | 1/1 · 4,8 s · 29,7 tok/s | 4/4 | 21,5 s | 15,9 s | 857 | 39,9 |
| RTX 3060 12 GB | 2 | — | 4/4 | 17,8 s | 13,8 s | 989 | 55,7 |
| Tesla P40 24 GB | 1 | 1/1 · 14,5 s · 22,9 tok/s | 3/4 | 33,6 s | 25,0 s | 1172 | 34,8 |
| Tesla P40 24 GB | 2 | — | 4/4 | 19,9 s | 16,1 s | 966 | 48,4 |

### Escalado por numero de bucles (4 agentes, 4 tareas)

| GPU | 1 bucle | 2 bucles | 4 bucles |
|---|---:|---:|---:|
| RTX 3060 (tok/s agregados) | 132,1 | 82,2 | 47,3 |
| Tesla P40 (tok/s agregados) | 97,6 | 55,7 | 35,6 |

### Barrido de concurrencia (8 instancias, N agentes) — tok/s agregados

RTX 3060 12 GB:

| Agentes | 1 bucle | 2 bucles | 4 bucles |
|---:|---:|---:|---:|
| 1 | 81,9 | 57,0 | 35,3 |
| 2 | 129,3 | 85,2 | 47,7 |
| 4 | 120,7 | 101,4 | 45,1 |
| 8 | 149,9 | 60,6 | 46,6 |

Tesla P40 24 GB:

| Agentes | 1 bucle | 2 bucles | 4 bucles |
|---:|---:|---:|---:|
| 1 | 54,2 | 38,5 | 23,3 |
| 2 | 88,5 | 60,2 | 35,6 |
| 4 | 86,2 | 77,8 | 45,4 |
| 8 | 118,1 | 74,0 | 49,1 |

Las tasas de exito oscilaron entre 6/8 y 8/8 debido al muestreo con temperatura 1,0. La unica metrica de calidad del modelo cuantizado es la perplexidad de control: 13,55 (3,5 bpw) frente a 13,12 (BF16). No se han publicado resultados comparables de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,8 GB para los pesos de la GGUF 3,5 bpw, mas el contexto KV; el autor no publica la VRAM total ocupada.
- GPU recomendadas: consumer y datacenter ligeras; el autor ejecuta en RTX 3060 12 GB y Tesla P40 24 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con >= 4 GB de VRAM razonablemente, siempre que la compilacion de llama.cpp soporte Dory2.
- Opciones de despliegue: `llama-server` / llama.cpp con la rama `shan18/llama.cpp:nemotron-academia`; el repositorio tambien incluye pesos safetensors BF16 fusionados que requieren el port local `dory2_model/` (Transformers 5.27.1 no incluye Dory2 y el Hub base no tiene archivo remoto de modelado).
- Latencia y rendimiento estimados: segun las tablas del autor, entre 20 y 30 tok/s por agente solo en RTX 3060 y Tesla P40, y de 80 a 150 tok/s agregados con 1 a 8 agentes en 1 bucle; los bucles adicionales reducen la velocidad aproximadamente a la mitad o un tercio.
- Entrenamiento: el LoRA se entreno en una Tesla P40 de 24 GB en aproximadamente 7.603 s con base fp16 y LoRA fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2-4B-SmolSwarm-LoRA (este) | 4B | no disponible | Solo mediciones locales de agentes; sin benchmarks estandar | AGPL-3.0 (adaptacion) + OpenMDW-1.1 (base) | Hugging Face, GGUF 3,5 bpw + safetensors |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | No disponible en la informacion proporcionada | OpenMDW-1.1 | Hugging Face (modelo base) |
| SmolSwarm-9B (referencia mencionada por el autor) | 9B | no disponible | El autor advierte de que no debe compararse con el piloto | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos suficientes para una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- Es un piloto con 27 transcripciones y 14 pasos de optimizacion: el sobreajuste al subconjunto y la capacidad de generalizacion fuera de tareas matematicas cortas no estan evaluados.
- El autor declara explicitamente que no ha realizado una evaluacion exhaustiva y que las cifras no deben compararse con los resultados completos de SmolSwarm-9B.
- Solo soporta ingles; no hay capacidad multilingue verificada.
- La longitud de contexto no esta documentada en la model card; el subconjunto de entrenamiento se filtro a <= 6.144 tokens y el ejemplo de `llama-server` aparece truncado (`-c 327`).
- Riesgo alto de alucinacion por lo acotado del ajuste; las tasas de exito en las pruebas varian entre 3/4 y 8/8 segun la muestra aleatoria (temperatura 1,0).
- Licencia AGPL-3.0 en la adaptacion: restringe el uso en productos propietarios y obliga a liberar el codigo bajo las condiciones de la AGPL, algo a tener en cuenta en produccion. El modelo base mantiene OpenMDW-1.1.
- La cuantizacion se ha generado con una pipeline adaptada de herramientas publicas; el autor senala que la pipeline oficial GSQ-RCO de ISTA-DASLab no esta publicada (IST-DASLab/GSQ#9).
- El requisito de una rama no oficial de llama.cpp (`shan18/llama.cpp:nemotron-academia`) limita el despliegue a infraestructura propia controlada hasta que el soporte Dory2 se integre en mainline.
- Los pesos BF16 fusionados requieren el port local `dory2_model/`; no funcionan con Transformers 5.27.1 de serie.
- Las cifras de rendimiento son mediciones de referencia con temperatura 1,0 y no deben interpretarse como throughput sostenido de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemonrat/Dory2-4B-SmolSwarm-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Rama de llama.cpp con soporte Dory2: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- Repositorio GSQ de IST-DASLab (incidencia citada, #9): https://github.com/IST-DASLab/GSQ/issues/9
- Archivos adicionales dentro del repo del modelo: `adapter/`, `dory2_model/`, `quantization/`, `benchmarks/QUANTIZATION.md`, `benchmarks/`, `training/`, `LICENSE`, `LICENSE-OPENMDW-1.1.txt`

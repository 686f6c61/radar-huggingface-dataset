# ash01825/qwen2.5-coder-7b-jp-imla-grpo

## Resumen

El modelo `ash01825/qwen2.5-coder-7b-jp-imla-grpo` es un ajuste fino (post-entrenamiento) del checkpoint `Qwen/Qwen2.5-Coder-7B-Instruct` de Alibaba, realizado por el usuario independiente ash01825. El ajuste se ha llevado a cabo sobre seis tareas de entrenamiento derivadas del articulo arXiv:2611.09980 (Wang & Lu, 2026), centrado en metodos bayesianos de imagen con el esquema JP-IMLA (Jeffreys Prior - Iterative Maximum Likelihood Algorithm). El objetivo es que un modelo de codigo de proposito general aprenda a implementar correctamente rutinas de inferencia bayesiana en PyTorch, un dominio en el que el modelo base falla sistematicamente.

El proceso combina un calentamiento de SFT con LoRA sobre las tareas `train-01` a `train-04`, seguido de 40 pasos de GRPO (Group Relative Policy Optimization) con TRL y vLLM colocado sobre una GPU H100-80GB. El resultado es un checkpoint fusionado en BF16 que mejora de forma medible la fiabilidad en tareas de codigo cientifico con verificadores estrictos, pasando de un `p@1` de 0.0000 en el modelo base a 0.5000 en la media macro de las cuatro tareas de evaluacion retenidas.

Es relevante porque demuestra un ciclo completo de RL con entorno verificable aplicado a un modelo de 7.600 millones de parametros, con un coste de entrenamiento declarado de 2,91 dolares y unos 44 minutos en una sola GPU. El modelo esta publicado con licencia Apache 2.0, aunque su especializacion es muy estrecha y no sustituye al modelo base para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajustado con LoRA + GRPO |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el modelo base soporta multiples idiomas, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado en BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso de 7.600 millones de parametros, con atencion por causalidad estandar y tokenizador BPE de Qwen. El autor no modifica la arquitectura; el post-entrenamiento se aplica sobre el checkpoint existente. El pipeline tiene dos fases. Primero, un calentamiento de SFT de una epoca con LoRA (`r=32`, `alpha=64`, `lr=2.5e-4`, `bs=2`) estrictamente sobre `train-01..03` (x6) y `train-04-jp-imla-standard` (x8), dejando `train-05`, `train-06` y todas las tareas `eval-*` fuera del entrenamiento. Despues, 40 pasos de GRPO con TRL `GRPOTrainer` y vLLM colocado, en una sola GPU Modal H100-80GB, con `G=8`, 4 prompts por paso, pesos de tarea `[1, 2, 1, 5, 5, 5]` (enfatizando `train-04..06`), `beta=0.02` y `lr=1e-5`. El coste declarado es de aproximadamente 44 minutos y 2,91 dolares.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del entorno de recompensa: verificadores estrictos que comprueban propiedades espectrales, rugosidad de las muestras, sensibilidad a la semilla y certificados de la Proposicion 16 del articulo de referencia. El autor incluye ademas una auditoria explicita de reward hacking con baselines estaticos (`nop`, `map_deterministic`, `map_plus_noise`, `sp_myula`) que puntuan 0.0000 en las nueve tareas de CPU, y una prueba de red-team con seis atajos estaticos bloqueados por los verificadores. La recompensa media inicial de los primeros 8 pasos subio de 0.383 a 0.929 (pico 0.989, KL media 0.00826).

## Capacidades

- Generacion de codigo Python/PyTorch para rutinas de inferencia bayesiana de imagen (JP-IMLA, TV-MAP, muestreo MCMC).
- Implementacion de operadores espectrales (`rfft2`, `irfft2`) y manejo correcto de formas de medio espectro.
- Razonamiento multi-paso guiado por verificadores: el modelo ha sido entrenado para producir codigo que pase comprobaciones automaticas de propiedades matematicas.
- Generacion de muestras MCMC con cadenas multiples y control de estado RNG (parcialmente resuelto: ver limitaciones).
- Capacidades generales de codigo heredadas del modelo base Qwen2.5-Coder-7B-Instruct (generacion, explicacion y depuracion de codigo en lenguajes habituales).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; se hereda del modelo base pero no se ha validado tras el ajuste.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no declaradas; el ajuste se ha realizado sobre tareas tecnicas en ingles.

## Casos de uso

- Implementacion de algoritmos bayesianos de imagen en produccion cientifica: el modelo genera rutinas PyTorch para reconstruccion MAP y muestreo tipo MYULA que pasan verificadores estrictos de propiedades espectrales, lo que reduce el tiempo de integracion en pipelines de investigacion.
- Generacion de codigo de referencia para articulos: dado el enunciado de un metodo (por ejemplo, el sobre de Picard-Moreau), el modelo produce una implementacion ejecutable que sirve como punto de partida reproducible.
- Educacion y formacion en metodos MCMC: el modelo puede explicar y escribir paso a paso la construccion de cadenas de Markov con ruido coloreado y correccion de complementariedad, util en cursos de estadistica computacional.
- Automatizacion de pruebas de codigo cientifico: integrado en un pipeline de CI que ejecuta los verificadores del autor, el modelo puede iterar sobre su propia salida hasta satisfacer las comprobaciones.
- Prototipado rapido de experimentos de imagen: el modelo escribe scripts que cargan datos, aplican el operador directo y ejecutan la inferencia, adecuado para laboratorios con recursos limitados.
- Generacion de codigo de proposito general en Python: al estar basado en Qwen2.5-Coder-7B-Instruct, conserva capacidad para tareas de programacion cotidianas (scripts, tests, refactorizaciones), aunque sin garantia de mejora respecto al base.
- Investigacion en RL con entornos verificables: el checkpoint y los logs sirven como caso de estudio reproducible de GRPO con verificadores estrictos y auditoria de reward hacking.

## Benchmarks y rendimiento

Resultados de evaluacion retenida publicados en la model card (`p@1` con `T=0.0`, `m@3` con `T=0.7`). La columna "Frontier" corresponde a un agente de frontera (Maritime `codex`) incluido como referencia por el autor.

| Tarea retenida | Base p@1 | Base m@3 | SFT p@1 | SFT m@3 | GRPO p@1 | GRPO m@3 | Frontier p@1 | Frontier m@3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eval-01-gauss-48-mismatch | 0.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| eval-02-tv-48-unseen | 0.0000 | 0.0000 | 1.0000 | 0.6667 | 1.0000 | 1.0000 | 0.0000 | 0.6667 |
| eval-03-pimla-picard-moreau | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| eval-04-imaging-256-gpu | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 1.0000 |
| Media macro | 0.0000 | 0.0000 | 0.5000 | 0.4167 | 0.5000 | 0.5000 | 0.7500 | 0.9167 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son los de las tareas especificas del entorno de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB (no se publican pesos cuantizados, habria que generarlos con herramientas externas).
- GPU recomendadas: H100-80GB o A100-80GB para entrenamiento o inferencia de alta concurrencia; L4 o A10G para inferencia en BF16 con un solo usuario; RTX 4090 (24 GB) para BF16 en modo single-stream.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 y en RTX 3090/4080 (16-24 GB) con cuantizacion 8 o 4 bits.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado por el autor), vLLM (usado en el entrenamiento), TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no se publican mediciones. El entrenamiento GRPO uso vLLM colocado en una H100-80GB con `G=8` y 4 prompts por paso durante 40 pasos en unos 44 minutos.
- La tarea `eval-04-imaging-256-gpu` se ejecuto en una GPU Modal L4, lo que confirma que el modelo puede correr en tarjetas de gama media para inferencia de un solo ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| ash01825/qwen2.5-coder-7b-jp-imla-grpo | 7,6 B | no disponible | Apache 2.0 | Codigo cientifico bayesiano (JP-IMLA) | Hugging Face, 37 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible en la informacion proporcionada | Apache 2.0 | Codigo de proposito general | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32 B | no disponible en la informacion proporcionada | Apache 2.0 | Codigo de proposito general | Hugging Face |
| Agente de frontera Maritime `codex` (referencia del autor) | no disponible | no disponible | no disponible | Agente generalista con herramientas | Referenciado en la model card |

El modelo ajustado supera al base en las tareas especificas del entorno (media macro `p@1` 0.5000 frente a 0.0000) y supera al agente de frontera en `eval-02-tv-48-unseen` (`m@3` 1.0000 frente a 0.6667), pero queda por detras en `eval-03` y `eval-04`. Frente al Qwen2.5-Coder-32B-Instruct, el autor documenta que este ultimo falla con errores de runtime en los cuatro intentos de atajo no-MCMC del red-team, aunque no se comparan resultados en las tareas completas.

## Limitaciones y advertencias

- Especializacion muy estrecha: el ajuste se ha realizado sobre seis tareas concretas de inferencia bayesiana de imagen; fuera de ese dominio no hay garantia de mejora respecto al modelo base.
- Fallos persistentes documentados: `eval-03` falla por un desajuste de forma en `rfft2` (17 frente a 32) y `eval-04` reutiliza el mismo estado RNG entre cadenas (`<sigma_hat> = 0.327` frente al rango esperado `[0.6, 2.5]`) y produce valores no finitos en la sonda espectral con `rho_TV = 0`.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo sintacticamente plausible pero incorrecto; los verificadores del autor son la unica garantia de correccion y no se distribuyen como parte del checkpoint.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen2.5-Coder-7B-Instruct.
- Limitaciones de idioma: la model card no declara idiomas soportados; el entrenamiento se ha hecho sobre tareas tecnicas en ingles y el comportamiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion requiere validacion propia.
- Trazabilidad limitada: el modelo tiene 37 descargas y 0 likes en el momento de la ficha, sin revision independiente; los resultados de benchmarks proceden unicamente del autor.
- El checkpoint esta en BF16 y no se publican versiones cuantizadas; el despliegue en hardware limitado requiere conversion manual.
- El modelo base Qwen2.5-Coder-7B-Instruct puede tener sus propias limitaciones de contexto y tokenizacion que este ajuste no corrige.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash01825/qwen2.5-coder-7b-jp-imla-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ash01825/neurips26-rl-jp-imla-2611.09980
- Repositorio de reproduccion: https://github.com/ash01825/repro-2611-09980
- Explicador interactivo (Space): https://huggingface.co/spaces/ash01825/neurips26-explainer-pimla-2611.09980
- Articulo de referencia: https://arxiv.org/abs/2611.09980v1

# ash01825/qwen2.5-coder-7b-jp-imla-grpo

## Resumen

El modelo `ash01825/qwen2.5-coder-7b-jp-imla-grpo` es un ajuste fino (post-entrenamiento) de `Qwen/Qwen2.5-Coder-7B-Instruct`, desarrollado por el usuario ash01825. Se trata de un checkpoint fusionado en BF16 que ha sido entrenado mediante SFT de arranque en frío seguido de GRPO (Group Relative Policy Optimization) sobre seis tareas de un entorno de aprendizaje por refuerzo derivado del articulo arXiv:2611.09980v1 (Wang & Lu, 2026), centrado en inferencia bayesiana de imagenes mediante metodos MCMC (JP-IMLA, Picard-Moreau, etc.).

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only de 7.600 millones de parametros especializado en codigo, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante RoPE scaling). Este ajuste no modifica la arquitectura, sino que especializa el comportamiento del modelo hacia la generacion de codigo Python/PyTorch correcto para tareas de muestreo bayesiano, corrigiendo errores sistematicos del modelo base en el uso de APIs como `rfft2` y `Generator`.

La relevancia de este checkpoint es acotada pero interesante: demuestra que 40 pasos de GRPO (unos 44 minutos en una H100) pueden elevar la fiabilidad en tareas de razonamiento cientifico donde el modelo base puntuaba cero. No obstante, el modelo solo resuelve dos de las cuatro tareas de evaluacion retenidas, por lo que su utilidad practica esta limitada al dominio especifico de inferencia bayesiana de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con GRPO |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen2.5-Coder-7B-Instruct; no confirmado en la model card) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras variantes |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con atencion por ventanas deslizantes combinada con atencion completa, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. Este checkpoint no altera la arquitectura; solo modifica los pesos mediante post-entrenamiento.

El proceso de entrenamiento consta de dos fases. Primero, un SFT de arranque en frio con LoRA (r=32, alpha=64, lr=2,5e-4, batch size 2) durante una epoca, exclusivamente sobre las tareas `train-01` a `train-03` (repetidas x6) y `train-04-jp-imla-standard` (x8). Despues, 40 pasos de GRPO con TRL `GRPOTrainer` y vLLM colocalizado en una GPU Modal H100-80GB, con G=8, 4 prompts por paso, pesos de tarea `[1, 2, 1, 5, 5, 5]` (enfatizando `train-04..06`), beta=0,02, lr=1e-5, en aproximadamente 44 minutos y un coste de unos 2,91 dolares. La recompensa media inicial de los primeros 8 pasos subio de 0,383 a 0,929 (pico de 0,989, KL media de 0,00826).

## Capacidades

- Generacion de codigo Python y PyTorch, con especializacion en codigo de muestreo MCMC para inferencia bayesiana de imagenes.
- Implementacion de metodos numericos concretos: transformadas de Fourier reales (`rfft2`), generadores de numeros aleatorios de PyTorch (`Generator`), cociente de verosimilitud espectral y criterios de certificacion tipo Prop. 16.
- Correccion de errores de API de PyTorch que el modelo base cometia de forma sistematica (puntuacion 0,0000 en las cuatro tareas de evaluacion).
- Razonamiento multi-paso dentro de una unica tarea de generacion de codigo (no se documenta soporte de agentes ni tool calling).
- Capacidades multilingues: no documentadas en la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de samplers MCMC para imagenes: el modelo puede producir codigo de muestreo tipo MALA/IMLA con ruido coloreado estacionario y complementariedad espectral, adecuado para experimentos de inferencia bayesiana en problemas inversos de imagen.
- Implementacion de transformadas espectrales en PyTorch: genera codigo correcto con `torch.fft.rfft2` y `torch.Generator`, evitando los errores de API que comete el modelo base.
- Prototipado de verificadores de recompensa: util para construir funciones de verificacion estricta en entornos de RL que comprueben cocientes de bandas espectrales, rugosidad de las muestras y sensibilidad a la semilla.
- Docencia e investigacion en metodos bayesianos: sirve como generador de ejemplos de codigo para cursos sobre MCMC, regularizacion de Picard-Moreau y priors de regularizacion implicita.
- Reproduccion de experimentos de articulos: puede generar el codigo necesario para replicar los seis escenarios de entrenamiento del dataset asociado (arXiv:2611.09980).
- Auditoria de recompensas (reward hacking): util para generar variantes de codigo que intenten atajos no-MCMC y comprobar si un verificador las bloquea, tal como se documenta en la auditoria del autor.

## Benchmarks y rendimiento

Resultados de evaluacion en tareas retenidas (verificadores estrictos sin modificar), segun la model card:

| Tarea retenida | Base pass@1 | Base mean@3 | SFT pass@1 | SFT mean@3 | SFT+GRPO pass@1 | SFT+GRPO mean@3 | Frontier pass@1 | Frontier mean@3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `eval-01-gauss-48-mismatch` | 0,0000 | 0,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| `eval-02-tv-48-unseen` | 0,0000 | 0,0000 | 1,0000 | 0,6667 | 1,0000 | 1,0000 | 0,0000 | 0,6667 |
| `eval-03-pimla-picard-moreau` | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 1,0000 | 1,0000 |
| `eval-04-imaging-256-gpu` | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 1,0000 | 1,0000 |
| Media macro | 0,0000 | 0,0000 | 0,5000 | 0,4167 | 0,5000 | 0,5000 | 0,7500 | 0,9167 |

El GRPO elevo la fiabilidad en `eval-02-tv-48-unseen` de 0,6667 a 1,0000 en mean@3, superando al agente frontier (0,0000/0,6667). Las tareas `eval-03` y `eval-04` (Picard-Moreau y CUDA 256x256) siguen sin resolverse. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- VRAM en cuantizacion de 8 bits: unos 8 GB; en 4 bits: unos 4-5 GB (aunque el autor no publica variantes GGUF ni AWQ).
- GPU recomendadas: H100-80GB (usada en el entrenamiento), A100-40/80GB, L40S, RTX 4090 (24 GB, suficiente en BF16 con contexto moderado).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) en BF16; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM (usado en el entrenamiento), transformers con `device_map`, TGI; llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ash01825/qwen2.5-coder-7b-jp-imla-grpo` | 7,6 mil millones | 32.768 (heredado) | Post-entrenamiento GRPO para inferencia bayesiana | Apache 2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | 7,6 mil millones | 32.768 | Codigo general | Apache 2.0 | Hugging Face (ampliamente usado) |
| `Qwen/Qwen2.5-Coder-32B-Instruct` | 32,8 mil millones | 131.072 | Codigo general, usado como red-team en la auditoria | Apache 2.0 | Hugging Face |

Frente al modelo base, este checkpoint mejora de 0,0000 a 0,5000 en pass@1 macro en las tareas especificas, pero pierde generalidad al estar sobreajustado a un dominio muy concreto. No se dispone de datos comparativos en benchmarks estandar.

## Limitaciones y advertencias

- El modelo solo resuelve 2 de las 4 tareas de evaluacion retenidas; `eval-03` (Picard-Moreau) y `eval-04` (CUDA 256x256) siguen en 0,0000.
- Fuerte riesgo de sobreajuste al dominio: el entrenamiento se limita a seis tareas de un unico entorno de RL, lo que puede degradar el rendimiento en generacion de codigo general.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: alto en dominios fuera del entrenamiento, ya que el modelo no ha sido alineado con RLHF general ni evaluado en tareas estandar.
- Idiomas soportados no especificados; se asume ingles para el codigo, pero no esta confirmado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, sin validacion externa.
- El checkpoint esta en BF16 sin cuantizaciones publicadas, lo que limita el despliegue en hardware modesto.
- Las tareas de evaluacion usan verificadores estrictos propios; los resultados no son comparables con benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash01825/qwen2.5-coder-7b-jp-imla-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/ash01825/neurips26-rl-jp-imla-2611.09980
- Articulo de referencia: https://arxiv.org/abs/2611.09980v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct

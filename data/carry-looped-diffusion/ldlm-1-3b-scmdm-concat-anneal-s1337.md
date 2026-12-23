# carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337

## Resumen

LDLM 1.3B r8 (SCMDM self-conditioned, math-annealed, seed 1337) es un modelo de lenguaje de difusión enmascarada con arquitectura de transformer en bucle (looped transformer) desarrollado por el usuario de Hugging Face `carry-looped-diffusion`. Se trata de un checkpoint de investigación derivado del modelo `ldlm-1.3b-r8-mix2-packed` en el paso 192.512, al que se le aplicaron 5.851 pasos adicionales de annealing sobre una mezcla con un 50 % de datos matemáticos (`midtrain-premix-omi50`), incorporando self-conditioning SCMDM con fusión por concatenación en el embedding de entrada.

El modelo tiene aproximadamente 1.300 millones de parámetros y utiliza una arquitectura recurrente de profundidad con 8 bloques de prelude, 8 recurrentes y 8 de coda, con una recurrencia media de 8. Su relevancia radica en que forma parte de un estudio controlado sobre mecanismos de carry de estado entre pasos de denoising en modelos de difusión para lenguaje, publicado en el paper arXiv:2612.24815 ("Don't Restart the Loop: Carrying State in Looped Diffusion Language Models").

Es un modelo estrictamente de investigación: no está pensado para producción, no declara idiomas soportados y requiere un loader específico (`modeling_scmdm.py`) incluido en el repositorio, ya que la librería estándar `parcae_lm.from_pretrained` descarta silenciosamente los tensores de self-conditioning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (8 prelude / 8 recurrent / 8 coda), masked diffusion LM con SCMDM self-conditioning (fusión por concatenación) |
| Parametros totales | ~1.3B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, repo de 5.6 GB) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (safetensors/checkpoint; librería `parcae_lm`, loader propio `modeling_scmdm.py`) |

## Arquitectura y entrenamiento

El modelo es un diffusion language model enmascarado construido sobre un transformer en bucle con profundidad recurrente: 8 capas de prelude, 8 capas recurrentes que se ejecutan repetidamente (recurrencia media de 8) y 8 capas de coda. La innovación principal es la incorporación de SCMDM (self-conditioned masked diffusion model) con fusión por concatenación en el embedding de tokens (`transformer.wte`), que añade dos tensores no presentes en la arquitectura Parcae estándar: `wte.proj_sc.weight` de forma [1536, 32832] y `wte.fuse.weight` de forma [1536, 3072]. La inicialización de `proj_sc` es N(0, 0.02) —no cero— porque con fusión por concatenación una inicialización a cero impediría que la ruta del carry recibiera gradiente; `fuse` se inicializa como `[I | 0]`.

El entrenamiento hereda el pretraining del checkpoint padre `ldlm-1.3b-r8-mix2-packed` hasta el paso 192.512 y aplica 5.851 pasos adicionales de annealing (198.363 pasos totales, 3.07 B tokens) sobre `midtrain-premix-omi50` con semilla 1337. Se usó optimizador Muon + AdamW (lr AdamW 6e-3, Muon 8e-3 en pico), schedule trapezoidal con 50 % de cooldown y 0 pasos de warmup, batch de 256 secuencias en world y micro-batch de 8, con schedule de recurrencia lineal. El modelo control (`ldlm-1.3b-control-anneal-s1337`) parte del mismo checkpoint padre y entrena los mismos pasos con los mismos datos y semilla; la única diferencia es el self-conditioning.

## Capacidades

- Generación de texto mediante denoising iterativo (masked diffusion), no autoregresiva.
- Razonamiento matemático: el annealing se realizó sobre una mezcla con 50 % de datos matemáticos y se evaluó en GSM8K-CoT.
- Relleno de máscaras (pipeline `fill-mask`): el modelo está diseñado para predecir tokens enmascarados de forma iterativa.
- Self-conditioning SCMDM: en cada paso de denoising el llamador debe ejecutar una primera pasada bajo `no_grad`, obtener la distribución sobre el vocabulario y pasarla al embedding antes de la segunda pasada.
- Carry de estado entre pasos de denoising (loop-state carry), configurable por llamada.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: el modelo está pensado para reproducir y extender los experimentos del paper arXiv:2612.24815 sobre carry de estado y self-conditioning en transformers en bucle.
- Evaluación comparada de mecanismos de self-conditioning: al existir un modelo control con la misma semilla y datos, permite aislar el efecto del SCMDM en tareas de razonamiento matemático.
- Experimentos de denoising con número variable de pasos: el sampler permite configurar los pasos de generación (en la evaluación se usaron 256 pasos), lo que resulta útil para estudiar el compromiso entre calidad y coste computacional.
- Estudio de profundidad recurrente: la arquitectura con prelude/recurrent/coda y recurrencia media 8 permite investigar el efecto de la profundidad efectiva en modelos de difusión.
- Benchmarking de razonamiento matemático en modo few-shot: el modelo se evaluó en GSM8K-CoT con 8 ejemplos y 1319 ítems, y puede reutilizarse con el mismo harness.
- Análisis de redundancia entre mecanismos: los resultados muestran que el carry de estado y el self-conditioning son parcialmente redundantes, lo que convierte al modelo en una herramienta para estudiar interacciones entre mecanismos de condicionamiento.
- Reproducción de resultados con control de variables: útil para grupos que quieran validar la reproducibilidad de mejoras reportadas en un solo seed.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación, S=8 (profundidad entrenada). "Carry" indica si el estado del bucle se propaga entre pasos de denoising.

| Modelo | Carry off | Carry on |
|---|---|---|
| Este modelo (scmdm-concat) | 21.15 | 25.02 |
| Control, misma semilla | 16.60 | 23.58 |
| Δ (scmdm − control) | +4.55 | +1.44 |

No se adjunta test de significación al Δ: los ficheros de resultados solo registran precisión agregada, no corrección por ítem, por lo que no se puede calcular un p-valor pareado. Los valores deben tratarse como estimaciones puntuales de una sola semilla. El self-conditioning ayuda más cuando el carry está desactivado y mucho menos cuando está activado, lo que sugiere redundancia parcial entre ambos mecanismos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1.3B parámetros en fp16 se estiman del orden de 3-4 GB de pesos, más overhead de activaciones y del doble pase de self-conditioning.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) y en A100/H100 para experimentos con batch grande.
- Cabe en GPU consumer: previsiblemente sí (1.3B parámetros), aunque no hay confirmación oficial.
- Opciones de despliegue: requiere el loader propio `modeling_scmdm.py` del repositorio; `parcae_lm.from_pretrained` no es válido porque descarta los tensores de self-conditioning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El protocolo de self-conditioning duplica las pasadas por paso de denoising (pass 1 bajo `no_grad` + pass 2), y la evaluación usó 256 pasos de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-CoT (carry on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LDLM 1.3B scmdm-concat (este) | ~1.3B | no disponible | 25.02 | MIT | Hugging Face |
| LDLM 1.3B control anneal s1337 | ~1.3B | no disponible | 23.58 | MIT | Hugging Face |
| LDLM 1.3B r8 mix2 packed (padre) | ~1.3B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos de difusión para lenguaje de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No cargar con `parcae_lm.from_pretrained`: descarta silenciosamente `wte.proj_sc.weight` y `wte.fuse.weight` (van a `unexpected` por `strict=False`), lo que produce el modelo control con etiqueta SCMDM sin error ni aviso. Usar el loader `load_scmdm` incluido en el repo, que carga en modo estricto.
- El repositorio upstream `sandyresearch/parcae` no puede cargar estos checkpoints: su clase de configuración no tiene el campo `causal` y lanza `TypeError` sobre este `config.json`.
- Cargar los pesos no basta para reproducir los números: el self-conditioning es un protocolo de decodificación. En cada paso hay que ejecutar la pass 1 bajo `no_grad`, obtener `probs` desacopladas y asignarlas a `wte._scmdm` antes de la pass 2. Una pasada única no equivale a la función entrenada.
- El carry es one-shot y falla de forma segura (carry cero si no se ha fijado), pero tras el entrenamiento un carry cero ya no es la identidad sobre el embedding de tokens.
- Los resultados son de una sola semilla y sin test de significación; no deben presentarse como mejoras estadísticamente significativas.
- Los números solo son interpretables si se indica explícitamente S, si el carry está activado y si se ejecutó la pasada de self-conditioning.
- Sesgos conocidos: no documentados. Riesgo de alucinación: no evaluado. Idiomas soportados: no declarados.
- Licencia MIT: permite uso comercial, pero el modelo es de investigación y no hay garantías de calidad para producción.
- No se documentan cuantizaciones ni formatos alternativos a PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337
- Modelo control: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337
- Checkpoint padre: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Código (loaders, sampler, harness): https://github.com/sdi1100041/carry-looped-diffusion
- Repositorio upstream Parcae: https://github.com/sandyresearch/parcae
- Paper: https://arxiv.org/abs/2612.24815
- Referencia SCMDM citada en la model card: arXiv 2604.26985v2 (concatenation fusion)

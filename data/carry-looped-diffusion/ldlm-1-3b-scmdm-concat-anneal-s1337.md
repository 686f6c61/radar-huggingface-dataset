# carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337

## Resumen

LDLM 1.3B r8 es un modelo de lenguaje de difusión enmascarada (masked diffusion LM) con arquitectura de transformer recurrente ("looped transformer"), desarrollado por el proyecto carry-looped-diffusion. Concretamente, es una variante "SCMDM self-conditioned" del checkpoint `ldlm-1.3b-r8-mix2-packed`, afinada durante 5.851 pasos adicionales sobre una mezcla con un 50 % de datos matemáticos (`midtrain-premix-omi50`), con semilla 1337.

El modelo tiene 1.300 millones de parámetros, una dimensión de embedding de 1536, 12 cabezas de atención y una recurrencia media de 8 (8 bloques de prelude, 8 recurrentes y 8 de coda). Su peculiaridad principal es la incorporación de SCMDM (self-conditioning) mediante fusión por concatenación en el embedding de entrada, lo que lo convierte en un objeto de investigación sobre decodificación iterativa más que en un modelo listo para producción.

Es relevante porque compara de forma controlada el efecto del self-conditioning frente a su modelo de control (idéntico checkpoint padre, mismos datos y semilla, sin SCMDM), y porque documenta un protocolo de decodificación en dos pasadas que debe respetarse para reproducir sus resultados. El repo ocupa 5,6 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente ("looped"), 8 prelude / 8 recurrent / 8 coda, recurrencia media 8 |
| Parametros totales | ~1,3 B (1.300 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; el repo pesa 5,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (state dict; tensores `transformer.wte.proj_sc.weight` y `transformer.wte.fuse.weight`) |

Especificaciones adicionales de arquitectura: `n_embd` 1536, 12 cabezas, `intermediate` 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados (tied), sin sesgos (no biases), profundidad media de backprop 4, muestreo `poisson-truncated-full`. Biblioteca: `parcae_lm`. Pipeline tag: `fill-mask`.

## Arquitectura y entrenamiento

El modelo hereda intacto el preentrenamiento del checkpoint padre `ldlm-1.3b-r8-mix2-packed` hasta el paso 192.512. La única diferencia es la fase final de anneal: 5.851 pasos adicionales (192.512 → 198.363) sobre 3,07 B de tokens del dataset `midtrain-premix-omi50`, con un 50 % de mezcla matemática. El optimizador es Muon + AdamW (AdamW lr 6e-3, Muon lr 8e-3 en pico), con schedule trapezoidal, 50 % de cooldown y 0 pasos de warmup; batch de 256 secuencias (micro 8), schedule de recurrencia lineal y semilla 1337.

La innovación técnica es SCMDM (self-conditioning) con fusión por concatenación instalada en el embedding de entrada, según el paper arXiv 2604.26985v2. El módulo añade dos tensores ausentes en la arquitectura Parcae estándar: `proj_sc` (proyección de la distribución de probabilidad de la pasada anterior, inicializada con N(0, 0,02), no a cero porque con fusión por concatenación un `proj_sc` nulo bloquearía el gradiente de la mitad "carry" de `fuse`) y `fuse` (matriz de 1536×3072 inicializada como `[I | 0]`, identidad sobre el embedding de tokens). En los pesos liberados, `||fuse carry half|| = 76,88` y la mitad del embedding ha derivado 14,82 respecto a la identidad inicial, lo que confirma que la ruta "carry" entrenó realmente.

El self-conditioning es un protocolo de decodificación, no solo un conjunto de pesos: en cada paso de denoising hay que ejecutar una primera pasada bajo `no_grad`, tomar la distribución detached sobre el vocabulario y pasarla al embedding antes de la segunda pasada. El "carry slot" es one-shot y falla de forma segura (si no se fija, usa carry cero), pero tras el entrenamiento una pasada única no equivale a la función con la que se entrenó el modelo.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión enmascarada), no autoregresivo.
- Razonamiento matemático con cadena de pensamiento (evaluado en GSM8K-CoT 8-shot).
- Relleno de huecos (pipeline `fill-mask`).
- Self-conditioning con carry de estado de bucle entre pasos de denoising, configurable por llamada.
- Recurrencia configurable: `S` (profundidad de bucle) y carry se fijan en cada llamada, no están fijados en el checkpoint.
- No se documentan capacidad de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación sobre decodificación en modelos de difusión: el modelo está diseñado para estudiar el efecto del self-conditioning frente a un control idéntico, por lo que su uso principal es experimental y reproducible en laboratorio.
- Evaluación de arquitecturas recurrentes ("looped transformers"): permite medir cómo varía la precisión al cambiar la profundidad de recurrencia `S` y el carry de estado entre pasos.
- Experimentos de razonamiento matemático: con su mezcla de anneal al 50 % de matemáticas, sirve para estudiar si el self-conditioning mejora tareas de CoT en GSM8K.
- Comparación de variantes de fusión (concatenación frente a aditiva): el repo incluye un loader que detecta la variante desde el fichero de pesos, útil para análisis comparativos.
- Reproducción de resultados de un paper: el modelo documenta paso a paso el protocolo de dos pasadas necesario para reproducir las cifras publicadas.
- Estudio de infraestructura de inferencia no autoregresiva: sirve para analizar coste de dos pasadas por paso de denoising y latencia en GPUs de consumo.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1.319 ítems, 256 pasos de generación, S=8 (profundidad entrenada). "Carry" indica si el estado de bucle se propaga entre pasos de denoising.

| Modelo | Carry off | Carry on |
|---|---|---|
| Este modelo (scmdm-concat) | 21,15 | 25,02 |
| Control, misma semilla | 16,60 | 23,58 |
| Δ (scmdm − control) | +4,55 | +1,44 |

El autor advierte de que no hay test de significación asociado a la fila Δ: los ficheros de resultados solo registran precisión agregada, no corrección por ítem, por lo que no puede calcularse un p-valor. Los valores deben tratarse como estimaciones puntuales de una única semilla. Además, el self-conditioning ayuda más cuando el carry está desactivado y mucho menos cuando está activado, lo que sugiere redundancia parcial entre ambos mecanismos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; con ~1,3 B de parámetros, en fp16 rondaría ~2,6 GB de pesos y en fp32 ~5,2 GB, pero el repo pesa 5,6 GB y no se documentan cuantizaciones.
- GPU recomendadas: no disponible en la información; el ejemplo del autor usa `device="cuda"`.
- Cabe en GPU de consumo: probablemente sí para un modelo de 1,3 B, pero no está confirmado en la información disponible.
- Opciones de despliegue: el repo exige su propio loader `modeling_scmdm.load_scmdm` (carga estricta); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-CoT (carry off / on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ldlm-1.3b-scmdm-concat-anneal-s1337 | ~1,3 B | No disponible | 21,15 / 25,02 | MIT | Hugging Face (0 descargas) |
| ldlm-1.3b-control-anneal-s1337 | ~1,3 B | No disponible | 16,60 / 23,58 | MIT | Hugging Face |
| ldlm-1.3b-r8-mix2-packed (padre) | ~1,3 B | No disponible | No disponible | MIT | Hugging Face |

No se dispone de comparación con modelos de difusión de lenguaje de otros proyectos en la información proporcionada.

## Limitaciones y advertencias

- No cargar con `parcae_lm.from_pretrained`: los tensores `proj_sc` y `fuse` se descartan silenciosamente (`strict=False`), y se obtendría el modelo de control con etiqueta SCMDM.
- El self-conditioning exige un protocolo de dos pasadas por paso de denoising; una pasada única no reproduce la función entrenada.
- Los resultados de benchmark son de una sola semilla y sin test de significación; no deben citarse como concluyentes.
- Las cifras dependen de tres interruptores declarados por llamada: `S`, carry on/off y si se ejecutó la pasada de self-conditioning.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto.
- Licencia MIT: permite uso comercial, pero el modelo es de investigación y no está validado para producción.
- El repo no documenta cuantizaciones ni soporte en frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337
- Modelo de control: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337
- Checkpoint padre: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Paper SCMDM: arXiv 2604.26985v2 (referenciado en la model card)

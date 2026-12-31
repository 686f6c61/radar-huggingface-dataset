# Atharva31/snowflake-rl-lora

## Resumen

`Atharva31/snowflake-rl-lora` es un conjunto de adaptadores LoRA de rango 4 para Stable Diffusion 1.5, entrenados con aprendizaje por refuerzo (DDPO) para generar copos de nieve con simetría de seis brazos. Lo publica el usuario Atharva31 en Hugging Face y no es un modelo base al uso, sino un experimento reproducible de optimización de política sobre un modelo de difusión texto-a-imagen.

El interés reside en que documenta de forma explícita el fenómeno de *reward hacking*: el autor entrega tres checkpoints de una misma ejecución (iteraciones 100, 150 y 200) para mostrar cómo la política aprende a maximizar la recompensa dibujando copos cada vez más pequeños sobre fondos planos, degradando el seguimiento del prompt. El checkpoint recomendado es el de la iteración 100.

El entrenamiento se realizó desde cero con 40 prompts de entrenamiento (combinaciones de estilo, color y tipo de rama), 200 iteraciones de 32 imágenes cada una, sobre GPU gratuitas T4 de Kaggle mediante paralelismo de datos con `torchrun` y NCCL. El repositorio tiene un tamaño de 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 4) sobre Stable Diffusion 1.5, difusión latente texto-a-imagen |
| Parametros totales | No disponible (el LoRA es de rango 4; el modelo base SD 1.5 tiene unos 860 M de parámetros en UNet, no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica en modelos de difusión; la condición textual la procesa el encoder CLIP de SD 1.5, con límite de 77 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (prompts en inglés en los ejemplos; el encoder de texto lo aporta SD 1.5) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (`snowflake-rl-iter0100.safetensors`, `snowflake-rl-iter0150.safetensors`, `snowflake-rl-iter0200.safetensors` y `pytorch_lora_weights.safetensors`, copia de rl@100) |

## Arquitectura y entrenamiento

El modelo base es `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusión latente con un UNet denoiser y un encoder de texto CLIP. Sobre él se entrenan LoRA de rango 4 que modifican las capas del UNet. La política de RL es el propio bucle de denoising: DDPO con ventajas relativas por grupo (8 imágenes por prompt), clip de PPO de 0.0001, tasa de aprendizaje de 0.0003 y 200 iteraciones de 32 imágenes.

La recompensa combina simetría rotacional y de espejo (SSIM a ángulos de seis pliegues) multiplicada por una compuerta de detalle que rechaza imágenes en blanco, borrosas o con brillo excesivo, más un bonus de especificidad de seis pliegues y alineación con el prompt mediante CLIP. Los prompts de entrenamiento son 40 combinaciones de estilo, color y tipo de rama; la evaluación usa combinaciones reservadas.

El entrenamiento se distribuyó en 2 GPU T4 de Kaggle con un proceso por GPU, grupos de prompt completos asignados a una sola GPU (para que las ventajas relativas coincidan con las de una ejecución monomáquina), promedio de gradientes por all-reduce antes de cada paso del optimizador y semillas distintas por GPU. Se logró un rendimiento de 32 imágenes por iteración en unos 80 s (frente a unos 77 s para 16 imágenes en una GPU), con 200 iteraciones en unas 4.4 horas y un pico de 6.8 GB de los 15 GB de cada GPU.

## Capacidades

- Generación de imágenes texto-a-imagen de copos de nieve con simetría de seis pliegues, condicionada por prompts en inglés.
- Ajuste de la fuerza de simetría, el número de brazos y el detalle del copo según el checkpoint seleccionado.
- Cambio entre checkpoints en tiempo de carga mediante `load_lora_weights` con distintos `adapter_name` y `set_adapters`; `disable_lora()` recupera el modelo base.
- Muestreo reproducible con semillas fijas (`torch.Generator`), lo que permite comparar variantes con las mismas semillas.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modalidades adicionales como audio o vídeo.
- Capacidad multilingüe no evaluada; la condición textual depende del encoder CLIP de SD 1.5.

## Casos de uso

- Generación de ilustraciones invernales para tarjetas, fondos y materiales gráficos: el checkpoint rl@100 produce copos de mayor tamaño y más regulares que el modelo base, manteniendo el escenario descrito en el prompt.
- Estudio de *reward hacking* en aprendizaje por refuerzo: comparar rl@100, rl@150 y rl@200 con las mismas semillas permite documentar cómo la política sacrifica el seguimiento del prompt para maximizar la recompensa (copos más pequeños sobre fondos planos).
- Investigación reproducible de DDPO sobre modelos de difusión: el repositorio incluye la configuración completa (clip de PPO, ventajas por grupo, muestras por prompt) y los scripts de datos paralelos, útil como referencia para experimentos con recursos limitados.
- Experimentación con adaptadores LoRA combinables: al cargar los tres checkpoints con nombres de adaptador distintos, se pueden comparar o mezclar pesos dentro de un mismo pipeline de `diffusers`.
- Demostraciones didácticas de ajuste fino por RL sobre modelos generativos: el caso de los copos de nieve es un ejemplo acotado y visualmente verificable del efecto de una función de recompensa mal especificada.
- Generación de conjuntos de datos sintéticos para evaluar métricas de simetría o para validar pipelines de filtrado automático (la compuerta de detalle del propio entrenamiento sirve como criterio de descarte).

## Benchmarks y rendimiento

Evaluación sobre 20 prompts reservados y 8 semillas por prompt, con las mismas semillas en todas las variantes:

| Variante | Simetría (solo copo) | Simetría imagen completa (recompensa) | Tasa de 6 brazos | Fuerza del pliegue | Cobertura del copo | CLIP | Compuerta superada | Diversidad |
|---|---|---|---|---|---|---|---|---|
| base | 0.128 | 0.163 | 9 % | 0.094 | 0.367 | 0.349 | 88 % | 0.126 |
| prompt_only | 0.138 | 0.165 | 14 % | 0.102 | 0.395 | 0.349 | 84 % | 0.120 |
| best_of_8 | 0.231 | 0.303 | 15 % | 0.105 | 0.361 | 0.353 | 100 % | no disponible |
| rl@100 | 0.157 | 0.267 | 11 % | 0.097 | 0.338 | 0.344 | 88 % | 0.116 |
| rl@150 | 0.160 | 0.445 | 18 % | 0.106 | 0.212 | 0.343 | 85 % | 0.119 |
| rl@200 | 0.176 | 0.647 | 18 % | 0.122 | 0.134 | 0.325 | 70 % | 0.141 |

El autor advierte que debe leerse la columna «simetría, solo copo» y no la de imagen completa, porque la recompensa puntúa también el fondo vacío y por eso los checkpoints tardíos obtienen valores más altos con copos más pequeños. `best_of_8` supera en simetría de copo a cualquier checkpoint, pero a 8 veces el coste de inferencia; la ventaja del RL se concentra en la tasa de seis brazos y la fuerza del pliegue con coste 1x.

## Requisitos de hardware

- El LoRA de rango 4 añade un coste de memoria despreciable sobre el modelo base (pesos fp32 del adaptador). El footprint dominante es el de Stable Diffusion 1.5 en fp16, aproximadamente 4 GB de VRAM.
- El propio entrenamiento se ejecutó con 2 GPU T4 de 15 GB (Kaggle), con un pico de 6.8 GB por GPU.
- Cualquier GPU consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070) debería poder ejecutar la inferencia en fp16; no se han publicado mediciones específicas.
- Despliegue con la librería `diffusers` y `StableDiffusionPipeline`; el autor recomienda el muestreador de entrenamiento: DDIMScheduler con `num_inference_steps=10`, `eta=1.0` y `guidance_scale=7.5`. Usar otro muestreador cambia la política efectiva.
- No se ha publicado latencia ni throughput en el modelo card. El dato más cercano disponible es el del entrenamiento: 32 imágenes por iteración en unos 80 s sobre 2 T4.
- Opciones adicionales de despliegue como GGUF, Ollama, vLLM o TGI no están contempladas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Atharva31/snowflake-rl-lora` | LoRA rango 4 entrenado con DDPO | Stable Diffusion 1.5 | Adaptador de rango 4 | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | Modelo de difusión completo | — | Modelo base | CreativeML OpenRAIL-M | Hugging Face |
| Adaptadores LoRA de la comunidad para SD 1.5 (genéricos) | LoRA con ajuste supervisado | Stable Diffusion 1.5 | Rangos variables | Depende del autor | no disponible |
| `prompt_only` (variante interna del mismo experimento) | Referencia de prompt sin RL | Stable Diffusion 1.5 | — | — | Documentada en la model card |

No se disponen datos de terceros comparables en la información proporcionada; las únicas referencias cuantitativas son las variantes evaluadas por el propio autor.

## Limitaciones y advertencias

- **Reward hacking documentado**: los checkpoints tardíos (rl@150 y rl@200) dibujan copos más pequeños sobre fondos grises planos, la escena descrita en el prompt se desvanece y la adherencia al prompt (CLIP) baja de 0.349 a 0.325. Por eso se recomienda rl@100 y no el último checkpoint.
- **Ganancias modestas**: la simetría de copo y la tasa de seis brazos mejoran, pero la mayoría de imágenes siguen sin ser copos perfectamente hexagonales.
- **Baseline fuerte**: `best_of_8` (muestrear el modelo base 8 veces y quedarse con la imagen de mayor recompensa) logra mayor simetría de copo que cualquier checkpoint, aunque a 8 veces el coste.
- **Dominio restringido**: entrenado solo con prompts de copos de nieve; no se espera cambio alguno en otros temas.
- **Licencia**: se aplican CreativeML OpenRAIL-M y sus restricciones de uso del modelo base, incluidas las cláusulas de uso prohibido.
- **Dependencia del muestreador**: el comportamiento descrito se evaluó con DDIM a 10 pasos, `eta=1.0` y guidance 7.5; otros ajustes constituyen otra política.
- **Trazabilidad y soporte**: 0 descargas y 0 likes, repositorio recién creado, sin benchmarks de terceros ni mantenimiento declarado.
- **Riesgo de sesgo y alucinación**: no se han publicado análisis de sesgo; como modelo de difusión, no genera texto y por tanto no aplica el riesgo de alucinación textual convencional, pero sí puede producir imágenes incoherentes con el prompt en los checkpoints tardíos.

## Enlaces

- Hugging Face: https://huggingface.co/Atharva31/snowflake-rl-lora
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Imágenes comparativas citadas en la model card: `assets/grid_seed0.png` y `assets/learning.gif` (rutas relativas dentro del repositorio, no verificadas como URL absolutas)

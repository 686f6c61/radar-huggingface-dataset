# lishuai118/Nitro-1-SD

## Resumen

Nitro-1-SD es un modelo de generacion de imagenes texto-a-imagen destilado de Stable Diffusion 2.1 base, desarrollado por AMD (Advanced Micro Devices) y publicado bajo licencia Apache 2.0. Su principal innovacion es que ha sido destilado para realizar inferencia en un unico paso, frente a los 50 pasos que requiere el modelo base, manteniendo una calidad visual muy cercana. El modelo forma parte de la serie Nitro-1, que incluye tambien una variante basada en PixArt-Sigma para alta resolucion.

El modelo emplea la misma arquitectura UNet que Stable Diffusion 2.1, por lo que es plenamente compatible con la libreria `diffusers` y puede utilizarse como sustituto directo del checkpoint original. La destilacion se realizo mediante una reimplementacion de Latent Adversarial Diffusion Distillation (LADD), el mismo metodo empleado para construir Stable Diffusion 3 Turbo. AMD libera tanto los pesos como el codigo de entrenamiento en su repositorio de GitHub, algo que los autores originales de LADD no proporcionaron.

La relevancia de este modelo radica en su eficiencia computacional: reduce los FLOPs en un 95,9% respecto al modelo base con solo un 2,5% de perdida en CLIP score y un 2,2% de incremento en FID. Esto lo hace especialmente atractivo para despliegues en produccion con requisitos de baja latencia o hardware limitado. El modelo fue entrenado en 4 GPUs AMD Instinct MI250 y el proceso de destilacion completo tarda menos de 2 dias en un solo nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet (identica a Stable Diffusion 2.1 base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, sin contexto de texto extenso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint compatible con diffusers; el quickstart usa `torch.load`) |

## Arquitectura y entrenamiento

Nitro-1-SD conserva la arquitectura UNet de Stable Diffusion 2.1 base, incluyendo el encoder de texto y el VAE originales. La unica parte modificada es la UNet, que se destila para predecir la imagen final en un solo paso de difusion. El modelo se entrena con un scheduler DDPM y se infiere con `num_inference_steps=1`, `guidance_scale=0` y `timesteps=[999]`, eliminando por completo la necesidad de classifier-free guidance.

El entrenamiento se basa en una reimplementacion de Latent Adversarial Diffusion Distillation (LADD), que combina una perdida adversarial en el espacio latente con una perdida de destilacion respecto al modelo profesor (Stable Diffusion 2.1). El dataset de entrenamiento consiste en 1 millon de prompts extraidos de DiffusionDB, para los cuales se generan las imagenes correspondientes usando el modelo base. El proceso de destilacion se ejecuto en un solo nodo con 4 GPUs AMD Instinct MI250 y completo en menos de 2 dias. El codigo de entrenamiento soporta ademas destilacion a 2, 4 u 8 pasos, aunque el checkpoint publicado esta optimizado para 1 paso.

## Capacidades

- Generacion de imagenes texto-a-imagen en un unico paso de inferencia.
- Compatibilidad total con el pipeline `DiffusionPipeline` de `diffusers` y con el scheduler DDPM de Stable Diffusion 2.1.
- Sustitucion directa de la UNet de Stable Diffusion 2.1 sin cambios en el resto del pipeline.
- Generacion de imagenes a la resolucion nativa de Stable Diffusion 2.1 base (512x512).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni comprension multimodal.
- Capacidades multilingues: no documentadas; los prompts de entrenamiento provienen de DiffusionDB, predominantemente en ingles.

## Casos de uso

- Generacion de imagenes en tiempo real para interfaces interactivas: al requerir un solo paso de inferencia, el modelo permite generar imagenes en aproximadamente 0,18 segundos en una MI250, lo que habilita previsualizaciones instantaneas mientras el usuario escribe un prompt.
- Prototipado rapido de conceptos visuales: disenadores y equipos de producto pueden generar bocetos en un solo paso para iterar sobre ideas antes de recurrir a modelos de mayor calidad y mas lentos.
- Generacion masiva de imagenes en pipelines de datos: la reduccion del 95,9% en FLOPs permite generar grandes volumenes de imagenes sinteticas para aumento de datos o entrenamiento de otros modelos con un coste computacional muy bajo.
- Despliegue en hardware con recursos limitados: al mantener la arquitectura de SD 2.1 pero requerir un solo paso, el modelo reduce drasticamente el tiempo de computo por imagen, lo que facilita su ejecucion en GPUs de consumo o en entornos con presupuesto energetico restringido.
- Integracion en aplicaciones moviles o edge: la baja latencia y el bajo coste computacional lo hacen adecuado para entornos donde no es viable ejecutar 50 pasos de difusion.
- Investigacion en destilacion de modelos de difusion: al liberarse el codigo de entrenamiento, sirve como referencia reproducible para experimentar con LADD y otras tecnicas de destilacion en una o varias etapas.
- Generacion de imagenes en entornos de CI/CD para pruebas automatizadas: permite validar pipelines de generacion de imagenes de forma rapida y economica.

## Benchmarks y rendimiento

| Modelo | FID (menor es mejor) | CLIP (mayor es mejor) | FLOPs | Latencia en AMD Instinct MI250 (s) |
|---|---|---|---|---|
| Stable Diffusion 2.1 base, 50 pasos (cfg=7.5) | 25,47 | 0,3286 | 83,04 | 4,94 |
| Nitro-1-SD, 1 paso | 26,04 | 0,3204 | 3,36 | 0,18 |

Los datos muestran una reduccion del 95,9% en FLOPs y una mejora de latencia de aproximadamente 27x (de 4,94 s a 0,18 s) a costa de un incremento de 2,2% en FID y una caida de 2,5% en CLIP score.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al mantener la arquitectura de SD 2.1, se espera un consumo similar al del modelo base (en torno a 4-6 GB en FP16, aunque este dato no se confirma en la informacion proporcionada).
- GPU recomendadas: AMD Instinct MI250 (usada en el entrenamiento y evaluacion); cualquier GPU compatible con `diffusers` y PyTorch.
- Cabe en GPU de consumo: previsiblemente si, al compartir arquitectura con SD 2.1, aunque no se confirma en la documentacion.
- Opciones de despliegue: `diffusers` (pipeline oficial), con scheduler DDPM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion).
- Latencia: 0,18 s por imagen en AMD Instinct MI250 con 1 paso.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Pasos de inferencia | FID | CLIP | FLOPs | Licencia |
|---|---|---|---|---|---|
| Nitro-1-SD | 1 | 26,04 | 0,3204 | 3,36 | Apache 2.0 |
| Stable Diffusion 2.1 base | 50 | 25,47 | 0,3286 | 83,04 | CreativeML Open RAIL++-M |
| Nitro-1-PixArt (misma serie) | 1 | no disponible | no disponible | no disponible | Apache 2.0 |

La comparativa directa con Stable Diffusion 2.1 base es la mas relevante, ya que Nitro-1-SD es una destilacion del mismo. Frente a otros modelos de difusion destilados de un solo paso (como SDXL Turbo o LCM), no se proporcionan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- La calidad visual es ligeramente inferior al modelo base: 2,2% peor FID y 2,5% peor CLIP score.
- Al usar `guidance_scale=0`, se elimina el control fino mediante classifier-free guidance, lo que puede reducir la adherencia al prompt en casos complejos.
- El modelo esta disenado exclusivamente para 1 paso; no se garantiza un comportamiento correcto con mas pasos de inferencia.
- Sesgos conocidos: no documentados, pero al derivar de Stable Diffusion 2.1 y entrenarse con prompts de DiffusionDB, hereda los sesgos presentes en esos datos.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes o no fieles al prompt.
- Limitaciones de idioma: los prompts de entrenamiento son mayoritariamente en ingles; el rendimiento con otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Stable Diffusion 2.1 tiene su propia licencia (CreativeML Open RAIL++-M) que puede imponer restricciones adicionales sobre los pesos derivados; conviene revisar ambas licencias antes de un uso comercial.
- El checkpoint se carga mediante `torch.load` sobre la UNet, lo que requiere seguir el procedimiento del quickstart; no se proporciona un formato GGUF ni safetensors empaquetado listo para usar.
- No hay garantias de soporte ni mantenimiento por parte de AMD para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lishuai118/Nitro-1-SD
- Modelo original de AMD (Nitro-1-SD): https://huggingface.co/amd/SD2.1-Nitro
- Modelo Nitro-1-PixArt: https://huggingface.co/amd/PixArt-Sigma-Nitro
- Codigo de entrenamiento (GitHub): https://github.com/AMD-AIG-AIMA/AMD-Diffusion-Distillation
- Paper LADD (arXiv): https://arxiv.org/abs/2403.12015
- Dataset DiffusionDB: https://huggingface.co/datasets/poloclub/diffusiondb
- Modelo base Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1-base
- Proyecto PixArt-Sigma: https://pixart-alpha.github.io/PixArt-sigma-project/

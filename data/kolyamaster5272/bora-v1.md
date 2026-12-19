# kolyamaster5272/bora-v1

## Resumen

Bora V1 es un modelo de generación de vídeo de pequeño tamaño publicado por el usuario kolyamaster5272 dentro de la serie atribuida a @Codeically. Se trata de un Diffusion Transformer (DiT) entrenado con flow matching sobre los latentes congelados del VAE de Wan2.1, con 336 millones de parámetros, dimensión 1024 y profundidad 20. Genera clips de 256x256 píxeles a 8 fps en bloques de 4 fotogramas latentes con 1 fotograma de solapamiento, empleando 8 pasos de muestreo.

El modelo se entrenó durante 50.000 pasos con batch 32 sobre una única A100 de 80 GB, usando el conjunto de datos `Ami1ne/Bora`, compuesto por clips de Pexels, Pixabay y NASA. El codificador de texto es google/t5-v1_1-base con un límite de 32 tokens. Su relevancia radica en ser una propuesta de generación de vídeo de muy bajo coste computacional, reproducible en un solo acelerador y con código de entrenamiento e inferencia incluido en el repositorio.

El repositorio pesa 8,9 GB e incluye pesos EMA en bf16, el estado completo de entrenamiento para reanudar, el código del modelo y del sampler, vídeos de muestra cada 2.000 pasos y curvas de entrenamiento y validación. No se dispone de información sobre licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching sobre latentes de Wan2.1-VAE |
| Parametros totales | 336 M (dim 1024, depth 20) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens de texto (codificador T5-v1_1-base) |
| Tipos de cuantizacion | no disponible; pesos EMA en bf16 |
| Idiomas soportados | no disponible (el prompt de texto depende de T5-v1_1-base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (EMA, bf16) y checkpoint .pt de entrenamiento |

## Arquitectura y entrenamiento

Bora V1 es un DiT de 336 M de parámetros con dimensión 1024 y 20 capas, entrenado con flow matching sobre los latentes congelados del VAE de Wan2.1. La generación opera en bloques de 4 fotogramas latentes con 1 fotograma de solapamiento, a resolución 256x256 y 8 fps, con 8 pasos de muestreo. El condicionamiento textual se realiza mediante google/t5-v1_1-base con un máximo de 32 tokens, lo que limita la longitud y complejidad de los prompts.

El entrenamiento se llevó a cabo durante 50.000 pasos con batch 32 en una única A100-80G sobre el dataset `Ami1ne/Bora`, compuesto por clips de Pexels, Pixabay y NASA. El repositorio incluye el script de entrenamiento (`bora_train.py`), el de dataset (`bora_dataset.py`), el del modelo y sampler (`bora_dit.py`) y el de ejecución (`bora_run.py`), además de checkpoints y curvas de validación. No se documenta el número total de tokens de vídeo vistos ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Generación de vídeo texto-a-vídeo a 256x256 y 8 fps en clips cortos de 4 fotogramas latentes con solapamiento de 1.
- Muestreo eficiente con 8 pasos mediante flow matching.
- Condicionamiento por prompt de texto en inglés a través de T5-v1_1-base (hasta 32 tokens).
- Decodificación de latentes con el VAE de Wan2.1 (`vae.decode(z * latents_std + latents_mean)`).
- Reanudación de entrenamiento desde `checkpoints/ckpt_last.pt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Prototipado rápido de texto-a-vídeo en investigación: el modelo cabe en una GPU de consumo con cuantización y permite iterar sobre prompts y pasos de muestreo sin infraestructura grande.
- Generación de clips de baja resolución para vídeos explicativos o fondos animados en 256x256, aptos para escalado posterior o uso en miniaturas.
- Estudio de flow matching y DiT aplicados a vídeo: el repositorio incluye código de entrenamiento, dataset y sampler, lo que facilita reproducir experimentos académicos.
- Fine-tuning sobre dominios concretos (por ejemplo, clips de NASA o naturaleza) partiendo de `ckpt_last.pt` para reanudar el entrenamiento.
- Evaluación comparativa de VAE congelados: al usar los latentes de Wan2.1, sirve para medir el impacto del codificador latente en la calidad del vídeo generado.
- Generación de datos sintéticos de vídeo de bajo coste para aumento de datasets de visión por computador en tareas de baja resolución.
- Demostraciones educativas de generación de vídeo en entornos con recursos limitados, dado el tamaño reducido del modelo (336 M) y los 8 pasos de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M de parámetros en bf16 y el VAE de Wan2.1, el consumo es reducido y cabe en GPUs de consumo con 8-12 GB, aunque el dato exacto no está documentado.
- GPU recomendadas: el entrenamiento se realizó en una A100-80G; para inferencia son suficientes GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se disponga del VAE de Wan2.1.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más; no se proporciona una cifra oficial.
- Opciones de despliegue: scripts propios del repositorio (`code/bora_run.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a DiT de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo reutiliza el VAE de Wan2.1, pero no se ofrecen cifras que permitan una comparación cuantitativa con otros modelos de generación de vídeo.

| Modelo | Parametros | Contexto texto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bora V1 | 336 M | 32 tokens (T5-base) | 256x256, 8 fps | no disponible | Hugging Face (kolyamaster5272/bora-v1) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolución muy baja (256x256) y tasa de 8 fps, insuficiente para producción audiovisual convencional.
- Prompts limitados a 32 tokens, lo que restringe la complejidad de las descripciones.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa ni benchmarks publicados.
- Riesgo de artefactos y alucinaciones visuales propio de modelos de difusión pequeños entrenados con 50.000 pasos.
- Dependencia del VAE de Wan2.1 para decodificar latentes; es necesario obtenerlo por separado.
- No se documentan sesgos específicos ni cobertura multilingüe; el condicionamiento textual depende de T5-v1_1-base y del dataset de entrenamiento (Pexels, Pixabay, NASA).
- No hay garantías de soporte ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kolyamaster5272/bora-v1
- Dataset citado: `Ami1ne/Bora` (no se proporciona URL directa en la información disponible)
- Codificador de texto: google/t5-v1_1-base (no se proporciona URL directa en la información disponible)
- VAE: Wan2.1-VAE (no se proporciona URL directa en la información disponible)

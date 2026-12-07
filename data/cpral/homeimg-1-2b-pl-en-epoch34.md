# cpral/HomeIMG-1.2B-PL-EN-epoch34

## Resumen

HomeIMG-1.2B-PL-EN-epoch34 es un modelo de difusión texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario cpral. Se trata de un checkpoint intermedio de un curriculum de resolución progresiva: parte de las ponderaciones EMA de HomeIMG-1.2B-PL-EN-epoch22 (12 bloques, 1235M parámetros) y se entrena durante 12 épocas adicionales a 64×64 píxeles. El objetivo de esta etapa es que el modelo ejercite de forma económica la composición y la comprensión del prompt, ya que a 64 px una imagen se reduce a solo 16 tokens latentes.

El modelo emplea una arquitectura de diffusion transformer con rectified flow (flow matching), un encoder de texto propio denominado Poziomka (bilingüe, con expertos en int8) y el decodificador pequeño de FLUX.2 como VAE. Es relevante porque documenta de forma transparente una estrategia de entrenamiento por etapas (64 → 96 → 128 → 256 px) sobre hardware de consumo (8× RTX 3090 Ti), y porque publica pesos, código y métricas de validación.

Debe subrayarse que este checkpoint **solo genera resultados aceptables a 64×64 píxeles**. A 256 px el modelo ha perdido la capacidad de generar imágenes coherentes tras las 12 épocas a baja resolución; para esa resolución debe usarse el checkpoint anterior epoch22. Por tanto, es una pieza de investigación y de curriculum, no un modelo listo para producción a resolución estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow (flow matching); encoder de texto Poziomka bilingüe; VAE FLUX.2 small decoder |
| Parametros totales | 1.235.000.832 (denoiser, 12 bloques) |
| Parametros activos | no disponible (no es MoE; el text encoder usa expertos en int8) |
| Longitud de contexto | no disponible (prompt de texto; sin límite documentado) |
| Tipos de cuantizacion | bf16 en denoiser y text encoder; expertos del text encoder en int8 |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache-2.0 (denoiser, refiner y código); text_encoder bajo openmdw-1.1 (Poziomka-Baza); vae Apache-2.0 (FLUX.2, sin cambios) |
| Formato de pesos | safetensors (librería diffusers, pipeline custom `AuroraIMG2Pipeline`) |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusión de 12 bloques y 1235M parámetros que opera sobre latentes de 4×4×128 (16 tokens de imagen a 64 px). El objetivo de entrenamiento es rectified flow con `z_t = (1−t)·x + t·ε`, predicción de `ε − x`, pérdida MSE y muestreo de `t` con distribución logit-normal(0, 1), sin desplazamiento del horario para baja resolución. Un 10% de los prompts se sustituyen por vacío. No se emplea REPA. El encoder de texto es Poziomka, un modelo bilingüe propio con expertos cuantizados en int8 y tokenizer propio, que se mantiene congelado; el VAE es el decodificador pequeño de FLUX.2.

Los datos proceden de QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imágenes), reescaladas a 64×64 px: cada latente de 256 px se decodifica con el decodificador completo de FLUX.2, se reduce con bicúbico con antialiasing y se recodifica con el encoder de FLUX.2. El 50% de los captions están en polaco (cpral/FLUX-Reason-6M-captions-pl, traducciones automáticas de un modelo de 2B). El entrenamiento comprende 12 épocas, 17 227 pasos × 4096 = 70,6 millones de muestras, sobre 8× RTX 3090 Ti en bf16, con optimizador MuLoCo (8 réplicas promediadas cada 64 pasos), Muon (CMuon, lr 3e-3, momentum en bf16, Newton-Schulz cada 3 pasos) y AdamW para el resto. El throughput observado es de unas 900–1250 imágenes/s. En 64 px, aproximadamente el 70% del cómputo corresponde al texto (Poziomka, refiner y proyecciones K/V en cross-attention), no a la imagen. El código de entrenamiento está en el repositorio `adamo1139/trenowanie_generatora_obrazkow` (`train_pp.py --res 64`, `prepare_lowres.py`).

## Capacidades

- Generación de imágenes texto-a-imagen a 64×64 píxeles, resolución de entrenamiento del checkpoint.
- Comprensión de prompts en polaco e inglés (bilingüe, con captions mitad en cada idioma).
- Composición y coherencia global de escena a baja resolución (16 tokens latentes).
- Parámetro `resolution=` en el pipeline para tamaños cuadrados múltiplos de 16 (aunque el modelo solo rinde bien a 64 px).
- Muestreo con scheduler Euler, 50 pasos y CFG 3,0 en los ejemplos publicados; pesos EMA disponibles.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Investigación sobre curriculum de resolución progresiva: sirve para estudiar cómo evoluciona la comprensión del prompt cuando la imagen se reduce a 16 tokens, comparando val/loss entre etapas (0,7568 a 64 px frente a 0,6170 a 256 px de epoch22, no comparables por cambio de escala).
- Prototipado rápido de pipelines de difusión: al generar a 64 px, permite iterar sobre la integración de diffusers, el pipeline custom `AuroraIMG2Pipeline` y el encoder Poziomka con un coste de cómputo muy bajo.
- Validación de infraestructura de entrenamiento distribuido: el repositorio de código y la configuración MuLoCo/Muon sobre 8× RTX 3090 Ti documentan un flujo reproducible para experimentos de flow matching en hardware de consumo.
- Pruebas de generación bilingüe pl/en: útil para evaluar la cobertura del tokenizer y del encoder Poziomka en ambos idiomas antes de escalar a resoluciones mayores.
- Generación de miniaturas o placeholders de 64×64 px en aplicaciones móviles: el autor publica una app Android (Nightmare Mobile para HomeIMG) que usa estos checkpoints, donde el tamaño reducido encaja con recursos limitados.
- Estudio de sesgos y calidad de captions traducidos automáticamente: permite analizar el impacto de captions de traducción máquina (modelo 2B) en la fidelidad prompt-imagen.
- Base para el siguiente paso del curriculum: punto de partida para etapas a 96, 128 y 256 px, donde se recuperará la resolución estándar.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| EMA val/loss a 64 px | 0,7568 | Velocity MSE sobre 4096 imágenes reservadas, a 64 px; seguía bajando al final (0,7573 en el paso 16 384) |
| val/loss a 256 px (epoch22, referencia) | 0,6170 | No comparable con el valor a 64 px por cambio de escala de la tarea |
| FD-DINOv2 | no medido | El autor indica que no se midió |
| Calidad a 256 px | mala | El modelo perdió la capacidad de generar a 256 px; ver grid comparativo del repositorio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1235M parámetros en bf16 el denoiser ocupa unos 2,5 GB, a los que se suman el text encoder Poziomka (bf16, expertos int8) y el VAE FLUX.2. En la práctica, cabe con holgura en GPUs de consumo de 8–12 GB, aunque el dato exacto no está documentado.
- GPU recomendadas: el autor entrena con 8× RTX 3090 Ti en bf16; para inferencia basta una RTX 3090, 4090 o superior.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, dado el tamaño del denoiser y la resolución de 64 px.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline=REPO, trust_remote_code=True)` y `AutoencoderKLFlux2`; app Android Nightmare Mobile para HomeIMG. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se observan 900–1250 imágenes/s con 8× RTX 3090 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch34 | 1235M | 64×64 px (entrenamiento) | Apache-2.0 (con text_encoder openmdw-1.1) | Hugging Face, diffusers |
| HomeIMG-1.2B-PL-EN-epoch22 | 1235M | 256×256 px | Apache-2.0 (con text_encoder openmdw-1.1) | Hugging Face, diffusers |
| FLUX.2 (Black Forest Labs) | no disponible | resolución estándar | Apache-2.0 (decodificador pequeño usado como VAE) | Hugging Face |

La comparación con modelos de difusión de propósito general de mayor escala (por ejemplo, familias FLUX o SD) no está disponible en la información proporcionada, y las diferencias de resolución y de escala de entrenamiento hacen que la comparación directa de rendimiento no sea significativa.

## Limitaciones y advertencias

- Solo genera bien a 64×64 px; a 256 px el resultado es claramente peor que epoch22. Es un checkpoint intermedio de curriculum, no un modelo para resolución estándar.
- A 64 px no hay espacio para detalles: caras, texto y objetos pequeños quedan solo esbozados.
- Los captions en polaco son traducciones automáticas de un modelo de 2B, por lo que heredan sesgos y errores de traducción del dataset.
- Sesgos conocidos: los derivados de los datos de entrenamiento (FLUX-Reason-6M) y de las traducciones automáticas; no se documenta una evaluación de sesgos.
- Riesgo de alucinación visual: a baja resolución el modelo puede producir composiciones plausibles pero incorrectas respecto al prompt.
- Restricciones de licencia: el denoiser, refiner y código son Apache-2.0, pero `text_encoder/` incluye pesos de Poziomka-Baza bajo openmdw-1.1 y `vae/` es FLUX.2 (Apache-2.0, sin cambios); los datasets tienen sus propios términos. El uso comercial debe revisar la licencia openmdw-1.1 del text encoder.
- Para producción a resolución normal debe usarse epoch22 o esperar a las etapas posteriores del curriculum.
- No se documentan capacidades de tool calling, agentes ni multimodalidad de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch34
- Checkpoint anterior (epoch22): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Text encoder Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- App Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases

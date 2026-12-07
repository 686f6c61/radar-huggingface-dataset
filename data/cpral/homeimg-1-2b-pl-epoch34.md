# cpral/HomeIMG-1.2B-PL-epoch34

## Resumen

HomeIMG-1.2B-PL-epoch34 es un modelo de generación de imágenes texto-a-imagen desarrollado por el usuario cpral, especializado en generación bilingüe polaco-inglés a resolución muy baja (64×64 píxeles). Se trata de un checkpoint intermedio dentro de un currículum de entrenamiento progresivo de resolución (64 → 96 → 128 → 256 px) cuyo objetivo es que el modelo aprenda composición y comprensión de prompts de forma barata antes de escalar la resolución. Con 1.235 millones de parámetros, emplea una arquitectura de diffusion transformer con flow matching (rectified flow) y un text encoder propio denominado Poziomka.

El modelo parte de los pesos EMA de HomeIMG-1.2B-PL-EN-epoch22 (12 bloques, 1.235M parámetros) y se entrena durante 12 épocas adicionales a 64×64 px sobre 5,88 millones de imágenes derivadas del dataset FLUX-Reason-6M, con el 50% de los captions traducidos al polaco. La relevancia de este checkpoint es metodológica: demuestra que a 64 px la imagen se reduce a 16 tokens, lo que permite múltiples pasadas sobre los datos a bajo coste computacional. No obstante, el propio autor advierte que este modelo solo genera bien a 64×64 px y que a 256 px ofrece resultados deficientes.

Es, por tanto, un modelo de investigación y desarrollo de currículum, no un modelo de producción para generación de imágenes en resolución estándar. Su licencia es Apache-2.0 para refiner, denoiser y código, aunque el text encoder incorpora pesos de Poziomka-Baza bajo licencia openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con flow matching (rectified flow); 12 bloques; text encoder Poziomka (expertos en int8) |
| Parametros totales | 1.235.000.832 |
| Parametros activos | no disponible (no es MoE; el text encoder usa expertos en int8) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | bf16 en denoiser y text encoder; expertos del text encoder en int8; sin GGUF declarado |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache-2.0 (refiner, denoiser, código); text encoder bajo openmdw-1.1; VAE FLUX.2 small decoder Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline personalizado AuroraIMG2Pipeline) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de 12 bloques y 1.235M parámetros que utiliza un objetivo de rectified flow con `z_t = (1−t)·x + t·ε`, objetivo `ε − x`, pérdida MSE y muestreo de `t` con distribución logit-normal(0, 1), sin desplazamiento del horario para baja resolución. El 10% de los prompts se sustituyen por prompts vacíos. No emplea REPA. El text encoder es Poziomka, un componente propio del autor con expertos cuantizados a int8 y tokenizer propio, empaquetado con atención varlen sin padding y normas, router y atención compiladas.

El entrenamiento parte de los pesos EMA de HomeIMG-1.2B-PL-EN-epoch22 y acumula 34 épocas totales: 15 en inglés con Slayer149 a 256 px, 4 bilingües con Poziomka (6 bloques, 256 px), 3 bilingües tras ampliar a 12 bloques (256 px) y 12 bilingües a 64 px. La fase específica de este checkpoint comprende 17.227 pasos × 4096 = 70,6 millones de muestras sobre 5,88 millones de imágenes del dataset QLNI/FLUX-Reason-6M-flux2-latents, recodificadas a 64×64 px mediante decodificación con el decodificador completo de FLUX.2, reducción bicúbica con antialiasing y recodificación con el encoder de FLUX.2 (latent 4×4×128). El 50% de los captions son traducciones automáticas al polaco de un modelo de 2B. El optimizador combina MuLoCo (8 réplicas promediadas cada 64 pasos), Muon (CMuon, lr 3e-3, momentum en bf16, Newton-Schulz cada 3 pasos) y AdamW para el resto. El entrenamiento se ejecutó en 8× RTX 3090 Ti en bf16, con un rendimiento de 900–1250 imágenes/s. A 64 px, aproximadamente el 70% del cómputo corresponde a texto (Poziomka, refiner y proyecciones K/V en cross-attention) y no a imagen.

## Capacidades

- Generación de imágenes texto-a-imagen bilingüe polaco-inglés, limitada a 64×64 px como resolución de entrenamiento.
- Comprensión de composición y semántica de prompt a baja resolución: el autor indica que el modelo ejercita composición y entendimiento de prompt en esta fase.
- Generación con seeds reproducibles y parámetros de inferencia configurables (pasos de inferencia, guidance scale, generador).
- Parámetro `resolution=` para tamaños cuadrados múltiplos de 16, aunque solo 64 px produce resultados válidos.
- Integración con diffusers mediante pipeline personalizado (`AuroraIMG2Pipeline`) y `trust_remote_code`.
- Soporte de pesos EMA para inferencia.
- No dispone de tool calling, function calling, capacidades de agente, visión de entrada, audio ni modo de razonamiento; es exclusivamente un modelo de síntesis de imagen.

## Casos de uso

- Investigación en currículum de resolución: el modelo sirve como checkpoint intermedio para estudiar cómo evoluciona la comprensión de composición al entrenar a baja resolución antes de escalar; su val/loss EMA de 0,7568 a 64 px permite monitorizar la fase.
- Experimentación con flow matching y rectified flow: útil para reproducir el objetivo de entrenamiento y comparar el efecto de la resolución en la pérdida de velocidad, dado que el autor documenta que la val/loss a 64 px no es comparable con la de 256 px.
- Desarrollo de pipelines de difusión personalizados: sirve para validar la integración de `AuroraIMG2Pipeline` y `AutoencoderKLFlux2` en diffusers antes de desplegar los checkpoints de mayor resolución.
- Generación de miniaturas y placeholders de 64×64 px: para prototipos de interfaz o maquetas donde la resolución baja es suficiente y no se requiere detalle.
- Pruebas de generación bilingüe pl/en: permite evaluar el comportamiento del text encoder Poziomka con captions en polaco e inglés en un entorno controlado.
- Despliegue en Android mediante Nightmare Mobile: el autor publica releases de la aplicación para HomeIMG, lo que permite probar la inferencia en dispositivo móvil con este checkpoint.
- Docencia y demostraciones de difusión: su tamaño de 1.235M parámetros y su resolución de 64 px lo hacen manejable para explicar el funcionamiento de un diffusion transformer sin grandes requisitos de hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| EMA val/loss a 64 px | 0,7568 | Velocity MSE sobre 4096 imágenes reservadas, a 64 px; descendía aún al final (0,7573 en el paso 16.384) |
| EMA val/loss a 256 px (epoch22, referencia) | 0,6170 | No comparable con la métrica a 64 px por diferencia de escala |
| FD-DINOv2 | no medido | El autor indica que no se midió |
| Rendimiento de entrenamiento | 900–1250 imágenes/s | 8× RTX 3090 Ti, bf16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.235M parámetros en bf16 y el text encoder con expertos en int8, el modelo es ligero y cabe holgadamente en GPU de consumo, aunque el autor no publica cifras exactas.
- GPU de entrenamiento documentadas: 8× RTX 3090 Ti en bf16.
- GPU recomendadas para inferencia: cualquier GPU con soporte bf16; el autor distribuye una aplicación Android (Nightmare Mobile), lo que sugiere viabilidad en hardware móvil.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (1.235M parámetros); no se especifica la VRAM mínima exacta.
- Opciones de despliegue: diffusers con pipeline personalizado (`DiffusionPipeline.from_pretrained` con `custom_pipeline` y `trust_remote_code=True`), requiriendo diffusers con `AutoencoderKLFlux2`; también mediante la app Nightmare Mobile para Android. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-epoch34 | 1.235M | 64×64 px (entrenamiento) | pl, en | Apache-2.0 (con text encoder openmdw-1.1) | Hugging Face, 61 descargas, 1 like |
| HomeIMG-1.2B-PL-EN-epoch22 | 1.235M (12 bloques) | 256×256 px | pl, en | Apache-2.0 (con text encoder openmdw-1.1) | Hugging Face (modelo base de este checkpoint) |
| Modelos texto-a-imagen de difusión de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otros modelos de la misma categoría; la única referencia directa es el checkpoint previo epoch22, del que este modelo es continuación y que sigue siendo la opción recomendada para 256 px.

## Limitaciones y advertencias

- Solo genera bien a 64×64 px; a 256 px los resultados son claramente peores que epoch22, ya que tras 12 épocas a 64 px perdió la capacidad de generar a 256 px.
- Es un checkpoint intermedio de currículum, no un modelo para generación en resolución estándar.
- A 64 px no hay espacio para detalles: rostros, texto y objetos pequeños aparecen solo como contornos.
- Los captions en polaco son traducciones automáticas de un modelo de 2B, por lo que heredan los sesgos y errores de ese modelo y de los datos de entrenamiento.
- La val/loss a 64 px (0,7568) no es comparable con la de 256 px (0,6170) de ediciones anteriores por diferencia de escala del objetivo.
- Restricciones de licencia: refiner, denoiser y código son Apache-2.0, pero el text encoder incorpora pesos de Poziomka-Baza bajo openmdw-1.1, y el VAE FLUX.2 small decoder es de Black Forest Labs (Apache-2.0, sin modificaciones); los datasets tienen sus propias condiciones de uso.
- Riesgo de alucinación visual y de interpretación errónea de prompts complejos, agravado por la baja resolución.
- El pipeline requiere `trust_remote_code=True` y un pipeline personalizado, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- No se han medido métricas de calidad perceptual como FD-DINOv2, por lo que no hay una evaluación objetiva de la fidelidad de las imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch34
- Checkpoint previo (recomendado para 256 px): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Text encoder Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Android (Nightmare Mobile para HomeIMG): https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases

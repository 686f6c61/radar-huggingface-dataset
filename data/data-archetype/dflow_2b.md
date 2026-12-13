# data-archetype/dflow_2b

## Resumen

dflow_2b es un modelo de generación de imágenes a partir de texto (text-to-image) de tipo indie, desarrollado por data-archetype y publicado bajo licencia Apache 2.0. Se trata de un modelo de 2.133.866.592 parámetros (aproximadamente 2B) que utiliza flow matching como paradigma de difusión, entrenado desde cero en una única GPU y enfocado principalmente en fotografías y arte clásico. Su estado actual es el de una versión preview 0.9, todavía en entrenamiento, por lo que los checkpoints y el comportamiento cambiarán entre releases.

El modelo destaca por su enfoque de entrenamiento accesible (una sola GPU) y por su soporte de dos modos de condicionamiento: captions de texto ordinarios y captions de layout en formato JSON, este último cercano al formato de MOSS-Image, cuyos layouts se convierten internamente. El paquete incluye los pesos, el código de inferencia `dflow` y nodos para ComfyUI, lo que facilita su integración en flujos de trabajo de generación de imágenes ya existentes.

Como base de texto utiliza una porción de T5Gemma 2 270M de Google, bajo los Gemma Terms of Use, mientras que el autoencoder (dinac3_96) es propio del autor y se descarga automáticamente en el primer uso. El modelo está pensado para investigadores y desarrolladores que quieran experimentar con un text-to-image de código abierto, ligero y ejecutable en hardware de consumo, aunque con la advertencia de que la calidad de generación es aún irregular y requiere búsqueda de semillas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching (denoiser de 2B parámetros) con text encoder T5Gemma 2 270M y autoencoder propio dinac3_96 |
| Parámetros totales | 2.133.866.592 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat16 (principal), int8 (pesos de los bloques de imagen, `model_int8.safetensors`) |
| Idiomas soportados | No disponible (condicionamiento mediante captions en inglés en los ejemplos) |
| Licencia | Apache 2.0 (con la porción T5Gemma bajo Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors`, `model_int8.safetensors`) |

## Arquitectura y entrenamiento

dflow_2b emplea un enfoque de flow matching para la generación de imágenes, con un denoiser de aproximadamente 2B parámetros. El condicionamiento textual se realiza mediante una porción del modelo T5Gemma 2 270M de Google, mientras que la codificación y decodificación de imágenes corre a cargo de un autoencoder propio del autor, denominado dinac3_96, que se descarga automáticamente en el primer uso. El modelo acepta tanto captions de texto ordinarios como captions de layout en formato JSON, con un esquema cercano al de MOSS-Image, cuyos layouts se convierten internamente.

El entrenamiento se realizó desde cero en una única GPU, lo que constituye una de las señales de identidad del proyecto: un text-to-image de escala 2B entrenado con recursos limitados y centrado en fotografías y arte clásico. El repositorio incluye código de referencia para fine-tuning y entrenamiento de LoRAs, lo que permite adaptar el modelo a dominios concretos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el informe técnico del repositorio cubre la arquitectura y el entrenamiento, pero esos datos no se han proporcionado en la información disponible.

## Capacidades

- Generación de imágenes a partir de captions de texto en lenguaje natural, orientada a fotografía y arte clásico.
- Condicionamiento mediante captions de layout en formato JSON, con conversión interna de layouts compatibles con MOSS-Image.
- Inferencia en bfloat16 e inferencia opcional en int8 para los bloques de imagen.
- Integración con ComfyUI mediante nodos personalizados y workflows de ejemplo.
- Paquete de inferencia en Python (`dflow`) con API `DFlowPipeline` y `GenerationSettings`.
- Soporte de fine-tuning y entrenamiento de LoRAs mediante el código de referencia incluido.
- Ejecución en GPU NVIDIA con soporte bfloat16 y en Apple Silicon Mac.
- No se han documentado capacidades de tool calling, agentes, visión, audio ni modo de razonamiento, por tratarse de un modelo text-to-image.

## Casos de uso

- Generación de imágenes fotorrealistas para prototipado: el modelo puede producir fotografías de paisajes, retratos y escenas cotidianas a partir de captions descriptivos, útil para maquetas rápidas y pruebas de concepto visuales.
- Ilustración de arte clásico: dado su entrenamiento en arte clásico, puede emplearse para generar pinturas al óleo y escenas de estilo pictórico, como se observa en los ejemplos de paisajes y bodegones del repositorio.
- Diseño de carteles y composiciones con layout: el soporte de captions JSON permite especificar la disposición de elementos, adecuado para carteles de eventos, portadas y piezas gráficas con estructura definida.
- Integración en pipelines de ComfyUI: los nodos incluidos permiten incorporar el modelo en flujos de trabajo existentes de ComfyUI, combinándolo con otros nodos de posprocesado, upscaling o control.
- Fine-tuning para dominios específicos: el código de entrenamiento y LoRAs incluido permite adaptar el modelo a estilos o temáticas concretas con recursos moderados.
- Experimentación e investigación en flow matching: al ser un modelo pequeño y entrenado desde cero, sirve como banco de pruebas para estudiar flow matching, condicionamiento por layout y entrenamiento en una sola GPU.
- Generación en hardware de consumo: con aproximadamente 8 GB de VRAM en GPU NVIDIA o 16 GB en Apple Silicon, puede ejecutarse en equipos de gama alta domésticos para pruebas y demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB libres en GPU NVIDIA con soporte bfloat16 para inferencia en bfloat16; la variante int8 reduce los requisitos de los bloques de imagen.
- GPU recomendadas: NVIDIA con soporte bfloat16 (por ejemplo, RTX 4090); en Apple Silicon se requiere un Mac con 16 GB de memoria o más y PyTorch 2.14 o posterior.
- Cabe en GPU de consumo: sí, con aproximadamente 8 GB de VRAM en NVIDIA; en un M5 una imagen de 832×1216 tarda unos 2,5 minutos.
- Opciones de despliegue: paquete Python `dflow` con `DFlowPipeline`, nodos de ComfyUI; la generación se compila con `torch.compile`. En Windows con NVIDIA se requiere el paquete `triton-windows` para la compilación.
- Latencia y throughput: en una RTX 4090, una imagen de 832×1216 tarda unos 10 segundos tras la compilación inicial, que añade entre 30 y 45 segundos en la primera imagen. En Apple Silicon M5, unos 2,5 minutos por imagen de 832×1216.
- Requisitos de software: Python 3.12 o posterior, PyTorch 2.13 con CUDA para NVIDIA, o PyTorch 2.14 o posterior para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dflow_2b | 2,13B | No disponible | Sin benchmarks publicados; preview 0.9 en entrenamiento | Apache 2.0 (T5Gemma bajo Gemma Terms of Use) | Hugging Face, ComfyUI, paquete Python |
| MOSS-Image | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub |
| T5Gemma 2 270M | 270M | No disponible | No disponible | Gemma Terms of Use | Hugging Face (solo text encoder, no es text-to-image) |

La comparación con alternativas de la misma categoría (text-to-image de escala 2B) no está disponible en la información proporcionada. MOSS-Image se menciona únicamente como referencia de formato de layout, no como modelo comparable en parámetros o rendimiento.

## Limitaciones y advertencias

- Estado preview 0.9: el modelo sigue en entrenamiento, por lo que los checkpoints y el comportamiento cambiarán entre releases.
- Calidad irregular: las generaciones son aún desiguales y requieren búsqueda de semillas (seed hunting) para obtener resultados aceptables.
- Sesgos conocidos: no se han documentado sesgos específicos, pero al entrenarse principalmente con fotografías y arte clásico puede reproducir sesgos de ese corpus.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir imágenes que no correspondan fielmente al caption, especialmente en escenas complejas o layouts detallados.
- Limitaciones de idioma: no se dispone de información sobre idiomas soportados; los ejemplos del repositorio están en inglés, por lo que el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: el modelo principal es Apache 2.0, pero la porción del text encoder T5Gemma 2 270M está sujeta a los Gemma Terms of Use, que imponen condiciones adicionales para uso comercial.
- Requisitos de compilación: en Windows con NVIDIA es necesario instalar `triton-windows` para que funcione `torch.compile`.
- Madurez para producción: al ser una versión preview, no se recomienda su uso en producción sin evaluación adicional y sin asumir cambios entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Galería de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe técnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de release: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Guía de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- T5Gemma 2 270M (text encoder base): https://huggingface.co/google/t5gemma-2-270m-270m
- MOSS-Image (referencia de formato de layout): https://github.com/OpenMOSS/MOSS-Image

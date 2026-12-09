# beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO

## Resumen

Wan2.2-TI2V-5B-GSQ-RCO es una compresión experimental del modelo de difusión de vídeo Wan2.2-TI2V-5B, publicada por beemodels-lab. Se trata de un artefacto de investigación, no de un lanzamiento oficial, cuyo objetivo es evaluar si las asignaciones discretas aprendidas y la asignación de precisión mixta resultan viables en modelos de difusión de vídeo a baja anchura de bits. El modelo base, Wan2.2-TI2V-5B, es un transformer de difusión (DiT) de 5.680.910.336 parámetros que genera vídeo a partir de texto o de una imagen más texto.

La compresión combina dos técnicas: RCO, que asigna un tipo de cuantización por bloque DiT bajo un presupuesto medio exacto (15 bloques a 3 bits y 15 bloques a 4 bits, resultando 3,5 bpw), y GSQ, que parte de una solución GPTQ y entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales por peso. El resultado se distribuye en formato GGUF y se ejecuta con stable-diffusion.cpp junto al encoder T5 en q8_0 y el VAE de Wan2.2 en GGUF.

Su relevancia actual reside en la reducción del peso del repositorio a 9,7 GB frente a los aproximadamente 11,4 GB que ocuparía el modelo en BF16, manteniendo el pipeline image-text-to-video. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el autor advierte explícitamente de que es un artefacto de investigación con fidelidad reducida respecto a la receta completa de los papers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para generación de vídeo, base Wan2.2-TI2V-5B |
| Parámetros totales | 5.680.910.336 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con precisión mixta: 15 bloques DiT a 3 bits y 15 bloques a 4 bits (3,5 bpw de media); encoder T5 en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (DiT, encoder T5 q8_0 y VAE) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un transformer de difusión para generación de vídeo condicionada por texto o por imagen más texto. La compresión GSQ-RCO actúa sobre los bloques del DiT. RCO (asignación de cuantización por bloque) fija un tipo de cuantización por bloque bajo un presupuesto medio exacto, mediante proyección tangente, Adam, retracción y transporte vectorial sobre la variedad del presupuesto, con Gumbel straight-through y un paso discreto restringido por presupuesto. La asignación final es de 15 bloques a 3 bits y 15 bloques a 4 bits.

GSQ parte de una solución GPTQ calculada a partir de estadísticas de Hessiano de calibración y después entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales para cada peso. Todos los pesos de un bloque se optimizan conjuntamente con el optimizador Lion, con un calendario de 22 pasos, temperatura de 2,0 a 0,15 y escala de logits de 100 a 320. La calibración es sintética y el calendario está acortado, por lo que el autor califica el resultado de fidelidad reducida y no como la reproducción exacta de la receta de los papers. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen y texto (image-to-video, pipeline image-text-to-video).
- Cuantización de precisión mixta por bloque con media de 3,5 bpw en el DiT.
- Ejecución en formato GGUF mediante stable-diffusion.cpp con encoder T5 q8_0 y VAE de Wan2.2.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de generación de vídeo en local: el checkpoint GGUF de 9,7 GB permite probar el pipeline image-text-to-video en estaciones de trabajo con stable-diffusion.cpp, sin necesidad de cargar el modelo en BF16.
- Investigación en cuantización de modelos de difusión: sirve como referencia para estudiar el efecto de asignaciones discretas por bloque y de precisión mixta a 3,5 bpw sobre la calidad del vídeo generado.
- Evaluación comparativa de técnicas de compresión: el autor publica métricas frente a BF16 y frente a una línea base uniforme de 3 bits, lo que permite reproducir y contrastar resultados.
- Generación de clips cortos para previsualización de conceptos: útil en equipos de diseño que necesitan iterar sobre ideas visuales a partir de una imagen de referencia y una descripción textual.
- Despliegue con recursos limitados: al reducir el peso del DiT, encaja en entornos donde el modelo completo en BF16 no cabría junto al encoder y el VAE.
- Docencia y formación técnica: permite explicar en un caso real el funcionamiento de GPTQ, Gumbel-Softmax y la asignación de precisión mixta en modelos generativos de vídeo.

## Benchmarks y rendimiento

El autor incluye en el repositorio una imagen de métricas (`assets/metrics.png`) que compara BF16, este checkpoint GSQ-RCO y una línea base uniforme de 3 bits. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,7 GB en GGUF, por lo que se requiere al menos esa cantidad de memoria sumada a la del encoder T5 q8_0 y el VAE.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint sugiere que puede requerir GPUs con 16 GB o más de VRAM, pero este dato no está verificado en la información disponible.
- Opciones de despliegue: stable-diffusion.cpp, con DiT GGUF, encoder T5 q8_0 y VAE Wan2.2 GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GSQ-RCO | 5.680.910.336 | no disponible | GGUF (3,5 bpw DiT) | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B (base) | 5.680.910.336 | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Línea base uniforme de 3 bits (mencionada por el autor) | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es un lanzamiento oficial ni una reproducción exacta de los papers.
- Fidelidad reducida: la calibración es sintética y el calendario de GSQ está acortado (22 pasos), por lo que la calidad puede diferir de la receta completa.
- La asignación de precisión mixta (15 bloques a 3 bits, 15 a 4 bits) puede introducir degradaciones no uniformes entre bloques.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Idiomas soportados no disponibles; el condicionamiento textual depende del encoder T5 q8_0, cuya cobertura lingüística no se detalla.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación conviene validar la calidad antes de usarlo en producción.
- El despliegue está orientado a stable-diffusion.cpp; no se garantiza compatibilidad con otros runners.
- No se especifican requisitos mínimos de VRAM ni latencias, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Imagen de métricas del autor: assets/metrics.png (dentro del repositorio)
- Banner del autor: assets/beemodels-banner.png (dentro del repositorio)

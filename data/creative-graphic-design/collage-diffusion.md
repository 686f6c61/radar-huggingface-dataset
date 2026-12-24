# creative-graphic-design/collage-diffusion

## Resumen

Collage Diffusion es un método de generación de imágenes condicionada que armoniza capas RGBA ordenadas y descritas mediante texto para producir una imagen coherente. Lo desarrollan Vishnu Sarukkai, Linden Li, Arden Ma, Christopher Ré y Kayvon Fatahalian, y se publicó en WACV 2024 (arXiv:2303.00262). El repositorio de Hugging Face lo comparte la organización creative-graphic-design.

No es un modelo con pesos propios: el paquete distribuye únicamente el código del pipeline compatible con diffusers, que en inferencia carga el checkpoint base sd2-community/stable-diffusion-2-1-base en una revisión fijada. La innovación está en el condicionamiento: las máscaras alfa visibles guían la atención cruzada hacia el prompt de cada capa y los niveles de ruido por capa controlan cuánto se preserva de cada imagen de origen durante la difusión.

Es relevante para flujos de composición gráfica donde el usuario ya tiene recortes u objetos colocados manualmente y quiere que la escena resultante se integre de forma realista sin perder el control de la disposición espacial. Actualmente el repositorio ocupa 0.0 GB y el pipeline aparece como "planned, code only", sin checkpoint entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (Stable Diffusion 2.1 base, U-Net) con condicionamiento por capas RGBA y texto |
| Parámetros totales | No disponible en la información proporcionada (depende del checkpoint base SD 2.1) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el condicionamiento textual depende del tokenizador CLIP del base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés para los prompts de escena y de capa |
| Licencia | Apache-2.0 para el paquete; el checkpoint base y los assets de entrada mantienen sus propios términos (CreativeML Open RAIL++-M para SD 2.1) |
| Formato de pesos | No se publican pesos propios; se carga sd2-community/stable-diffusion-2-1-base en revision 4e63672c03103b6c636b8fb4119ba982469b2955 |

## Arquitectura y entrenamiento

Collage Diffusion se construye sobre Stable Diffusion 2.1 base sin fine-tuning adicional del checkpoint: el método modifica el proceso de muestreo, no los pesos. El pipeline recibe un prompt de escena y una lista ordenada de capas RGBA, cada una con su propia imagen, prompt, posición, nivel de ruido y pesos de atención positiva y negativa. Las máscaras alfa visibles dirigen la atención cruzada hacia el texto de cada capa, mientras que el nivel de ruido por capa determina el grado de preservación de la fuente original durante la difusión.

El paquete exige el scheduler EulerAncestralDiscreteScheduler (declarado en model_index.json y scheduler_config.json) porque la guía de atención cruzada utiliza los valores sigma del scheduler. El ejemplo de la model card ejecuta el pipeline con 20 pasos de inferencia, seed fijo y prompt negativo "collage" para evitar que el resultado conserve aspecto de collage. También admite embeddings de inversión textual aportados por el usuario mediante un mapeo token-a-fichero, asignando el token correspondiente a la CollageLayer. El entrenamiento de ControlNet e inversión textual queda fuera del alcance del paquete. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes de tipo image-to-image con condicionamiento por capas RGBA y texto.
- Armonización de collages: integra objetos recortados en una escena coherente.
- Control de posición por capa mediante coordenadas explícitas.
- Control del grado de preservación de cada capa mediante niveles de ruido individuales.
- Guiado de atención cruzada con pesos positivos y negativos por capa.
- Soporte de prompts negativos a nivel de escena.
- Carga de embeddings de inversión textual aportados por el llamante.
- Control de reproducibilidad mediante seed.
- Sin soporte de tool calling, agentes, visión de entrada más allá de las capas RGBA ni capacidades de audio.

## Casos de uso

- Diseño de producto y mockups: componer un objeto recortado (por ejemplo, un juguete de madera) sobre una mesa de estudio y armonizar iluminación y sombras manteniendo la posición exacta mediante coordenadas de capa.
- Ilustración editorial: ensamblar varios elementos gráficos descritos por separado y obtener una escena unificada sin perder el control de la composición.
- Prototipado rápido de conceptos gráficos: el usuario define la disposición con capas y el modelo rellena la integración estilística; el nivel de ruido por capa permite desde preservar el recorte casi intacto hasta reinterpretarlo.
- Generación de material para catálogos: colocar productos recortados sobre fondos controlados y reducir el aspecto de collage con prompt negativo y pasos de difusión.
- Investigación en generación condicionada: base para experimentar con atención cruzada guiada por máscaras, niveles de ruido por capa y embeddings de inversión textual.
- Integración en pipelines de diseño con diffusers: el pipeline expone una API de Python con seed y número de pasos, adecuada para automatizar variaciones de una misma composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del checkpoint base SD 2.1 cargado en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipeline de diffusers (CollageDiffusionPipeline) con EulerAncestralDiscreteScheduler; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión.
- Latencia y throughput: no disponible; el ejemplo de la model card usa 20 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos propios | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Collage Diffusion | Pipeline de difusión sobre SD 2.1 base | No (code only) | Capas RGBA, texto, niveles de ruido, atención guiada | Apache-2.0 para el paquete; RAIL++-M para el base | Hugging Face y repositorio GitHub |
| Stable Diffusion 2.1 base | Difusión latente texto-imagen | Sí | Texto | CreativeML Open RAIL++-M | Hugging Face (sd2-community/stable-diffusion-2-1-base) |
| Alternativas de composición por capas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete no incluye pesos entrenados específicos: depende por completo del checkpoint base SD 2.1 y de su revisión fijada para reproducibilidad.
- La licencia Apache-2.0 cubre solo el paquete; el uso comercial queda condicionado por los términos del checkpoint base (CreativeML Open RAIL++-M) y de los assets de entrada.
- Los prompts de escena y de capa están orientados al inglés.
- El repositorio de código original (VSAnimator/collage-diffusion) y la UI relacionada no declaran licencia; su código no está incluido en el paquete.
- ControlNet y el entrenamiento de inversión textual quedan fuera del alcance actual.
- El estado del pipeline en el Hub figura como "planned, code only"; el tamaño del repositorio es de 0.0 GB.
- Riesgo de alucinación visual inherente a los modelos de difusión: detalles generados que no corresponden a las capas de entrada.
- No hay información sobre sesgos del modelo base en la documentación proporcionada.
- La exigencia de EulerAncestralDiscreteScheduler es una restricción técnica: otros schedulers pueden alterar la guía de atención cruzada.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/collage-diffusion
- Paper (arXiv): https://arxiv.org/abs/2303.00262
- Repositorio de código: https://github.com/VSAnimator/collage-diffusion
- Notebook de demostración: https://github.com/VSAnimator/collage-diffusion/blob/main/CollageDiffusionDemo.ipynb
- UI relacionada: https://github.com/linden-li/collage-diffusion-ui
- Assets de origen en el repo: https://huggingface.co/creative-graphic-design/collage-diffusion/tree/main/source-assets
- Checkpoint base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Guía de reproducción: https://github.com/creative-graphic-design/design-generators/blob/main/models/collage-diffusion/REPRODUCING.md
- Documentación de diffusers: https://huggingface.co/docs/diffusers/index

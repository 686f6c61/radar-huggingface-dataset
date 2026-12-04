# itskulveer/toothfairy

## Resumen

itskulveer/toothfairy es un adaptador LoRA publicado en Hugging Face por el usuario itskulveer, pensado para el ajuste fino de modelos de generación de imágenes texto-a-imagen. La model card declara como modelo base black-forest-labs/FLUX.1-dev, con stable-diffusion-xl-base-1.0 como alternativa, y emplea el formato estándar de entrenamiento LoRA con un `instance_prompt` de activación (en este caso, el marcador genérico "your_trigger_word").

El repositorio tiene un tamaño de 0,2 GB, coherente con un conjunto de pesos LoRA (no con un modelo completo), y fue creado y actualizado el 29 de noviembre de 2026. No se especifica el tema concreto del ajuste, el dataset utilizado ni los hiperparámetros de entrenamiento. La licencia declarada es "cc" con nombre "flux", lo que vincula el uso del adaptador a los términos de la licencia del modelo base FLUX.1-dev.

La relevancia de esta ficha es limitada: se trata de un artefacto sin descargas ni likes en el momento de la consulta, sin pipeline declarado y con documentación mínima. Sirve como ejemplo de LoRA para FLUX.1-dev, pero no debe considerarse un modelo listo para producción sin una evaluación previa por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión texto-a-imagen (base declarada: black-forest-labs/FLUX.1-dev) |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base FLUX.1-dev tiene 12 000 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; sin ventana de texto declarada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc (license_name: flux, enlazada a LICENSE del repo) |
| Formato de pesos | no disponible (repo de 0,2 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El adaptador se presenta como un LoRA (Low-Rank Adaptation) para un modelo de difusión texto-a-imagen. La model card indica como base principal black-forest-labs/FLUX.1-dev y menciona stabilityai/stable-diffusion-xl-base-1.0 como alternativa, lo que sugiere que el autor dejó la plantilla de entrenamiento sin personalizar del todo. No se detalla qué módulos del transformer de difusión se adaptan (atención, proyecciones, etc.), ni el rango del LoRA, ni el alpha, ni la tasa de aprendizaje.

No hay información sobre el dataset de entrenamiento: no se indica número de imágenes, resolución, composición ni si hubo regularización o captions automáticos. Tampoco se documenta el uso de técnicas como DreamBooth, fine-tuning con captions o entrenamiento con text encoder congelado. La ausencia de estos datos impide reproducir el entrenamiento o evaluar su calidad de forma objetiva.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por el modelo base FLUX.1-dev, una vez cargado el adaptador LoRA.
- Activación mediante un `instance_prompt` (marcador de disparo), que en la plantilla aparece como "your_trigger_word" sin sustituir.
- Compatibilidad potencial con pipelines de difusión que soporten carga de adaptadores LoRA (por ejemplo, diffusers con `load_lora_weights`).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingües: no disponibles; dependen del text encoder del modelo base.
- No se documenta modo thinking, visión de entrada ni otras capacidades especiales.

## Casos de uso

- Prueba de concepto de ajuste fino con LoRA sobre FLUX.1-dev: un desarrollador puede cargar el adaptador en un pipeline de diffusers para verificar que el formato de pesos es compatible y que el modelo base responde.
- Estilización de imágenes con un concepto concreto: si el autor sustituye el marcador de activación por el término real, el LoRA podría aplicar un estilo o sujeto específico en generaciones controladas.
- Experimentación académica con adaptadores de bajo rango: sirve como ejemplo de estructura de repo LoRA (pesos, LICENSE, model card) para comparar con otros adaptadores.
- Integración en flujos de generación por lotes: al ser un adaptador ligero (0,2 GB), puede cargarse y descargarse de memoria con rapidez en entornos con GPU limitada, siempre que el modelo base esté disponible.
- Evaluación comparativa de calidad de LoRA: un investigador puede medir la fidelidad al concepto y la degradación de la imagen base frente a otros adaptadores del mismo modelo.
- Docencia sobre difusión: útil para explicar cómo se estructura un LoRA y qué metadatos mínimos debería incluir una model card frente a lo que aquí falta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa unos 0,2 GB, pero requiere cargar el modelo base FLUX.1-dev (12 000 millones de parámetros), lo que en precisión bf16 supone del orden de 24 GB o más solo para los pesos, además de memoria para activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con cuantización agresiva del modelo base; en consumer GPU de 24 GB puede ser ajustado.
- ¿Cabe en consumer GPU? El adaptador sí; el modelo base completo no cabe con holgura en GPUs de 8-16 GB sin cuantización o técnicas de offload.
- Opciones de despliegue: diffusers (carga de LoRA con `load_lora_weights`), ComfyUI, Automatic1111/Forge con soporte FLUX, o servidores de inferencia que acepten adaptadores LoRA.
- Latencia y throughput: no disponibles; dependen del modelo base, la GPU y los pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| itskulveer/toothfairy | LoRA sobre FLUX.1-dev | no disponible (adaptador) | no disponible | cc / flux | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.1-dev | Difusión texto-a-imagen | 12 000 millones | no aplica | FLUX.1-dev (no comercial) | Hugging Face, ampliamente usado |
| stabilityai/stable-diffusion-xl-base-1.0 | Difusión texto-a-imagen | 3500 millones (UNet) | no aplica | CreativeML Open RAIL++-M | Hugging Face, muy extendido |

No se dispone de datos de rendimiento del adaptador que permitan compararlo cuantitativamente con otros LoRA o con los modelos base.

## Limitaciones y advertencias

- La model card es una plantilla sin personalizar: el `instance_prompt` sigue siendo "your_trigger_word", por lo que se desconoce el término de activación real.
- No se documenta el dataset, los hiperparámetros ni el objetivo del entrenamiento; la reproducibilidad es nula.
- Licencia "cc" con nombre "flux": el uso comercial queda condicionado a la licencia del modelo base FLUX.1-dev, que restringe el uso comercial sin acuerdo.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión; no hay evaluación de calidad publicada.
- Sin descargas ni likes en el momento de la consulta, lo que impide inferir validación por parte de la comunidad.
- No se declaran idiomas soportados; el comportamiento multilingüe depende del text encoder del modelo base.
- El pipeline no está declarado, lo que puede dificultar la integración automática en herramientas que lo infieran.
- Para producción, se recomienda verificar la integridad de los pesos, el formato real y la compatibilidad con la versión de diffusers antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/itskulveer/toothfairy
- Modelo base declarado: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Modelo base alternativo: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0

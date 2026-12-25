# khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw es un derivado cuantizado del modelo base OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante sin censura ("abliterated") de la familia DeepSeek V4.1 Flash. Lo publica el usuario khaytbaev en Hugging Face dentro de su serie "Sushi-STQ", orientada a cuantizaciones de muy baja precisión (1,75 bits por peso) con el objetivo de ejecutar modelos MoE de gran tamaño en hardware con memoria limitada, en particular Apple Silicon.

El modelo conserva la modalidad image-text-to-text del original (procesamiento conjunto de imagen y texto) y se distribuye bajo licencia MIT, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. La relevancia actual reside en que permite explorar inferencia de un MoE grande en equipos de escritorio mediante una compresión extrema, a costa de una pérdida de calidad cuantitativa no documentada en la información disponible.

El repositorio ocupa 461,2 GB, lo que refleja el tamaño del modelo original en coma flotante o semi-precisión; el artefacto cuantizado a 1,75 bpw reduce drásticamente ese peso, pero los detalles exactos de parámetros totales y activos no están disponibles en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia DeepSeek V4.1, tag `deepseek_v41`; soporte image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bits por peso (bps); el repo menciona `fp8` entre sus etiquetas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion STQ) |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 461,2 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 239 descargas, 6 likes |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de mezcla de expertos (MoE) de la familia DeepSeek V4.1, según la etiqueta `deepseek_v41`. El modelo base, OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, es una versión "abliterated" y "uncensored": se ha eliminado o reducido el comportamiento de rechazo del modelo original mediante técnicas de abliteración, es decir, la supresión selectiva de direcciones en el espacio de activaciones asociadas al rechazo de peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en el proceso de alineamiento original.

La innovación destacable de esta ficha es el método de cuantización STQ (presumiblemente "Sushi Tensor Quantization", según el nombre de la serie) a 1,75 bits por peso, una compresión muy agresiva que supera la de cuantizaciones típicas de 4 o 2 bits. Esta técnica busca hacer viable la inferencia de un MoE de gran tamaño en plataformas Apple Silicon, tal como refleja la etiqueta `apple-silicon`. No hay información pública en la ficha sobre el algoritmo exacto de cuantización, el impacto medido en calidad ni el soporte de kernel o motor de inferencia específico.

## Capacidades

- Generación de texto conversacional multiacturno (etiqueta `conversational`).
- Procesamiento conjunto de imagen y texto (`image-text-to-text`), heredado del modelo base.
- Razonamiento y generación de código según la naturaleza de la familia DeepSeek V4.1, aunque no se detallan capacidades concretas en la información disponible.
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir rechazos en temas sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido ("thinking mode"): no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: la cuantización a 1,75 bpw y la etiqueta `apple-silicon` apuntan a ejecutar el modelo en Macs con memoria unificada (M3 Max, M4 Max, Mac Studio), permitiendo uso offline sin GPU dedicada.
- Investigación sobre cuantización extrema: evaluar el impacto de STQ a 1,75 bpw en calidad de generación, comparando outputs frente al modelo base en fp8 o en precisión completa.
- Estudio de modelos sin censura: análisis de cómo la abliteración afecta a la tasa de rechazo y a la calidad en tareas sensibles o de seguridad.
- Prototipado multimodal: uso de la capacidad image-text-to-text para experimentos con descripción de imágenes y diálogo sobre contenido visual en entornos locales.
- Generación de datos sintéticos en dominios sin restricciones de contenido, donde un modelo "uncensored" evita rechazos sistemáticos.
- Evaluación de despliegue en memoria limitada: medir latencia y throughput de un MoE grande en entornos de un solo nodo con menos de 64 GB de memoria unificada.
- Educación e investigación sobre decodificación cuantizada: referencia práctica para estudiar cómo se comporta un MoE cuantizado a menos de 2 bits en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no es posible calcularla a partir de los datos proporcionados (los parámetros totales y activos no están disponibles). El tamaño del repositorio (461,2 GB) corresponde al modelo base sin cuantizar; el artefacto STQ a 1,75 bpw sería mucho más pequeño, pero su tamaño real no se detalla en la ficha.
- GPU recomendadas: no disponible. La etiqueta `apple-silicon` sugiere diseñado para memoria unificada de Apple (M-series con 64 GB o más), pero no hay confirmación.
- Cabe en consumer GPU: no se puede afirmar sin conocer el tamaño cuantizado exacto. Con la compresión a 1,75 bpw es plausible en GPUs de 24 GB o superiores si el modelo es del orden de decenas de miles de millones de parámetros, pero es una inferencia no verificada.
- Opciones de despliegue: no disponible. No se menciona soporte de vLLM, llama.cpp, Ollama, TGI ni MLX/Apple Silicon nativo.
- Latencia y throughput: no disponibles.
- Acceso: al ser gated, requiere aceptar condiciones y autenticación con token de Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw (esta ficha) | MoE, DeepSeek V4.1, image-text-to-text | no disponible | STQ 1,75 bpw | MIT | Gated, HF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (modelo base) | MoE, DeepSeek V4.1, image-text-to-text | no disponible | no cuantizado / fp8 | no disponible | HF |
| Alternativas cuantizadas de la familia DeepSeek V4.1 | MoE | no disponible | GGUF / fp8 | según repositorio | HF |

No se dispone de datos de rendimiento ni de contexto para establecer comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- La cuantización a 1,75 bpw es extremadamente agresiva; es esperable una degradación notable en coherencia, razonamiento y fidelidad factual, pero no se ha documentado ni medido en la ficha.
- El modelo está "abliterated" y "uncensored": puede generar contenido sensible, ofensivo o potencialmente inseguro sin rechazo, lo que exige filtros o supervisión en producción.
- Licencia MIT: permite uso comercial, pero el modelo base podría tener términos adicionales no detallados aquí; conviene revisar la licencia del repositorio base antes de producción.
- Acceso restringido (gated): no es directamente descargable sin aceptar condiciones, lo que complica pipelines automatizados.
- No se indican idiomas soportados, longitud de contexto ni parámetros totales/activos; estas cifras son imprescindibles para planificar despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor aún con cuantizaciones extremas.
- No hay información sobre sesgos conocidos ni sobre el proceso de entrenamiento.
- Ficha con muy poca información técnica verificable: cualquier uso en producción debe ir precedido de evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Perfil del autor: https://huggingface.co/khaytbaev
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.

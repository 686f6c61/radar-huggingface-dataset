# kmewhort/finger-painting-festival-sdxl

## Resumen

Este repositorio contiene cinco LoRAs independientes de rango 16 entrenados sobre Stable Diffusion XL 1.0, creados por el autor kmewhort como parte de su proyecto Finger Painting. Cada adaptador aprende el tratamiento visual de un preset de estilo concreto ("Spirit World", "Psychedelic", "Extra-terrestrial", "Sci-fi Worldbuilder" y "Magic of Nature") a partir de renders curados de recetas originales de SD 1.5, y se activa mediante una palabra clave o trigger única. No es un modelo de lenguaje, sino un conjunto de adaptadores de imagen para un canvas de dibujo interactivo.

La relevancia práctica es acotada: se trata de un experimento de estilización visual para un runtime propio (Dreambox) más que de un modelo generalista. El repo pesa 0,2 GB, no registra descargas ni likes en el momento de la consulta, y su licencia es OpenRAIL++ heredada de SDXL. La documentación es honesta sobre sus límites: validación visual, checkpoints de paso 600 y advertencia explícita de no cargar los pesos en otro backbone distinto de SDXL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre U-Net de Stable Diffusion XL 1.0 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusión de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | openrail++ (CreativeML Open RAIL++-M para SDXL) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los cinco adaptadores son LoRAs de rango 16 que condicionan por palabras clave la U-Net de SDXL 1.0. Cada uno se entrenó durante 600 pasos con una tasa de aprendizaje de 0,00015 sobre renders curados generados a partir de recetas originales de LoRAs de SD 1.5 del propio proyecto. Los nombres de los presets identifican paletas y texturas, y cada archivo tiene su propio trigger: `ayahuasca.safetensors` con `vzxqel` (Spirit World, sujeto de partida "un castillo en un bosque"), `lsd.safetensors` con `qyrvex` (Psychedelic, "una mariposa con alas estampadas"), `shrooms.safetensors` con `zuvqen` (Extra-terrestrial, "una medusa"), `ketamine.safetensors` con `xevqor` (Sci-fi Worldbuilder, "un horizonte urbano brillante") y `thc.safetensors` con `qovzyn` (Magic of Nature, "un árbol junto a un río").

No se incluyen binarios originales de LoRA de SD 1.5 de terceros. La validación del estilo fue visual, comparando sujetos vistos y retenidos, y el autor advierte que la geometría fina y la intensidad del color varían según el sujeto. El script `engine/dedicated.py` del proyecto comprueba el trigger y el prefijo de tensores de cada archivo.

## Capacidades

- Generación de imágenes estilizadas sobre SDXL 1.0 mediante LoRA de rango 16.
- Condicionamiento por palabra clave (trigger) para activar cada preset de estilo.
- Control de intensidad del estilo mediante el peso del adaptador (el autor sugiere 0,65 como punto de partida).
- Transferencia de motivos visuales al sujeto cuando se usa el trigger sin sujeto explícito.
- Cinco presets diferenciados: Spirit World, Psychedelic, Extra-terrestrial, Sci-fi Worldbuilder y Magic of Nature.
- Compatibilidad con el pipeline de Diffusers para SDXL (`load_lora_weights` + `set_adapters`).
- Integración con el runtime Dreambox del proyecto Finger Painting.
- No soporta tool calling, agentes, razonamiento multilingüe ni otras capacidades de modelos de lenguaje: es un adaptador de imagen.

## Casos de uso

- Estilización interactiva en canvas de dibujo: el modelo se integra en el runtime Dreambox para aplicar un tratamiento visual concreto a los trazos del usuario, seleccionando uno de los cinco presets y ajustando el peso del adaptador según la intensidad deseada.
- Generación de ilustraciones con estética psicodélica: usando `lsd.safetensors` con trigger `qyrvex` a peso 0,65 se obtienen mariposas y sujetos similares con paletas y texturas psicodélicas, útil para prototipado visual rápido.
- Exploración de paisajes de ciencia ficción: `ketamine.safetensors` con trigger `xevqor` sobre horizontes urbanos brillantes permite generar conceptos de ciudades futuristas para moodboards.
- Escenas de fantasía natural: `thc.safetensors` con trigger `qovzyn` sobre árboles y ríos sirve para ilustraciones de naturaleza con tratamiento mágico.
- Experimentación artística con motivos transferidos: usar el trigger desnudo sin sujeto permite que los motivos del estilo se transfieran al sujeto, útil para explorar variaciones creativas.
- Evaluación comparativa de estilos en investigación de LoRA: el repositorio documenta el flujo de entrenamiento (600 pasos, LR 0,00015) y la validación visual, lo que permite reproducir o comparar adaptadores de estilo sobre SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la validación fue visual, con comparaciones de sujetos vistos y retenidos, sin métricas cuantitativas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del pipeline SDXL 1.0 completo, no solo del LoRA (0,2 GB de repo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el proyecto menciona un "GPU setup" en su README sin detallar modelos.
- Opciones de despliegue: Diffusers (carga con `load_lora_weights` y `set_adapters`), runtime Dreambox del proyecto Finger Painting, y descarga vía `huggingface_hub` (`hf download`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kmewhort/finger-painting-festival-sdxl | 5 LoRAs rank 16 sobre SDXL 1.0 | no disponible | no aplica | openrail++ | Hugging Face, 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base de difusión | no disponible en la información | no aplica | CreativeML Open RAIL++-M | Hugging Face |
| LoRAs de estilo de SD 1.5 originales (recetas del proyecto) | LoRAs de estilo | no disponible | no aplica | no disponible | Referenciados como origen de los renders, no incluidos |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos están entrenados específicamente para SDXL 1.0; el autor advierte explícitamente de no cargarlos en otro backbone.
- La geometría fina y la intensidad del color varían según el sujeto, según la validación visual del autor.
- Los triggers son cadenas aleatorias (`vzxqel`, `qyrvex`, `zuvqen`, `xevqor`, `qovzyn`); usarlos sin el sujeto puede transferir motivos no deseados que oscurezcan el dibujo.
- Licencia OpenRAIL++ con restricciones de uso heredadas de SDXL; es necesario revisar los términos de los modelos y datasets subyacentes.
- No se incluyen imágenes de entrenamiento ni registros de sesiones de visitantes en el repositorio.
- El runtime integrado Dreambox y los logs de experimentos requieren acceso al checkout del proyecto en GitHub.
- Repositorio sin descargas ni likes en el momento de la consulta; validación limitada a inspección visual.
- No hay datos de benchmarks, cuantización ni requisitos de hardware publicados.

## Enlaces

- Hugging Face: https://huggingface.co/kmewhort/finger-painting-festival-sdxl
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Proyecto Finger Painting (rama revamp): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas de experimentos: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-16-dedicated-styles.md

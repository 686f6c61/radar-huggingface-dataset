# lantianws666/moss-whale-girl

## Resumen

`lantianws666/moss-whale-girl` es un LoRA (Low-Rank Adaptation) de personaje para generación de imágenes texto-a-imagen, entrenado sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base`. Lo publica el usuario `lantianws666` en Hugging Face y representa un personaje original de estilo anime llamado "DeepSeek Whale Girl" (DeepSeek 鲸鱼娘), una chica con rasgos de ballena: orejas en forma de aleta, cola de ballena y vestido de sirvienta en tonos azul marino. El repositorio ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

El LoRA se encuentra en su versión v3, descrita por el autor como un reentrenamiento completo en precisión BF16 con 1500 pasos (60 épocas) sobre 25 imágenes curadas a resolución 1024, con rango y alpha de 32, programación de tasa de aprendizaje coseno de 1e-4 a 1e-6 y un `caption_dropout_rate` de 0,05. La versión v3 reduce la norma de pesos del LoRA de 4,59 (v2) a 2,33, lo que según el autor mejora la composición con otros LoRA de estilo y en escenas con múltiples personajes.

Es relevante para desarrolladores e investigadores que trabajen con personalización de modelos de difusión: muestra un flujo de trabajo completo de entrenamiento de LoRA de personaje (etiquetado con `wd-eva02-large-tagger-v3`, anclaje de palabra de activación, ajuste de pesos y parámetros de muestreo) y sirve como caso práctico de integración con la librería `diffusers` y con el ecosistema MOSS-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen; el modelo base es `OpenMOSS-Team/MOSS-Image-Base` |
| Parametros totales | No disponible (el LoRA tiene rango 32 y alpha 32; el número exacto de parámetros del adaptador no se indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el prompt de texto se procesa con el codificador `Qwen3.5-9B`) |
| Tipos de cuantizacion | No disponible; el autor recomienda BF16 en el modelo base y en el codificador de texto, y evitar int8 |
| Idiomas soportados | No disponible (las etiquetas del prompt están en inglés; la model card incluye explicaciones en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`moss_whale_v3_1500.safetensors`), librería `diffusers` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 32 entrenado sobre `OpenMOSS-Team/MOSS-Image-Base`, un modelo de difusión texto-a-imagen. El entrenamiento se realizó en precisión BF16 tanto para el modelo base como para el codificador de texto `Qwen3.5-9B` (sin cuantización int8), a resolución 1024, durante 1500 pasos (60 épocas) con programación de tasa de aprendizaje coseno de 1e-4 a 1e-6, `caption_dropout_rate` de 0,05 y objetivo FlowMatch. El conjunto de datos consta de 25 imágenes curadas, etiquetadas automáticamente con `wd-eva02-large-tagger-v3` (umbral 0,35) y ancladas a la palabra de activación `moss_whalegirl`.

La innovación principal de la v3 es el reentrenamiento completo en BF16 con una norma de pesos del LoRA de 2,33 frente a 4,59 en la v2, lo que según el autor permite apilar el adaptador con LoRA de estilo (por ejemplo `V6-1500` a peso 0,75) y con escenas de varios personajes sin sobresaturación ni artefactos en los bordes. El autor también documenta ajustes de inferencia específicos: VAE `flux2-vae` con decodificación en fp32, sampler `flowmatch` con shift 5.0 o Euler Simple, CFG 3.0, entre 30 y 50 pasos, y `uncond_skip_layers` (SLG) en `[22]` (o `[24]` para poses complejas).

## Capacidades

- Generación de imágenes texto-a-imagen de un personaje anime concreto mediante la palabra de activación `moss_whalegirl`.
- Reproducción consistente de rasgos de personaje: pelo largo ondulado con degradado azul oscuro a cian, ahoge en bucle, orejas en forma de aleta de ballena horizontales, ojos azul zafiro, cola de ballena lisa de color azul marino y vestido de sirvienta con delantal.
- Cambio de vestuario manteniendo la identidad del personaje (el autor recomienda conservar el bloque de identidad y sustituir solo la descripción de la ropa).
- Composición con LoRA de estilo adicionales (documentado con `V6-1500` a 0,75) y escenas con varios personajes (ejemplo de trío con LoRA regional).
- Control de poses y escenarios mediante prompts detallados (por ejemplo, terraza junto al mar, dormitorio).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de audio o vídeo: es un adaptador de generación de imágenes.

## Casos de uso

- Ilustración de personaje para proyectos de fans o cómics: el LoRA mantiene consistencia de rasgos entre viñetas usando la palabra `moss_whalegirl` y un bloque de identidad fijo, lo que reduce el trabajo de retoque manual.
- Generación de material promocional o avatares de marca: se puede producir un personaje reconocible en distintos escenarios (terraza, dormitorio, playa) cambiando solo la descripción del fondo y la pose.
- Creación de variaciones de vestuario: el autor documenta explícitamente el intercambio de ropa conservando la identidad, útil para diseñar una línea de productos o merch con el mismo personaje.
- Composición de escenas grupales: la v3 está pensada para apilarse con LoRA regionales y generar escenas con varios personajes sin artefactos, aplicable a ilustraciones de grupo o portadas.
- Integración en pipelines de `diffusers`: al ser un LoRA en safetensors compatible con `diffusers`, se puede cargar en scripts de generación por lotes para producir datasets sintéticos o prototipos de diseño.
- Experimentación en investigación sobre personalización de modelos de difusión: sirve como referencia reproducible de un flujo completo (etiquetado automático con `wd-eva02-large-tagger-v3`, anclaje de trigger, ajuste de norma de pesos y parámetros de muestreo) para estudiar el efecto del rango, la precisión y la tasa de aprendizaje en LoRA de personaje.
- Pruebas de apilamiento de adaptadores: el caso documentado con `V6-1500` a 0,75 permite evaluar cómo interactúan un LoRA de personaje y uno de estilo en términos de saturación y limpieza de bordes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numéricas con otros LoRA; solo describe cualitativamente mejoras de la v3 frente a la v2 (norma de pesos 2,33 frente a 4,59, mayor estabilidad de orejas y cola, mejor apilamiento con LoRA de estilo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El autor recomienda BF16 en el modelo base y en el codificador de texto `Qwen3.5-9B`, lo que implica requisitos de memoria propios de un modelo de difusión de gran tamaño más un codificador de 9B parámetros; no se indica una cifra concreta de VRAM.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU; la recomendación de evitar int8 en el codificador de texto sugiere GPUs con suficiente memoria para BF16.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: librería `diffusers` (formato safetensors); el autor menciona el VAE `flux2-vae` con decodificación en fp32, sampler `flowmatch` o Euler Simple y `uncond_skip_layers` (SLG). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no menciona LoRA de personaje alternativos con los que comparar parámetros, contexto o rendimiento. El único adaptador relacionado citado es `V6-1500` del mismo autor, que se usa como LoRA de estilo apilable y no como alternativa equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un LoRA de personaje anime entrenado con 25 imágenes, su comportamiento fuera de ese dominio visual es limitado.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje, pero sí existe riesgo de deriva visual en detalles concretos; el autor advierte que la palabra `flukes` puede desviar la cola hacia "hojas azules" y recomienda describirla como "smooth unscaled glossy dark-navy whale tail".
- Limitaciones de contexto o idioma: las etiquetas de entrenamiento están en inglés y generadas automáticamente con `wd-eva02-large-tagger-v3`; no se garantiza el comportamiento con prompts en otros idiomas. El tamaño del conjunto de datos (25 imágenes) limita la variedad de poses y expresiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `OpenMOSS-Team/MOSS-Image-Base` tiene su propia licencia que debe verificarse por separado antes de un uso comercial.
- Caveats para producción: el autor recomienda encarecidamente BF16 en el codificador de texto y evitar int8, lo que condiciona el despliegue en hardware con memoria limitada. Los parámetros de muestreo (peso del LoRA 0,85 en solitario, 0,80 apilado con estilo a 0,75, CFG 3.0, 30-50 pasos, SLG en `[22]` o `[24]`) son heurísticos y pueden requerir ajuste. La versión v3 se actualizó en diciembre de 2026 y el repositorio es de un autor individual, sin garantías de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lantianws666/moss-whale-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA de estilo citado (V6-1500): https://huggingface.co/lantianws666/V6-1500
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

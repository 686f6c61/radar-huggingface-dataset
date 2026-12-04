# lantianws666/moss-moss-girl

## Resumen

MOSS Girl es un LoRA de personaje para la familia de modelos de generación de imágenes MOSS-Image, desarrollado por el usuario lantianws666 y publicado en Hugging Face bajo licencia Apache 2.0. El adaptador incorpora un personaje original, MOSS 娘 (MOSS Girl), definido por un conjunto muy específico de rasgos visuales: corte de pelo tipo medusa en azul cobalto con capa inferior verde lima, heterocromía (ojo derecho azul océano, ojo izquierdo escarlata con anillos concéntricos), auricular espiral cian, blusa blanca con insignia orbital en forma de M y falda plisada azul marino con cinta `550W` en la cadera.

El modelo resuelve el problema de consistencia de personaje en pipelines de text-to-image basados en MOSS-Image: en lugar de describir el personaje en cada prompt (lo que produce deriva visual), el LoRA fija su identidad mediante un trigger word (`moss_mossgirl`) y una batería de tags de identidad. Es relevante para ilustradores, equipos de narrativa visual y desarrolladores que construyan herramientas de generación de personajes recurrentes sobre MOSS-Image.

Técnicamente es un adaptador de rango 32 y alpha 32, entrenado sobre 30 imágenes durante 1500 pasos (50 épocas) a resolución 1024, con un único checkpoint de 141,8 MiB en formato safetensors. No es un modelo autónomo: requiere el modelo base MOSS-Image, el text encoder Qwen3.5-9B y el VAE flux2-vae para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image MOSS-Image |
| Parametros totales | No disponible (el checkpoint pesa 141,8 MiB; rango 32, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un LoRA de imagen) |
| Tipos de cuantizacion | No disponible (el autor recomienda BF16 para el text encoder y fp32 para el VAE; no documenta cuantizaciones del LoRA) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_mossgirl_v1_1500.safetensors`, 141,8 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre el modelo base OpenMOSS-Team/MOSS-Image-Base, un modelo de difusión text-to-image de la familia MOSS-Image. El pipeline completo combina el modelo de difusión con un text encoder Qwen3.5-9B en BF16 y un VAE flux2-vae (con decodificación recomendada en fp32). El LoRA no es compatible con SDXL, SD1.5 ni FLUX, según advierte el autor.

El entrenamiento se realizó sobre un dataset de 30 imágenes: 21 del atuendo tecnológico principal, 3 con sudadera con capucha, 3 con cazadora bomber y 3 con jersey de punto. Se ejecutaron 1500 pasos (50 épocas) a resolución 1024, con LR coseno de 1e-4 a 1e-6 y FlowMatch como scheduler. El captioning se generó con `wd-eva02-large-tagger-v3` más tags manuales de identidad (anclas de personaje), una técnica habitual para reforzar la consistencia de rasgos distintivos como la insignia orbital M y la cinta `550W`. El autor recomienda el checkpoint final de 1500 pasos y no documenta etapas de RLHF ni ajuste por preferencias, algo esperable en un LoRA de personaje.

## Capacidades

- Generación de imágenes text-to-image de un personaje concreto (MOSS Girl) con identidad visual consistente mediante el trigger word `moss_mossgirl`.
- Control fino de rasgos: heterocromía, peinado, auricular, insignia y cinta `550W` se reproducen con fiabilidad si se incluyen los tags de identidad completos.
- Cambio de vestuario integrado: el LoRA incluye variantes entrenadas de sudadera con capucha, cazadora bomber y jersey de punto, que se activan sustituyendo el bloque de ropa del prompt y manteniendo el bloque de identidad.
- Composición de escenas: admite prompts con iluminación, encuadre (cuerpo completo, plano medio), fondo y expresión, con resultados estables según los ejemplos del autor.
- Compatibilidad con otros LoRA de estilo: el autor documenta el apilado con un LoRA de estilo (Chenbin V6) ajustando el peso del personaje a 0.80 y el de estilo a 0.75.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas; es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Ilustración de personaje recurrente para narrativa serializada: el LoRA mantiene la identidad de MOSS Girl entre viñetas o capítulos, lo que evita la deriva visual típica de describir el personaje en cada prompt. Adecuado para cómics, webtoons o novelas ligeras.
- Diseño de personaje para videojuegos o VTubers: permite generar hojas de personaje (vistas frontal, lateral, expresiones) manteniendo coherencia de rasgos como la heterocromía y el auricular, a partir de un bloque de identidad fijo.
- Producción de fan-art y contenido para comunidades: el trigger word y los tags de identidad permiten a terceros generar imágenes del personaje con resultados predecibles, útil en encargos o galerías comunitarias.
- Pruebas de vestuario y variantes de diseño: las variantes entrenadas (sudadera, bomber, jersey) permiten explorar estilos de ropa alternativos sin perder la identidad del personaje, útil en fases de concept art.
- Integración en pipelines de generación por lotes: al ser un safetensors de 141,8 MiB, se puede cargar junto al modelo base en servicios de inferencia (por ejemplo, con diffusers) para producir catálogos de imágenes de un personaje concreto.
- Composición con LoRA de estilo: equipos que ya usan un LoRA de estilo pueden apilar MOSS Girl a peso 0.80 para obtener el personaje con la estética de su pipeline, lo que facilita incorporarlo a flujos de trabajo existentes.
- Demostraciones y material promocional de MOSS-Image: sirve como ejemplo de adaptación de personaje sobre la familia MOSS-Image y como referencia para quienes quieran entrenar sus propios LoRA de personaje sobre este base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas cuantitativas (FID, CLIP score, similitud de personaje) ni comparaciones numéricas con otros LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El LoRA en sí ocupa 141,8 MiB, pero requiere cargar el modelo base MOSS-Image, el text encoder Qwen3.5-9B en BF16 (aproximadamente 18 GB solo el encoder) y el VAE flux2-vae en fp32, por lo que el requisito agregado es elevado.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del text encoder (Qwen3.5-9B en BF16), se necesitan GPUs de gama alta con memoria amplia; no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del text encoder en BF16 hace improbable que quepa en GPUs de consumo con 8-12 GB sin cuantización, y el autor desaconseja explícitamente int8 para el text encoder.
- Opciones de despliegue: la librería indicada es diffusers; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusión). El autor menciona sampler flowmatch (shift 5.0) y Euler Simple, y SLG con `uncond_skip_layers [22]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lantianws666/moss-moss-girl | LoRA de personaje sobre MOSS-Image | 141,8 MiB (rango 32) | No aplica | Apache 2.0 | Hugging Face, 34 descargas |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base text-to-image | No disponible | No aplica | No disponible en la información | Hugging Face (referenciado como base) |
| LoRA de personaje sobre SDXL / FLUX | Adaptadores de personaje en otros ecosistemas | Variable | No aplica | Variable | Amplia disponibilidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a tipo, tamaño del artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo funciona con MOSS-Image; el autor indica explícitamente que no es compatible con SDXL, SD1.5 ni FLUX.
- Requiere el text encoder Qwen3.5-9B en BF16 completo; el autor desaconseja int8, lo que limita el despliegue en hardware modesto.
- Dataset de entrenamiento muy pequeño (30 imágenes), lo que puede provocar sobreajuste a las poses, encuadres e iluminación de las imágenes de entrenamiento.
- La fidelidad de detalles finos (insignia orbital M, cinta `550W`) depende de escribir el bloque completo de tags de identidad; prompts abreviados pueden degradar esos elementos.
- Riesgo de deriva de identidad al apilar con otros LoRA: el autor recomienda bajar el peso a 0.80, pero no documenta el comportamiento fuera de ese rango.
- No hay información sobre sesgos demográficos, culturales o de estilo del personaje; al ser un personaje de anime, puede reproducir estereotipos propios del género.
- No se documentan limitaciones idiomáticas; los prompts de ejemplo son en inglés y no se indica soporte de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el text encoder tienen sus propias licencias, que no se detallan en la información disponible y deben verificarse antes de un uso en producción.
- El repositorio tiene 34 descargas y 0 likes, por lo que no hay evidencia de validación comunitaria ni de casos de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lantianws666/moss-moss-girl
- Modelo base referenciado: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

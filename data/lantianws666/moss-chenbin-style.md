# lantianws666/moss-chenbin-style

## Resumen

`lantianws666/moss-chenbin-style` es un LoRA de estilo para generación de imágenes texto-a-imagen construido sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base`. Su objetivo es reproducir la estética de ilustración del artista Chenbin (鬼针草): linework delicado y expresivo, paleta de luz solar cálida contra sombras lavanda-violeta, rubor diagonal en las mejillas, iris con degradado luminoso y reflejos blancos finos, masas de pelo en forma de cinta y texturas de medias de nailon transparente de 20 deniers. El autor es el usuario de Hugging Face `lantianws666`, que publica la versión v6 Pure del adaptador.

El adaptador se distribuye como un único archivo safetensors de aproximadamente 0,3 GB dentro de un repo con licencia Apache 2.0 y biblioteca `diffusers`. No es un modelo autónomo: requiere el modelo base MOSS-Image, el text encoder Qwen3.5-9B y el VAE `flux2-vae` para funcionar. Está etiquetado como `text-to-image`, `lora`, `style` y `anime`, y acumula 475 descargas y 1 like en el momento de la consulta.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho orientado a ilustración anime con un pipeline de inferencia muy específico (BF16, flow matching, SLG con `uncond_skip_layers`), no de un modelo fundacional. Su interés práctico reside en la receta de entrenamiento publicada y en los parámetros de inferencia recomendados, que condicionan fuertemente la calidad del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen MOSS-Image |
| Parametros totales | no disponible (el repo pesa 0,3 GB; el LoRA se entrena con rank 32 / alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la ventana útil es la longitud de prompt admitida por Qwen3.5-9B) |
| Tipos de cuantizacion | El autor recomienda BF16 sin cuantizar para el LoRA, el modelo base y el text encoder; desaconseja explícitamente int8 en el text encoder; decodificación VAE en fp32 |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`cb_v6_pure_1500.safetensors`), integrable vía `diffusers` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre `OpenMOSS-Team/MOSS-Image-Base` en BF16, con el text encoder `Qwen3.5-9B` también en BF16 sin cuantizar. El entrenamiento se realizó a resolución 1024 durante 1500 pasos con optimizador `adamw8bit`, scheduler coseno con tasa de aprendizaje de 1e-4 a 1e-6, `caption_dropout_rate` de 0,05, objetivo `flowmatch` y `uncond_skip_layers: [22]`. El dataset es una selección curada de 73 ilustraciones, reducida desde un conjunto anterior de 117 imágenes para eliminar material de baja calidad.

La innovación declarada por el autor es la eliminación de etiquetas explícitas de dominante de color e iluminación en los captions de entrenamiento, de modo que la paleta cálido-frío característica quede internalizada en los pesos del LoRA en lugar de depender de tokens de sesgo cromático. Según la model card, esto permite adaptar el estilo a esquemas de color de personaje diversos, interiores nocturnos, vistas traseras y escenas con múltiples personajes sin sobreajuste. El autor afirma una mejora de más del 35 % en detalle de alta frecuencia respecto a versiones previas, orientada a la reproducción del tejido de nailon y del sombreado diagonal del rubor; no se aportan métricas objetivas que respalden esa cifra.

## Capacidades

- Generación de ilustración anime con un estilo de autor concreto, activado por la palabra clave `chenbin_style`.
- Control de paleta cálido-frío (luz solar cálida y sombras lavanda-violeta) internalizado en los pesos.
- Renderizado de detalle fino en superficies: tejido de nailon transparente de 20 deniers, costuras de refuerzo en la puntera, indentación en el borde superior de la media.
- Composición de ojos con degradado de iris, reflejos blancos múltiples y rubor diagonal en las mejillas.
- Apilamiento con LoRAs de personaje (hasta dos personajes simultáneos con pesos de 0,75 cada uno).
- Compatibilidad con LoRA regional para distribución espacial izquierda/derecha en escenas de dos personajes.
- Ajuste de composición mediante SLG (`uncond_skip_layers`), con valor `[22]` general y `[24]` para poses complejas sentadas, reclinadas o con piernas cruzadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelo de lenguaje: es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustración de personajes originales en estilo Chenbin: usar `chenbin_style, anime illustration, 1girl, solo, ...` con el modelo base SFT en BF16 y peso de LoRA 0,75 para obtener el trazo y la paleta del artista sin depender de un personaje concreto.
- Integración de un personaje existente en el estilo: apilar el LoRA de estilo a 0,75 con un LoRA de personaje a 0,80, colocando el trigger del personaje tras `chenbin_style` y separando el bloque de identidad del bloque de escena.
- Escenas de dos personajes con layout espacial: combinar el LoRA de estilo con dos LoRAs de personaje a 0,75 y, opcionalmente, un LoRA regional, describiendo explícitamente qué personaje ocupa la izquierda y cuál la derecha.
- Ilustración de producto textil (medias, tejidos finos): los bloques de prompt de nailon de 20 deniers permiten generar renders con translucidez de piel, sombra bajo la rodilla y brillo de tela controlados, útiles para referencias de moda o catálogo estilizado.
- Pruebas de concepto de dirección de arte: generar variantes de una misma escena cambiando esquemas de color de personaje o iluminación (interior nocturno, contraluz, vista trasera) para evaluar la adaptabilidad de la paleta internalizada.
- Producción de ilustración editorial o fan art con flujo `diffusers`: el adaptador se carga como LoRA estándar sobre el pipeline de MOSS-Image, lo que permite integrarlo en scripts de generación por lotes con semilla fija y resolución 1216x1712 o 1024x1536.
- Investigación sobre entrenamiento de estilo: la receta publicada (73 imágenes, rank 32, flow matching, eliminación de tags de color) sirve como referencia reproducible para estudiar cómo afecta la limpieza de captions al sobreajuste de paleta en LoRAs de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una mejora cualitativa de más del 35 % en detalle de alta frecuencia respecto a la versión v2, sin metodología ni métricas verificables.

## Requisitos de hardware

- El LoRA en sí ocupa unos 0,3 GB, pero la inferencia requiere cargar el modelo base MOSS-Image en BF16, el text encoder Qwen3.5-9B en BF16 y el VAE `flux2-vae` en fp32; el consumo dominante proviene del text encoder de 9B y del UNet de difusión, no del adaptador.
- VRAM estimada: no disponible de forma exacta en la información proporcionada; por el tamaño del text encoder en BF16 (aproximadamente 18 GB solo en pesos) y el modelo de difusión, se requiere hardware de gama alta, previsiblemente GPUs de 40-80 GB (A100 40/80 GB, H100) para el pipeline completo sin cuantizar.
- El autor desaconseja cuantizar el text encoder a int8, lo que limita las estrategias habituales para reducir VRAM en GPUs de consumo.
- No hay confirmación de que el pipeline completo quepa en GPUs de consumo como la RTX 4090 (24 GB) con la configuración recomendada; el dato no está disponible.
- Opciones de despliegue: biblioteca `diffusers` con el pipeline de MOSS-Image; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no disponibles. Los ajustes recomendados son 50 pasos (rango 30-50), CFG 3,0 y sampler `flowmatch` con shift 5,0 o Euler Simple.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lantianws666/moss-chenbin-style` (v6 Pure) | LoRA de estilo anime | MOSS-Image-Base | rank 32 / alpha 32; repo 0,3 GB | no aplica | Apache 2.0 | Hugging Face, 475 descargas |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo fundacional texto-a-imagen | propio | no disponible | no aplica | no disponible en la información | Hugging Face |
| LoRA de estilo sobre Flux / SDXL | Adaptadores de estilo | Flux.1 o SDXL | típicamente rank 16-64 | no aplica | variable según autor | Amplia disponibilidad en Hugging Face |

La comparación cuantitativa con alternativas no está disponible: no se han publicado benchmarks ni métricas de similitud estilística que permitan situar este LoRA frente a adaptadores equivalentes sobre otras bases. La diferencia principal frente a LoRAs de estilo convencionales es la dependencia de un stack concreto (MOSS-Image + Qwen3.5-9B + flux2-vae) y de un modo de inferencia con SLG, lo que reduce la portabilidad.

## Limitaciones y advertencias

- Modelo de nicho: solo funciona con el ecosistema MOSS-Image; no es un modelo autónomo ni se puede cargar en pipelines de SDXL, Flux o similares.
- Requiere BF16 sin cuantizar en el text encoder según el autor; el uso de int8 degrada el resultado, lo que encarece el despliegue en VRAM.
- Dependencia de la palabra clave `chenbin_style` al inicio del prompt; omitirla o colocarla en otra posición puede reducir la fidelidad al estilo.
- El autor advierte de que ciertos modificadores de prompt (micro-mechones de pelo, brillos fuertes en medias blancas) rompen el resultado; el prompt necesita una redacción específica y poco intuitiva.
- Dataset de entrenamiento muy pequeño (73 imágenes) y de un único artista: riesgo alto de sobreajuste a composiciones y poses presentes en el conjunto, y cobertura limitada de escenas fuera de distribución.
- Riesgo de reproducción de sesgos del dataset de ilustración anime (cánones de cuerpo, representación de personajes) sin documentación al respecto.
- No hay información sobre filtros de seguridad, moderación de contenido ni evaluación de sesgos.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del estilo de un artista identificable puede tener implicaciones de derechos de autor que la licencia no resuelve; conviene revisar la situación antes de un uso en producción.
- No se documentan idiomas soportados; los ejemplos están en inglés y no hay evidencia de que los prompts en castellano funcionen igual de bien.
- Fechas de creación y actualización del repo (2026) posteriores a la información de referencia disponible; verificar la vigencia de la versión v6 antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lantianws666/moss-chenbin-style
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Text encoder referenciado: Qwen3.5-9B (no se proporciona URL en la información disponible)
- VAE referenciado: `flux2-vae` (no se proporciona URL en la información disponible)
- Paper, blog o demo oficial: no disponibles en la información proporcionada

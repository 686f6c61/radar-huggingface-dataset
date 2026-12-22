# lantianws666/moss-dragon-girl

## Resumen

`lantianws666/moss-dragon-girl` es un LoRA de personaje para generacion de imagenes texto-a-imagen, entrenado sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base`. Representa a "GPT Dragon Girl" (GPT 龙娘), una chica dragona de estetica anime con pelo blanco plateado, cuernos de dragon azul hielo, alas translucidas y vestido ceremonial blanco y plata. El autor es `lantianws666`, un usuario particular que publica LoRAs de personajes para el ecosistema MOSS-Image.

La version destacada es la v3 (`moss_dragon_v3_1500.safetensors`), reentrenada desde cero en precision BF16 completa con el text encoder `Qwen3.5-9B` en BF16, a resolucion 1024, con rank 32 y 1500 pasos de entrenamiento sobre 25 imagenes curadas. El objetivo practico es fijar de forma fiable un diseno de personaje concreto (cuernos, alas, cola escamada y vestido) mediante una unica palabra de activacion, `moss_dragongirl`, algo que la version v2 no conseguia sin un prompt muy extenso.

Su relevancia es acotada pero clara: es un adaptador ligero (141,8 MiB) que demuestra el flujo de trabajo de LoRA de personaje sobre MOSS-Image, con documentacion detallada de hiperparametros, ajustes de inferencia recomendados y compatibilidad con otros LoRAs de estilo del mismo autor. No es un modelo fundacional, sino un componente de personalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de flujo (FlowMatch) MOSS-Image; no se especifica la arquitectura interna del modelo base |
| Parametros totales | No disponible (adaptador LoRA de rango 32 / alpha 32; tamano del fichero 141,8 MiB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; el prompt se procesa con el text encoder `Qwen3.5-9B`) |
| Tipos de cuantizacion | No se documentan cuantizaciones del LoRA; el autor recomienda BF16 completo en el modelo base y en el text encoder, y fp32 en la decodificacion del VAE |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles; la model card incluye documentacion en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_dragon_v3_1500.safetensors`, `moss_dragon_v2.safetensors`), libreria `diffusers` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre `OpenMOSS-Team/MOSS-Image-Base` con el text encoder `Qwen3.5-9B` en BF16 y el VAE `flux2-vae`. El esquema de muestreo del modelo base es FlowMatch, coherente con los ajustes recomendados en la model card (sampler `flowmatch` con shift 5.0, o Euler Simple). El LoRA se aplica sobre el modelo de difusion; el autor indica explicitamente que solo es compatible con MOSS-Image y no con SDXL, SD1.5 ni FLUX.

El entrenamiento de la v3 se hizo desde cero en BF16 completo (sin cuantizacion int8), a resolucion 1024, durante 1500 pasos (60 epocas) sobre un dataset de 25 imagenes curadas, con programacion de learning rate coseno de 1e-4 a 1e-6, `caption_dropout_rate` de 0.05 y subtitulado generado con `wd-eva02-large-tagger-v3` (umbral 0.35) anclado a la palabra de activacion `moss_dragongirl`. La mejora principal respecto a la v2 es la reduccion de la norma del LoRA de 3.94 a 2.07, lo que segun el autor permite apilarlo con LoRAs de estilo (por ejemplo `V6-1500` a peso 0.75) y con escenas multpersonaje sin ruido de borde ni lavado de color. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes texto-a-imagen de un personaje anime concreto ("GPT Dragon Girl") mediante la palabra de activacion `moss_dragongirl`.
- Reproduccion fiable de atributos de diseno: cuernos de dragon azul hielo, alas translucidas simetricas, cola escamada azul hielo, vestido ceremonial blanco y plata con cuello alto, broche de nudo entrelazado y colgante de diamante azul, mangas acampanadas bordadas, medias blancas y zapatos Mary Jane.
- Vinculacion fuerte de la palabra de activacion: segun el autor, la v3 genera cuernos, alas, cola y vestido incluso con el trigger aislado, sin necesidad del bloque completo de etiquetas.
- Apilamiento con LoRAs de estilo del mismo autor (por ejemplo `V6-1500` a 0.75) y con otros LoRAs de personaje de MOSS-Image para escenas multpersonaje (peso 0.80 por personaje o enmascarado regional espacial del DiT).
- Control de proporciones mediante etiquetas: por defecto produce una silueta anime esbelta; con `petite, short stature, small body` se obtiene una figura mas pequena.
- Resoluciones soportadas segun la model card: 1216x1712, 1024x1536 y 1024x1024.
- No dispone de soporte de tool calling, agentes, vision ni audio: es un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de personaje consistente para proyectos de ficcion o juegos: con `moss_dragongirl` y un peso de LoRA de 0.85 se obtiene el mismo diseno de personaje en poses y escenarios distintos (interior, exterior, plano completo), lo que permite mantener coherencia visual en una serie de ilustraciones.
- Generacion de retratos y arte promocional de estilo anime: a 1024x1536 con 30-50 pasos, CFG 3.0 y sampler flowmatch (shift 5.0) se producen imagenes de calidad de portada con detalles finos como el broche o los cuernos cristalinos.
- Creacion de variantes de vestuario y expresion manteniendo la identidad: el LoRA fija rasgos invariantes (pelo, cuernos, alas, cola) mientras el prompt controla vestuario, iluminacion y pose, util para hojas de personaje o concept art iterativo.
- Escenas con varios personajes: combinando este LoRA con otros LoRAs de personaje de MOSS-Image a peso 0.80, o mediante enmascarado regional espacial del DiT, se pueden componer escenas grupales (la model card incluye un ejemplo de trio).
- Integracion en pipelines de generacion por lotes con `diffusers`: al ser un safetensors estandar cargable con la libreria `diffusers`, puede incorporarse a scripts de produccion de imagenes para catalogos, avatares o contenido editorial, con el modelo base y el text encoder fijados en BF16.
- Experimentacion academica o de investigacion sobre personalizacion de modelos de difusion: el repositorio documenta hiperparametros completos (rank, alpha, LR coseno, pasos, dropout de caption, tagger), lo que lo convierte en una referencia reproducible para estudiar el efecto de la norma del LoRA y del reentrenamiento en BF16 sobre la fidelidad del personaje.
- Pruebas de composicion con LoRAs de estilo: apilando `V6-1500` a 0.75 y este LoRA a 0.80 se pueden explorar combinaciones de estilo pictorico y personaje sin degradacion apreciable, segun las notas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros LoRAs; solo aporta la norma del LoRA (2.07 en v3 frente a 3.94 en v2) como indicador cualitativo de estabilidad al apilar adaptadores.

## Requisitos de hardware

- El adaptador en si ocupa 141,8 MiB en BF16; el requisito real de VRAM lo determina el modelo base MOSS-Image junto con el text encoder `Qwen3.5-9B` en BF16 y el VAE `flux2-vae` en fp32. No se proporcionan cifras de VRAM en la informacion disponible.
- El autor recomienda encarecidamente BF16 completo en el text encoder y evitar int8, lo que incrementa la huella de memoria frente a configuraciones cuantizadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del text encoder (9B en BF16) y la resolucion de trabajo (hasta 1216x1712), se requiere una GPU con memoria suficiente para cargar el pipeline completo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible. No se indica si el pipeline completo cabe en tarjetas de 16, 24 o 48 GB.
- Opciones de despliegue: la libreria declarada es `diffusers`, por lo que el despliegue natural es mediante scripts de `diffusers` con el modelo base `OpenMOSS-Team/MOSS-Image-Base` o `MOSS-Image-SFT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput: no disponibles. Los ajustes recomendados son 30-50 pasos de muestreo con CFG 3.0 y sampler flowmatch (shift 5.0) o Euler Simple, con `uncond_skip_layers` en `[22]` (o `[24]` para poses complejas sentadas o con piernas cruzadas).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lantianws666/moss-dragon-girl` (v3) | LoRA de personaje sobre MOSS-Image | Adaptador de 141,8 MiB (rank 32, BF16) | Resoluciones 1024x1024 a 1216x1712; prompt procesado por Qwen3.5-9B | Apache 2.0 | Hugging Face, 295 descargas, 1 like |
| `lantianws666/V6-1500` | LoRA de estilo sobre MOSS-Image | No disponible | No disponible | No disponible en la informacion | Hugging Face (referenciado por el autor) |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo base texto-a-imagen | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| `MOSS-Image-SFT` | Modelo base ajustado con SFT | No disponible | No disponible | No disponible en la informacion | Recomendado por el autor como base |

La comparativa con alternativas de otros ecosistemas (LoRAs de personaje para SDXL, SD1.5 o FLUX) no es aplicable en terminos de pesos, ya que el autor indica explicitamente que este LoRA no es compatible con esos modelos base. No se dispone de datos de rendimiento comparado con otros LoRAs de personaje de MOSS-Image.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con MOSS-Image; no es compatible con SDXL, SD1.5 ni FLUX.
- Dependencia del text encoder: el autor recomienda BF16 completo en `Qwen3.5-9B` y advierte contra int8; usar cuantizacion puede degradar la fidelidad del personaje.
- Dataset muy pequeno: 25 imagenes curadas y 60 epocas sobre ellas, lo que aumenta el riesgo de sobreajuste a las poses y escenarios del conjunto de entrenamiento.
- Deriva de color: la model card advierte de que, si no se especifica `pure white and silver ceremonial dress`, el vestido puede virar a azul oscuro.
- Proporciones por defecto: la silueta es esbelta; para figuras mas pequenas hay que anadir etiquetas explicitas (`petite, short stature, small body`).
- Riesgo de artefactos en escenas complejas: el autor sugiere `uncond_skip_layers` en `[24]` para poses sentadas o con piernas cruzadas, lo que implica que en poses dificiles pueden aparecer artefactos con el ajuste por defecto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `OpenMOSS-Team/MOSS-Image-Base` tiene su propia licencia, que no se detalla en la informacion disponible y debe verificarse antes de un uso comercial.
- Sesgos: no se documentan sesgos especificos, pero al tratarse de un LoRA de personaje anime entrenado con 25 imagenes, la diversidad de representaciones es limitada por construccion.
- Alucinacion y fidelidad: no hay evaluacion cuantitativa publicada de fidelidad al diseno ni de tasa de fallo en la generacion de atributos (cuernos, alas, cola); las afirmaciones de mejora de la v3 son cualitativas y provienen del propio autor.
- Idiomas: no se especifica el soporte multilingue de prompts; los ejemplos estan en ingles y la documentacion en chino, por lo que el comportamiento con prompts en castellano no esta verificado.
- Repositorio de baja adopcion: 295 descargas y 1 like en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lantianws666/moss-dragon-girl
- LoRA de estilo referenciado por el autor: https://huggingface.co/lantianws666/V6-1500
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ficheros del repositorio: `moss_dragon_v3_1500.safetensors` (141,8 MiB, recomendado) y `moss_dragon_v2.safetensors` (141,8 MiB, legado)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.

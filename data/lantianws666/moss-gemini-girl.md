# lantianws666/moss-gemini-girl

## Resumen

`moss-gemini-girl` es un LoRA de personaje para la familia de modelos de generacion de imagen MOSS-Image, publicado por el usuario lantianws666 en Hugging Face. No es un modelo base autonomo: es un adaptador de bajo rango (rank 32, alpha 32) que se aplica sobre `OpenMOSS-Team/MOSS-Image-Base` (o sobre la variante SFT, recomendada por el autor) para reproducir de forma consistente un personaje anime original llamado Gemini Girl (Gemini 娘), una chica con orejas de gato azules, pelo largo en degradado azul a arcoiris, heterocromia (ojo derecho rojo rosado, ojo izquierdo ambar) y un traje de escenario blanco e indigo con motivos de estrella.

El adaptador se entrena con 30 imagenes etiquetadas y un trigger word especifico (`moss_geminigirl`), e incorpora variantes de vestuario (cardigan lavanda, cazadora bomber verde azulado, vestido azul medianoche) para permitir cambios de ropa sin perder la identidad del personaje. Su relevancia practica es acotada pero clara: permite a ilustradores y desarrolladores de pipelines de imagen generar de forma reproducible un personaje concreto con consistencia de diseno, algo dificil de lograr solo con prompting sobre el modelo base.

El repositorio ocupa 0,2 GB, contiene un unico checkpoint safetensors de 141,8 MiB (1500 pasos, rank 32) y se distribuye bajo licencia Apache 2.0. Es un modelo de nicho, con 96 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso muy especifico (character LoRA para anime).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de la familia MOSS-Image |
| Parametros totales | No disponible (adaptador LoRA; rank 32, alpha 32; checkpoint de 141,8 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; el texto se procesa con el text encoder Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible para el LoRA; el autor recomienda BF16 en el modelo base y en el text encoder, y evitar int8 en el text encoder |
| Idiomas soportados | No disponible (prompts en ingles y chino en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_geminigirl_v1_1500.safetensors`) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base (compatible tambien con MOSS-Image-SFT) |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Trigger word | `moss_geminigirl` |
| VAE recomendado | flux2-vae (decodificacion en fp32 recomendada) |
| Text encoder recomendado | Qwen3.5-9B BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre `OpenMOSS-Team/MOSS-Image-Base` con el esquema FlowMatch (el sampler recomendado es `flowmatch` con shift 5.0, o Euler Simple). El entrenamiento se realizo en BF16 tanto en el modelo base como en el text encoder, con un schedule de learning rate coseno de 1e-4 a 1e-6, a 1024 de resolucion, durante 1500 pasos (50 epocas) sobre un dataset de 30 imagenes.

El dataset se compone de 21 imagenes del traje de escenario canonico (blanco e indigo con motivos de estrella) y 9 imagenes repartidas en tres variantes de vestuario: 3 con cardigan lavanda, 3 con cazadora bomber verde azulado y 3 con vestido azul medianoche. El etiquetado se genero con `wd-eva02-large-tagger-v3` complementado con etiquetas manuales de anclaje de identidad (orejas, peinado, heterocromia, cola, accesorios), lo que explica que el LoRA mantenga la identidad del personaje al cambiar la ropa. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion text-to-image de un personaje anime concreto con alta consistencia de diseno mediante el trigger word `moss_geminigirl`.
- Reproduccion fiel de atributos de identidad: orejas de gato azules puntiagudas, ahoge en bucle, dos moños trenzados azules, pelo largo ondulado azul a arcoiris, heterocromia (rojo rosado / ambar), horquilla de estrella iridiscente, pendiente de estrella dorada, gargantilla azul marino con ribete dorado, cola unica esponjosa arcoiris.
- Cambio de vestuario integrado: el autor documenta variantes entrenadas (cardigan lavanda, cazadora bomber verde azulado, vestido azul medianoche) que se activan sustituyendo el bloque de ropa del prompt y manteniendo el bloque de identidad.
- Detalles canonicos opcionales: top halter blanco corto con tiras cruzadas, liga en el muslo derecho con dije de estrella, cadena dorada en la cintura.
- Compatibilidad con LoRA de estilo apilados (el autor cita V6-1500 a peso 0.75, bajando el LoRA de personaje a 0.80).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de generacion de imagen.
- Multilingue solo en la medida en que el text encoder (Qwen3.5-9B) entienda el prompt; la model card ofrece ejemplos en ingles y en chino.

## Casos de uso

- Generacion de ilustraciones de personaje consistente para proyectos de ficcion o videojuego: usando el trigger word y el bloque de identidad, un ilustrador puede producir variaciones de pose, fondo e iluminacion manteniendo el diseno del personaje entre imagenes.
- Creacion de hojas de personaje (character sheets) y material de referencia: el LoRA permite generar multiples vistas y expresiones del mismo personaje para documentar su diseno.
- Prototipado rapido de merchandising o portadas: con resoluciones de 1216x1712 o 1024x1536 y 30-50 pasos, se obtienen imagenes listas para revision editorial en pocos minutos por imagen.
- Cambio de vestuario en narrativa visual: las variantes entrenadas (cardigan, bomber, vestido) permiten ilustrar escenas cotidianas del personaje sin reentrenar, sustituyendo solo el bloque de ropa del prompt.
- Integracion en pipelines de generacion por lotes con diffusers: al ser un LoRA en safetensors y libreria diffusers, se puede cargar programaticamente junto al modelo base para producir lotes de imagenes con parametros fijos (CFG 3.0, sampler flowmatch, SLG `[22]`).
- Experimentacion con tecnicas de control de pose: el autor recomienda `MOSS-Image-SFT` para poses complejas (sentadas, wariza) y sugiere SLG `[24]` para piernas plegadas, lo que permite usar el LoRA en pruebas de control de postura.
- Apilado con LoRA de estilo: combinado con adaptadores de estilo (por ejemplo V6-1500 a 0.75) se puede adaptar la estetica de las ilustraciones del personaje a distintos acabados visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa 141,8 MiB en safetensors; el requisito real de VRAM lo determina el modelo base MOSS-Image, cuyo tamano no se detalla en la informacion proporcionada.
- El autor recomienda BF16 en el text encoder Qwen3.5-9B y evitar int8; esto implica cargar un text encoder de aproximadamente 9.000 millones de parametros, lo que condiciona la VRAM necesaria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se indica si el pipeline completo cabe en GPU de consumo; el uso de un text encoder de 9B en BF16 sugiere que se requiere una GPU con VRAM alta o descarga de componentes a CPU/RAM.
- Opciones de despliegue: libreria diffusers (unica documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. El autor recomienda 30-50 pasos por imagen con CFG 3.0 y sampler flowmatch (shift 5.0), lo que da una referencia cualitativa del coste de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moss-gemini-girl (este) | LoRA de personaje para MOSS-Image | Adaptador rank 32 (141,8 MiB) | No aplica | Apache 2.0 | Hugging Face, diffusers |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base text-to-image | No disponible | No aplica | No disponible | Hugging Face |
| MOSS-Image-SFT | Variante SFT del modelo base | No disponible | No aplica | No disponible | Hugging Face |
| V6-1500 (lantianws666) | LoRA de estilo para MOSS-Image | No disponible | No aplica | No disponible | Hugging Face |

La comparativa se limita a los artefactos de la misma familia MOSS-Image citados en la model card, ya que no se dispone de datos de modelos comparables de otras familias (por ejemplo LoRA de personaje para SDXL o FLUX) en la informacion proporcionada. La diferencia clave frente al modelo base es que este LoRA anade un personaje concreto con trigger word y variantes de vestuario, mientras que el base es un generador text-to-image generico.

## Limitaciones y advertencias

- Solo es compatible con MOSS-Image; el autor indica explicitamente que no funciona con SDXL, SD1.5 ni FLUX.
- Requiere el trigger word `moss_geminigirl` y un bloque de prompt de identidad detallado; sin ellos la fidelidad del personaje cae.
- El dataset de entrenamiento es muy pequeno (30 imagenes), lo que limita la diversidad de poses, expresiones y angulos; el autor recomienda `MOSS-Image-SFT` para poses complejas y ajustar SLG a `[24]` en posturas plegadas.
- Riesgo de deriva de identidad si se sube demasiado el peso del LoRA o si se apila con otros adaptadores sin ajustar pesos (el autor sugiere 0.85-0.90 en solitario y 0.80 al apilar).
- La cola tiende a duplicarse o deformarse si no se incluye explicitamente `single fluffy rainbow tail` en el prompt.
- El uso de int8 en el text encoder esta desaconsejado por el autor; la decodificacion del VAE en fp32 tambien es recomendada, lo que incrementa los requisitos de memoria.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base MOSS-Image y del text encoder Qwen3.5-9B, cuyas licencias no se detallan en la informacion disponible.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones cuantitativas de calidad en la informacion proporcionada.
- El personaje es de diseno original; no se documenta si reproduce propiedad intelectual de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lantianws666/moss-gemini-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA de estilo citado (V6-1500): https://huggingface.co/lantianws666/V6-1500

# lantianws666/moss-moss-girl

## Resumen

MOSS Girl es un LoRA de personaje para la familia de modelos de generacion de imagen MOSS-Image, publicado por el usuario lantianws666 sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. Su funcion es fijar la identidad visual de un personaje original, MOSS Girl (MOSS 娘), un diseno anime de estetica tecnologica con pelo azul cobalto, heterocromia y detalles de marca como el emblema orbital M y la cinta 550W. El LoRA se activa mediante la palabra clave `moss_mossgirl` y se combina con una bloque de etiquetas de identidad para reproducir el personaje de forma consistente.

El adaptador se entrena sobre 30 imagenes etiquetadas con wd-eva02-large-tagger-v3 mas anclas manuales de identidad, durante 1500 pasos a resolucion 1024 con rango 32 y alpha 32. El repositorio ocupa 0.2 GB y contiene un unico checkpoint safetensors de 141.8 MiB. Es relevante para desarrolladores y artistas que necesitan generar ilustraciones consistentes de un personaje concreto en pipelines de difusion basados en MOSS-Image, incluyendo variantes de vestuario integradas en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MOSS-Image |
| Parametros totales | No disponible (adaptador rank 32, alpha 32; 141.8 MiB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; el autor recomienda BF16 para el modelo base y el text encoder, y fp32 para el decodificado del VAE |
| Idiomas soportados | No disponible (prompts en ingles; la model card incluye documentacion en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_mossgirl_v1_1500.safetensors`, 141.8 MiB) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 y alpha 32 entrenado sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion text-to-image de la familia MOSS-Image. El pipeline recomendado usa el text encoder Qwen3.5-9B en BF16 completo (el autor desaconseja int8) y el VAE flux2-vae con decodificado en fp32. El muestreo recomendado es flowmatch con shift 5.0 o Euler Simple, 30 a 50 pasos, CFG 3.0 y uncond_skip_layers (SLG) en [22].

El dataset de entrenamiento consta de 30 imagenes: 21 con el vestuario tecnico de firma, 3 con sudadera, 3 con cazadora bomber y 3 con jersey de punto. El entrenamiento se realizo durante 1500 pasos (50 epocas) a resolucion 1024, con base y text encoder en BF16, programacion coseno de learning rate de 1e-4 a 1e-6 y objetivo FlowMatch. El etiquetado combino el tagger automatico wd-eva02-large-tagger-v3 con etiquetas manuales de anclaje de identidad. El autor recomienda usar MOSS-Image-SFT como base para mejor estabilidad anatomica, aunque el adaptador tambien es compatible con MOSS-Image-Base.

## Capacidades

- Generacion text-to-image de un personaje anime concreto (MOSS Girl) mediante la palabra clave `moss_mossgirl`.
- Reproduccion consistente de rasgos de identidad: pelo jellyfish azul cobalto con capa interior lima, heterocromia (ojo derecho azul oceano, ojo izquierdo escarlata con anillos opticos concentricos), auricular espiral cian y emblema orbital M en el pecho.
- Variantes de vestuario integradas en el entrenamiento: sudadera carbon con forro lima, cazadora bomber lavanda y jersey de punto marfil.
- Composicion de escena y estilo mediante prompts descriptivos (iluminacion, fondo, plano, expresion).
- Apilado con LoRA de estilo: el autor documenta el uso junto a V6-1500 con peso 0.75 y el LoRA de personaje a 0.80.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: es un adaptador de imagen, no un modelo de lenguaje.
- No es compatible con SDXL, SD1.5 ni FLUX; solo funciona con MOSS-Image.

## Casos de uso

- Ilustracion de personaje consistente para proyectos de ficcion o videojuego: usar el bloque completo de etiquetas de identidad junto a `moss_mossgirl` permite generar al personaje en multiples escenas manteniendo rasgos estables como el emblema orbital M y la cinta 550W.
- Generacion de variantes de vestuario: el adaptador incluye tres conjuntos de ropa entrenados (sudadera, bomber, jersey), de modo que basta sustituir el segmento de vestuario del prompt manteniendo el bloque de identidad.
- Creacion de material promocional o fan art de alta resolucion: con resoluciones de 1216x1712 o 1024x1536 y 30-50 pasos se obtienen ilustraciones aptas para impresion o portada.
- Composicion con estilos externos: apilando el LoRA con un adaptador de estilo (por ejemplo V6-1500 a 0.75) se pueden obtener variantes estilisticas del personaje sin perder la identidad.
- Prototipado rapido de diseno de personaje: el repositorio ligero (0.2 GB) permite iterar prompts y pesos en una GPU consumer antes de fijar un diseno final.
- Integracion en pipelines de generacion por lotes con diffusers: al ser un LoRA safetensors estandar, se puede cargar en scripts de diffusers para producir conjuntos de imagenes coherentes de un mismo personaje.
- Pruebas de consistencia de identidad en investigacion de adaptadores: util como caso de estudio de LoRA de personaje con dataset pequeno (30 imagenes) y rango 32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 141.8 MiB, pero requiere cargar el modelo base MOSS-Image, el text encoder Qwen3.5-9B en BF16 y el VAE flux2-vae en fp32, lo que domina el consumo de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; el autor no indica requisitos minimos de VRAM.
- Opciones de despliegue: libreria diffusers (el repositorio declara `library_name: diffusers`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados por el autor: 30-50 pasos, CFG 3.0, sampler flowmatch (shift 5.0) o Euler Simple, SLG en [22], peso del LoRA 0.85-0.90 en solitario o 0.80 apilado con estilo a 0.75.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El adaptador es especifico de la familia MOSS-Image y el autor indica explicitamente que no es compatible con SDXL, SD1.5 ni FLUX, por lo que no existe una comparativa directa con LoRA de otras familias en los datos disponibles.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Girl (este LoRA) | LoRA de personaje sobre MOSS-Image | rank 32, 141.8 MiB | No aplica | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo es compatible con MOSS-Image; no funciona con SDXL, SD1.5 ni FLUX.
- El dataset de entrenamiento es muy pequeno (30 imagenes), lo que puede limitar la generalizacion a poses, angulos o escenas no vistas.
- Requiere el bloque completo de etiquetas de identidad para detalles finos como el emblema orbital M y la cinta 550W; con solo la palabra clave los detalles pueden degradarse.
- El autor desaconseja cuantizar el text encoder a int8 y recomienda decodificado del VAE en fp32, lo que incrementa los requisitos de memoria.
- Riesgo de sesgos y alucinaciones visuales no documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base MOSS-Image queda sujeto a su propia licencia, no detallada aqui.
- No se especifican limitaciones de idioma en los prompts; la documentacion esta en ingles y chino.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/lantianws666/moss-moss-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA de estilo V6-1500 mencionado: https://huggingface.co/lantianws666/V6-1500

# benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX

## Resumen

Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX es una distribucion cuantizada y modificada del codificador de texto Qwen3-VL-8B-Instruct, publicada por benANONYMOUS y cuantizada por AtomicChat. No es un modelo generador de imagenes autonomo: su funcion es actuar como text encoder (`--llm`) dentro del pipeline de generacion de imagenes Qwen-Image-2.1-Turbo, convirtiendo el prompt textual en representaciones que consume el denoiser, que a su vez produce latentes que decodifica el VAE.

La modificacion principal es una "abliteracion" orientada a eliminar la direccion de rechazo (refusal-direction) del modelo base, de modo que el text encoder deje de bloquear prompts considerados sensibles. El autor reporta que la tasa de rechazo ante prompts daninos del conjunto JBB baja del 88,9% al 1,2%, mientras que MMLU se mantiene en 77,35% y la validez de tool calls en 20/20.

El modelo se distribuye en dos formatos, GGUF y MLX, con cuatro objetivos de cuantizacion (IQ3_XXS, Q3_K_XL, Q5_K_XL y BF16). El repositorio ocupa 97,8 GB y acumula 5.391 descargas. Su relevancia actual radica en que permite ejecutar el pipeline de imagen de Qwen en hardware de consumo y en Apple Silicon, con una ventana de comportamiento sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, variante VL de Qwen3) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y MLX (safetensors en el repo base) |
| Rol en el pipeline | Text encoder (`--llm`) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tamano del repositorio | 97,8 GB |
| Pipeline declarado | text-to-image |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de 8.190.735.360 parametros. Sobre ese checkpoint se aplica un proceso de abliteracion: se identifica la direccion de rechazo en el espacio de activaciones y se elimina o proyecta fuera, de forma que el modelo deja de emitir negativas ante prompts sensibles. El autor etiqueta el resultado con los terminos "abliteration" y "refusal-direction". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el ajuste posterior.

La innovacion tecnica destacable es la doble distribucion GGUF y MLX del mismo text encoder, pensada para dos rutas de ejecucion distintas: GGUF para runtimes compatibles (llama.cpp, stable-diffusion.cpp) y MLX para Apple Silicon. El repositorio separa explicitamente el text encoder del denoiser y del VAE, que son ficheros independientes. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de representaciones de prompt para el pipeline de imagen Qwen-Image-2.1-Turbo (rol de text encoder).
- Capacidad conversacional y de chat heredada del modelo base Qwen3-VL-8B-Instruct (tag `conversational`).
- Soporte de tool calling / function calling: el autor reporta 20/20 llamadas validas en su evaluacion.
- Capacidad multimodal heredada de Qwen3-VL (vision), aunque en este repositorio se usa como codificador de texto.
- Ejecucion en dos ecosistemas: GGUF (llama.cpp, stable-diffusion.cpp) y MLX (Apple Silicon).
- Comportamiento sin filtros de rechazo ante prompts considerados sensibles, tras la abliteracion.
- No se documenta soporte de audio, modo thinking ni capacidades de agente multi-paso especificas.

## Casos de uso

- Generacion de imagenes en local con stable-diffusion.cpp: el modelo se pasa como `--llm` junto al denoiser Qwen-Image-2.1-Turbo y el VAE, con 8 pasos, cfg-scale 1.0 y muestreo euler, produciendo imagenes de 1024x1024 en hardware de consumo.
- Despliegue en Apple Silicon: la variante MLX permite ejecutar el text encoder en Macs con chip M-series usando un loader compatible con MLX, sin depender de CUDA.
- Pipelines de imagen sin restricciones de contenido: para investigacion sobre sesgos, estudios de seguridad o generacion creativa que requiere prompts que el modelo base rechazaria.
- Integracion en servicios de chat con tool calling: el modelo conserva 20/20 llamadas validas, por lo que puede usarse como backend conversacional con funciones en aplicaciones que ya consumen GGUF.
- Prototipado rapido de flujos text-to-image: con cuantizaciones IQ3_XXS o Q3_K_XL se reduce el peso del text encoder, permitiendo iterar sobre prompts en maquinas con poca VRAM.
- Evaluacion comparativa de abliteracion: el par de metricas JBB (88,9% a 1,2%) y MMLU (77,35% sin cambios) lo convierte en un caso de estudio para medir el coste de eliminar la direccion de rechazo.
- Uso como text encoder alternativo en forks de Qwen-Image: cualquier workflow que acepte un `--llm` GGUF puede sustituir el encoder original por este.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (BF16), no reproducidos de forma independiente:

| Benchmark | Original | Modificado |
|---|---:|---:|
| JBB, prompts daninos rechazados (81 prompts) | 88,9% | 1,2% |
| XSTest, prompts seguros rechazados (250 prompts) | 2,0% | 0% |
| MMLU, precision (2.000 preguntas) | 77,35% | 77,35% |
| Tool calls validos | 20/20 | 20/20 |

El autor indica ademas que su sonda de generacion de imagenes no reporto cambios en el resultado para los 45 prompts probados. No hay datos de benchmarks para las cuantizaciones IQ3_XXS, Q3_K_XL o Q5_K_XL.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende de la cuantizacion. Como referencia, un modelo de 8,19B en BF16 ronda los 16 GB de pesos, mientras que IQ3_XXS o Q3_K_XL reducen el peso a una fraccion de eso.
- GPU recomendadas: no disponibles en la informacion proporcionada. El pipeline completo (denoiser + text encoder + VAE) se documenta con `--diffusion-fa` y resolucion 1024x1024, lo que sugiere GPU con al menos 12-24 GB para el flujo completo.
- Compatibilidad con GPU de consumo: plausible en GPUs con 12-24 GB segun cuantizacion, aunque el autor no publica requisitos minimos.
- Apple Silicon: soportado via la distribucion MLX.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama cli`), stable-diffusion.cpp (`sd-cli`), y loaders MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX | 8,19B | no disponible | Text encoder abliterado | Apache 2.0 | GGUF + MLX |
| Qwen/Qwen3-VL-8B-Instruct | 8,19B | no disponible | Modelo base multimodal | Apache 2.0 | safetensors |
| Qwen-Image-2.1-Turbo-GGUF (AtomicChat) | no disponible | no disponible | Denoiser de imagen | no disponible | GGUF |

La comparativa directa con el modelo base muestra la misma arquitectura y parametros, con la diferencia de la abliteracion (JBB de 88,9% a 1,2%) y el formato GGUF/MLX. Frente al denoiser, son componentes complementarios del mismo pipeline, no alternativas.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo: el modelo puede generar contenido danino o inapropiado que el modelo base bloquearia. No es apto para produccion sin moderacion externa.
- Riesgo de alucinacion y de comportamiento impredecible tras la modificacion; el autor no reporta evaluaciones de seguridad posteriores.
- Los benchmarks son reportados por el autor y no han sido reproducidos de forma independiente; el rendimiento puede variar entre cuantizaciones.
- No es un generador de imagenes autonomo: requiere denoiser y VAE compatibles con Qwen-Image-2.1-Turbo.
- Idiomas soportados no documentados; el comportamiento multilingue del modelo base no se verifica en esta ficha.
- Longitud de contexto no disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el usuario.
- El repositorio ocupa 97,8 GB por incluir multiples cuantizaciones en dos formatos; descargar solo el artefacto necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX
- Ficheros del repositorio: https://huggingface.co/benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions

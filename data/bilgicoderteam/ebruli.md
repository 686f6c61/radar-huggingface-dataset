# bilgicoderteam/Ebruli

## Resumen
Ebruli 2.5.0 es un modelo de generacion de imagenes texto-a-imagen especializado en turco, desarrollado por BilgiCoderTeam como un adaptador LoRA sobre el modelo base abierto Tongyi-MAI/Z-Image (6 000 millones de parametros). Su objetivo principal es responder a peticiones en turco cotidiano y renderizar texto legible dentro de la imagen con los caracteres propios del turco (ı, İ, ğ, ş, ç, ö, ü), un punto debil tipico de los modelos generalistas.

Se distribuye como paquete de libreria `diffusers` (el repositorio ocupa aproximadamente 0,9 GB, mas el peso del modelo base, que se descarga aparte) y se encuentra en fase de acceso temprano ("erken-erisim"). Incluye una capa que interpreta la peticion en turco y la traduce a una descripcion en ingles antes de la generacion, ademas de parametros para controlar pasos de muestreo y guia.

Su relevancia radica en que, segun el autor, es el primer modelo abierto de generacion de imagenes entrenado especificamente para escribir texto en turco, con una tasa declarada de texto correcto letra por letra del 73 sobre 100 frente al 23 del Z-Image base en la misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Tongyi-MAI/Z-Image; tuberia de difusion texto-a-imagen en `diffusers` |
| Parametros totales | 6 000 millones (modelo base Z-Image; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica contexto de tokens) |
| Tipos de cuantizacion | bf16 (requiere GPU NVIDIA con soporte bf16: RTX 30 o superior, L4, A100); no se documentan otras cuantizaciones |
| Idiomas soportados | turco (tr) y ingles (en) |
| Licencia | ebruli-topluluk-lisansi-1.0 (licencia de comunidad de Ebruli; uso no comercial segun la tabla comparativa de la model card) |
| Formato de pesos | pesos en formato `diffusers` (repositorio `diffusers`; tamaño del repo 0,9 GB); no se declara safetensors ni GGUF explicitamente |

## Arquitectura y entrenamiento
Ebruli es un adaptador LoRA (`base_model_relation: adapter`) montado sobre Tongyi-MAI/Z-Image, un modelo de difusion texto-a-imagen de 6 000 millones de parametros. El pipeline propio (`ebruli_pipeline.Ebruli`) incluye un paso previo que interpreta la instruccion en turco y la convierte en una descripcion en ingles con los fragmentos de texto a renderizar entre comillas, gestionando automaticamente los caracteres turcos; este paso puede desactivarse con la opcion `yorumla=False` si se proporciona directamente una descripcion en ingles.

Los valores por defecto documentados son 1024 x 1024 pixeles (16 px de lado multiplo; 896 x 1152 para formato vertical), 30 pasos de muestreo, guia de condicionamiento de 4,0 y un parametro `uzak` para indicar elementos que no se desean en la imagen. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO. Tampoco se describen innovaciones como decodificacion especulativa o attention lineal.

## Capacidades
- Generacion de imagenes texto-a-imagen a partir de peticiones libres en turco, con interpretacion automatica de la instruccion y traduccion a descripcion en ingles.
- Renderizacion de texto dentro de la imagen en caracteres turcos (ı, İ, ğ, ş, ç, ö, ü); el texto a dibujar se indica entre comillas dobles dentro de la peticion.
- Control de elementos indeseados mediante el parametro `uzak`.
- Generacion en resoluciones configurables multiplos de 16 (por ejemplo, 1024 x 1024 o 896 x 1152 en vertical).
- Ajuste de pasos de muestreo (20 para mayor velocidad, 30 por defecto para mejor fidelidad de texto) y de guia de condicionamiento.
- Uso directo del adaptador LoRA con `diffusers` y `ZImagePipeline` (sin la capa de interpretacion del turco).
- Capacidades de vision, audio, tool calling o razonamiento multi-paso: no disponibles en este modelo.

## Casos de uso
- Rotulacion y carteleria en turco: generar carteles, letreros y senalizacion con texto correcto en caracteres turcos (por ejemplo, una placa con "Işıklar Lokantası") usando la peticion en turco entre comillas.
- Material editorial y turistico: ilustracion de portadas, articulos o guias con titulos en turco integrados en la imagen, ahorrando un paso posterior de edicion y colocacion de texto.
- Prototipado de producto y packaging: propuestas visuales de etiquetas para productos locales (alimentos, ceramica, artesania) con marcas y descriptores en turco.
- Educacion y material didactico: generacion de laminas y ejercicios con frases en turco impresas correctamente (por ejemplo, refranes o definiciones) para clases de idioma o primaria.
- Marketing local y redes sociales: creacion rapida de publicaciones para comercios y pymes turcas a partir de una sola frase en turco, sin necesidad de describir la escena en ingles.
- Aplicaciones de diseno integradas: instalacion del LoRA dentro de pipelines `diffusers` para automatizar variantes de imagenes en herramientas de diseno; validar el texto renderizado con un OCR antes de publicar.
- Exploracion e investigacion: punto de partida para estudiar la generacion de texto multilingue en modelos de difusion y comparar el rendimiento de LoRA especializados frente al modelo base.

## Benchmarks y rendimiento
Segun la model card, se evaluo la correccion letra por letra del texto turco generado. Las cifras se refieren a la tasa de acierto sobre 100 peticiones con el mismo prompt en ingles, texto en turco, 30 pasos, contadas por un modelo lector de texto (lo que el autor advierte podria resultar ligeramente optimista). El autor indica que su sistema completo con relectura y reintento alcanza 92, pero ese paso de lectura no esta incluido en el paquete.

| Metrica | Z-Image base (una generacion) | Ebruli 2.5.0 (una generacion) |
|---|---:|---:|
| Texto correcto letra por letra | 23 / 100 | 73 / 100 |
| Caracter `ı` correcto (prueba aparte de 90 peticiones) | 39 | 92 |
| Caracter `ğ` correcto (prueba aparte de 90 peticiones) | 78 | 98 |

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP, etc.) en la informacion disponible. Las cifras de `ı` y `ğ` provienen de un conjunto de 90 peticiones parcialmente usado en la seleccion de version, lo cual el propio autor advierte que puede ser optimista.

## Requisitos de hardware
- VRAM medida: 25 GB de pico en tarjetas con 30 GB o mas a 1024 px y 30 pasos (medido en L40S, latencia de 25 s).
- Modo de memoria reducida automatico: 13 GB de pico cuando la tarjeta no cabe entera (carga fragmentada secuencial), con 38 s por imagen en L40S.
- GPU recomendadas: RTX 30 o superior, L4 y A100, siempre con soporte bf16. La T4 gratuita de Colab no funciona con el codigo proporcionado.
- Impacto adicional: la primera ejecucion descarga el modelo base Z-Image, aproximadamente 20 GB.
- Despliegue: la model card proporciona un pipeline propio en `diffusers` (`ebruli_pipeline.Ebruli`) y un ejemplo alternativo con `ZImagePipeline` para el LoRA directo. No se mencionan soporte para vLLM, llama.cpp, Ollama, TGI u otros motores.
- Latencia y throughput: solo se reporta la latencia en L40S anterior; no se publica throughput por minuto ni mediciones en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Idiomas de la peticion | Entrenamiento para texto turco | Resolucion | Tamaño | Licencia |
|---|---|---|---|---|---|
| **Ebruli 2.5.0** (BilgiCoderTeam) | turco e ingles | Si (73 / 100) | 1024 px | 6 000 M | ebruli-topluluk-lisansi-1.0 (uso no comercial) |
| BAAR5-IMG (aixk) | turco entre 20 idiomas | No se indica | 512 px | 335 M | uso no comercial |
| AltDiffusion-m18 (BAAI) | turco entre 18 idiomas | No se indica | 512 px | Stable Diffusion 2.1 | no indicada en la ficha |
| Turke Mini Gorsel Uretici (zoaosoa/nekun) | No (frase fija) | No | 128 px | ~3 M | CC BY-NC 4.0 |
| T-Shirt LoRA (halilugur) | Ejemplos en ingles | No se indica | 1024 px | LoRA sobre Z-Image-Turbo | Apache 2.0 |
| MertLens (mertturedu) | No verificable | No verificable | no disponible | Z-Image-Turbo y FLUX.2 klein | Apache 2.0 |

El autor indica que no se encontraron modelos abiertos comparables entrenados especificamente para escribir texto en turco. No se han medido servicios generalistas (ChatGPT, Gemini, Midjourney) frente a Ebruli, por lo que no hay comparativa numerica frente a ellos.

## Limitaciones y advertencias
- Version de acceso temprano ("erken-erisim") con fallos reconocidos por el autor; no apta para produccion sin validacion.
- Tasa de texto correcto del 73 / 100 en prueba unica: aproximadamente 1 de cada 4 imagenes tendra al menos una letra incorrecta; el autor sugiere reintentar con otra semilla (`seed`).
- El paso de relectura y reintento que elevaria la tasa al 92 no esta incluido en el paquete publicado.
- Las evaluaciones de `ı` y `ğ` usan un conjunto parcialmente visto durante la seleccion de version, por lo que pueden ser optimistas.
- Requiere GPU NVIDIA con bf16 (no funciona con T4); descarga inicial de ~20 GB y pico de 13-25 GB de VRAM.
- Licencia "ebruli-topluluk-lisansi-1.0": uso no comercial segun la tabla comparativa; revisar el archivo LICENSE.md para el detalle y la dependencia de la licencia del modelo base Z-Image.
- El metodo de generacion de texto integra la instruccion en turco; al usar solo el LoRA con `ZImagePipeline` la interpretacion del turco no esta disponible y hay que escribir una descripcion en ingles detallada.
- Idiomas limitados a turco e ingles; no se documentan sesgos ni riesgos de alucinacion especificos, aunque al ser un modelo de difusion puede producir contenido visual incorrecto o inesperado.
- No se documenta soporte para cuantizaciones GGUF/INT4, por lo que no cabe en GPU de consumo de forma directa segun la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bilgicoderteam/Ebruli
- Foro de discusion y feedback: https://huggingface.co/bilgicoderteam/Ebruli/discussions
- Sitio web del proyecto: https://ebruli.art
- Repositorio GitHub: https://github.com/zynordev/Ebruli
- Documentacion del test de texto turco: https://github.com/zynordev/Ebruli/blob/main/docs/turkce-yazi-testi.md
- Modelo base Z-Image (Tongyi-MAI): https://huggingface.co/Tongyi-MAI/Z-Image
- Contacto indicado en la model card: iletisim@bilgicoderteam.tr
- Web del autor: https://bilgicoderteam.tr

# abbuibuibui/Kasumi-Lora

## Resumen

Kasumi-Lora es un LoRA de personaje no oficial para Kasumi, personaje de la serie *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*, entrenado sobre el modelo base AutismMix Pony (una variante de Stable Diffusion XL orientada a un estilo de ilustracion concreto). Lo publica el usuario abbuibuibui en Hugging Face bajo la libreria diffusers. El repositorio contiene exclusivamente la rama AutismMix Pony, con los pesos en la carpeta `autism_pony/`.

El problema que resuelve es la reproduccion fiel de un personaje concreto en generacion de imagenes mediante difusion: el LoRA introduce en el modelo base la identidad visual del personaje (pelo largo negro, adorno rosa en el pelo, ojos marrones) sin necesidad de reentrenar el modelo completo. Es relevante para quienes generan fan art o contenido derivado dentro del ecosistema Pony/AutismMix, aunque su utilidad es muy acotada y no tiene aplicaciones de texto, codigo o agentes.

El archivo recomendado por el autor es `kasumi-000006.safetensors` (epoch 6, E6), con un tamano de 456.495.276 bytes y rango 64 / alpha 32. El repositorio ocupa 3,2 GB en total, lo que incluye las siete epocas y las imagenes de muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (linea AutismMix Pony) |
| Parametros totales | No disponible (LoRA con rango 64 / alpha 32) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (etiquetas y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

Datos adicionales relevantes: el repositorio esta etiquetado con `diffusers`, `sdxl`, `lora`, `pony`, `character`, `bofuri` y `kasumi`. El archivo recomendado, `kasumi-000006.safetensors`, tiene SHA-256 `152e066cec65c881bb9b82bea11b261f0eadb1a31f05fd07906012d77b99fc41`.

## Arquitectura y entrenamiento

No se trata de un transformer de lenguaje sino de un adaptador LoRA de rango bajo aplicado sobre SDXL en la variante AutismMix Pony. El LoRA se define con rango 64 y alpha 32, lo que modula la intensidad y la capacidad de ajuste sobre las capas de atencion del modelo de difusion base.

El entrenamiento se realizo con 55 imagenes fijas, 7 epocas, repeticiones 3 y un total de 385 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural; la identidad se describe mediante la frase "long black hair, pink hair ornament, brown eyes", sin token especifico de vestuario: la ropa se describe en el prompt. Existen siete checkpoints (E1 a E6 numerados y el archivo sin numerar `kasumi.safetensors` que corresponde a E7, no recomendado). No se detalla el dataset de origen, el metodo de regularizacion ni si se aplico algun tipo de fine-tuning adicional. Las imagenes de muestra del autor se generaron con AutismMix Confetti a 832x1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de personaje con difusion sobre modelos SDXL de la linea Pony/AutismMix.
- Reproduccion de la identidad visual de Kasumi (pelo largo negro, adorno rosa en el pelo, ojos marrones).
- Control de vestuario y escena mediante prompts en lenguaje natural, sin token de outfit.
- Soporte de prompts negativos para excluir atributos no deseados (otros colores de pelo, ojos, genero de personajes, etc.).
- Compatibilidad con el ecosistema diffusers/Stable Diffusion WebUI en formato safetensors.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion de fan art de Kasumi: el LoRA se aplica sobre AutismMix Pony o AutismMix Confetti para producir ilustraciones del personaje en distintas poses y escenarios manteniendo la identidad visual.
- Creacion de imagenes de vestuario alternativo: al no existir token de outfit, se puede describir ropa en el prompt (kimono rosa, hakama, atuendos modernos) sin perder los rasgos faciales del personaje.
- Produccion de material para comunidades de fans y contenido derivado no comercial, respetando la licencia CreativeML OpenRAIL-M y los derechos sobre la obra original.
- Iteracion creativa en flujos de trabajo con ControlNet, inpainting o img2img, usando el LoRA como capa de identidad sobre las tecnicas de control del modelo base.
- Comparacion de estilos entre variantes de AutismMix Pony y AutismMix Confetti: las muestras del autor indican que el LoRA se comporta sobre ambos.
- Base para fine-tuning adicional: al ser un LoRA ligero (456 MB el checkpoint recomendado), se puede combinar con otros LoRAs o ajustar la intensidad sin reentrenar el modelo base.
- Evaluacion de tecnicas de entrenamiento de LoRA de personaje con datasets pequenos (55 imagenes, 7 epocas, rango 64) como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo incluye una imagen de muestra de E6 a 832x1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, sin matriz completa de evaluacion.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. Como referencia generica de SDXL, el modelo base requiere del orden de 8-10 GB en fp16 y algo menos con cuantizacion, pero no se aportan datos especificos del LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (libreria declarada), y por formato safetensors los entornos habituales de Stable Diffusion WebUI/Automatic1111 y ComfyUI, aunque no se documentan explicitamente en la ficha del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abbuibuibui/Kasumi-Lora | LoRA de personaje | AutismMix Pony (SDXL) | No aplica | creativeml-openrail-m | Hugging Face, 0 descargas al momento de la ficha |
| Otros LoRAs de personaje en Pony/AutismMix | LoRA de personaje | SDXL Pony | No aplica | Variable (habitualmente CreativeML OpenRAIL-M) | Amplia en Hugging Face y Civitai; cifras no disponibles |
| Modelos base SDXL | Modelo completo | SDXL | No aplica | CreativeML OpenRAIL-M | Amplia |
| AutismMix Pony / Confetti | Checkpoint base | SDXL | No aplica | CreativeML OpenRAIL-M | Comunitario; no verificado en esta ficha |

No se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: los derechos sobre Kasumi y *BOFURI* pertenecen a sus titulares; el LoRA es un producto hecho por fans.
- Solo contiene la rama AutismMix Pony; el autor advierte explicitamente de que no debe cargarse en Illustrious ni en MOSS. WAI/Illustrious y MOSS-Image estan previstos en el futuro pero no disponibles.
- El archivo `autism_pony/kasumi.safetensors` corresponde a E7 y no es el recomendado; el autor indica usar E6 @ 1.0.
- Dataset muy pequeno (55 imagenes): puede haber sesgo hacia las poses, angulos e iluminacion del material de entrenamiento y riesgo de sobreajuste.
- El LoRA no define token de vestuario: es necesario describir la ropa en el prompt, lo que reduce la reproducibilidad de atuendos concretos.
- Al ser un modelo de difusion, no tiene capacidades de razonamiento, texto, codigo ni agentes; no debe evaluarse con benchmarks de LLM.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable, pero el contenido generado con personajes con copyright puede tener limitaciones adicionales.
- No hay descargas ni likes registrados en el momento de la ficha; no existe validacion independiente de la calidad del LoRA.
- Riesgo de alucinacion en el sentido de generacion de detalles anatomicos o de vestuario inconsistentes, inherente a los modelos de difusion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/Kasumi-Lora
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- Carpeta de pesos: `autism_pony/`
- Imagenes de muestra: `./showcase_autism_pony/` dentro del repositorio
- No se proporcionan papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.

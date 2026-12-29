# abbuibuibui/Sally-Lora

## Resumen

Sally-Lora es un LoRA de personaje no oficial para SDXL que representa a Sally, protagonista de la serie *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*. Lo publica el usuario abbuibuibui en Hugging Face como derivado hecho por fans, sin relacion con los titulares de derechos de la obra original.

El adaptador esta entrenado sobre la variante de modelos AutismMix Pony, una rama de modelos Pony para SDXL, y las imagenes de muestra se generaron con AutismMix Confetti. El repositorio ocupa 3,2 GB e incluye los pesos de las epocas E1 a E7 dentro de la carpeta `autism_pony/`, aunque la version recomendada es la E6.

Su interes actual es acotado: se trata de un LoRA de personaje de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para generar ilustraciones consistentes del personaje con una receta de prompt documentada y un conjunto de siete checkpoints para ajustar la intensidad del estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (base Pony / AutismMix Pony), libreria diffusers |
| Parametros totales | No disponible (rank 64, alpha 32 en el adaptador LoRA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (etiquetas de la ficha; los prompts y captions estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`); el archivo E6 ocupa 456.495.084 bytes |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de tipo diffusers aplicado sobre un modelo base SDXL de la familia Pony (linea AutismMix Pony). No modifica la arquitectura del modelo base: inyecta matrices de bajo rango en las capas de atencion, con rank 64 y alpha 32. La rama publicada es unicamente la de AutismMix Pony; la model card indica que los archivos de WAI/Illustrious y MOSS-Image se publicaran mas adelante en la raiz y en `moss/`, respectivamente, y advierte de que los pesos actuales no deben cargarse sobre Illustrious ni sobre MOSS.

El entrenamiento se hizo con 54 imagenes fijas, 3 repeticiones por imagen, 7 epocas y 364 pasos de optimizador. Las leyendas (captions) estan en prose natural, sin token de vestuario separado: la ropa se describe en el prompt. La identidad se fija mediante la frase "brown hair, white hair ribbons, brown eyes". El repositorio incluye los checkpoints `sally-000001.safetensors` a `sally-000006.safetensors` (epocas E1 a E6) y un `sally.safetensors` sin numerar que corresponde a E7 y no es el archivo recomendado. La version recomendada es E6 al 1.0, con SHA-256 `1de1b5cea703cdeb9433c4ce9aa3d0e22ebc855cc0206c14d081bfb20e25c2dd`.

## Capacidades

- Generacion de imagenes de personaje (Sally de BOFURI) dentro de un pipeline de difusion SDXL/Pony.
- Consistencia de rasgos faciales y de color: pelo marron, cintas blancas para el pelo, ojos marrones.
- Composicion de escenas variadas segun los ejemplos publicados: plano medio, primer plano del rostro, mirada de lado, plano de cuerpo entero con cielo, abrigo blanco, bufanda azul.
- Control de expresion: se pueden omitir los ojos en el prompt para generar ojos cerrados (la model card indica que en ese caso se omite el color de ojos).
- Soporte de prompt negativo especifico para excluir estilos de Pony/furry y evitar confundir rasgos con otros personajes (lista negativa de colores de pelo y ojos).
- No hay capacidades de texto, codigo, tool calling, agentes ni razonamiento; es un modelo generativo visual.

## Casos de uso

- Ilustracion de fan art consistente: el LoRA reproduce un personaje concreto con una receta documentada (prompt de activacion mas descripcion de vestuario), util para mantener continuidad entre varias imagenes de una misma serie.
- Creacion de hojas de personaje para proyectos derivados de fans: planos de cara, cuerpo entero y ropa alternativa con el mismo modelo y seed fija.
- Generacion de portadas o banners para micrositios y blogs de la obra: el pipeline SDXL funciona en hardware de consumo moderado.
- Edicion de escenas de ficcion: composicion de planos con bufanda, abrigo u otros atuendos descritos en el prompt, sin token de vestuario adicional.
- Prototipado de contenido para comunidad: imagenes de muestra como las incluidas en el repositorio, con receta de `832x1216`, Euler a, 24 pasos, CFG 6 y CLIP skip 2.
- Como punto de partida para fusionar con otros LoRA de la misma familia Pony, siempre que se respete el rango y la carga especifica sobre AutismMix Pony.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta los parametros de generacion de las imagenes de muestra (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y los datos de entrenamiento; no hay evaluaciones cuantitativas, FID, CLIP score ni comparaciones medidas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un LoRA sobre SDXL, requiere el modelo base SDXL completo ademas de los 456.495.084 bytes del archivo E6.
- GPU recomendadas: no especificadas; el modelo base Pony/AutismMix es un difusor SDXL, opcionalmente ejecutable en GPU de consumo con cuantizacion del base.
- Cabe en GPU de consumo: no se indica en la model card; el adaptador pesa menos de 0,5 GB, pero la inferencia depende del modelo SDXL completo.
- Opciones de despliegue: libreria `diffusers` (según los metadatos de la ficha); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un difusor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abbuibuibui/Sally-Lora | LoRA de personaje | AutismMix Pony (SDXL) | rank 64 / alpha 32 | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas |
| Hallazgos de LoRA de personajes Pony en Hugging Face | LoRA de personaje | Pony SDXL | no disponible | no aplica | creativeml-openrail-m (tipica) | publico |
| LoRA SDXL genericos de personajes anime | LoRA de personaje | SDXL | no disponible | no aplica | CreativeML OpenRAIL-M | publico |

No se han aportado datos comparativos especificos de estos modelos en la informacion disponible; la comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Repositorio recien creado con 0 descargas y 0 likes; no hay validacion de la comunidad ni evaluaciones independientes.
- Los pesos publicados solo son validos sobre AutismMix Pony; la model card advierte expresamente de no cargarlos sobre Illustrious ni sobre MOSS.
- Es una obra derivada hecha por fans, no oficial; los derechos del personaje y de la obra original siguen siendo de sus titulares.
- El archivo `autism_pony/sally.safetensors` sin numerar corresponde a E7 y no es el recomendado; usarlo de forma inadvertida cambia el resultado.
- Los captions estan en prose natural y no hay token de vestuario; la calidad depende de describir la ropa en el prompt.
- La licencia CreativeML OpenRAIL-M incluye restricciones de uso (no uso comercial sin condiciones y prohibicion de usos ilicitos o discriminatorios); conviene revisar los terminos antes de uso en produccion.
- El idioma de los prompts y captions es ingles; las etiquetas "zh" se refieren a la documentacion (README_zh.md), no a capacidades de generacion de texto.
- Riesgo de deriva de identidad y de sesgo estetico propio del modelo base Pony, no medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Sally-Lora
- README en chino: https://huggingface.co/abbuibuibui/Sally-Lora/blob/main/README_zh.md
- Archivo recomendado (E6): https://huggingface.co/abbuibuibui/Sally-Lora/blob/main/autism_pony/sally-000006.safetensors
- Carpeta de pesos: https://huggingface.co/abbuibuibui/Sally-Lora/tree/main/autism_pony
- Imagenes de muestra: https://huggingface.co/abbuibuibui/Sally-Lora/tree/main/showcase_autism_pony
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.

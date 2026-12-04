# maxbeettww/meme-swap-siglip2-lora

## Resumen

meme-swap-siglip2-lora es un adaptador LoRA desarrollado por maxbeettww como proyecto de curso, construido sobre el modelo de vision-lenguaje SigLIP2 de Google (variante base-patch16-224). No es un modelo generativo, sino un sistema de recuperacion (retrieval) especializado en memes de tipo image-macro: su objetivo es separar, dentro del espacio de embeddings, la "plantilla" visual del meme (la imagen base, como Drake o Two Buttons) del "topico" del que trata el texto (escuela, trabajo, gaming, etc.).

La innovacion principal es un esquema de desenredo (disentanglement) en dos subespacios: `z_template` se deriva solo de la imagen y `z_topic` de imagen mas texto. Esto permite consultas de "intercambio" que combinan la plantilla de un meme A con el topico de un meme B, algo que los embeddings crudos de SigLIP2 no logran de forma fiable.

Es relevante ahora por su enfoque practico en busqueda semantica multimodal con etiquetas generadas automaticamente, y porque demuestra que un adaptador LoRA pequeno (r=16) sobre un encoder congelado puede mejorar drasticamente tareas de recuperacion especificas sin reentrenar el modelo base. El proyecto esta claramente acotado: 28 plantillas, 10 topicos y uso declarado solo para entretenimiento y aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 base (transformer vision-lenguaje) + adaptador LoRA (r=16) en `q_proj`/`v_proj` de ambos transformers + tres cabezas lineales (768 -> 128) |
| Parametros totales | no disponible (adaptador LoRA r=16 sobre SigLIP2-base; el modelo base tiene ~375M de parametros, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagenes y texto con ventana fija de SigLIP2; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos PEFT en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y `heads.pt` (PyTorch) |

## Arquitectura y entrenamiento

El sistema parte de google/siglip2-base-patch16-224, un encoder vision-lenguaje de tipo dual-tower con patch size 16 y resolucion 224. Sobre el se aplica un adaptador LoRA de rango 16 en las proyecciones `q_proj` y `v_proj` de ambos transformers (vision y texto), manteniendo el resto del modelo base congelado. A la salida se anaden tres cabezas lineales que proyectan de 768 a 128 dimensiones para producir los subespacios `z_template` y `z_topic`, mas un parametro `beta`.

El entrenamiento se realizo sobre aproximadamente 2.200 memes de 28 plantillas extraidas de ImgFlip575K. Las etiquetas de topico y las frases de escena fueron generadas automaticamente por un modelo de lenguaje (Claude) a partir del texto del caption y verificadas manualmente en una muestra (89% de concordancia sobre 100 casos). Se filtraron captions politicos, de odio y NSFW, aunque el autor advierte que el filtro no es perfecto. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO, algo esperable al tratarse de un encoder de recuperacion y no de un modelo generativo.

La innovacion tecnica es el esquema de desenredo: una consulta de intercambio `alpha * z_template(A) (+) (1 - alpha) * z_topic(B)` permite recuperar memes con la plantilla de A y el topico de B. Existe una variante `v2` con soporte para consultas en chino.

## Capacidades

- Recuperacion multimodal texto-imagen: proyecta una consulta de texto libre (en ingles, o chino en `v2`) al espacio `z_topic` para buscar memes por tematica.
- Clasificacion y recuperacion de plantillas: identifica la imagen base del meme a partir unicamente de la imagen (`z_template`).
- Recuperacion por intercambio (swap): combina plantilla de un meme y topico de otro mediante interpolacion ponderada por `alpha`.
- Desenredo de factores: separa el contenido visual estructural (plantilla) del contenido semantico textual (topico).
- Capacidades multilingues: ingles y chino (chino solo en la carpeta `v2`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un sistema de embeddings y recuperacion.

## Casos de uso

- Busqueda semantica de memes por tematica: dado un texto como "examenes finales", recuperar memes cuyo caption trate ese topico, usando el espacio `z_topic` con una tasa de acierto R@5 del 92,4% en el conjunto de test.
- Clasificacion automatica de plantillas: etiquetar un corpus de memes por imagen base (Drake, Two Buttons, etc.) con una R@5 del 100% sobre las 28 plantillas vistas, util para organizar librerias.
- Generacion asistida de memes: recuperar la plantilla adecuada para un topico dado y combinarla con el caption, acelerando flujos de creacion de contenido.
- Sistemas de recomendacion de memes: usar el espacio `z_topic` para sugerir memes tematicamente afines a un usuario, con una precision P@5 del 80,4%.
- Investigacion en desenredo de representaciones: el esquema template/topico sirve como caso de estudio reproducible para experimentos de disentanglement multimodal con LoRA.
- Filtrado y moderacion de contenido: el pipeline de filtrado de captions politicos, de odio y NSFW puede adaptarse como componente de un sistema de moderacion, aunque con las cautelas del autor.
- Recuperacion cross-lingue: la variante `v2` permite consultas en chino sobre un corpus de memes en ingles (R@5 del 74,5%), util en plataformas multilingues.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado (623 memes, 28 plantillas), segun `results.json`:

| Sistema | topic R@5 (cross-template) | topic P@5 | template R@5 | text->image R@5 (en) | text->image R@5 (zh) | swap success (image B) | swap success (text B) |
|---|---|---|---|---|---|---|---|
| raw_image | 85,9% | 44,3% | 99,8% | 89,7% | 57,6% | 12,7% | 27,0% |
| raw_image_plus_text | 88,5% | 55,5% | 94,2% | 86,8% | 49,8% | 8,7% | 13,3% |
| v1 | 92,4% | 80,4% | 100,0% | 91,2% | 53,8% | 76,0% | 68,7% |
| v2 | 92,0% | 80,3% | 100,0% | 92,6% | 74,5% | 77,3% | 60,3% |
| v1_image_only | 87,4% | 71,6% | 100,0% | 86,2% | 45,7% | 66,0% | 61,3% |
| v1b | 93,3% | 80,0% | 100,0% | 93,6% | 60,4% | 74,3% | 65,3% |

El exito de intercambio se mide como el resultado top-1 que tiene la plantilla de A y el topico de B, sobre 300 pares aleatorios. "raw" corresponde a los embeddings de imagen de SigLIP2 sin modificar.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es minimo (repo de 0,0 GB), pero la inferencia requiere cargar el modelo base SigLIP2-base-patch16-224 completo, que ocupa aproximadamente 1,5 GB en fp16 (estimacion basada en el tamano tipico de un encoder base; no confirmada en la informacion).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para el modelo base en fp16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido tamano del encoder base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor proporciona un repositorio de GitHub con una clase `MemeSwap` para cargar el adaptador y las cabezas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meme-swap-siglip2-lora | Adaptador LoRA r=16 sobre SigLIP2-base | no disponible | Recuperacion de memes con desenredo | apache-2.0 | Hugging Face + GitHub |
| google/siglip2-base-patch16-224 (base) | ~375M (no confirmado) | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| CLIP (OpenAI) | ~150M-400M segun variante | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de terceros para una comparativa cuantitativa directa con alternativas de la misma tarea especifica (recuperacion de memes con desenredo), por lo que la comparacion se limita a la categoria y al modelo base.

## Limitaciones y advertencias

- Solo funciona con memes de tipo plantilla de las 28 plantillas vistas durante el entrenamiento; no generaliza a plantillas nuevas.
- Solo reconoce 10 topicos gruesos; la granularidad tematica es limitada.
- Las etiquetas de topico fueron generadas automaticamente por un modelo de lenguaje, con solo un 89% de concordancia en la verificacion manual, lo que introduce ruido en el entrenamiento y en la evaluacion.
- El filtro de contenido politico, de odio y NSFW no es perfecto; pueden persistir sesgos en los datos.
- Las imagenes de los memes estan protegidas por derechos de autor de sus creadores y no se distribuyen en el repositorio.
- El autor declara el modelo "solo para entretenimiento y aprendizaje"; no se recomienda para produccion sin validacion adicional.
- Soporte limitado de idiomas: ingles y chino (este ultimo solo en `v2`); el rendimiento en chino es notablemente inferior (R@5 del 74,5% frente al 92,6% en ingles).
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de recuperaciones irrelevantes fuera de la distribucion de entrenamiento.
- La licencia apache-2.0 se aplica al adaptador; conviene verificar la licencia del modelo base SigLIP2 para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/maxbeettww/meme-swap-siglip2-lora
- Repositorio de codigo: https://github.com/Heng1222/advanced-innovative-tech-final
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset de origen (ImgFlip575K): no disponible en la informacion proporcionada

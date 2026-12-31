# armstrong64/Voidspark-26B-A4B

## Resumen

Voidspark-26B-A4B es un modelo de lenguaje de la familia Gemma 4 (arquitectura Mixture-of-Experts con 26B de parámetros totales y aproximadamente 4B activos, segun la nomenclatura del identificador) publicado por el usuario armstrong64 en Hugging Face. No es un entrenamiento desde cero, sino un merge de cinco derivados de Gemma 4 26B-A4B orientados a escritura creativa y roleplay: Wicked-Stuff, Gemma-4-Irrlicht-Untied, Orion, Fenrir-X y Kitchoon.

El objetivo declarado del autor es combinar voces narrativas mas atrevidas y espontaneas con anclas mas disciplinadas, de modo que se compensen entre si. El merge se realiza con el metodo Karcher Mean sobre la hiperesfera unitaria con pesos iguales del 20% por modelo, y se preserva de forma especifica la cabeza de salida no atada (untied output head) del modelo Irrlicht, que es el unico de los cinco padres con `lm_head.weight` entrenado por separado.

Su relevancia practica es acotada pero clara: ofrece un punto de partida ya fusionado y con cuantizaciones listas (GGUF y NVFP4-F8) para equipos que quieran un modelo conversacional de 26B con capacidad de vision y despliegue en GPU de consumo, sin tener que replicar el proceso de merge. El pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts de la familia Gemma 4, con cabeza de salida no atada y torre de vision |
| Parametros totales | 26B (segun el identificador del modelo; recuento de parametros no verificado) |
| Parametros activos | aproximadamente 4B (segun el identificador A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: tres variantes propias (18,24 GB, 15,75 GB y 14,20 GB) con Q8_0 fijado en embeddings, cabeza de salida, atencion y MLPs densos compartidos; lineup completo adicional con imatrix de Bartowski; pack NVFP4-F8 (17,16 GiB) con expertos enrutados en NVFP4, atencion y MLP compartido en FP8, torre de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 53,1 GB), GGUF y NVFP4-F8 (packs de terceros) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 en su variante 26B-A4B, que combina capas de atencion, routers, MLPs densos compartidos y expertos MoE enrutados, e incluye ademas una torre de vision que justifica el pipeline image-text-to-text. No hay entrenamiento adicional sobre el merge: todas las capacidades provienen de los cinco modelos padres.

El cuerpo del modelo se fusiono en FP32 con el metodo Karcher Mean (referencia arXiv:2603.04972) sobre la hiperesfera unitaria, con pesos iguales del 20% para cada uno de los cinco modelos, y posteriormente se convirtio a bfloat16. La cabeza `lm_head.weight` se trato de forma diferenciada mediante injerto residual alineado: solo Irrlicht tenia una cabeza desatada entrenada por separado, y el autor la mantuvo a aproximadamente el 85% de fuerza para preservar su efecto sobre la adherencia de personaje, frente al 20% que le corresponderia en el promedio uniforme. Segun la model card, el autor inspecciono los pesos y encontro que Wicked-Stuff, Irrlicht, Orion y Fenrir-X comparten embeddings de entrada identicos bit a bit; esa parte del texto queda truncada en la informacion disponible.

Los cinco modelos padres cumplen funciones complementarias segun la model card: Irrlicht como base de roleplay fiable y con criterio de personaje; Orion como segundo backbone con prosa vivida; Wicked-Stuff como aporte de contenido sin inhibiciones y mayor temperatura; Kitchoon como fuente de espontaneidad y sensacion de conversacion natural; y Fenrir-X como contrapeso de rigor y profundidad de razonamiento.

## Capacidades

- Generacion de texto conversacional con orientacion a roleplay, ficcion y escritura creativa.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text, con torre de vision presente en el pack NVFP4-F8).
- Mantenimiento de personaje y consistencia de caracterizacion, reforzado por la cabeza de salida no atada heredada de Irrlicht.
- Prosa estilizada, con voces narrativas variadas en tono y registro segun el prompt.
- Razonamiento y seguimiento de detalles, aportado principalmente por Fenrir-X dentro del blend.
- Soporte de tool calling / function calling: no disponible como capacidad documentada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingues: no disponibles (idiomas no declarados en la ficha).
- Capacidades especiales: no se documentan modo de razonamiento explicito, audio ni otras modalidades distintas de vision.

## Casos de uso

- Escritura creativa asistida y generacion de ficcion larga: el modelo esta disenado para prosa vivida y consistente de personaje, por lo que encaja en herramientas de redaccion narrativa o generacion de borradores de novela y guion.
- Personajes conversacionales persistentes en aplicaciones de entretenimiento: la cabeza no atada preservada a 85% de fuerza ayuda a que el personaje mantenga tension y personalidad en lugar de derivar hacia la complacencia, algo critico en bots de rol mantenidos durante muchas sesiones.
- Prototipado de narrativa interactiva y videojuegos textuales: con temperatura 0,8-1,0, min-p 0,05 y top-k 64 recomendados, el blend produce respuestas mas espontaneas que un Gemma base, util para dialogos ramificados no guionizados.
- Investigacion en tecnicas de merge de modelos: al documentar el metodo Karcher Mean y el injerto residual de la cabeza de salida, sirve como caso reproducible para estudiar fusion de MoE y preservacion de componentes no atados.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones GGUF desde 14,20 GB y el pack NVFP4-F8 de 17,16 GiB permiten ejecutar un modelo de 26B totales en equipos con 16-24 GB de VRAM, para tareas de generacion creativa sin requisitos de servidor.
- Evaluacion comparativa de cuantizaciones: al existir tres variantes GGUF propias con Hessian refinement y DKL, mas el lineup imatrix de Bartowski, se pueden medir diferencias de calidad y velocidad entre esquemas de cuantizacion sobre el mismo modelo.
- Generacion multimodal basica de descripcion y dialogo sobre imagenes: el pipeline image-text-to-text y la torre de vision permiten escenarios donde el personaje comenta o reacciona a imagenes aportadas por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas comparativas.

## Requisitos de hardware

- VRAM estimada: el repo completo en safetensors ocupa 53,1 GB, lo que corresponde a pesos en bfloat16 y requiere del orden de 60 GB de VRAM para inferencia sin cuantizar. Con las variantes GGUF de 14,20 GB, 15,75 GB y 18,24 GB, el requisito baja a una horquilla aproximada de 16-24 GB de VRAM segun el tamano elegido y la longitud de contexto. El pack NVFP4-F8 ocupa 17,16 GiB.
- GPU recomendadas para cuantizacion completa o BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: cabe en GPUs de 24 GB como la RTX 4090 con las cuantizaciones GGUF de menor tamano; el pack NVFP4-F8 esta orientado a RTX 50 (Blackwell), que cuenta con aceleracion nativa NVFP4.
- Opciones de despliegue: llama.cpp y GGUF (lineup propio y de Bartowski), Ollama a partir de los GGUF, y el ecosistema transformers dado que la libreria declarada es transformers. No hay documentacion de soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado medidas.
- Ajustes de muestreo recomendados por el autor: temperatura 0,8-1,0, min-p 0,05, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voidspark-26B-A4B | 26B totales, aproximadamente 4B activos | no disponible | Merge de 5 derivados de Gemma 4 para RP y escritura creativa | no disponible | Hugging Face, GGUF propios, imatrix de Bartowski, NVFP4-F8 |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / aproximadamente 4B activos | no disponible | RP fiable con cabeza de salida no atada | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B / aproximadamente 4B activos | no disponible | RP generalista con prosa vivida | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B / aproximadamente 4B activos | no disponible | RP sin inhibiciones, contenido de alta temperatura | no disponible | Hugging Face |
| Vortex5/Fenrir-X-26B-A4B | 26B / aproximadamente 4B activos | no disponible | Razonamiento y precision de detalles | no disponible | Hugging Face |
| SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP | 26B / aproximadamente 4B activos | no disponible | Conversacion natural y espontanea, menos robusto en logica | no disponible | Hugging Face |

Los cuatro modelos comparables son directamente los padres del merge, por lo que la comparativa relevante es frente a cada uno de ellos aislado: Voidspark no aporta parametros nuevos ni contexto ampliado, sino una combinacion estabilizada de sus rasgos. No se dispone de datos de rendimiento cuantitativo para establecer diferencias medidas.

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: antes de cualquier uso comercial hay que verificar los terminos del repositorio y, en cascada, las licencias de Gemma 4 y de los cinco modelos padres.
- Idiomas soportados no declarados: no hay garantia documentada de comportamiento multilingue fuera del ingles, que es el idioma de la model card.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que dependan de ventanas largas sin verificar la configuracion del modelo base.
- Riesgo de alucinacion: la model card reconoce explicitamente que Kitchoon, uno de los padres, es propenso a "deslizarse en logica o alucinar detalles", y que el objetivo del merge es mitigarlo, no eliminarlo.
- El autor advierte de que Wicked-Stuff "puede ser dificil de dirigir por si solo" y que el blend busca atemperarlo; no hay evaluacion cuantitativa que confirme el grado de mitigacion logrado.
- Ausencia de benchmarks publicados: no existen datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad que permitan comparar objetivamente con los padres o con otros modelos de 26B.
- El recuento de parametros no esta verificado por el repositorio, y los tamanos de pesos y requisitos de VRAM aqui indicados son estimaciones basadas en los ficheros publicados.
- Modelo orientado a escritura creativa y roleplay: no esta optimizado ni validado para tareas de codigo, matematicas, agentes o tool calling, y no hay documentacion de soporte para ellas.
- La preservacion de la cabeza no atada al 85% y el injerto residual son decisiones manuales del autor sin validacion publicada; su efecto real sobre la calidad final no esta medido.
- El repo tiene 213 descargas y 7 likes en el momento de la ficha, un nivel de adopcion bajo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- GGUF propios (Hessian-refined y DKL): https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- Lineup imatrix completo de Bartowski: https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Pack NVFP4-F8 Basalt: https://huggingface.co/Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt
- Modelo padre Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo padre ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo padre TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo padre Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Modelo padre SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Metodo Karcher Mean (paper): https://arxiv.org/abs/2603.04972
- mergekit (implementacion del merge): https://github.com/arcee-ai/mergekit
- gguf-refine (refinado Hessian de GGUF): https://github.com/AesSedai/gguf-refine
- Basalt (pack NVFP4-F8): https://github.com/jesdga95/basalt

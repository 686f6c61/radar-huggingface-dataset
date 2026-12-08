# MarBad/siglip2-so400m-patch16-512-eng-32768-fineweb-2

## Resumen

siglip2-so400m-patch16-512-eng-32768-fineweb-2 es una variante del modelo de vision-lenguaje SigLIP 2 desarrollada por el usuario MarBad, que parte del checkpoint oficial google/siglip2-so400m-patch16-512 y le aplica una reduccion del vocabulario del tokenizer de texto a 32.768 tokens, seleccionados a partir de las frecuencias observadas en el corpus fineweb-2 para el idioma ingles. El resto de los pesos del modelo se mantiene identico al modelo base, de modo que la unica diferencia funcional es el espacio de embeddings de texto.

El modelo hereda la arquitectura SigLIP 2 (par de torres vision y texto con atencion tipo transformer y funcion de perdida sigmoidea) y sus 879 millones de parametros, orientada a tareas de recuperacion imagen-texto, clasificacion zero-shot y alineamiento multimodal. La intervencion sobre el vocabulario busca reducir el tamano de la matriz de embeddings y acelerar ligeramente la tokenizacion y el calculo de representaciones textuales, manteniendo la calidad en textos que quedan cubiertos por el vocabulario reducido.

Es relevante para quienes despliegan SigLIP 2 en pipelines de recuperacion o clasificacion y quieren un tokenizer mas compacto con menor huella de memoria en el encoder de texto, aunque conviene verificar que el recorte de vocabulario no degrade el rendimiento en dominios especializados o en idiomas distintos del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de torres vision y texto, transformer con perdida sigmoidea) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa parches de 16x16 y resolucion 512; la longitud de secuencia de texto no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte de vocabulario se ha realizado sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Tamano del repositorio | 3.5 GB |
| Vocabulario de texto | 32.768 tokens (recortado respecto al base) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/siglip2-so400m-patch16-512, que emplea la arquitectura SigLIP 2: dos torres independientes, una vision y otra texto, entrenadas de forma conjunta con una funcion de perdida sigmoidea en lugar de softmax contrastivo. La variante so400m corresponde a una configuracion de aproximadamente 400 millones de parametros en la torre vision, con parches de 16x16 y resolucion de entrada de 512 pixeles. El total de 879 millones de parametros incluye ambas torres.

La unica modificacion respecto al base es el recorte del vocabulario del tokenizer de texto a 32.768 tokens, seleccionados segun su frecuencia en el corpus fineweb-2 para el ingles. Segun la model card, el tokenizer pasa el texto a minusculas, como en el entrenamiento original de SigLIP 2, y los textos completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se indica que se haya realizado un reentrenamiento adicional de los pesos ni un ajuste fino tras el recorte, por lo que se trata de una intervencion sobre el tokenizer y la matriz de embeddings, no sobre el resto de la red.

## Capacidades

- Recuperacion imagen-texto: genera embeddings alineados para busqueda y matching entre imagenes y descripciones textuales.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Generacion de representaciones multimodales para tareas de vision-lenguaje.
- Tokenizacion de texto en minusculas, coherente con el entrenamiento original de SigLIP 2.
- Compatibilidad con textos cubiertos por el vocabulario reducido, que producen embeddings identicos a los del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el recorte se ha optimizado para ingles).
- Capacidades especiales (thinking mode, vision, audio): vision y texto; no se documentan otras.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: se generan embeddings de las imagenes y de las consultas de texto con el modelo y se indexan en un motor vectorial; el vocabulario reducido disminuye la memoria del encoder de texto.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes frente a categorias definidas por prompts textuales, aprovechando la alineacion imagen-texto del modelo base.
- Etiquetado automatico de imagenes en pipelines de datos: generacion de embeddings para agrupar y anotar grandes volumenes de imagenes con un coste de inferencia contenido.
- Sistemas de recomendacion visual: comparacion de embeddings entre imagenes de producto y descripciones de usuario para ordenar resultados por similitud.
- Filtrado y deduplicacion de datasets multimodales: calculo de similitud entre pares imagen-texto para descartar muestras mal emparejadas.
- Prototipado de aplicaciones de vision-lenguaje: sustitucion directa del modelo base cuando se quiere un tokenizer mas compacto y se trabaja principalmente con texto en ingles.
- Investigacion sobre recorte de vocabulario: referencia para estudiar el impacto de reducir el vocabulario de un modelo multimodal sobre las representaciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3.5 GB en safetensors; en precision completa (fp32) el modelo de 879 millones de parametros requiere del orden de 3.5 GB solo para los pesos, y en fp16 o bf16 aproximadamente 1.8 GB, a lo que hay que sumar memoria para activaciones y el encoder de vision.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU de consumo con al menos 8 GB de VRAM en fp16, aunque este dato no esta confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 8 GB o mas de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-32768-fineweb-2 | 879.392.434 | no disponible | no disponible | Hugging Face (0 descargas) | Vocabulario de texto recortado a 32.768 tokens sobre fineweb-2 ingles |
| google/siglip2-so400m-patch16-512 | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face (modelo base oficial) | Modelo original sin recorte de vocabulario |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos que contengan tokens fuera del vocabulario reducido, ya que estos se reconstruiran con tokens parciales o desconocidos.
- El vocabulario se ha seleccionado sobre fineweb-2 en ingles, por lo que el comportamiento en otros idiomas no esta garantizado.
- El tokenizer convierte el texto a minusculas, lo que puede afectar a tareas sensibles a mayusculas (entidades, acronimos, codigo).
- No se han publicado benchmarks ni evaluaciones de calidad tras el recorte, por lo que no hay evidencia cuantitativa de la perdida de rendimiento.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base google/siglip2-so400m-patch16-512.
- El modelo tiene 0 descargas y 0 likes, sin validacion comunitaria ni mantenimiento documentado.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- No se documentan limitaciones de contexto especificas mas alla de las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512

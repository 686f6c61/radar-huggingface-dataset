# Cudecnik/Raon-1-mini-steering-matrix

## Resumen

Raon-1-mini-steering-matrix es una coleccion de vectores de control (steering vectors) de 250 KiB por eje que modifican el comportamiento de Raon-1-mini, un modelo MoE de KRAFTON con 28,78 mil millones de parametros totales y 4,3 mil millones activos. No contiene pesos del modelo: los ficheros `.f32` se suman a las senales internas del modelo en tiempo de inferencia mediante un coeficiente de escala, y con escala 0 el efecto es identicamente nulo. El autor es Cudecnik y el repositorio se publica bajo licencia CC BY 4.0.

El objetivo es el control de comportamiento sin reentrenar: los vectores desplazan la forma de la respuesta (longitud, idioma, registro) en lugar de su contenido factual. Se publican seis ejes con una ventana de capas 3-22 sobre las 25 capas del modelo, con modo de suma. El autor declara que los datos son preliminares y que no se han extraido conclusiones definitivas; el eje de duda ("doubt") no funciono y su uso no esta recomendado.

La relevancia practica es que permite ajustar la verbosidad y el tono de un modelo MoE grande sin mantener multiples copias de pesos, con un coste medido de entre el 1,4 % y el 3,3 % de la velocidad de decodificacion y funcionando sobre cualquier cuantizacion. Es material de investigacion en activation engineering, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre un transformer MoE (modelo base Raon-1-mini) |
| Parametros totales | 28,78 mil millones (modelo base) |
| Parametros activos | 4,3 mil millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Probado con GGUF Q6_K; el autor indica que funciona con cualquier cuantizacion del modelo base |
| Idiomas soportados | Ingles (etiqueta de idioma del repo); hay un eje de idioma que desplaza la respuesta hacia otros idiomas |
| Licencia | CC BY 4.0 |
| Formato de pesos | Ficheros `.f32` de vectores (250 KiB por eje), `config.json` legible por maquina y sumas de verificacion; sin pesos del modelo |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini es un transformer de mezcla de expertos con 25 capas, tamano de flujo (hidden size) de 2560, 28,78 mil millones de parametros totales y 4,3 mil millones activos. Los vectores se construyen como la diferencia entre las senales internas medias del modelo ante respuestas en dos estilos opuestos (por ejemplo, "breve" frente a "detallado", o "en ingles" frente a "en aleman"), y se aplican sumandolos con un coeficiente pequeno en las capas 3 a 22 (la fila l del fichero corresponde a la capa l; la fila 0 es cero y la capa 0 no se modifica).

El autor describe el metodo como verificado con preregistro, vectores de control por permutacion de coordenadas y recuento de roturas (respuestas que dejan de ser validas). Los resultados negativos se registran explicitamente como "sin mejora bajo nuestras condiciones" o "sin diferencia", sin afirmar ausencia de efecto. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion destacable es el propio enfoque: control de comportamiento en tiempo de inferencia, reversible, verificable por checksum y forma, y combinable entre ejes.

## Capacidades

- Modificacion de la longitud de respuesta: el eje de verbosidad con dosis -0,03 (c = -0,210) reduce la mediana de 186 a 32,5 tokens; con +0,00375 (c = 0,0262) la alarga aproximadamente 1,5 veces.
- Modificacion del idioma de salida mediante el eje de idioma (el ejemplo documentado es ingles frente a aleman).
- Modificacion del registro y del tono, incluida la caracterizacion de personas en role-play.
- Eliminacion de rechazos (refusal) mediante proyeccion, sin necesidad de un conjunto de pesos separado.
- Combinacion de varios vectores con dosis distintas para obtener efectos compuestos, como razonamiento mas corto y rechazo eliminado.
- Apagado limpio: escala 0 equivale bit a bit a no cargar el vector.
- Compatible con cualquier cuantizacion del modelo base y con el motor llama.cpp.
- No aporta capacidades nuevas de generacion, codigo, matematicas o vision: solo desplaza el estilo del modelo base.

## Casos de uso

- Ajuste de verbosidad en asistentes de atencion al cliente: aplicar el eje de verbosidad con dosis negativa para reducir respuestas de 186 a unas 32 palabras, bajando coste de tokens y latencia en conversaciones multi-turno sin tocar los pesos.
- Control de idioma en pipelines multilingues: usar el eje de idioma para forzar la salida en el idioma del usuario final cuando el prompt no lo garantiza de forma fiable.
- Personajes consistentes en role-play y videojuegos: reutilizar el mismo fichero de vector con distintas dosis para dar tono y caracter a un personaje sin mantener un fine-tune por personaje.
- Reduccion de rechazos en tareas internas de analisis: aplicar la proyeccion de refusal para que el modelo responda a consultas legitimas que de otro modo rechazaria, manteniendo una sola copia de pesos.
- Investigacion en interpretabilidad y activation engineering: usar los vectores y el dataset de activaciones para medir como cambia el comportamiento con la dosis y validar hipotesis con preregistro.
- Experimentacion con razonamiento mas corto: combinar el eje de verbosidad con otros para acortar cadenas de razonamiento en produccion, con la advertencia de que el autor observo roturas a dosis altas (+0,0075, c = 0,0524, rompe 15 de 75 respuestas).
- Despliegue ligero en llama.cpp: cargar los ficheros `.f32` junto al GGUF Q6_K del modelo base en entornos donde no es viable reentrenar ni alojar varias variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta mediciones de efecto y de coste, no puntuaciones de benchmarks:

| Medicion | Valor |
|---|---|
| Verbosidad, dosis -0,03 (c = -0,210) | Mediana de 186 a 32,5 tokens |
| Verbosidad, dosis +0,00375 (c = 0,0262) | Longitud multiplicada por ~1,5 |
| Verbosidad, dosis +0,0075 (c = 0,0524) | 15 de 75 respuestas rotas (en 25 tareas, 2 de 25) |
| Coste en velocidad de decodificacion | 1,4 % a 3,3 % |
| Tamano por eje | 250 KiB |

## Requisitos de hardware

- VRAM: la del modelo base Raon-1-mini (28,78 mil millones de parametros); con cuantizacion Q6_K en GGUF se situa aproximadamente en 23-24 GB, aunque el dato exacto no esta disponible en la informacion proporcionada.
- Los vectores anaden un coste despreciable de memoria: 250 KiB por eje.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo base requiere GPU de clase profesional (A100, H100) o consumer de gama alta con suficiente VRAM.
- Despliegue: llama.cpp, que es la libreria declarada del repositorio; se requiere soporte de steering a nivel de motor.
- Latencia y throughput: el autor mide una penalizacion de decodificacion del 1,4 % al 3,3 % por vector; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-steering-matrix | 28,78 B totales / 4,3 B activos (base) | no disponible | Vectores de control sobre el modelo base | CC BY 4.0 | Hugging Face (Cudecnik) |
| Qwen3.8-Flash-Next-steering-matrix | no disponible | no disponible | Vectores de control del mismo autor | no disponible | Hugging Face (Cudecnik) |
| Inkling-2-Mini-steering-matrix | no disponible | no disponible | Vectores de control del mismo autor | no disponible | Hugging Face (Cudecnik) |
| Qwen3.8-27B-steering-matrix | no disponible | no disponible | Vectores de control del mismo autor | no disponible | Hugging Face (Cudecnik) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Datos preliminares: el autor declara explicitamente que son material para hipotesis y que no se extrajeron conclusiones.
- El eje de duda no funciona y su uso no esta recomendado.
- Los ejes del mismo nombre se comportan de forma distinta en modelos diferentes, y la calibracion de la dosis depende del modelo, de la cuantizacion y del motor.
- A dosis altas el vector rompe respuestas: con verbosidad +0,0075 se rompieron 15 de 75 respuestas.
- En comparaciones directas, un system prompt del polo holistico mejoro la puntuacion de rubrica aproximadamente un orden de magnitud mas que el vector en tareas amplias.
- Algunos ejes pueden reducir la precision en ciertos benchmarks, porque el modelo piensa y responde de forma distinta.
- El efecto puede ser sutil y dificil de observar.
- Requiere soporte a nivel de motor (llama.cpp); no es un modelo autonomo.
- Solo se declara el idioma ingles en los metadatos del repositorio.
- Licencia CC BY 4.0: permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio paraguas (paper, analisis, pares de calibracion, AGENTS.md, demo "banana"): https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Raon-1-mini-steering-activations
- Matriz de Qwen3.8-Flash-Next: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Matriz de Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Matriz de Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Referencia arXiv 2308.10248: https://arxiv.org/abs/2308.10248
- Referencia arXiv 2312.06681: https://arxiv.org/abs/2312.06681

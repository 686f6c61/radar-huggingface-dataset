# Cudecnik/Qwen3.8-Flash-Next-steering-matrix

## Resumen

Qwen3.8-Flash-Next-steering-matrix es un repositorio de vectores de control (steering vectors) en formato GGUF para el modelo Qwen3.8-Flash-Next de Qwen, publicado por el usuario Cudecnik. No contiene pesos del modelo: cada fichero es una matriz de direcciones de activacion de entre 0,4 y 0,5 MiB que se suma a las señales internas del modelo en tiempo de inferencia para desplazar su comportamiento (longitud de respuesta, idioma, registro) sin modificar los pesos. El autor lo enmarca en el campo de la ingenieria de activaciones e interpretabilidad, con verificacion practica, preregistro y evaluacion ciega.

El modelo base es una version experimental de arquitectura hibrida MoE: 48 capas (12 de atencion completa y 36 de atencion lineal Gated DeltaNet), 512 expertos con 10 enrutados y 1 compartido activos por token, 125 mil millones de parametros totales y 6 mil millones activos, segun la model card citada. Los vectores se aplican con un coeficiente de escala regulable; escala 0 equivale bit a bit a no cargar ningun vector.

La relevancia practica es doble: por un lado, permite ajustar el comportamiento del modelo sin fine-tuning ni variantes de pesos adicionales; por otro, documenta de forma transparente los limites del metodo (dependencia del modelo, la cuantizacion y el motor, efectos sutiles, posibles perdidas de precision en algunos benchmarks). El vector de verbosidad incluido es de terceros y queda fuera de la licencia CC BY 4.0 de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (steering vectors) sobre Qwen3.8-Flash-Next; el modelo base es un transformer hibrido MoE con atencion completa y atencion lineal Gated DeltaNet |
| Parametros totales | 125 mil millones (modelo base, segun model card citada); los ficheros de vectores ocupan 0,4-0,5 MiB cada uno |
| Parametros activos | 6 mil millones (modelo base, MoE, sin contar embeddings n-gram) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vectores aplicables a cualquier cuantizacion del modelo base; probado con IQ3_XXS (aproximadamente 3 bits por numero) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 (el vector de verbosidad de terceros es Apache-2.0 y no se rige por esta licencia) |
| Formato de pesos | GGUF (vectores de control); no se incluyen pesos del modelo |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que construye vectores como la diferencia entre las señales internas medias del modelo en respuestas de dos estilos opuestos. Al sumar el vector con un coeficiente pequeño, el comportamiento se desplaza en la direccion prevista. El metodo no es original del autor; el aporte es la verificacion practica y la combinacion de ejes con preregistro, vectores de control y evaluacion ciega.

El modelo base Qwen3.8-Flash-Next es una arquitectura hibrida: 48 capas, 12 con atencion completa y 36 con atencion lineal Gated DeltaNet, 512 expertos con 10 enrutados y 1 compartido activos por token. Los vectores se aplican en tiempo de ejecucion sobre las activaciones, con un coste de entre el 1,4 % y el 3,3 % de la velocidad de decodificacion, y funcionan con cualquier cuantizacion del modelo. La model card documenta resultados negativos como "sin mejora bajo nuestras condiciones" o "sin diferencia", y advierte que los experimentos son pequeños y que el modelo y las dosis fueron elegidos por el autor.

## Capacidades

- Desplazamiento de la forma de la respuesta (longitud, idioma, registro) sin modificar los pesos del modelo base.
- Regulacion de la dosis de estimulacion mediante un parametro numerico de escala.
- Combinacion de varios vectores y dosis para obtener efectos compuestos (por ejemplo, razonamiento mas corto y eliminacion de rechazos).
- Proyeccion para eliminar rechazos sin mantener variantes de pesos separadas.
- Ajuste de tono, estilo y caracter de persona en escenarios de role-play, reutilizable entre escenarios y dosis.
- El vector de verbosidad de terceros permite obtener respuestas mas cortas o mas largas que los niveles minimo y maximo de razonamiento del modelo.
- Desactivacion total con escala 0, equivalente bit a bit a no cargar el vector.
- Verificabilidad de los ficheros mediante checksum y comprobacion de forma.

## Casos de uso

- Ajuste de longitud de respuesta en produccion: aplicar el vector de verbosidad de terceros con una escala negativa (por ejemplo, s = -0,05, dosis relativa 0,034) reduce la respuesta entre un 67 % y un 78 %, util para APIs con coste por token y latencia acotada.
- Respuestas extendidas para documentacion tecnica: con escala positiva (s = +0,05) la longitud aumenta entre un 236 % y un 289 %, adecuado para generar explicaciones detalladas sin cambiar de modelo.
- Control de registro y tono en atencion al cliente: un vector de estilo permite fijar un registro formal o cercano de forma consistente entre conversaciones, sin depender de prompts largos.
- Role-play y personajes: el mismo fichero de vector se reutiliza en distintos escenarios y dosis para definir la voz de un personaje, con la ventaja de poder desactivarlo por completo.
- Moderacion de rechazos en pipelines internos: la proyeccion permite eliminar respuestas de rechazo en tareas donde el filtrado ya se hace en otra capa, sin mantener una variante de pesos separada.
- Experimentacion en interpretabilidad: investigadores pueden medir el efecto de una direccion de activacion concreta sobre el comportamiento del modelo, con checksums y preregistro que facilitan la reproducibilidad.
- Despliegue con cuantizacion agresiva: los vectores funcionan a cualquier cuantizacion (probado con IQ3_XXS), lo que permite ajustar comportamiento en entornos con memoria limitada.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos cuantitativos publicados son sobre el efecto del vector de verbosidad:

| Medicion | Valor |
|---|---|
| Escala s = -0,05 (dosis relativa 0,034) | Reduccion de longitud del 67-78 % |
| Escala s = +0,05 | Aumento de longitud del 236-289 % |
| Dosis relativa inferior a 0,03 | 0 bucles en 260 generaciones |
| Dosis relativa desde 0,045 | Señales de rotura en el 48 % de las generaciones |
| Coste en velocidad de decodificacion | 1,4-3,3 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Qwen3.8-Flash-Next (125 mil millones de parametros totales, 6 mil millones activos); no se especifica en la informacion disponible. Los vectores añaden solo 0,4-0,5 MiB por fichero.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base, por su tamaño total, requiere cuantizacion agresiva (probado con IQ3_XXS) y probablemente offloading.
- Opciones de despliegue: llama.cpp (libreria declarada); el soporte de vectores de control requiere soporte a nivel de motor.
- Latencia y throughput: el coste de aplicar un vector es del 1,4-3,3 % de la velocidad de decodificacion; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-steering-matrix (este) | Vectores de 0,4-0,5 MiB sobre base de 125B/6B activos | no disponible | CC BY 4.0 | GGUF | Vectores de control; no incluye pesos |
| Qwen3.8-27B-steering-matrix | Vectores sobre base Qwen3.8-27B | no disponible | no disponible | GGUF | Misma familia de matrices del mismo autor |
| Inkling-2-Mini-steering-matrix | Vectores sobre Inkling-2-Mini | no disponible | no disponible | GGUF | Misma familia; alberga la demo "banana" |
| Raon-1-mini-steering-matrix | Vectores sobre Raon-1-mini | no disponible | no disponible | GGUF | Misma familia |

No se dispone de datos de rendimiento comparativo entre estas matrices en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; requiere descargar Qwen3.8-Flash-Next por separado.
- El efecto de un vector puede ser sutil y dificil de observar.
- Los ejes del mismo nombre se comportan de forma distinta en modelos diferentes, y la calibracion de la dosis depende del modelo, la cuantizacion y el motor.
- La ventana de dosis es estrecha: por debajo de 0,03 no hay efecto observable y desde 0,045 aparecen roturas en el 48 % de las generaciones.
- En comparaciones directas, un prompt de sistema no es mas debil que el vector: en tareas amplias, el prompt eleva la puntuacion de rubrica aproximadamente un orden de magnitud mas.
- Algunos ejes pueden reducir la precision en ciertos benchmarks.
- El vector de verbosidad es de terceros (Apache-2.0) y no se rige por la licencia CC BY 4.0 de esta publicacion.
- Idiomas soportados: solo ingles declarado.
- Los experimentos son pequeños y el modelo y las dosis fueron elegidos por el autor; los resultados negativos no prueban ausencia de efecto.
- Se requiere soporte a nivel de motor para aplicar los vectores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio paraguas (paper, analisis, pares de calibracion, AGENTS.md): https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Qwen3.8-Flash-Next-steering-activations
- Vector de verbosidad de terceros: https://huggingface.co/MonumentalSystems/Qwen3.8-Flash-Next-control-vectors
- Matriz para Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Matriz para Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Matriz para Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Referencias citadas en tags: arxiv:2308.10248, arxiv:2312.06681, arxiv:2406.11717

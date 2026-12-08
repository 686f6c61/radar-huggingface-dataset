# Cudecnik/Qwen4-35B-A3B-steering-matrix

## Resumen

Qwen4-35B-A3B-steering-matrix no es un modelo de lenguaje completo, sino un conjunto de artefactos de control (vectores de direccion, tambien llamados steering vectors o control vectors) para el modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario Cudecnik dentro de su proyecto umbrella "steering-matrix" y se publica bajo licencia CC-BY-4.0. El repositorio no contiene pesos del modelo: contiene vectores que se suman a las activaciones internas del modelo base durante la inferencia y que pueden desactivarse poniendo la escala a cero.

El paquete incluye cinco ejes de comportamiento (verbosity, refusal y otros tres no detallados en la informacion disponible), un vector de proyeccion de rechazo (refusal projection vector) y diez vectores de idioma (en, zh, ru, es, de, fr, ja, pt, ko, ar) que empujan el razonamiento del modelo hacia una lengua concreta. La propuesta resuelve un problema practico de ingenieria: modificar el estilo y el comportamiento del modelo sin reentrenar pesos ni mantener multiples fine-tunes, con un coste de entre el 1,4 % y el 3,3 % de la velocidad de decodificacion.

Es relevante ahora porque ofrece una via reproducible y reversible (checksum, forma, escala 0) para ajustar forma de la respuesta, idioma de razonamiento y rechazo en un modelo grande y multilingue. Conviene leer con cuidado sus propias limitaciones: de los cinco ejes, solo `verbosity` mostro efecto confirmado en tareas held-out; los demas no mostraron diferencia bajo las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion sobre el modelo base Qwen/Qwen4-35B-A3B (no incluye pesos) |
| Parametros totales | 73.728 (dato de safetensors del repo; corresponde al modelo base referenciado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los vectores se tomaron sobre una build NVFP4 del modelo base) |
| Idiomas soportados | en (declarado); vectores de idioma para en, zh, ru, es, de, fr, ja, pt, ko, ar |
| Licencia | cc-by-4.0 |
| Formato de pesos | Artefactos de vectores (no hay pesos del modelo); libreria basalt; el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

Los vectores se obtienen por diferencia de medias de activaciones internas (activation addition) en las capas 4-39 para los cinco ejes de comportamiento, y por proyeccion en las capas 12-29 para el vector de rechazo. Las grabaciones de activaciones con las que se construyeron estan publicadas en el dataset Cudecnik/Qwen4-35B-A3B-steering-activations. No hay entrenamiento de pesos: se trata de ingenieria de activaciones e interpretabilidad, no de un fine-tune.

La dosis se expresa en unidades del RMS del residual stream. El autor documenta que una dosis de -0,015 en el eje de verbosity acorta la respuesta a "What is a banana?" de 1569 a 769 caracteres, mientras que +-0,03 en cualquier eje rompe la generacion (bucles). Los vectores se midieron sobre una build NVFP4 del modelo en una rama propia del motor, no en upstream, por lo que la aplicacion requiere soporte a nivel de motor.

## Capacidades

- Desplazamiento de la forma de la respuesta (longitud, idioma, registro) sin modificar los pesos.
- Control de verbosity en ambas direcciones: permite respuestas mas cortas y mas largas que los niveles minimo y maximo de razonamiento del modelo.
- Eliminacion de rechazo mediante vector de proyeccion, sin mantener variantes separadas del modelo.
- Redireccion del idioma de razonamiento hacia una de diez lenguas mediante vectores de idioma.
- Combinacion de vectores y dosis para aproximar el efecto de un fine-tune (por ejemplo, razonamiento mas corto y rechazo eliminado).
- Reversibilidad total: escala 0 desactiva el efecto; el vector es un fichero verificable (checksum, forma).
- No consume espacio de contexto y anade solo un 1,4-3,3 % de coste en velocidad de decodificacion.

## Casos de uso

- Ajuste de longitud de respuesta en produccion: con el eje de verbosity se puede acortar o alargar la salida segun el canal (chat, API, resumen) sin reentrenar; es el unico eje con efecto confirmado en tareas held-out.
- Razonamiento en el idioma del usuario: los vectores de idioma permiten que el modelo razone en es, de, fr, etc., util para auditoria y para reducir mezcla de lenguas en la cadena de pensamiento.
- Eliminacion de rechazos en entornos controlados: el vector de proyeccion de rechazo permite desplegar un unico conjunto de pesos para casos de uso que requieren respuestas sin bloqueo, con la cautela etica correspondiente.
- Experimentacion en interpretabilidad: las grabaciones de activaciones y los vectores publicados sirven para estudiar como se codifican estilo, idioma y rechazo en las capas 4-39 y 12-29.
- Personalizacion de tono y personaje en role-play: un mismo fichero de vector se reutiliza en escenarios y dosis distintas para fijar registro o caracter.
- Investigacion comparativa entre modelos: las fichas hermanas (Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B, Raon-1-mini) permiten contrastar como se comportan ejes del mismo nombre en modelos distintos.
- Despliegue con multiples perfiles de comportamiento: en lugar de mantener varios fine-tunes, se sirve un modelo y se conmutan vectores por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente comprobaciones held-out: 50 tareas por eje (efecto confirmado solo para `verbosity`) y 60 tareas por idioma (la cuota de razonamiento en la lengua sube en los 9 idiomas no ingleses, con caida de precision en ja, pt y de, y generaciones rotas en ru y ja). El coste medido es de 1,4-3,3 % de velocidad de decodificacion.

## Requisitos de hardware

- VRAM: depende del modelo base Qwen4-35B-A3B (73.728 parametros reportados en safetensors); los vectores en si ocupan 0,1 GB.
- GPU recomendadas: no disponible para el modelo base en la informacion proporcionada; los vectores se midieron sobre una build NVFP4.
- Cabe en GPU de consumo: no disponible.
- Despliegue: requiere un motor con soporte de activation steering (libreria basalt, rama propia del autor; no upstream). No basta con vLLM, llama.cpp u Ollama estandar segun la informacion disponible.
- Latencia y throughput: sobrecoste de 1,4-3,3 % en decodificacion; cifras absolutas no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-steering-matrix | Vectores de control | 73.728 (base) | no disponible | cc-by-4.0 | 5 ejes + rechazo + 10 idiomas; solo verbosity confirmado |
| Qwen3.8-Flash-Next-steering-matrix | Vectores de control | no disponible | no disponible | no disponible | Ficha hermana del mismo autor |
| Qwen3.8-27B-steering-matrix | Vectores de control | no disponible | no disponible | no disponible | Ficha hermana del mismo autor |
| Inkling-2-Mini-steering-matrix | Vectores de control | no disponible | no disponible | no disponible | Ficha hermana del mismo autor |

No se dispone de datos de benchmarks para comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- De los cinco ejes, solo `verbosity` mostro efecto confirmado en 50 tareas held-out por eje; los otros cuatro no mostraron diferencia bajo las condiciones del autor.
- Dosis de +-0,03 en cualquier eje rompe la generacion (bucles); el margen util es estrecho.
- El efecto de los vectores es sutil y dependiente del modelo, la cuantizacion y el motor; la calibracion no es portable.
- Los vectores de idioma tienen efectos secundarios: caida de precision en ja, pt y de, y generaciones rotas en ru y ja.
- Requiere soporte a nivel de motor (rama propia, no upstream); no funciona en stacks estandar.
- En tareas amplias, un system prompt del polo holistico supera al vector en puntuacion de rubrica en aproximadamente un orden de magnitud.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; aplican los del modelo base.
- El uso de abliteration/uncensored elimina rechazos de seguridad: requiere evaluacion etica y de cumplimiento antes de produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; verificar terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Cudecnik/Qwen4-35B-A3B-steering-matrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Qwen4-35B-A3B-steering-activations
- Repositorio umbrella: https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Ficha hermana Qwen3.8-Flash-Next: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Ficha hermana Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Ficha hermana Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Ficha hermana Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Referencias citadas en tags: arxiv:2308.10248, arxiv:2312.06681

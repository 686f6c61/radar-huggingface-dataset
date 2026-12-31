# mcnameface/ACE-Music-V1-Flash-Reference-Slot-LoRA-v2

## Resumen

ACE-Music-V1-Flash-Reference-Slot-LoRA-v2 es un adaptador LoRA de rango 64 para el modelo de lenguaje de ACE Music v1 Flash, un sistema de generacion de musica texto-a-audio desarrollado por ACE-Music. El adaptador, publicado por el usuario mcnameface, ensena al modelo a aprovechar el hueco `# Reference` de su prompt para transferir la voz y el timbre de una grabacion de referencia a una cancion nueva, manteniendo la descripcion textual y la letra aportadas por el usuario.

El modelo resuelve un problema concreto de los sistemas text-to-audio: la dificultad de controlar el timbre vocal y el caracter sonoro de la salida sin retocar la letra o la descripcion. Con este LoRA, los tokens musicales extraidos de la referencia se insertan en el slot y guian tanto el plan como la generacion musical, siempre que la referencia se suministre tambien al DiT como prefijo bloqueado.

Su relevancia es practica para creadores y desarrolladores que generan musica con ACE Music v1 Flash: el LoRA ocupa solo 0,3 GB, se carga como adaptador PEFT y mejora de forma medible la similitud de voz (0,63 frente a 0,47 del modelo base con descripcion coherente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo de lenguaje de ACE Music v1 Flash, con DiT acoplado para la sintesis de audio |
| Parametros totales | No disponible (adaptador de rango 64; tamano del repo 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | ACE Music v1 Flash Community License (uso restringido a investigacion, aprendizaje y uso personal; codigo bajo Apache 2.0) |
| Formato de pesos | Safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 insertado en el modelo de lenguaje del sistema ACE Music v1 Flash. El pipeline completo codifica la referencia de audio en un latente y en tokens musicales a 25 tokens por segundo, coloca esos tokens en el segmento `# Reference` del prompt (en lugar de `none`) y alimenta ademas al DiT con los tokens y el latente de la referencia como prefijo bloqueado, que se recorta antes de la decodificacion. Segun el autor, omitir ese prefijo en el DiT elimina la mayor parte de la mejora en la coincidencia de voz.

El entrenamiento se realizo con referencias de entre 24 y 80 segundos, segun el rango descrito en la ficha del autor. El LoRA no se ha probado con el clip de 20 segundos que usa la aplicacion de ACE Music. Los detalles completos del procedimiento se remiten al archivo RECIPE.md del repositorio; la informacion disponible no incluye numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de audio musical a partir de descripcion textual y letra, heredada del modelo base ACE Music v1 Flash.
- Transferencia de voz y caracter sonoro de una grabacion de referencia mediante el slot `# Reference` del prompt.
- Control desacoplado: la letra y la descripcion proceden del usuario, mientras el timbre y el sonido aproximan los de la referencia.
- Convivencia con descripciones que chocan con la referencia: el LoRA sigue la descripcion contradictoria de forma comparable al modelo base (0,51 frente a 0,52 de similitud texto-a-audio).
- Integracion con la aplicacion ACE Music mediante el parametro `--style` y la opcion `--lora` en el servidor `acemusic serve`.
- No es un adaptador de vision, codigo, razonamiento o tool calling: su alcance es exclusivamente generacion musical con referencia.

## Casos de uso

- Produccion musical con huella vocal consistente: el usuario aporta 24-80 segundos de una grabacion y obtiene canciones nuevas con un timbre vocal cercano, util para maquetas o demos con una identidad sonora estable.
- Composicion con letra propia sobre una referencia sonora: permite escribir letras nuevas y describir el estilo sin perder el caracter de la grabacion de partida, gracias al desacoplamiento entre `# Reference` y el texto.
- Exploracion de estilos en diseno sonoro: generar variaciones de una misma pieza (pop, blues, folk, orquestal, como en los ejemplos publicados) usando referencias distintas y comparando tomas.
- Creacion de bandas sonoras para proyectos audiovisuales: obtener cortes de 40 segundos o mas con un timbre acordado con el cliente, encadenando varias tomas y seleccionando la mejor a oido.
- Investigacion sobre transferencia de estilo en modelos text-to-audio: el adaptador y su receta de entrenamiento sirven como punto de partida reproducible para estudiar el efecto del prefijo bloqueado en el DiT frente al slot del modelo de lenguaje.
- Prototipado de herramientas de generacion musical personal: dado que el uso permitido por la licencia se limita a investigacion, aprendizaje y uso personal, encaja en prototipos y entornos de prueba individuales, no en servicios comerciales.
- Generacion asistida de parodias o versiones personales: sustituyendo letra y descripcion manteniendo un timbre de referencia, dentro del ambito de uso personal que autoriza la licencia.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con ocho referencias no vistas durante el entrenamiento, letras nuevas y salidas de 40 segundos por referencia, con una descripcion coherente y otra en conflicto. La metrica de coincidencia de voz es la similitud de embeddings de hablante entre las voces separadas de la salida y de la referencia.

| Configuracion | Coincidencia de voz (descripcion coherente / en conflicto) | Salidas marcadas por reutilizar la referencia |
|---|---|---|
| Modelo base con referencia en el slot | 0,47 / 0,44 | 0 de 48 |
| Con este LoRA | 0,63 / 0,57 | 1 de 48 |
| Con este LoRA, DiT sin referencia | 0,54 / 0,46 | No comprobado |

Notas de la evaluacion: la ultima fila se midio sobre 16 salidas, las demas sobre 48. La ganancia varia mucho segun la referencia; en las tres referencias cantadas de los ejemplos publicados, la coincidencia de voz promediada sobre cuatro tomas fue de 0,56, 0,47 y 0,38 con el LoRA, frente a 0,49, 0,43 y 0,38 sin el. La medicion se realizo con referencias de audio no latentes; con referencias generadas por Flash, el modelo base ya rinde bien.

## Requisitos de hardware

- El adaptador pesa 0,3 GB y se carga sobre el modelo base ACE Music v1 Flash; los requisitos de VRAM reales dependen de ese modelo base, no disponibles en la informacion proporcionada.
- GPU recomendadas para el modelo base: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y del tipo de cuantizacion.
- Despliegue: aplicacion ACE Music (`acemusic serve --lora ACE-Music-V1-Flash-Reference-Slot-LoRA-v2` y `acemusic run ... --style referencia.flac`), o integracion PEFT directa en otro software si se sigue el flujo de tokens `# Reference` y prefijo bloqueado en el DiT.
- Latencia y throughput: no disponibles. El autor indica que la aplicacion usa un clip de 20 segundos, pero no se probo con este LoRA, y que la fuerza recomendada es 1,0; en una prueba, 1,5 rompio el plan.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE-Music-V1-Flash-Reference-Slot-LoRA-v2 | LoRA sobre ACE Music v1 Flash | No disponible (repo 0,3 GB) | No disponible | Coincidencia de voz 0,63 / 0,57 | ACE Music v1 Flash Community (solo investigacion, aprendizaje y uso personal) | Hugging Face |
| ACE-Music-V1-Flash (base) | Modelo texto-a-audio | No disponible | No disponible | Coincidencia de voz 0,47 / 0,44 | ACE Music v1 Flash Community | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Se usan los datos proporcionados en la ficha del autor; no se han encontrado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se distribuyen bajo ACE Music v1 Flash Community License, con uso limitado a investigacion, aprendizaje y uso personal; el uso comercial requiere autorizacion aparte.
- La ganancia en coincidencia de voz varia notablemente entre referencias; el propio autor recomienda generar varias tomas y quedarse con la mejor.
- Sin el prefijo bloqueado de la referencia en el DiT, la mejora en voz se reduce sustancialmente (0,54 frente a 0,63).
- Riesgo de que el modelo replique la grabacion de referencia: 1 de 48 salidas fue marcada por reutilizar la referencia, lo que exige revision antes de publicar.
- No se probo con el clip de 20 segundos que utiliza la aplicacion ACE Music; el rango de entrenamiento fue de 24 a 80 segundos.
- Fuerza 1,5 puede romper el plan de generacion; se recomienda 1,0.
- Puede aparecer un chasquido al inicio de la cancion si no se anade aproximadamente medio segundo de silencio tras el prefijo.
- Con referencias generadas por el propio Flash, el modelo base rinde bien y la ventaja del LoRA disminuye.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada; el riesgo de reproduccion de audio de referencia es la advertencia documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcnameface/ACE-Music-V1-Flash-Reference-Slot-LoRA-v2
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de la aplicacion ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Web de ACE Music: https://acemusic.ai
- Receta de entrenamiento: https://huggingface.co/mcnameface/ACE-Music-V1-Flash-Reference-Slot-LoRA-v2/blob/main/RECIPE.md
- Licencia de los pesos: https://huggingface.co/mcnameface/ACE-Music-V1-Flash-Reference-Slot-LoRA-v2/blob/main/LICENSE-ACE-Music-v1-Flash

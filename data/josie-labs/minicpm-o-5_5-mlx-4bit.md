# josie-labs/MiniCPM-o-5_5-MLX-4bit

## Resumen

MiniCPM-o 5.5 MLX 4-bit es una cuantizacion en formato MLX del modelo omni MiniCPM-o 5.5 de OpenBMB, un transformer de mezcla de expertos (MoE) de 35 000 millones de parametros totales con 3 000 millones activos, preparado para su ejecucion en Apple silicon mediante la libreria mlx-vlm. Este repositorio concreto, publicado por josie-labs, es un espejo sin cambios de pesos de la conversion mixta 4/8-bit realizada originalmente por ahoybrotherbear a partir de los pesos oficiales de OpenBMB.

El modelo es any-to-any: acepta texto, imagenes y audio y puede devolver texto y voz. MiniCPM-o 5.5 esta disenado para conversacion en tiempo real con vision y habla, con soporte de interrupciones y uso de herramientas durante la llamada. Su relevancia ahora radica en que permite desplegar un modelo multimodal omni de 35B en un Mac de escritorio con unos 26 GB de memoria unificada, algo impensable en su version original en bfloat16.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 23,1 GB en disco. El modelo esta etiquetado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con atencion lineal en parte de las capas y codificador-decodificador de voz causal |
| Parametros totales | 35 000 millones (segun model card del conversor) |
| Parametros activos | 3 000 millones (segun model card del conversor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (grupo 64) en expertos, atencion y expertos compartidos; 8-bit (grupo 64) en routers, atencion lineal, embeddings y cabeza de salida; 16-bit en vision, audicion y habla |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con codigo personalizado, formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-o-5_5 es una mezcla de expertos con 35B de parametros totales y 3B activos por token. Integra, ademas del tronco de lenguaje, modulos de vision, audicion y sintesis de voz, con una atencion lineal en determinadas capas que actua como mecanismo de memoria de largo alcance. La conversion a MLX cuantiza los expertos, la atencion y los expertos compartidos a 4 bits con grupo de 64, mantiene los routers, la atencion lineal, los embeddings y la cabeza de salida a 8 bits con grupo de 64, y deja los modulos de vision, audicion y habla a 16 bits, igual que en el original. Segun la model card del conversor, mlx-vlm trata por defecto la atencion lineal, los embeddings y la cabeza de salida como sensibles y los mantiene a 16 bits; bajarlos a 8 bits aqui ahorra unos 2 GB.

No se dispone de informacion proporcionada sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detalla la innovacion tecnica de decodificacion especulativa, aunque la model card menciona un vocoder causal (causal_hift) portado a MLX desde el codigo de OpenBMB y llama.cpp-omni para la generacion de voz. El repositorio no anade entrenamiento sobre los pesos: son los mismos de la conversion original.

## Capacidades

- Generacion de texto en ingles y chino.
- Comprension de imagenes: descripcion de escenas, lectura de carteles, analisis de capturas de pantalla a traves de frames capturados cada segundo.
- Comprension de audio: transcripcion de voz a texto de grabaciones (WAV).
- Sintesis de voz: generacion de respuestas habladas con un decodificador de voz causal; permite clonar la voz de referencia con un archivo de audio corto (usar solo voces autorizadas).
- Conversacion en vivo: escucha mientras habla, admite interrupciones y mantiene la memoria de la conversacion; muestra una imagen por segundo de la camara o pantalla, con acercamientos de dos planos durante la escucha.
- Uso de herramientas durante la llamada: function calling en formato OpenAI; el port incluye una herramienta de reloj de ejemplo y se pueden anadir herramientas propias.
- Razonamiento multimodal de un turno: preguntas de texto sobre imagen, preguntas habladas con imagen y respuestas escritas o habladas.
- Modo any-to-any: combinaciones de texto, imagen y audio en la entrada y texto o voz en la salida.

## Casos de uso

- Conversacion en vivo con camara o pantalla en un Mac local: el modelo escucha, ve una imagen por segundo y responde por voz con latencia en tiempo real (unos 0,2 s de escucha con camara y 0,5 s de habla en un M3 Ultra), ideal para asistencia personal sin salida de datos a la nube.
- Transcripcion de reuniones o grabaciones cortas: introducir un WAV y pedir la transcripcion literal; util porque el modelo acepta audio directamente y produce texto en ingles o chino.
- Accesibilidad: asistencia hablada con descripcion de escena o lectura de capturas de pantalla, proporcionando previamente una herramienta de OCR cuando se requiere exactitud en textos largos, ya que el modelo por si solo omite o inventa palabras en pasajes extensos.
- Agente con herramientas durante una llamada: conectar un reloj, un buscador web o una API del tiempo en formato OpenAI y consultarlos en mitad de la conversacion para responder con datos actualizados.
- Analisis de imagenes en un turno: descripcion de fotos, lectura de carteles y preguntas sobre contenido visual mediante mlx_vlm.generate con --image.
- Clonacion de voz para respuestas TTS: generar respuestas habladas con la voz de una grabacion de referencia corta, siempre que se cuente con autorizacion para usar esa voz.
- Desarrollo y pruebas de pipelines multimodales en Apple silicon: validar prototipos omni sin GPU CUDA, antes de pasar a produccion con las versiones GGUF y llama.cpp-omni.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del conversor indica explicitamente que no se ejecuto ningun benchmark; solo se realizaron pruebas manuales en un M3 Ultra (preguntas cortas de texto, una imagen con un cartel, una pregunta hablada, dos grabaciones con una imagen y una respuesta hablada transcrita literalmente).

Los unicos datos de rendimiento medidos son latencias en una llamada en vivo con la version 4-bit en un M3 Ultra: unos 0,2 s por segundo de escucha con camara, unos 0,4 s con pantalla y unos 0,5 s por segundo de habla, con un throughput aproximado de 100 tokens por segundo en texto.

## Requisitos de hardware

- Memoria estimada: unos 27 GB con voz, y algo mas en llamadas largas; los pesos ocupan 23,1 GB en disco. La model card estima unos 26 GB de memoria en uso real con habla.
- GPU: la model card solo reporta pruebas en un Apple M3 Ultra. Modelos de Apple silicon inferiores pueden no mantener la velocidad en tiempo real; no hay datos de rendimiento en otros chips.
- Cabida en GPU de consumo: no procede para GPU CUDA; en Apple silicon entra en un M3 Ultra (memoria unificada de 96 GB o superior). No se dispone de datos para M1, M2 o M3 base y Pro/Max.
- Despliegue: libreria mlx y mlx-vlm con una rama especifica (pull request 3087 en Neywa-Labs/mlx-vlm y rama minicpm-o-5.5-live de BurntToastGPT); para una turno a la vez, mlx_vlm.generate; para conversacion en vivo, el script live/page.py servido en http://localhost:8842. Para la version GGUF oficial y conversacion en vivo, llama.cpp-omni de OpenBMB.
- Latencia y throughput: unos 100 tokens por segundo en M3 Ultra; en llamada en vivo, alrededor de 0,2 s de procesamiento por segundo de camara, 0,4 s por segundo de pantalla y 0,5 s por segundo de habla.
- Consideraciones extra: la primera llamada descarga el decodificador de voz (unos 0,8 GB); con altavoces el modelo puede oirse a si mismo y detenerse, por lo que se recomiendan auriculares; otros programas que usen la GPU pueden provocar tartamudeo.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 MLX 4-bit (este) | 35B totales, 3B activos (MoE) | Texto, imagen, audio, voz | Apache-2.0 | Apple silicon con mlx-vlm (rama) | 23,1 GB en disco; conversacion en vivo con camara/pantalla |
| MiniCPM-o 5.5 original (openbmb) | 35B totales, 3B activos (MoE) | Texto, imagen, audio, voz | Apache-2.0 | CUDA y otros; pesos bfloat16 | Tamanos de pesos y requisitos no disponibles en la informacion proporcionada |
| MiniCPM-o 5.5 GGUF (openbmb) | 35B totales, 3B activos (MoE) | Texto, imagen, audio, voz | Apache-2.0 | llama.cpp-omni | Cuantizacion GGUF; conversacion en vivo con llama.cpp-omni |
| Conversion MLX 4-bit original (ahoybrotherbear) | 35B totales, 3B activos (MoE) | Texto, imagen, audio, voz | Apache-2.0 | Apple silicon con mlx-vlm (rama) | Mismos pesos que este repositorio; este es un espejo de josie-labs |

No se dispone de datos en la informacion proporcionada sobre otros modelos omni comparables de otros laboratorios.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Alucinacion: en textos largos mostrados en pantalla el modelo omite palabras e inventa algunas; la model card recomienda usar una herramienta de OCR que devuelva el texto cuando se necesita lectura literal.
- Limitaciones de contexto y memoria: el contexto maximo no esta documentado en la informacion disponible. En llamadas largas solo conserva aproximadamente el ultimo minuto y medio de imagenes de camara, o medio minuto de pantalla, mediante picture_tokens, para evitar ralentizaciones.
- Requisitos de software: la conversacion en vivo y el modelo requieren una rama no publicada de mlx-vlm (pull request 3087) y la rama minicpm-o-5.5-live; no funciona con versiones estables actuales de la libreria.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la clonacion de voz exige tener derecho a usar la voz de referencia; la model card lo advierte explicitamente.
- Caveats de produccion: el pipeline solo se ha probado en un M3 Ultra; la latencia en tiempo real exige responder cada segundo dentro de un segundo. Con altavoces el modelo puede oirse a si mismo. Otros procesos que usen la GPU provocan tartamudeo. No se ejecuto ningun benchmark, por lo que el rendimiento en tareas estandar no esta verificado.
- Responsabilidad: todos los creditos del modelo pertenecen a OpenBMB; este repositorio es solo un espejo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/josie-labs/MiniCPM-o-5_5-MLX-4bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Conversion original de ahoybrotherbear: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit
- Version GGUF oficial: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/openbmb
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Pull request 3087 de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3087
- Rama de mlx-vlm para conversacion en vivo (BurntToastGPT): https://github.com/BurntToastGPT/mlx-vlm/tree/minicpm-o-5.5-live
- Repositorio llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni

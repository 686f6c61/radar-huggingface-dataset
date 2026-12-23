# litert-community/Ternary-Bonsai-2-9B

## Resumen

Ternary-Bonsai-2-9B es un modelo multimodal (imagen-texto a texto) de 9.000 millones de parametros desarrollado por Prism ML y empaquetado por la comunidad litert-community para el runtime LiteRT-LM de Google AI Edge. Se trata de una version cuantizada a ternario (int2, con bloques de 128 pesos y una escala por bloque) del modelo Bonsai 2 9B, derivada del checkpoint base `prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`. Su proposito es ejecutar inferencia multimodal directamente en la GPU de un telefono Android, sin depender de la nube.

El artefacto distribuido en este repositorio es un unico fichero `.litertlm` de 4,30 GB (4.297.097.216 bytes) pensado exclusivamente para el backend GPU de LiteRT-LM. El modelo acepta una imagen y una instruccion de texto y devuelve texto, con soporte de conversaciones multi-turno y un modo de razonamiento configurable mediante etiquetas think que el autor desactiva por defecto en los ejemplos.

Su relevancia radica en la combinacion de tamano (9B) con una cuantizacion ternaria agresiva que reduce el peso en disco a unos 4,3 GB, permitiendo que un modelo de esta escala y con vision funcione en hardware movil de gama alta (Galaxy S26, Pixel 11 Pro XL) y en GPUs de portatil (Mac M4 Max). La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador de vision); familia derivada de Qwen3.5 segun los tags del repositorio |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en los ejemplos documentados (`max_num_tokens=2048`); maximo nativo no disponible |
| Tipos de cuantizacion | Ternaria int2 con block size 128 (una escala por cada 128 pesos) en las capas lineales; activaciones en fp16 o fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero unico de 4,30 GB, solo backend GPU |
| Backend | GPU exclusivamente (vision encoder y LLM en GPU) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer multimodal en la que un codificador de vision procesa la imagen y la proyecta en el espacio de tokens del modelo de lenguaje, que genera la respuesta de texto. Los tags del repositorio apuntan a la familia Qwen3.5 como base arquitectonica, y el checkpoint original procede de Prism ML (Bonsai 2 9B). La innovacion principal es la cuantizacion ternaria int2 de las capas lineales con bloques de 128 pesos y una escala compartida por bloque, lo que reduce drasticamente el espacio de almacenamiento y el ancho de banda de memoria necesario en inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del proceso de destilacion o cuantizacion aplicado por Prism ML. El modelo soporta un modo de razonamiento controlable mediante etiquetas think: el autor lo desactiva explicitamente en los scripts de ejemplo, tanto por `ThinkingConfig` como por la variable `enable_thinking` de la plantilla de chat. La decodificacion en los ejemplos es greedy (top-k 1, temperatura 0,0).

## Capacidades

- Generacion de texto a partir de una imagen y una instruccion de texto (image-text-to-text).
- Descripcion de imagenes: identificacion de objetos principales, escenas y detalles relevantes.
- Razonamiento basico y respuesta a preguntas cortas de conocimiento general (el autor documenta aciertos en preguntas como el opuesto de "hot").
- Conversaciones multi-turno con memoria del contexto dentro de la ventana de 2.048 tokens (el autor verifica que el modelo recuerda nombre y ciudad del usuario en el segundo turno).
- Modo de razonamiento opcional mediante etiquetas think, desactivable por configuracion.
- Ejecucion on-device en Android (GPU) y en macOS (GPU M4 Max).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistencia visual en movil sin conexion: el modelo puede describir fotos capturadas por el usuario directamente en la GPU del telefono, sin enviar imagenes a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta (documentos personales, fotos medicas) gracias a sus 4,3 GB de peso y ejecucion local.
- Accesibilidad para personas con discapacidad visual: integrado en una app Android mediante la API Kotlin de LiteRT-LM, el modelo puede narrar el contenido de una imagen en tiempo real con respuestas de hasta 64-96 tokens, tal como se documento en el Galaxy S26.
- Clasificacion y moderacion de imagenes en el dispositivo: permite etiquetar o filtrar contenido en el propio terminal antes de subirlo, reduciendo coste de servidor y latencia.
- Chat multimodal de corta duracion: conversaciones de tres turnos o menos que combinan contexto textual e imagenes, utiles en asistentes de compras o soporte tecnico donde el usuario envia una foto del producto o del error.
- Prototipado de aplicaciones de vision en portatil: con el backend GPU de LiteRT-LM en un Mac M4 Max se puede validar el comportamiento del modelo antes de portarlo a Android, usando el script Python documentado.
- Extraccion de informacion de imagenes simples en campo: lectura de carteles, etiquetas o paneles fotografiados en entornos sin conectividad, con la ventaja de que el modelo corre integramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta comprobaciones cualitativas frente a la referencia en float32 de Prism ML: en el Galaxy S26, 8 de 8 respuestas cortas coincidieron textualmente con la referencia, y en el Mac M4 Max, 7 de 8 coincidieron (la restante fue correcta con redaccion mas larga). Las descripciones de dos fotos nombran los mismos objetos principales que la referencia en ambos dispositivos.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero pesa 4,30 GB; se necesita espacio libre equivalente mas la memoria de trabajo para activaciones (fp16 por defecto, fp32 tambien soportado) y el codificador de vision.
- GPU moviles verificadas: Galaxy S26 (SM-S942Q) y Pixel 11 Pro XL (este ultimo mediante la app Google AI Edge Gallery).
- GPU de escritorio verificada: Mac M4 Max.
- Backend CPU: no funcional. Con litert-lm 0.20.1 el motor falla al crearse (XNNPACK: `unsupported datatype (INT2)`); con 0.21.0 falla en el primer mensaje (`allow_blockwise was not true`) y ambos terminan con `Failed to allocate tensors`. Ademas, el proceso sale con codigo 0 aunque imprima `An error occurred`, por lo que hay que comprobar el texto de la respuesta.
- Opciones de despliegue: API Python de LiteRT-LM (litert-lm 0.20.1 y litert-lm-api 0.21.0), CLI `litert_lm_advanced_main` (v0.20.2) y API Kotlin de LiteRT-LM para Android; app Google AI Edge Gallery. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor limita las respuestas a 64 tokens (96 en chat) en las pruebas moviles, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B (LiteRT-LM) | 9B | 2.048 tokens en ejemplos | Ternaria int2, block 128 | Apache 2.0 | Solo GPU (Android, macOS) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B | no disponible | 2 bits MLX | no disponible | MLX (Apple Silicon) |
| Modelos de vision on-device de 3-4B (p. ej. familia Gemma 3n) | 3-4B | no disponible | int4/int8 | licencias variadas | Android, Web, CPU/GPU |

La comparativa con alternativas concretas no esta respaldada por datos de la informacion proporcionada; los modelos de la tabla distintos del primero se citan como categoria y sus cifras exactas no estan disponibles en esta ficha.

## Limitaciones y advertencias

- El modelo solo funciona en el backend GPU de LiteRT-LM; el backend CPU falla con errores de tipo de dato INT2 y de asignacion de tensores.
- Los fallos de ejecucion pueden devolver codigo de salida 0 con el mensaje `An error occurred`; hay que validar el contenido de la respuesta y no solo el codigo de retorno.
- El autor recomienda un motor por conversacion; reutilizar un motor para varias conversaciones puede provocar diferencias respecto a la referencia (se observo en el tercer turno de un chat de tres turnos).
- La ventana de contexto documentada es de 2.048 tokens; no se conoce el maximo nativo ni el comportamiento mas alla de ese limite.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion; al ser un modelo de 9B cuantizado a int2, cabe esperar degradacion frente a la version float32, aunque el autor reporta alta coincidencia en tareas cortas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales de Prism ML deben verificarse por separado si se redistribuyen.
- El repositorio tiene muy poca traccion (68 descargas, 0 likes) y la documentacion se limita a pruebas cualitativas en tres dispositivos; no hay garantias de estabilidad en produccion.
- El fichero distribuido tiene una cabecera modificada respecto al original (hash SHA-256 de la seccion de metadatos del LLM reescrito), segun indica el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-9B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- LiteRT-LM (libreria y runtime): no se proporciona URL en la informacion disponible
- App Google AI Edge Gallery: no se proporciona URL en la informacion disponible

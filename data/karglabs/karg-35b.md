# Karglabs/KARG-35B

## Resumen

KARG-35B es una redistribución y recompresión de pesos derivada de `mlx-community/Qwen3.6-35B-A3B-4bit`, a su vez una cuantización de 4 bits del modelo Qwen3.6-35B-A3B desarrollado por el equipo Qwen de Alibaba Cloud. La ficha pertenece a Karglabs y está etiquetada con el pipeline `text-generation`, los tags `karg` y `apple-silicon`, y la licencia Apache 2.0. El propósito declarado por el autor no es ofrecer un modelo de propósito general, sino los artefactos de pesos que consume KARG, una aplicación de IA para Macs con Apple Silicon que descarga estos ficheros automáticamente la primera vez que los necesita.

El repositorio ocupa 17,5 GB y contiene un `manifest.json` con el tamaño y el SHA-256 de cada fichero, de modo que la aplicación verifica la integridad tras la descarga. La model card advierte de forma explícita de que estos pesos solo funcionan en el motor propio de KARG y no cargan en Transformers, MLX, llama.cpp ni Ollama; para esos entornos debe usarse el modelo original. Los cambios respecto al modelo base se limitan a una compresión adicional de los pesos, su reorganización para el motor de KARG, la exclusión de las partes de imagen y vídeo (solo se conserva el texto) y el mantenimiento sin cambios del tokenizador y de la plantilla de chat.

Su relevancia es acotada pero práctica: documenta un caso de redistribución cuantizada con verificación de integridad dirigida a un runtime de inferencia local en Apple Silicon, e ilustra un patrón habitual en el ecosistema open source, el de artefactos ligados a una aplicación concreta que no son portables a los frameworks estándar. Los parámetros totales y activos no se detallan en la model card; por el identificador del modelo base (35B-A3B) cabe esperar una arquitectura MoE de aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos, aunque el autor no publica estos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.6-35B-A3B; clave de nombre A3B compatible con MoE, sin confirmar en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos comprimidos por encima del 4 bits del modelo intermedio `mlx-community/Qwen3.6-35B-A3B-4bit`; numero de bits no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (formato propietario del motor de KARG, con `manifest.json` de tamanos y SHA-256); no compatible con Transformers, MLX, llama.cpp ni Ollama |
| Tamano del repositorio | 17.5 GB |
| Modelo base | mlx-community/Qwen3.6-35B-A3B-4bit (relacion: quantized) |
| Modalidades | solo texto (imagen y video excluids) |
| Tokenizador y plantilla de chat | sin cambios respecto al modelo base |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura interna, los datos de entrenamiento, el proceso de alineamiento (RLHF, DPO u otros) ni las tecnicas de optimizacion del modelo. Todo lo que la model card indica sobre el origen es la cadena de derivacion: Qwen3.6-35B-A3B (Qwen, Alibaba Cloud) pasó a `mlx-community/Qwen3.6-35B-A3B-4bit` y de ahí a KARG-35B. Por la nomenclatura habitual de Qwen, "35B-A3B" codifica un modelo de mezcla de expertos con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, cifra que debe tomarse como inferencia terminologica y no como dato confirmado por el autor.

Los cambios tecnicos que declara Karglabs son tres: compresion adicional de los pesos y reorganizacion para su propio motor, eliminacion de los componentes multimodales (imagen y video) para quedarse solo con la parte textual, y conservacion del tokenizador y la plantilla de chat del modelo base. El autor advierte de que, como consecuencia de la recompresion, algunas respuestas pueden ser ligeramente peores que las del original. No se detalla el metodo de cuantizacion, la epoca de corte ni la tasa de bits efectiva.

## Capacidades

- Generacion de texto en modo conversacional, con la plantilla de chat del modelo base sin modificar.
- Razonamiento y conocimiento general heredados de Qwen3.6-35B-A3B, en la medida en que la recompresion adicional no los degrade.
- Capacidades multimodales no disponibles: la redistribucion elimina las partes de imagen y video.
- Tool calling, uso de agentes y razonamiento multi-paso: no disponibles de forma verificable en la model card; depende de la plantilla de chat heredada y del motor de KARG.
- Idiomas: no disponibles; la ficha de Hugging Face no declara ninguno.
- Modo de razonamiento o etiquetas think: no disponible como caracteristica documentada en esta ficha.
- Ejecucion restringida a KARG, la aplicacion de escritorio para Macs con Apple Silicon.

## Casos de uso

- Uso como asistente local en Mac con Apple Silicon: es el unico escenario para el que el artefacto esta disenado; la aplicacion KARG descarga los 17,5 GB, valida cada fichero contra el `manifest.json` y ejecuta la inferencia en su propio motor.
- Generacion de texto y asistencia de escritura sin salida a red: al tratarse de pesos descargados y verificados localmente, encaja en flujos de trabajo donde el texto no debe salir del equipo.
- Prototipado de aplicaciones de escritorio con inferencia local en Apple Silicon: util para integrar una experiencia de chat en una app macOS sin depender de APIs externas, aceptando la dependencia del motor de KARG.
- Resumen y reformulacion de documentos en local: tareas de un solo turno o de conversacion corta donde la calidad del base de 35.000 millones de parametros es mas que suficiente.
- Reproduccion e instalacion verificable: el `manifest.json` con SHA-256 permite auditar la integridad de los pesos, algo relevante en entornos con requisitos de trazabilidad.
- Referencia para quien construya un pipeline propio de cuantizacion y empaquetado: la ficha sirve como ejemplo documentado de redistribucion de pesos con verificacion de integridad y recorte de modalidades.
- No es adecuado como caso de uso para el que no esta previsto cargar los pesos en LiteLLM, vLLM, llama.cpp, Ollama o MLX, ni en servidores Linux con GPU; para esos escenarios debe usarse `Qwen/Qwen3.6-35B-A3B` o `mlx-community/Qwen3.6-35B-A3B-4bit`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Macs con Apple Silicon; el tag `apple-silicon` y la naturaleza de la aplicacion apuntan a memoria unificada del SoC, no a GPU dedicadas.
- Memoria necesaria estimada: el paquete completo de pesos ocupa 17,5 GB, por lo que hace falta al menos esa cantidad de memoria unificada mas el margen del runtime y del contexto; no se publica cifra oficial.
- GPU recomendadas: no disponible. No se documenta compatibilidad con NVIDIA, AMD ni aceleradores de servidor.
- Modelos comparables en memoria: por tamano de pesos, corresponderia a un Mac con 32 GB de memoria unificada o superior; el autor no lo confirma.
- Opciones de despliegue: exclusivamente KARG. Transformers, MLX, llama.cpp y Ollama no son compatibles segun el propio autor.
- Latencia y throughput: no disponibles.
- Almacenamiento: aproximadamente 17,5 GB libres, mas el espacio temporal de descarga y verificacion.

## Comparativa con modelos similares

| Modelo | Origen | Tamano | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KARG-35B | Karglabs (derivado) | 17.5 GB de pesos | no disponible | propietario de KARG | apache-2.0 | HF, solo util dentro de KARG |
| mlx-community/Qwen3.6-35B-A3B-4bit | mlx-community (derivado) | no disponible | no disponible | MLX 4 bits | apache-2.0 (segun el modelo base) | HF, ejecutable con MLX en Apple Silicon |
| Qwen/Qwen3.6-35B-A3B | Qwen, Alibaba Cloud | no disponible (nombre: 35B totales / A3B activos) | no disponible | safetensors de referencia y cuantizaciones | apache-2.0 | HF, soportado por los frameworks habituales |

## Limitaciones y advertencias

- No es portable: los pesos solo cargan en el motor de KARG y no funcionan con Transformers, MLX, llama.cpp ni Ollama.
- Degradacion por recompresion: el propio autor advierte de que algunas respuestas pueden ser ligeramente peores que las del original, porque la cuantizacion es mas agresiva que la de 4 bits de partida.
- Sin multimodalidad: se han eliminado las partes de imagen y video, de modo que no sirve para tareas de vision.
- Sesgos y alucinaciones: no se han publicado evaluaciones; hereda los del modelo base, sobre el que tampoco hay datos en la informacion proporcionada.
- Idiomas: no declarados; si se necesita cobertura multilingue debe verificarse en la ficha de Qwen.
- Licencia: Apache 2.0 con enlace al `LICENSE` de `Qwen/Qwen3.6-35B-A3B`, por lo que el uso comercial esta permitido; conviene revisar `NOTICE` por las atribuciones que imponga.
- Sin relacion oficial: KARG y KARG-35B no estan hechos ni respaldados por Qwen ni por Alibaba Cloud; no hay soporte ni garantias del proveedor original.
- Senales de adopcion nulas: 0 descargas y 0 likes en el momento de la consulta, con repositorio creado el 25 de diciembre de 2026; se trata de un artefacto muy reciente y sin validacion de terceros.
- Riesgo operativo de descarga: la aplicacion descarga 17,5 GB en la primera ejecucion; conviene prever espacio y una conexion estable, y comprobar el `manifest.json` tras la descarga.

## Enlaces

- Repositorio de KARG-35B: https://huggingface.co/Karglabs/KARG-35B
- Modelo base intermedio: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Contacto del autor: karglabs@gmail.com

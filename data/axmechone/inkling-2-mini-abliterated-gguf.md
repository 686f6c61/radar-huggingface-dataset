# axmechone/Inkling-2-Mini-abliterated-GGUF

## Resumen

Inkling-2-Mini-abliterated-GGUF es la distribucion en formato GGUF del modelo orcarouter/Inkling-2-Mini-abliterated, una version con alineamiento de seguridad reducido (abliterated) del Inkling 2 Mini desarrollado por Thinking Machines. Este repositorio, mantenido por axmechone, unicamente contiene los pesos cuantizados y no altera el comportamiento del modelo base; su proposito es facilitar la ejecucion local mediante llama.cpp de un modelo que, de otro modo, solo estaria disponible en safetensors BF16.

A pesar del calificativo "Mini", el modelo cuenta con 26.070.385.152 parametros fisicos totales y unos 3.400 millones activos por token, al ser un modelo de mezcla de expertos (MoE) con 128 expertos enrutados y 8 activos. Su arquitectura inkling2_loop aplica 24 capas decodificadoras, pero el nucleo central (capas 6 a 18) se ejecuta tres veces con pesos compartidos, resultando en 48 aplicaciones de capa por token. Incorpora atencion hibrida (ventana deslizante local mas capas globales) con un contexto nativo de 1 millon de tokens y capacidad multimodal nativa mediante un proyector de vision.

El modelo es relevante para desarrolladores que necesitan un MoE multimodal de contexto muy largo ejecutable en hardware local con llama.cpp reciente, y para investigadores interesados en el efecto de la abliteracion sobre los rechazos del modelo. La licencia Apache 2.0 heredada permite uso comercial, aunque la reduccion del alineamiento de seguridad traslada al usuario toda la responsabilidad sobre el comportamiento y las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer MoE con capas en bucle y atencion hibrida) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | 1.000.000 tokens nativo |
| Tipos de cuantizacion | Q8_0 y Q6_K (mas BF16 de referencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas decodificadoras. El diseno inkling2_loop reutiliza los pesos del nucleo central (capas 6 a 18) ejecutandolas tres veces, lo que produce 48 aplicaciones de capa por token sin incrementar el numero de parametros fisicos. Cada capa es un MoE con 128 expertos enrutados, 8 activos y ningun experto compartido. La atencion es hibrida: combina capas de ventana deslizante local con capas globales, lo que permite alcanzar un contexto nativo de 1 millon de tokens. La multimodalidad es nativa, con un vision transformer que proyecta las imagenes al espacio oculto del texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La variante abliterated fue producida por un tercero (orcarouter) reduciendo el alineamiento de seguridad del modelo original de Thinking Machines. Esta distribucion GGUF se genero convirtiendo los safetensors BF16 a GGUF BF16 y cuantizando despues con llama-quantize, sin recuantizar ficheros ya cuantizados y sin matriz de importancia (innecesaria a Q6/Q8). Algunos tensores (consultas entre pasadas del bucle y pesos de control del bucle) se mantienen deliberadamente en F32 porque la implementacion de referencia no los cuantiza. Incluye un cabezal de decodificacion especulativa MTP opcional (dspark) para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento y comprension de lenguaje natural en ingles.
- Entrada multimodal de texto e imagen mediante el proyector de vision (fichero mmproj, obligatorio para vision).
- Decodificacion especulativa opcional mediante el cabezal draft (dspark) emparejado con un modelo objetivo.
- Ejecucion local con llama.cpp, incluyendo servidor HTTP (llama-server) y CLI multimodal (llama-mtmd-cli).
- Comportamiento con rechazos reducidos (abliterated): responde a peticiones que el modelo original rechazaria.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 1 millon de tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin trocear, manteniendo coherencia entre secciones distantes.
- Descripcion y analisis de imagenes en local: cargando el fichero mmproj junto al modelo, se pueden generar descripciones, extraer texto de capturas o responder preguntas sobre fotografias sin enviar datos a servicios externos.
- Asistente conversacional privado: el despliegue con llama-server sobre hardware propio permite mantener conversaciones multi-turno con contexto largo sin dependencia de la nube, adecuado para entornos con requisitos de confidencialidad.
- Investigacion sobre alineamiento y seguridad: la variante abliterated sirve para estudiar como la reduccion del alineamiento afecta a la tasa de rechazos y a la calidad de las respuestas, comparandola con el modelo original.
- Prototipado de aplicaciones multimodales: el cabezal de vision y la API de llama.cpp permiten construir demos de image-text-to-text en estaciones de trabajo con GPU de gama alta.
- Generacion acelerada en produccion: el cabezal dspark de decodificacion especulativa reduce la latencia en cargas interactivas cuando se empareja con el modelo objetivo, util para servicios de chat con requisitos de tiempo de respuesta.
- Evaluacion de arquitecturas MoE con capas en bucle: investigadores pueden medir el equilibrio entre parametros fisicos (26,4B) y activos (3,4B) en tareas de razonamiento y compararlo con MoE convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validacion realizada por el autor se limita a comprobar la carga correcta de los ficheros Q8_0 y Q6_K con llama-cli, verificacion de metadatos (arquitectura, recuento de expertos, parametros de ventana deslizante), generacion coherente sin errores de forma de tensor y presencia del proyector de vision y del cabezal draft. No se realizo un estudio de divergencia KL ni de perplejidad frente a la referencia BF16, por lo que no hay medicion numerica de la perdida de calidad por cuantizacion.

## Requisitos de hardware

- VRAM estimada: unos 27,8 GB para Q8_0 y unos 23,5 GB para Q6_K, mas 639 MB del proyector de vision y 749 MB del cabezal draft si se usan.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 6000 Ada o cualquier GPU con 24 GB o mas para Q6_K; para Q8_0 se recomienda 32 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q6_K y contexto moderado; Q8_0 requiere tarjetas de 32 GB o mas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp reciente de upstream (commit 7f6ead10de4fdc3ddd5028db4de6d1dd3d8694b2 o posterior) con llama-cli, llama-mtmd-cli o llama-server. Requiere que el binario soporte la arquitectura inkling2_loop; los forks desactualizados fallaran al cargar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated | 26,4B | ~3,4B | 1M | Si (vision) | Apache 2.0 | GGUF, safetensors |
| Modelos MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo abliterated: el alineamiento de seguridad esta reducido, por lo que puede generar contenido que el modelo original rechazaria. El autor declara que el comportamiento y el uso son responsabilidad del usuario.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual.
- La cuantizacion no se valido con estudio de perplejidad o divergencia KL frente a BF16; la calidad se confirma solo por carga correcta y generacion coherente.
- Requiere una version muy reciente de llama.cpp con soporte de inkling2_loop; los forks y builds empaquetados antiguos fallaran al cargar con errores de arquitectura o de forma de tensor.
- Para entrada de imagen es obligatorio cargar el fichero mmproj; sin el, el modelo funciona solo con texto.
- El tamano de los ficheros refleja los 26,4B parametros fisicos, no los 3,4B activos; no es un modelo ligero y no cabe en GPU de gama media-baja.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original de Thinking Machines antes de desplegar en produccion.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/axmechone/Inkling-2-Mini-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp

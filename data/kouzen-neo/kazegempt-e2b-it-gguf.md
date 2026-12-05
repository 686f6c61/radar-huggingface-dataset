# kouzen-neo/KazeGemPT-E2B-it-GGUF

## Resumen

KazeGemPT-E2B-it-GGUF es la distribucion en formato GGUF del modelo KazeGemPT-E2B-it, desarrollado por el usuario kouzen-neo. Se trata de un modelo de traduccion automatica especializado en manga, disenado para traducir texto entre japones, ingles e indonesio. El repositorio contiene una cuantizacion Q4_K_M de aproximadamente 3,4 GB, pensada para ejecucion local con llama.cpp y clientes compatibles con la API de OpenAI.

El modelo base cuenta con 4.628.569.635 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de aproximadamente 4,6 mil millones de parametros. La nomenclatura "E2B" del nombre sugiere una variante orientada a traduccion, aunque la model card no detalla explicitamente la arquitectura interna mas alla de indicar que es un modelo de solo texto.

La relevancia de esta ficha radica en que se trata de un modelo pequeño, con licencia Apache 2.0 y empaquetado listo para desplegar en local, lo que lo hace atractivo para pipelines de traduccion de manga que requieran privacidad o ejecucion sin conexion. No obstante, la informacion publicada por el autor es muy limitada: no se detallan datos de entrenamiento, benchmarks ni arquitectura mas alla de lo basico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de solo texto; no se detalla en la model card) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 8192, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | japones (ja), ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no proporciona informacion sobre la arquitectura del modelo base, mas alla de indicar que es un modelo de solo texto ("Text only"). No se especifica si se trata de un transformer denso, un modelo MoE, un hibrido SSM ni ninguna innovacion concreta en atencion o decodificacion. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

El unico dato tecnico relevante es el numero de parametros (4,628 mil millones) y el hecho de que el modelo base se distribuye en safetensors mientras que este repositorio ofrece una cuantizacion Q4_K_M de 3,4 GB. Para obtener informacion sobre el formato de prompt, resultados y limitaciones conocidas, la model card remite explicitamente a la ficha del modelo base KazeGemPT-E2B-it, que no forma parte de la informacion proporcionada en esta busqueda.

## Capacidades

- Traduccion de texto entre japones, ingles e indonesio, con especial orientacion al dominio del manga.
- Generacion de texto conversacional (la etiqueta "conversational" aparece en los tags del repositorio).
- Ejecucion local mediante llama.cpp con servidor compatible con la API de OpenAI.
- Soporte de plantilla de chat mediante la flag `--jinja` en llama.cpp.
- Capacidad de desactivar el modo de razonamiento mediante `--reasoning off` (la model card lo menciona como opcion de arranque).
- Modelo de solo texto: no soporta vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de la flag de razonamiento mencionada.

## Casos de uso

- Traduccion de dialogos de manga del japones al ingles o al indonesio: el modelo esta especializado en este dominio y puede procesar lineas de dialogo y texto de bocadillos en pipelines por lotes, aprovechando su tamano reducido para ejecutarse en hardware modesto.
- Traduccion de manga en local sin conexion: al distribuirse en GGUF Q4_K_M de 3,4 GB, puede ejecutarse en un portatil con GPU consumer o incluso en CPU, lo que permite procesar capitulos completos sin enviar contenido a servicios externos.
- Preprocesado en pipelines de scanlation: integracion como paso de traduccion automatica antes de la revision humana, usando el servidor compatible con OpenAI que arranca llama.cpp para conectar con herramientas de gestion de proyectos.
- Traduccion asistida para lectores de manga en indonesio: el soporte nativo de id junto con ja e en permite generar versiones en indonesio de obras japonesas sin pasar por el ingles como idioma puente.
- Prototipado de aplicaciones de traduccion: gracias a la licencia Apache 2.0 y al formato GGUF, se puede integrar en demos y productos internos sin restricciones de uso comercial, usando clientes como Kazeru (KZRS) con proveedor personalizado.
- Evaluacion comparativa de traductores especializados: sirve como linea base ligera para comparar calidad de traduccion ja-en-id frente a modelos mayores en tareas de dominio manga, con un coste de inferencia muy bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con la cuantizacion Q4_K_M de 3,4 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070); tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media con al menos 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), y por compatibilidad de API de OpenAI, cualquier cliente que apunte a `http://127.0.0.1:8080/v1`. No se documenta soporte explicito de vLLM, TGI, Ollama u otros motores en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KazeGemPT-E2B-it-GGUF | 4.628.569.635 | no disponible | ja, en, id | Apache 2.0 | GGUF |
| Alternativas de traduccion ja-en de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta sesgos conocidos, tasas de alucinacion ni limitaciones especificas del modelo.
- Solo soporta tres idiomas (ja, en, id); no se garantiza calidad fuera de ese conjunto.
- Modelo de solo texto: no procesa imagenes, por lo que la deteccion de bocadillos y OCR deben realizarse con herramientas externas en un pipeline de manga.
- La longitud de contexto nativa no esta confirmada; el valor `-c 8192` del ejemplo es una configuracion de arranque de llama.cpp, no necesariamente el contexto de entrenamiento.
- No se documenta soporte de tool calling, lo que limita su uso en agentes que requieran invocar funciones.
- El repositorio tiene muy pocas descargas (213) y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar la ficha del modelo base por si existieran condiciones adicionales no reflejadas en este repositorio derivado.
- Al ser una cuantizacion Q4_K_M, puede existir una perdida de calidad respecto al modelo base en safetensors, especialmente en traducciones de matices o terminologia especifica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-GGUF
- Modelo base: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it
- Cliente Kazeru (KZRS): https://kazeru.kouzen.my.id

# jc-builds/SmolVLM2-256M-Video-Instruct-GGUF

## Resumen

SmolVLM2-256M-Video-Instruct-GGUF es un paquete de cuantizacion en formato GGUF del modelo multimodal SmolVLM2-256M-Video-Instruct, desarrollado originalmente por Hugging Face (HuggingFaceTB). El modelo resuelve la tarea de image-text-to-text: recibe una imagen y un prompt de texto, y genera una respuesta en lenguaje natural. Su relevancia radica en que es un modelo extremadamente pequeno (162,97 millones de parametros reales en safetensors) disenado para ejecutarse en dispositivos con recursos muy limitados, como telefonos iPhone.

Este repositorio concreto, publicado por jc-builds, no introduce pesos nuevos: los ficheros GGUF son copias byte a byte de la distribucion oficial de ggml-org. Lo que anade el autor es una seleccion de ficheros, una configuracion movil (haplo.json), pruebas de compatibilidad y documentacion orientada a la app Haplo. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo pertenece a la familia SmolVLM2 de Hugging Face, que combina un codificador visual con un modelo de lenguaje pequeno. La variante de 256M esta pensada para captions de imagenes y preguntas simples sobre una unica imagen. El paquete ocupa 235 MB en total (131,2 MB del modelo Q4_K_M y 103,8 MB del proyector Q8_0) y se recomienda un dispositivo con al menos 4 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + modelo de lenguaje); arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | 162.974.016 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el preset movil de Haplo; contexto de entrenamiento no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo) y Q8_0 (proyector mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base SmolVLM2-256M-Video-Instruct mas alla de que es un modelo image-text-to-text de la familia SmolVLM2 de Hugging Face. Se trata de un modelo multimodal que combina procesamiento de imagen y generacion de texto, con 162.974.016 parametros totales en pesos safetensors. El nombre original incluye "Video", pero el preset para iPhone documentado en este repositorio se centra en imagenes estaticas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Este repositorio no ha reentrenado los pesos: los ficheros GGUF son copias byte a byte de la distribucion de ggml-org, fijada a una version concreta. La innovacion practica del paquete es la configuracion movil: contexto limitado a 2.048 tokens, batches de hasta 64 tokens, y ajuste dinamico de contexto y batch segun memoria libre, condiciones termicas y energia. El proyector Q8_0 debe acompanar al modelo Q4_K_M.

## Capacidades

- Generacion de texto a partir de una imagen: responde preguntas simples sobre el contenido de una unica imagen.
- Captions de imagenes: describe el contenido visual de forma breve.
- Preguntas sobre color dominante y atributos visuales basicos.
- Conversacion de un solo turno por imagen: Haplo procesa una imagen estatica por turno.
- Ejecucion on-device en iPhone mediante llama.cpp y la app Haplo (version 1.3.0 o posterior).
- Compatibilidad con runtimes GGUF alternativos aplicando manualmente los ajustes (plantilla de chat embebida, temperatura 0.1, top-k 20, top-p 0.9, min-p 0, repetition penalty 1.02).
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Descripcion rapida de imagenes en el movil: el modelo genera un caption breve de una foto tomada con el iPhone, sin enviar datos a la nube, gracias a sus 235 MB y su ejecucion local en llama.cpp.
- Preguntas puntuales sobre una imagen: por ejemplo, identificar el color dominante de una foto; el preset de Haplo procesa una imagen por turno con contexto de 2.048 tokens.
- Clasificacion visual simple en apps moviles: integrar el modelo en una app iOS para etiquetar imagenes por atributos basicos (color, presencia de objetos grandes) sin conexion.
- Asistencia a personas con discapacidad visual en tareas acotadas: describir una imagen concreta en el dispositivo, con la advertencia de que los detalles finos y las relaciones espaciales pueden ser poco fiables.
- Prototipado de pipelines multimodales: usar el par Q4_K_M + proyector Q8_0 como base de pruebas en llama.cpp antes de escalar a modelos mayores.
- Educacion y demos: mostrar en un aula o demo como funciona un modelo vision-lenguaje pequeno ejecutandose en hardware de consumo, con memoria recomendada de 4 GB.
- Filtrado previo en dispositivos: descartar o etiquetar imagenes localmente antes de enviarlas a un modelo mayor en servidor, reduciendo coste y latencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona pruebas de compatibilidad: el par modelo-proyector identifico el color dominante de tres imagenes sinteticas en un Apple M2 y de una imagen roja en un simulador de iPhone. El propio autor indica que estas pruebas no miden la precision visual general, solo la compatibilidad bajo las condiciones descritas.

## Requisitos de hardware

- VRAM/memoria estimada: 235 MB de descarga total; se sugiere un dispositivo con al menos 4 GB de memoria disponible para la app.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo documentado es iPhone (y pruebas en Apple M2).
- Cabe en GPU de consumo: si, por su tamano (menos de 250 MB en cuantizacion Q4_K_M + Q8_0) es viable en practicamente cualquier GPU de consumo y en moviles.
- Opciones de despliegue: llama.cpp; app Haplo 1.3.0 o posterior en iPhone; otros runtimes GGUF aplicando manualmente los ajustes.
- Latencia y throughput: no disponibles. El autor advierte que velocidad, memoria disponible y bateria varian en telefonos fisicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-256M-Video-Instruct (este paquete GGUF) | 162,97 M | 2.048 tokens en preset movil; entrenado no disponible | Apache 2.0 | GGUF en Hugging Face; app Haplo |
| SmolVLM2-256M-Video-Instruct (original HuggingFaceTB) | 162,97 M | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| SmolVLM2-256M-Video-Instruct-GGUF (ggml-org) | 162,97 M | No disponible | Apache 2.0 | GGUF oficial en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El texto pequeno, el conteo exacto, los detalles finos y las relaciones espaciales pueden ser poco fiables.
- Haplo procesa una sola imagen estatica por turno; aunque el nombre original incluye "Video", el preset para iPhone se centra en imagenes fijas.
- Las pruebas de compatibilidad realizadas (tres imagenes sinteticas en M2 y una imagen roja en simulador) no miden la precision visual general.
- El preset movil limita el contexto a 2.048 tokens y batches de 64 tokens; son limites de configuracion de la app, no del contexto entrenado del modelo.
- El autor recomienda verificar de forma independiente los resultados importantes.
- Velocidad, memoria disponible y bateria varian entre telefonos fisicos.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico en la informacion disponible; como todo modelo generativo, puede producir descripciones incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE para la atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jc-builds/SmolVLM2-256M-Video-Instruct-GGUF
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct/tree/9cda5c165b28c68a52e9bb542d2b89f0f6963709
- Distribucion GGUF oficial (ggml-org): https://huggingface.co/ggml-org/SmolVLM2-256M-Video-Instruct-GGUF/tree/a48f519adb9e5a5f262e3a5004fb9a88fcfca54e

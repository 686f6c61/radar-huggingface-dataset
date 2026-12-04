# 1bit-MONSTER/Zamba2-VL-1.2B-GGUF

## Resumen

Zamba2-VL-1.2B-GGUF es la conversion a formato GGUF del modelo multimodal Zamba2-VL-1.2B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje Zamba2 con una torre de vision heredada de Qwen2.5-VL, lo que permite procesar imagenes y texto de forma conjunta. El resultado es un modelo compacto de aproximadamente 1.727 millones de parametros totales, con licencia Apache 2.0, pensado para despliegue local en entornos con recursos limitados.

La relevancia de esta publicacion reside en dos factores. Por un lado, Zamba2 emplea una arquitectura hibrida que alterna bloques de atencion con bloques de espacio de estados (SSM), lo que reduce el coste computacional en contextos largos frente a un transformer puro. Por otro, la conversion a GGUF con un conversor propio y una plantilla de chat compatible con el modelo original facilita su ejecucion en motores de inferencia locales como llama.cpp o el motor 1bit.

El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de vision en F16. La validacion reportada por el autor alcanza una similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan frente a las embeddings de referencia de transformers, lo que indica una conversion fiel. No obstante, el autor advierte de fallos conocidos en la GPU HRX de su propio motor para esta arquitectura, tanto en texto como en imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Zamba2 (atencion + SSM) con torre de vision Qwen2.5-VL |
| Parametros totales | 1.727.455.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-1.2B combina el modelo de lenguaje Zamba2 de Zyphra con una torre de vision tomada de Qwen2.5-VL. Zamba2 es una arquitectura hibrida que intercala capas de atencion con capas de espacio de estados (SSM), un diseno orientado a mejorar la eficiencia en el procesamiento de secuencias largas reduciendo el coste de atencion cuadratico. La torre de vision se encarga de proyectar las imagenes a embeddings que el modelo de lenguaje consume junto con el texto.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. Lo que si documenta el autor de la conversion es el proceso de cuantizacion: el modelo de lenguaje se convierte a Q8_0 y la torre de vision se mantiene en F16, con una plantilla de chat que replica la colocacion de imagenes del modelo original de Zyphra. La validacion de embeddings frente a transformers confirma la fidelidad numerica de la conversion.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Comprension de imagenes: identificacion de formas, colores y disposicion espacial.
- Lectura de texto en imagenes (OCR basico), con precision limitada segun la validacion del autor.
- Procesamiento multimodal conjunto de imagen y texto en una misma peticion.
- Compatibilidad con plantillas de chat Jinja para el formateo correcto de turnos e imagenes.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido o thinking: no disponible.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de un documento y extraer texto y estructura basica, aprovechando la torre de vision Qwen2.5-VL y su capacidad de lectura de caracteres, aunque con precision limitada en texto complejo.
- Clasificacion de imagenes en local: para tareas de etiquetado de formas, colores y composicion, el modelo cabe en hardware de consumo y puede ejecutarse sin conexion, lo que resulta adecuado en entornos con requisitos de privacidad.
- Asistentes conversacionales multimodales: integrado en una aplicacion de chat, permite al usuario adjuntar imagenes y mantener una conversacion multi-turno sobre ellas, con la ventaja de un modelo de 1.7B parametros que se ejecuta en CPU.
- Prototipado de pipelines de vision-lenguaje: investigadores pueden validar rapidamente hipotesis con un modelo pequeno antes de escalar a variantes mayores de la familia Zamba2.
- Educacion y demostraciones: su tamano reducido y licencia Apache 2.0 lo hacen idoneo para talleres y cursos donde se ensena inferencia local de modelos multimodales con llama.cpp.
- Procesamiento por lotes en CPU: el autor confirma que la ruta de CPU funciona correctamente para imagenes, por lo que puede usarse en servidores sin GPU para tareas de extraccion de informacion visual a baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de validacion de la conversion: similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan frente a las embeddings de transformers, y una prueba cualitativa sobre una imagen sintetica con formas y texto.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3.2 GB en total (Q8_0 del modelo de lenguaje mas F16 de la torre de vision), por lo que se necesita al menos ese espacio en memoria o VRAM para cargar ambos ficheros.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor menciona que la GPU HRX de su motor falla con esta arquitectura en la version v2026.49-rc1.
- GPU de consumo: por el tamano del repositorio (3.2 GB), es plausible que quepa en GPU de consumo con 6 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Despliegue: motor 1bit (`1bit serve`) y fork de llama.cpp del autor, con la opcion `--jinja` para usar la plantilla de chat embebida. Para imagenes en HRX se recomienda la ruta de CPU (`--device cpu`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Zamba2-VL-1.2B-GGUF (este) | 1.727 M | no disponible | Si (Qwen2.5-VL) | Apache 2.0 | GGUF |
| Zyphra/Zamba2-VL-1.2B (base) | 1.2B aprox. | no disponible | Si (Qwen2.5-VL) | Apache 2.0 | safetensors |
| Alternativas de ~1-2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El autor advierte de que en la GPU HRX de 1bit OS v2026.49-rc1 toda peticion devuelve error de computo por un nodo de copia de estado no soportado (engine#3491), medido sobre ficheros Zamba2-2.7B/7B-Instruct.
- Las peticiones de imagen fallan en la torre de vision sobre HRX (engine#3549); las imagenes solo funcionan en la ruta de CPU. El texto no se ve afectado.
- La lectura de texto en imagenes es imprecisa: en la prueba del autor, "HELLO 42" se leyo como "HElo 42".
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de la torre de vision Qwen2.5-VL en el repositorio original de Zyphra.
- El modelo es una conversion de terceros, no oficial de Zyphra; la fidelidad de la cuantizacion esta validada numericamente, pero no se han publicado evaluaciones funcionales exhaustivas.
- Para produccion se recomienda probar la ruta de CPU para vision y verificar la version del motor, dado que el fallo de HRX podria estar corregido en versiones posteriores a rc1 segun el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-VL-1.2B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-1.2B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/16
- Pull request del conversor (segundo): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue de error de computo en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de fallo en torre de vision: https://github.com/1bit-MONSTER/engine/issues/3549
- Pull request de correccion relacionada: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here

# alibayram/magibu-melez-mlx-4bit

## Resumen

Magibu Melez MLX 4-bit es una cuantizacion en 4 bits del modelo multimodal alibayram/magibu-melez, publicada por el usuario alibayram en formato MLX para su ejecucion en hardware de Apple (chips de la serie M). El modelo base es una arquitectura hibrida que combina capas Mamba-3 con mecanismos de atencion, orientada a tareas de imagen-texto-a-texto (image-text-to-text) y conversacion multimodal, con soporte declarado para turco e ingles.

La relevancia de esta ficha radica en que se trata de una cuantizacion especifica para el ecosistema MLX, lo que permite ejecutar un modelo multimodal de gran tamano en equipos Apple Silicon con memoria unificada, algo que no es posible con los formatos tradicionales de CUDA. El repositorio ocupa 20,7 GB y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

No se dispone de informacion publica sobre el numero exacto de parametros, la longitud de contexto ni los datos de entrenamiento del modelo base en la informacion proporcionada, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 + atencion (mlx-vlm) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-3 (modelos de espacio de estados, SSM) con mecanismos de atencion, segun las etiquetas del repositorio. Esta combinacion busca reducir el coste computacional del procesamiento de secuencias largas respecto a un transformer puro, manteniendo la capacidad de modelado de dependencias de largo alcance. El pipeline declarado es image-text-to-text, lo que indica que el modelo integra un codificador visual junto con el backbone de lenguaje para tareas multimodales.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La cuantizacion a 4 bits se ha realizado con la libreria MLX de Apple, que aplica cuantizacion por grupos a los pesos para reducir el espacio en memoria a costa de una ligera perdida de precision.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Procesamiento multimodal de imagen y texto (image-text-to-text): el modelo acepta imagenes como entrada junto con instrucciones textuales.
- Razonamiento multimodal basado en el contenido visual y el contexto textual.
- Soporte de conversacion multi-turno (etiqueta conversational).
- Capacidad de ejecucion en hardware Apple Silicon mediante MLX.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional multimodal en local para usuarios de Mac: el modelo puede ejecutarse en chips Apple M-series con memoria unificada, permitiendo conversaciones sobre imagenes sin enviar datos a la nube.
- Descripcion y analisis de imagenes en turco: util para aplicaciones de accesibilidad o documentacion que requieran generar descripciones en turco a partir de fotografias.
- Prototipado de aplicaciones de vision-lenguaje en entornos de desarrollo Apple: gracias al formato MLX, se puede integrar en aplicaciones Swift o Python que corran sobre macOS.
- Investigacion en arquitecturas hibridas SSM-atencion: el modelo sirve como caso de estudio para evaluar el rendimiento de Mamba-3 combinado con atencion en tareas multimodales.
- Clasificacion y extraccion de informacion de imagenes de documentos en turco: el modelo puede leer texto en imagenes y responder preguntas sobre el contenido.
- Chatbot de atencion al cliente con soporte de imagenes: el modelo puede recibir capturas de pantalla o fotos de productos y responder en turco o ingles, aunque con las limitaciones de contexto no documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 20,7 GB, lo que da una estimacion aproximada de memoria necesaria para cargar los pesos en 4 bits (el tamano real en memoria puede variar segun el runtime MLX y los buffers de activacion).
- Al estar en formato MLX, esta disenado para ejecutarse en Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada.
- No es compatible de forma nativa con GPU NVIDIA (CUDA) ni con llama.cpp, vLLM o TGI, que no soportan el formato MLX.
- El despliegue se realiza mediante la libreria MLX y mlx-vlm en macOS.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alibayram/magibu-melez-mlx-4bit | no disponible | no disponible | MLX safetensors | Apache 2.0 | Gated |
| alibayram/magibu-melez (base) | no disponible | no disponible | safetensors | Apache 2.0 | no disponible |
| Alternativas multimodales MLX | no disponible | no disponible | MLX | variable | variable |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base, lo que puede degradar tareas de razonamiento complejo o generacion precisa.
- Solo se declaran dos idiomas (turco e ingles); el rendimiento en castellano no esta documentado.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La arquitectura hibrida Mamba-3 es menos comun que los transformers estandar, por lo que el soporte en herramientas de terceros puede ser limitado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores con GPU NVIDIA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se conoce la longitud de contexto maxima, lo que impide garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-mlx-4bit
- Modelo base: https://huggingface.co/alibayram/magibu-melez
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm

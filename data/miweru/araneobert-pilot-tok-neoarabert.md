# miweru/AraNeoBERT-pilot-tok-neoarabert

## Resumen

AraNeoBERT-pilot-tok-neoarabert es un modelo de lenguaje enmascarado (fill-mask) para arabe, desarrollado por el usuario miweru y publicado en Hugging Face bajo acceso restringido. Se trata de un experimento piloto que combina la arquitectura NeoBERT con un tokenizador de tipo NeoAraBERT, segun indica el propio identificador del modelo. Con 298.133.224 parametros, se situa en la gama de los encoders de tamano medio, comparable a BERT-base pero con un tokenizador adaptado especificamente al arabe.

El modelo resuelve la tarea de modelado de lenguaje enmascarado: predecir tokens ocultos en una secuencia, lo que lo hace util como encoder base para tareas de comprension del lenguaje natural (clasificacion, NER, extraccion de informacion) previo ajuste fino. Su relevancia actual es limitada pero tecnica: representa una linea de trabajo de adaptacion de arquitecturas NeoBERT al dominio arabe mediante tokenizadores especializados, un area con relativamente pocos recursos abiertos comparada con el ingles.

La informacion publica es escasa: el repositorio tiene cero descargas y cero likes, la licencia no esta declarada y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face para descargar los pesos. Esto limita seriamente su evaluacion y su uso en produccion sin contacto directo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeoBERT (encoder transformer, segun tag `neobert`) |
| Parametros totales | 298.133.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | fill-mask (modelado de lenguaje enmascarado) |
| Tamano del repositorio | 1.2 GB |
| Acceso | restringido (gated) |
| Libreria | transformers, con `custom_code` |

## Arquitectura y entrenamiento

La etiqueta `neobert` indica que el modelo sigue la familia NeoBERT, una linea de encoders transformer que moderniza el diseno clasico de BERT (normalizacion, activaciones y esquemas de atencion actualizados). El sufijo `tok-neoarabert` sugiere que se ha sustituido o adaptado el tokenizador hacia un esquema de tipo NeoAraBERT, orientado al arabe. El tag `custom_code` implica que la carga requiere codigo personalizado incluido en el repositorio, no solo la configuracion estandar de transformers.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del corpus, si hubo entrenamiento contrastivo, MLM clasico u objetivos adicionales, ni sobre tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el modelo se inicializo desde NeoBERT original o se entreno desde cero. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) en arabe: predice tokens ocultos en una secuencia.
- Generacion de representaciones contextuales para texto arabe, utilizables como encoder en tareas downstream.
- Ajuste fino para clasificacion de texto, analisis de sentimiento, NER y extraccion de informacion en arabe.
- No se documenta soporte de tool calling ni function calling (no es un modelo instructivo).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al arabe segun los metadatos.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Clasificacion de documentos arabes: ajuste fino sobre las representaciones del encoder para categorizar noticias, contratos o tickets de soporte en arabe.
- Reconocimiento de entidades nombradas (NER): uso como base para extraer personas, organizaciones y lugares de textos arabes, aprovechando el tokenizador especializado.
- Busqueda semantica en corpus arabes: generacion de embeddings contextuales para indexar y recuperar documentos, previa adaptacion con objetivos de similitud.
- Moderacion de contenido en arabe: clasificacion de toxicidad o spam entrenando una cabeza sobre el encoder.
- Extraccion de informacion estructurada: identificacion de campos en formularios o correos arabes mediante ajuste supervisado.
- Investigacion en tokenizacion arabe: comparacion de esquemas de tokenizacion (NeoAraBERT frente a alternativas) sobre tareas de MLM y downstream, dado el caracter piloto del modelo.
- Preprocesamiento para pipelines RAG en arabe: uso como encoder de recuperacion si se valida su calidad en benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para pesos (298 M parametros), mas overhead de activaciones; en la practica, entre 2 y 3 GB.
- VRAM estimada en FP16/BF16: alrededor de 0,6 GB para pesos; entre 1,5 y 2 GB con overhead.
- VRAM estimada en INT8: aproximadamente 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por `custom_code`); exportacion a ONNX o TorchScript posible; llama.cpp y Ollama no aplican de forma nativa a un encoder fill-mask.
- Latencia y throughput: no disponibles; al ser un encoder de 298 M parametros, se espera un throughput alto en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraNeoBERT-pilot-tok-neoarabert | 298 M | no disponible | fill-mask (arabe) | no disponible | gated |
| AraBERT (v2) | ~136 M (base) | 512 tokens (tipico) | fill-mask / encoder | Apache 2.0 (segun version) | publica |
| MARBERT | ~163 M | 512 tokens (tipico) | fill-mask / encoder | no disponible en la informacion | publica |
| CAMeLBERT | ~110-160 M | 512 tokens (tipico) | fill-mask / encoder | no disponible en la informacion | publica |

La comparativa es orientativa: los datos de los modelos alternativos no proceden de la informacion proporcionada para este modelo y deben verificarse en sus respectivas model cards. AraNeoBERT destaca por un mayor numero de parametros (298 M) y por el uso de un tokenizador especifico, pero carece de licencia declarada y de acceso abierto, lo que lo hace menos atractivo para produccion que alternativas consolidadas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Cero descargas y cero likes: sin validacion externa ni evidencia de calidad.
- Sin benchmarks publicados: no hay forma de comparar su rendimiento con AraBERT, MARBERT u otros encoders arabes.
- Modelo piloto: el nombre sugiere un experimento, no un modelo listo para produccion.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar codigo del autor y un riesgo de seguridad asociado.
- Solo arabe: no apto para tareas multilingues.
- Riesgo de sesgos y alucinaciones inherente a los modelos MLM; al no haber documentacion, no se pueden evaluar sesgos especificos.
- No es un modelo generativo ni instructivo: no debe usarse para chat, agentes ni generacion libre de texto.
- Longitud de contexto desconocida: no se puede planificar su uso en documentos largos sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/miweru/AraNeoBERT-pilot-tok-neoarabert
- NeoBERT (referencia de arquitectura): no disponible en la informacion proporcionada
- NeoAraBERT (referencia de tokenizador): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible

# adubrou/bird-35b-v3-gguf

## Resumen

Bird 35B v3 es una distribucion en formato GGUF de un modelo multimodal de tipo image-text-to-text, publicada por el usuario adubrou bajo el identificador `adubrou/bird-35b-v3-gguf`. A pesar de que el nombre comercial sugiere 35B, los pesos en safetensors del repositorio declaran 56.376.690.560 parametros totales, es decir, aproximadamente 56,4 mil millones, lo que lo situa en la categoria de modelos grandes con requisitos de hardware propios de centros de datos o de configuraciones multi-GPU de gama alta. El modelo acepta entradas de imagen y texto y genera texto, con soporte declarado de frances e ingles.

La ficha de Hugging Face lo etiqueta como "conçu-en-france", lo que apunta a un desarrollo de origen frances, y emplea una licencia Apache 2.0, permisiva para uso comercial. El repositorio esta marcado como gated, de modo que cualquier descarga requiere aceptar condiciones en la plataforma. El tamano del repositorio (133 GB) es coherente con la publicacion de varias cuantizaciones GGUF de un modelo de ~56B.

La relevancia de esta ficha es limitada pero concreta: se trata de una distribucion GGUF de un modelo multimodal de gran tamano, lo que permite ejecucion en entornos con llama.cpp y compatibles, y su licencia Apache 2.0 facilita la integracion en productos. No obstante, la informacion publica disponible es muy escasa: no hay model card detallada, no se han publicado benchmarks y la arquitectura interna no se describe en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo publica pesos en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 133 GB; existen safetensors de referencia con 56,4B parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo en los datos proporcionados. Por la pipeline declarada (`image-text-to-text`) y las etiquetas, se trata de un modelo multimodal que combina un codificador de imagen con un decodificador de lenguaje, pero no se especifica si el componente de lenguaje es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal. La unica informacion verificable es el origen frances del desarrollo, el soporte bilingue fr/en y la publicacion en GGUF, lo que sugiere un enfasis en despliegue local y en el ecosistema de llama.cpp. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento de imagenes combinadas con instrucciones textuales, segun la modalidad declarada en la pipeline.
- Soporte bilingue declarado: frances e ingles.
- Formato GGUF orientado a inferencia local y a endpoints compatibles (etiqueta `endpoints_compatible`).
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision avanzada, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia documental con imagenes: el modelo puede recibir capturas, escaneos o fotografias junto con una pregunta en frances o ingles y devolver una descripcion o extraccion textual, aprovechando su naturaleza image-text-to-text para tareas de digitalizacion asistida.
- Atencion al cliente bilingue fr/en: al ser conversacional y soportar dos idiomas, puede gestionar dialogos multi-turno en un contact center frances o internacional, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Analisis de imagenes en flujos de back-office: clasificacion y descripcion de imagenes en procesos internos (por ejemplo, inventario visual o revision de documentos) mediante despliegue local en GGUF con llama.cpp.
- Prototipado rapido en entornos con GPU limitada: al existir cuantizaciones GGUF, permite experimentar con un modelo de ~56B en hardware mas modesto que el requerido por los pesos en precision completa, aunque el rendimiento dependera del nivel de cuantizacion.
- Despliegue en infraestructura propia por motivos de soberania de datos: la licencia Apache 2.0 y el origen frances lo hacen candidato para organizaciones que necesitan mantener los datos en instalaciones propias sin restricciones de licencia comercial.
- Integracion en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso detras de servidores de inferencia estandar, lo que facilita envolverlo en APIs internas para tareas de vision-lenguaje.
- Generacion de descripciones accesibles: produccion de texto alternativo o descripciones de imagenes en frances e ingles para plataformas de contenido, sujeto a validacion de calidad por la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de ~56,4B parametros requiere aproximadamente 112 GB en FP16/BF16, y las cuantizaciones GGUF reducen esta cifra de forma proporcional (por ejemplo, entorno a 30-40 GB en cuantizaciones de 4-5 bits), aunque el nivel concreto publicado en el repo no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de esta escala encaja en configuraciones multi-GPU (A100 80 GB, H100 80 GB) o en GPUs consumer de gran VRAM solo con cuantizacion agresiva.
- Cabe en GPU consumer: no disponible de forma confirmada; previsiblemente solo con cuantizaciones GGUF de baja precision y en GPUs con 24 GB o mas, con rendimiento degradado.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (Ollama, servidores basados en llama.cpp). vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Documentacion insuficiente: no hay model card detallada, benchmarks ni especificaciones de arquitectura, lo que impide evaluar su calidad frente a alternativas.
- Discrepancia de nomenclatura: el nombre indica "35b" pero los pesos declaran ~56,4B parametros; conviene verificar el artefacto concreto antes de dimensionar hardware.
- Idiomas limitados: solo frances e ingles declarados; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado por falta de evaluaciones publicadas.
- Sesgos: no documentados; sin informacion sobre composicion del dataset ni procesos de alineacion.
- Contexto: longitud de ventana desconocida, lo que limita el diseno de aplicaciones con documentos largos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el caracter gated anade un paso administrativo y conviene revisar los terminos exactos aceptados en la plataforma.
- Produccion: sin datos de latencia, throughput ni estabilidad, no se recomienda su uso en produccion sin una evaluacion interna previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adubrou/bird-35b-v3-gguf

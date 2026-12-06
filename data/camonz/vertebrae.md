# CamonZ/vertebrae

## Resumen

Vertebrae es un modelo de lenguaje publicado por el usuario CamonZ en Hugging Face bajo el identificador `CamonZ/vertebrae`. Se distribuye en formato GGUF, lo que indica que esta pensado para inferencia local mediante runtimes compatibles con este formato, como llama.cpp u Ollama. El repositorio incluye la etiqueta `endpoints_compatible`, lo que sugiere que puede desplegarse a traves de la infraestructura de inference endpoints de Hugging Face. El modelo esta marcado como conversacional, orientado por tanto a tareas de dialogo.

El dato mas relevante disponible es el recuento de parametros reales obtenido de los pesos en safetensors: 752.393.024 parametros, es decir, aproximadamente 752 millones. Se trata por tanto de un modelo de escala pequena, situado en la gama de los sub-1000 millones de parametros, adecuado para entornos con recursos limitados o para ejecucion en GPU de consumo. El tamano del repositorio es de 1,6 GB, coherente con una unica cuantizacion GGUF de un modelo de este tamano.

La informacion publica es muy escasa: no se declaran la licencia, los idiomas soportados, la arquitectura concreta, la longitud de contexto ni los datos de entrenamiento. Tampoco se han publicado resultados de benchmarks ni una model card descriptiva mas alla de las etiquetas. A pesar de estas lagunas, la ficha recoge lo que puede deducirse de los metadatos y advierte explicitamente de los datos no disponibles, de modo que el lector pueda evaluar el modelo con plena consciencia de sus limitaciones documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (aprox. 752 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 1,6 GB); recuento de parametros obtenido de safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los metadatos no indican si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante. Tampoco se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el mecanismo de atencion empleado. El unico dato estructural fiable es el recuento de parametros (752.393.024) y el hecho de que los pesos se distribuyen en formato GGUF, lo que implica que el modelo ha sido convertido para inferencia optimizada en CPU y GPU de consumo.

Respecto al entrenamiento, no se han publicado detalles sobre el volumen de tokens, la composicion del corpus, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre posibles innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta `conversational` sugiere que el modelo ha sido ajustado para mantener dialogos, pero no hay informacion que permita confirmar el metodo de ajuste ni la calidad del mismo. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` indica que el modelo esta orientado a mantener dialogos multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat soportadas.
- Inferencia local: al distribuirse en GGUF, puede ejecutarse en runtimes de inferencia local sin necesidad de GPU dedicada de gama alta.
- Despliegue en endpoints: la etiqueta `endpoints_compatible` sugiere compatibilidad con los inference endpoints de Hugging Face.
- Capacidades de codigo, matematicas, vision o audio: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un modelo de 752 M de parametros en GGUF, puede desplegarse en un portatil o en una maquina sin GPU dedicada para validar flujos de dialogo antes de invertir en modelos mayores.
- Experimentacion academica con modelos pequenos: su tamano reducido permite estudiar el comportamiento de un LLM conversacional en entornos de laboratorio con recursos limitados, por ejemplo para analizar sesgos o calidad de respuesta.
- Inferencia en el borde (edge computing): el formato GGUF y el reducido numero de parametros lo hacen candidato para ejecucion en dispositivos con poca memoria, como mini-PC o sistemas embebidos con CPU moderna.
- Chatbots internos de bajo coste: para tareas de soporte sencillas donde no se requiere maxima calidad y prima el coste por inferencia, puede desplegarse en CPU con llama.cpp.
- Pruebas de integracion con pipelines de Hugging Face: la etiqueta `endpoints_compatible` permite validar flujos de despliegue gestionado sin necesidad de infraestructura propia.
- Educacion y demos: util para talleres o demostraciones donde se necesita un modelo conversacional que quepa en un repositorio pequeno (1,6 GB) y se cargue rapidamente.
- Filtrado o clasificacion conversacional ligera: con validacion previa, podria emplearse en tareas de etiquetado o respuesta breve, aunque la ausencia de benchmarks obliga a evaluar su calidad empiricamente antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano (752 M de parametros), una cuantizacion de 4 bits requeriria del orden de 0,5-0,6 GB de memoria para los pesos, mas el overhead del runtime y la cache KV; una cuantizacion de 8 bits rondaria 0,8-1 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 4 GB de VRAM deberia poder alojarlo en cuantizaciones bajas; tambien es viable en CPU.
- Cabe en GPU de consumo: previsiblemente si, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; tambien inference endpoints de Hugging Face segun la etiqueta `endpoints_compatible`. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CamonZ/vertebrae | 752 M | no disponible | no disponible | GGUF | Hugging Face (137 descargas) |
| Qwen2.5-0.5B | 494 M | 32 K (segun version) | Apache 2.0 (tipicamente) | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B | 1,24 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| SmolLM2-1.7B | 1,7 B | 8 K (segun version) | Apache 2.0 (tipicamente) | safetensors, GGUF | Hugging Face |

La comparativa se ofrece a titulo orientativo por escala de parametros; los datos de los modelos alternativos deben verificarse en sus respectivas model cards, ya que pueden variar entre versiones. No se dispone de benchmarks de Vertebrae que permitan una comparacion de rendimiento real.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad con rigor.
- Licencia no declarada: no puede confirmarse si el uso comercial esta permitido; en ausencia de licencia explicita, debe asumirse que no hay autorizacion clara para uso comercial.
- Riesgo de alucinacion: no cuantificado; en modelos de este tamano el riesgo suele ser elevado, pero no hay datos que lo confirmen para este caso.
- Sesgos conocidos: no disponible; al no documentarse el corpus de entrenamiento no puede evaluarse el sesgo.
- Limitaciones de contexto e idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Trazabilidad limitada: el autor es un usuario individual y el modelo acumula muy pocas descargas (137) y ningun like, lo que reduce la evidencia de uso en la comunidad.
- Formato unico GGUF: no se ofrecen pesos en safetensors para fine-tuning o inspeccion, lo que limita su uso mas alla de la inferencia.
- Recomendacion: validar empiricamente calidad, seguridad y comportamiento antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CamonZ/vertebrae
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.

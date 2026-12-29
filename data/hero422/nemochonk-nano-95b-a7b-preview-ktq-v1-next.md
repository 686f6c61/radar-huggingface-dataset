# Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next

## Resumen

Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next es una cuantizacion KTQ (formato y libreria "radiance") del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Hero422. Se trata de una variante de 95.000 millones de parametros totales con 7.000 millones activos (denominacion A7B), lo que indica una arquitectura de mezcla de expertos (MoE) en la que solo una fraccion de los parametros se ejecuta por token. El repositorio ocupa 200,9 GB y la pipeline declarada es image-text-to-text, por lo que el modelo esta orientado a tareas multimodales con entrada de imagen y texto.

La relevancia de esta ficha es acotada: el propio README anuncia que el modelo ha migrado a https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-ktq, de modo que este repositorio debe considerarse un artefacto historico o espejo, no la referencia activa. La licencia declarada es la de pesos abiertos del ecosistema Mistral 5.

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna, composicion del dataset de entrenamiento, longitudes de contexto, idiomas soportados ni resultados de benchmarks. Todos esos campos se marcan como "no disponible" a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A7B sugiere mezcla de expertos; no confirmado en la informacion) |
| Parametros totales | 95B (segun el nombre del modelo y el repo base) |
| Parametros activos | 7B (segun la denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KTQ (variante v1-next, libreria radiance); niveles de bits no disponibles |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible (libreria de carga declarada: radiance) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. El nombre "NemoChonk-Nano-95B-A7B-Preview" indica 95.000 millones de parametros totales con 7.000 millones activos por token, un patron caracteristico de modelos de mezcla de expertos con enrutamiento disperso, pero no se confirma numero de expertos, dimensiones ocultas, tipo de atencion ni estrategia de enrutamiento. La pipeline declarada (image-text-to-text) implica componentes de vision, aunque no se detalla el codificador visual.

Tampoco se especifican los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otros metodos de alineacion. Respecto a la cuantizacion, esta version v1-next procede de un proceso KTQ (cuantizacion probablemente de bajo bit) sobre los pesos del modelo base; no se detalla el esquema de cuantizacion ni las metricas de degradacion.

## Capacidades

- Generacion de texto y razonamiento: derivado del modelo base, aunque no se documentan capacidades especificas.
- Codigo y matematicas: no disponible.
- Vision: la pipeline image-text-to-text indica soporte de entrada de imagen acompanada de texto, pero no se detalla el alcance (clasificacion, VQA, OCR, etc.).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible; la ficha de Hugging Face no lista idiomas.
- Capacidades especiales (modo de pensamiento, audio y similares): no disponibles.

## Casos de uso

- Inferencia multimodal de bajo coste por token: al activarse solo unos 7.000 millones de parametros, el modelo puede desplegarse en escenarios donde el coste de computo por consulta es critico y se requiere calidad de un modelo de 95.000 millones.
- Prototipado de asistentes con imagen: la pipeline image-text-to-text permite construir demos de preguntas y respuestas sobre imagenes, aunque la falta de documentacion obliga a evaluar el rendimiento real antes de usarlo en produccion.
- Evaluacion de cuantizacion KTQ: util para investigadores que quieran medir la perdida de calidad de la cuantizacion frente al modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.
- Despliegue en infraestructura con memoria limitada: el formato cuantizado busca reducir la huella de memoria de un modelo de 95B, aunque el repo de 200,9 GB indica que el ahorro no es extremo y requiere GPUs de gran capacidad.
- Investigacion sobre licencias de pesos abiertos: el uso de la mistral-5-ecosystem-open-weight-license conviene revisarlo para desarrollos derivados.
- Referencia historica del linaje del modelo: dado el aviso de migracion a ktquant/nemochonk-nano-95B-a7b-preview-ktq, este repo sirve para reproducir o auditar versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El tamano del repo es de 200,9 GB, lo que sugiere una huella de almacenamiento elevada; una estimacion de VRAM en funcion de la cuantizacion requiere conocer los bits por parametro, dato no disponible.
- GPUs recomendadas: no disponible. Por el volumen de pesos, se anticipa la necesidad de GPUs de centro de datos (A100/H100 con agregacion de varias unidades) o configuraciones offload a CPU/RAM, aunque esto no esta documentado.
- Compatibilidad con GPU de consumo: no disponible; 200,9 GB de pesos exceden la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: la libreria declarada es radiance; vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato KTQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Espejo; migrado a ktquant/... |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos | no disponible | no disponible en la informacion | Base sin cuantizar |
| ktquant/nemochonk-nano-95B-a7b-preview-ktq | no disponible | no disponible | no disponible | Destino de la migracion |

No se dispone de datos de rendimiento comparado para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Repositorio migrado: el README indica que el modelo ha migrado a ktquant/nemochonk-nano-95B-a7b-preview-ktq; este repo puede no recibir actualizaciones.
- Documentacion minima: no hay informacion sobre contexto, idiomas, arquitectura ni datos de entrenamiento; la evaluacion en produccion es arriesgada sin pruebas propias.
- Posible degradacion por cuantizacion: no se publican metricas comparativas frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos de evaluacion de fiabilidad.
- Licencia: la mistral-5-ecosystem-open-weight-license impone condiciones de uso; revisar los terminos completos antes de un uso comercial.
- Carga no estandar: la libreria radiance no es un ecosistema de despliegue ampliamente adoptado, lo que puede limitar la integracion con infraestructura existente.
- Huella de 200,9 GB: el despliegue requiere hardware de gran capacidad y almacenamiento importante.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next
- Destino de migracion: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en el campo "Modelo base"; no se proporciona URL directa en la informacion disponible)
- Paper, blogs, repositorios y demos adicionales: no disponibles.

# FerroLoop/Dextra-1.5-12B-G4-Uncensored-GGUF

## Resumen

Dextra-1.5-12B-G4-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo multimodal FerroLoop/Dextra-1.5-12B-G4-Uncensored, desarrollado por el usuario FerroLoop y publicado en Hugging Face. Se trata de un modelo de 11.907.350.576 parametros (aproximadamente 11,9 mil millones) orientado a tareas de vision-lenguaje, con soporte declarado para agentes de interfaz grafica (gui-agent) y uso de ordenador (computer-use), y con un ajuste "uncensored" que elimina parte de los filtros de rechazo tipicos de los modelos alineados.

El modelo declara estar construido sobre una base de la familia Gemma 4 ("gemma4" en los tags) y se distribuye bajo licencia Apache 2.0. La relevancia de esta publicacion concreta radica en que ofrece el modelo en formato GGUF con cuantizacion iMatrix, lo que permite ejecutarlo con llama.cpp en hardware de consumo, algo poco habitual en modelos multimodales de este tamano. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

No obstante, la informacion publicada es muy escasa: no se detallan idiomas soportados, datos de entrenamiento, benchmarks ni especificaciones de contexto, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los tags indican base Gemma 4; arquitectura concreta no detallada) |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizacion iMatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en otro formato no especificado |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna. Los metadatos del repositorio indican que el modelo deriva de FerroLoop/Dextra-1.5-12B-G4-Uncensored, que a su vez aparece etiquetado con "gemma4", lo que sugiere una base de la familia Gemma 4. El pipeline declarado es image-text-to-text, es decir, un modelo multimodal que acepta imagenes y texto como entrada y genera texto. El sufijo "G4" en el nombre podria referirse a la generacion o variante de la base, pero no hay documentacion que lo confirme.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de ajuste "uncensored". La cuantizacion se ha realizado con iMatrix, una tecnica de cuantizacion con matrices de importancia que suele mejorar la calidad de los GGUF de baja precision, pero no se especifican los niveles de bits disponibles ni los resultados de perplexidad.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y generacion condicionada por imagen.
- Uso como agente de interfaz grafica (gui-agent) y de ordenador (computer-use): interpretacion de capturas de pantalla y generacion de acciones sobre la interfaz.
- Comportamiento "uncensored": el ajuste reduce los rechazos ante solicitudes que los modelos alineados suelen declinar; no implica capacidades adicionales verificadas.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, modo de razonamiento explicito, audio ni capacidades multilingues concretas.

## Casos de uso

- Automatizacion de interfaces de escritorio: el modelo puede recibir capturas de pantalla y generar acciones o descripciones de los elementos visibles, lo que permite construir agentes que operen sobre aplicaciones sin API, aprovechando su etiquetado como computer-use.
- Agentes de navegador web: interpretacion de la pagina renderizada como imagen y decision de la siguiente accion (clic, escritura, desplazamiento) en flujos de automatizacion de tareas repetitivas.
- Accesibilidad y descripcion de imagenes: generacion de descripciones en texto de capturas y documentos escaneados en local, ejecutando el modelo con llama.cpp sin enviar datos a servicios externos.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o tickets fotografiados en un pipeline local, con la ventaja de que el formato GGUF permite despliegue en equipos sin GPU de datacenter.
- Evaluacion de investigacion sobre modelos sin filtros: estudio de sesgos, tasas de rechazo y comportamiento en dominios sensibles comparando esta variante "uncensored" con el modelo base alineado, siempre dentro de los limites de la licencia Apache 2.0.
- Prototipado de asistentes visuales en estaciones de trabajo: integracion mediante llama.cpp u Ollama en herramientas de escritorio que necesitan analizar imagenes sin conexion a internet.
- Generacion de codigo o razonamiento general: uso conversacional en tareas de texto, aunque sin benchmarks publicados que respalden su rendimiento frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (11,9 B parametros), en cuantizacion de 4 bits el modelo ocuparia del orden de 6-7 GB de pesos, mas el coste adicional de la torre de vision; en 8 bits, alrededor de 12-13 GB. Estos calculos son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria esperar buen funcionamiento en RTX 4090 (24 GB) y GPUs de 16 GB o mas en cuantizaciones bajas; para cuantizaciones altas o mayor contexto seria necesaria una A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 12-24 GB segun la cuantizacion, aunque no hay confirmacion oficial ni niveles de cuantizacion listados.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extension Ollama, LM Studio o servidores compatibles con llama.cpp; no se menciona vLLM ni TGI, que no son el destino principal de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el modelo pertenece a la categoria de modelos multimodales de unos 12 B de parametros con distribucion en GGUF, pero no se dispone de resultados que permitan contrastarlo con alternativas concretas.

## Limitaciones y advertencias

- La documentacion publicada es minimamente descriptiva: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni idiomas confirmados o de contexto.
- El etiquetado "uncensored" implica que el modelo puede generar contenido que otros modelos alineados rechazan; en produccion aumenta el riesgo de respuestas inapropiadas, sesgos no mitigados y cumplimiento normativo insuficiente si no se anaden capas de filtrado propias.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones publicadas, no puede estimarse su fiabilidad en tareas visuales o de razonamiento.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo deriva de una base etiquetada como Gemma 4: si la base original tiene condiciones adicionales de uso (como los terminos de Gemma), conviene verificarlas, ya que los metadatos del repo solo declaran Apache 2.0.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar pipelines automatizados.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia: no existe validacion de la comunidad ni historial que respalde la calidad de la cuantizacion iMatrix.
- El tamano del repo (30,0 GB) sugiere la inclusion de multiples niveles de cuantizacion, pero no se documentan cuales ni su calidad.
- No se especifica la longitud de contexto; no debe asumirse una ventana amplia para tareas de agente con muchas capturas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored (referenciado en los metadatos, no verificable en la informacion disponible)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.

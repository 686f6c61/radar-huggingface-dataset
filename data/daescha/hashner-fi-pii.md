# daescha/hashner-fi-pii

## Resumen

hashner-fi-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en finlandes. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion de hashner, una libreria propia escrita en Rust para la carga e inferencia del modelo. El modelo se obtiene por ajuste fino del modelo multilingue spaCy `xx_ent_wiki_sm` sobre texto de Wikipedia en finlandes etiquetado con GLiNER y sobre spans anotados del corpus OpenPII.

La relevancia del modelo reside en su proposito concreto: la anonimizacion y el filtrado de datos personales en pipelines de procesamiento de texto en finlandes, un idioma con relativamente pocos recursos NER especificos. El autor reporta mejoras muy sustanciales frente al modelo base en las categorias PERSON y LOCATION sobre el conjunto de evaluacion OpenPII, con valores de recall y precision superiores al 0,93 en ambas clases.

Se trata de un modelo de muy pequeno tamano (el repositorio ocupa 0,0 GB segun Hugging Face) orientado a despliegue ligero y ejecucion local, no a generacion de texto. No es un modelo de lenguaje generativo, sino un extractor de entidades entrenado para tres tipos: PERSON, LOCATION y ORGANIZATION.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER sobre modelo base spaCy `xx_ent_wiki_sm` (no disponible el detalle de la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | formato de exportacion hashner (libreria `hashner`); no disponible el detalle de serializacion |

## Arquitectura y entrenamiento

El modelo parte de `xx_ent_wiki_sm`, un modelo spaCy multilingue de reconocimiento de entidades, y se ajusta finamente para la tarea NER en finlandes con tres clases: PERSON, LOCATION y ORGANIZATION. El entrenamiento combina texto de Wikipedia en finlandes etiquetado mediante GLiNER con spans dorados (gold spans) del corpus OpenPII, segun indica el autor en la model card. El codigo de entrenamiento y la preparacion de datos estan publicados en el repositorio `daescha/pii-distill`.

El resultado se exporta al formato propio de hashner, una libreria de inferencia en Rust que permite cargar el modelo y ejecutarlo localmente. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de destilacion mas alla de lo que sugiere el nombre del repositorio de entrenamiento (`pii-distill`).

## Capacidades

- Reconocimiento de entidades nombradas de tipo PERSON en texto en finlandes.
- Reconocimiento de entidades de tipo LOCATION.
- Reconocimiento de entidades de tipo ORGANIZATION.
- Deteccion de informacion personal identificable (PII) para tareas de anonimizacion y filtrado.
- Inferencia local mediante la libreria hashner en Rust.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas conversacionales.
- No dispone de tool calling, capacidades de agente, vision ni audio.
- Soporte multilingue limitado: el modelo esta entrenado y evaluado exclusivamente para finlandes.

## Casos de uso

- Anonimizacion de textos antes de publicacion o comparticion: el modelo detecta nombres de personas, lugares y organizaciones en documentos en finlandes para sustituirlos o enmascararlos, reduciendo el riesgo de filtracion de datos personales.
- Cumplimiento normativo (RGPD): integrado en pipelines de preprocesamiento, permite localizar y marcar PII en registros, formularios o transcripciones antes de su almacenamiento o tratamiento.
- Limpieza de corpus para entrenamiento de modelos: al eliminar o etiquetar entidades personales en texto finlandes, se reduce el riesgo de memorizar datos sensibles en modelos posteriores.
- Procesamiento de registros sanitarios o administrativos: deteccion de nombres y localidades en documentacion estructurada o semiestructurada en finlandes para su desidentificacion.
- Moderacion y filtrado de contenido generado por usuarios: identificacion de datos personales en comentarios o mensajes antes de su publicacion o analisis.
- Extraccion de entidades para indexacion o busqueda: uso de las entidades reconocidas para enriquecer metadatos y mejorar la recuperacion de informacion en corpus finlandeses.
- Preprocesamiento en pipelines de NLP en Rust: al cargarse con hashner, encaja en aplicaciones de alto rendimiento que ya usan Rust y necesitan NER ligero sin dependencias de Python.

## Benchmarks y rendimiento

El autor publica resultados de recall/precision sobre el split de validacion de OpenPII (sin solapamiento con los textos de entrenamiento), comparando con el modelo base:

| Modelo | OpenPII PER (recall/precision) | OpenPII LOC (recall/precision) |
|---|---|---|
| xx_ent_wiki_sm | 0,668 / 0,377 | 0,230 / 0,398 |
| hashner-fi-pii | 0,932 / 0,941 | 0,955 / 0,937 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza del modelo, que no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,0 GB) y su base spaCy, se trata de un modelo muy ligero que probablemente se ejecuta en CPU.
- GPU recomendadas: no disponible; no requiere GPU dedicada segun la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamano reducido del modelo base.
- Opciones de despliegue: libreria hashner (Rust); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| hashner-fi-pii | NER (PERSON/LOC/ORG) | finlandes | CC BY-SA 4.0 | Hugging Face, libreria hashner |
| spaCy `xx_ent_wiki_sm` | NER multilingue | multilingue | MIT | spaCy, ampliamente disponible |
| Modelos NER finlandeses de spaCy (p. ej. `fi_core_news_sm`) | NER general | finlandes | MIT | spaCy |

No se dispone de datos de rendimiento de los modelos alternativos sobre el conjunto OpenPII en la informacion proporcionada, por lo que la comparacion cuantitativa con ellos no esta disponible.

## Limitaciones y advertencias

- El modelo solo soporta finlandes; su uso en otros idiomas no esta validado.
- Esta limitado a tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorias de PII como numeros de telefono, correos o identificadores fiscales.
- Los resultados publicados provienen del split de validacion de OpenPII y de la propia herramienta hashner; no hay evaluacion independiente disponible.
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El modelo base `xx_ent_wiki_sm` es multilingue y de cobertura general; el ajuste fino puede heredar sesgos de los datos de Wikipedia y de OpenPII.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de entidades.
- La libreria hashner es un proyecto propio del autor; conviene evaluar su madurez y mantenimiento antes de usarla en produccion.
- No se detallan requisitos de version, formato exacto de pesos ni garantias de compatibilidad futura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-fi-pii
- Repositorio de la libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm

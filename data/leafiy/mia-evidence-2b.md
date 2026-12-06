# leafiy/mia-evidence-2b

## Resumen

mia-evidence-2b es un modelo de extraccion de evidencia linguistica para analisis de sentimiento en chino, desarrollado por el usuario leafiy dentro del proyecto Mia. Su tarea no es clasificar el sentimiento, sino recibir una frase corta en chino junto con una actitud global ya decidida (positiva, negativa o neutra, presumiblemente por otro componente de la serie llamado mia-decider-2b) y devolver las palabras concretas del texto que sustentan esa actitud, etiquetadas y con su polaridad.

El modelo parte del base Qwen/Qwen3.5-2B, sobre el que se aplico un ajuste de baja jerarquia (LoRA) cuyos pesos se fusionaron posteriormente en el modelo final en bf16. Se distribuye con licencia Apache 2.0 y un tamano de repositorio de 4,4 GB, coherente con un modelo de aproximadamente 2.000 millones de parametros en precision bf16.

La relevancia de esta ficha es acotada: se trata de un modelo muy especializado, de nicho, solo para chino, sin descargas ni interacciones en el momento de la consulta, y cuya utilidad practica depende de integrarse en una cadena mas amplia de procesamiento. Aporta, eso si, un enfoque poco habitual: explicabilidad a nivel de token en lugar de una simple etiqueta de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B) con adaptacion LoRA fusionada |
| Parametros totales | aproximadamente 2.000 millones (derivado del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen, y se ha especializado mediante un ajuste de baja jerarquia (LoRA) cuyos pesos se fusionaron en el modelo final, exportado en bf16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo indica que la tarea se aprende por adaptacion sobre el base.

La innovacion principal no es arquitectonica sino de formulacion del problema: el modelo produce una salida estructurada con hasta 5 palabras de evidencia extraidas literalmente del texto original, cada una con direccion de contribucion, una de 28 etiquetas de categoria lexica y su polaridad intrinseca, mas un patron expresivo entre 12 clases (afirmacion directa, inversion por negacion, inversion ironica, refuerzo de grado, contraste emocional, enunciado neutro, concesion, pregunta retorica, urgencia condicional, marcador discursivo, expresion idiomatica global y descripcion de estado objetivo), junto con un indicador de negacion veritativa y la frase detonante clave. La configuracion de plantilla de entrada y tabla de etiquetas esta en `final/evidence-config.json`.

## Capacidades

- Extraccion de palabras de evidencia: identifica hasta 5 terminos del texto de entrada que sustentan la actitud global, siempre copiados literalmente del original.
- Etiquetado lexico fino: asigna a cada evidencia una de 28 categorias de palabra y su polaridad intrinseca.
- Clasificacion de patron expresivo: distingue 12 patrones retoricos y pragmaticos, incluidos ironia, negacion, concesion y refuerzo de grado.
- Deteccion de negacion veritativa y de frase detonante clave.
- Generacion de salida estructurada consumible por programas (formato definido por la configuracion del proyecto).
- Inferencia determinista con decodificacion greedy (do_sample=False) segun el ejemplo de uso.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de resenas de comercio electronico: dado un comentario corto y su polaridad global, extraer que terminos concretos ("envio", "calidad", "precio") justifican la valoracion, permitiendo agregar motivos de queja o elogio por categoria.
- Moderacion de opiniones en foros y redes: localizar la frase detonante de un mensaje negativo para revision humana, con la ventaja de que la evidencia se copia literalmente del texto y es verificable.
- Paneles de voz del cliente: procesar encuestas abiertas en chino y agrupar las evidencias por las 28 etiquetas lexicas para construir taxonomias de friccion.
- Deteccion de ironia y negacion: el patron expresivo permite separar criticas sarcasticas ("menuda maravilla de servicio") de elogios reales, un fallo habitual de los clasificadores de polaridad planos.
- Auditoria de modelos de sentimiento: usar mia-evidence-2b como capa de explicabilidad sobre un clasificador existente (por ejemplo mia-decider-2b) para justificar cada prediccion ante un revisor.
- Investigacion linguistica: anotacion asistida de corpus chinos con evidencia lexica y patrones retoricos para estudios de pragmatica o construccion de datasets etiquetados.
- Enriquecimiento de datos de entrenamiento: generar pares texto-evidencia que sirvan para entrenar modelos de atribucion o de explicacion de sentimiento.

## Benchmarks y rendimiento

Evaluacion sobre 400 textos reservados, comparando con el modelo de anotacion de referencia:

| Metrica | Resultado |
|---|---|
| Evidencias copiadas literalmente del original | 98,9 % |
| Precision de extraccion de palabras | 0,806 |
| Exhaustividad (recall) de extraccion de palabras | 0,795 |
| Concordancia de patron expresivo (actitud global del anotador) | 0,677 |
| Concordancia de patron expresivo (actitud global propia del anotador) | 0,784 |
| Concordancia del anotador consigo mismo (dos pasadas) | 0,790 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 4-5 GB solo para pesos, mas memoria para el contexto y el cache KV; con 8 GB de VRAM deberia ser suficiente para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en centro de datos, A100 o H100 resultan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; en cuantizacion de 4 bits podria caber en 4-6 GB.
- Opciones de despliegue: transformers (metodo documentado por el autor), y previsiblemente vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF, aunque el autor no las documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables en la misma tarea (extraccion de evidencia de sentimiento en chino). Como referencia de categoria por tamano y familia:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mia-evidence-2b | aproximadamente 2B | no disponible | Apache 2.0 | Especializado en evidencia de sentimiento, solo chino |
| Qwen3.5-2B (base) | aproximadamente 2B | no disponible | Apache 2.0 | Modelo generalista del que deriva |
| Modelos de analisis de sentimiento chinos (p. ej. variantes de Qwen o ChatGLM pequenos) | 1-7B | variable | variable | Suelen dar solo etiqueta de polaridad, sin evidencia |

Los datos de rendimiento de los alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho extremo: solo procesa chino y solo resuelve una subtarea concreta; no es un asistente general.
- Depende de una actitud global previa correcta; si el clasificador de entrada se equivoca, la evidencia extraida puede ser incoherente.
- Precision y exhaustividad de extraccion en torno a 0,80: aproximadamente una de cada cinco palabras relevantes puede faltar o ser incorrecta.
- La concordancia de patron expresivo (0,677-0,784) esta cerca del techo impuesto por la variabilidad del propio anotador (0,790), lo que limita la mejora esperable.
- Riesgo de alucinacion en la parte generativa de la salida (etiquetas, polaridad, patron), aunque la copia literal de evidencias reduce el riesgo en ese campo concreto.
- Sin descargas ni validacion externa en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- No se documentan sesgos especificos; al entrenarse sobre datos de anotacion, puede heredar los sesgos del anotador de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafiy/mia-evidence-2b
- Repositorio del proyecto: https://github.com/leafiy/mia
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

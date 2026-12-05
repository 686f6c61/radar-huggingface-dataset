# flintglass/Gemma-4-E4B-PrismExtract-GGUF

## Resumen

Gemma-4-E4B-PrismExtract es un modelo de extraccion de datos estructurados desarrollado por flintglass, derivado de la familia Gemma 4 con 7.463.013.674 parametros totales. Su proposito es convertir texto no estructurado en JSON valido conforme a un esquema predefinido, con especial enfasis en invariancia matematica (preservacion exacta de cifras, unidades y expresiones numericas) y en la validez estricta del esquema de salida. El autor reporta un 97,67 % de exactitud exacta (EM) en validacion, un 97,43 % en el conjunto Hard EM y un 97,29 % en esquemas OOD estrictamente no vistos, con un 100 % de validez de esquema y matematica.

Esta publicacion es la version cuantizada en GGUF del modelo base flintglass/Gemma-4-E4B-PrismExtract, pensada para inferencia en CPU y dispositivos de borde mediante llama.cpp y Ollama. Se ofrecen tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) que cubren desde portatiles convencionales hasta equipos con 16 GB de RAM. La relevancia actual reside en que un modelo de ~7,5 B de parametros afirma superar a LLMs frontera entre 30 y 160 veces mas grandes en tareas de extraccion con esquema, lo que lo posiciona como alternativa economica para pipelines de datos estructurados en produccion.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El repositorio ocupa 19,0 GB e incluye unicamente pesos GGUF, sin pipeline declarado en Hugging Face. El modelo esta etiquetado como conversacional y compatible con endpoints, con soporte explicito para JSON Schema y salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 4); detalles de atencion no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de arranque de llama-server); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en la familia Gemma 4 y su naturaleza de transformer decoder-only con 7.463.013.674 parametros. No se especifica si emplea atencion lineal, atencion con ventana deslizante, mezcla de expertos u otras variantes presentes en la familia Gemma. Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La innovacion declarada por el autor es doble: por un lado, el ajuste orientado a la extraccion conforme a JSON Schema, con enfasis en la validez estricta de la estructura de salida; por otro, la invariancia matematica, es decir, la preservacion literal de cifras, unidades y expresiones numericas del texto de entrada en el JSON de salida. El autor afirma que estas capacidades se mantienen en esquemas OOD (fuera de distribucion) estrictamente no vistos durante el entrenamiento, lo que sugiere un entrenamiento orientado a la generalizacion de esquemas y no a plantillas concretas. No se aportan detalles sobre el procedimiento de verificacion ni sobre el conjunto de evaluacion empleado.

## Capacidades

- Extraccion de datos estructurados: genera JSON valido conforme a un JSON Schema proporcionado en el prompt.
- Invariancia matematica: preserva cifras, unidades y expresiones numericas sin redondeos ni reformateos, segun la evaluacion del autor.
- Generalizacion a esquemas no vistos: el autor reporta 97,29 % de EM en esquemas OOD estrictamente no vistos.
- Salida estructurada verificada: 100 % de validez de esquema y de matematica en la evaluacion reportada.
- Modo conversacional: etiquetado como conversational en Hugging Face, apto para interacciones multi-turno.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que facilita su despliegue como servicio.
- Inferencia en CPU y borde: cuantizaciones GGUF ejecutables con llama.cpp y Ollama.
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y albaranes: el modelo recibe el texto OCR de un documento y un esquema con campos como importe, fecha, IVA y proveedor, y devuelve JSON valido. La invariancia matematica garantiza que las cifras no se alteren, algo critico en contabilidad.
- Procesamiento de curriculos a JSON: a partir de texto libre se extraen nombre, experiencia, formacion y habilidades segun un esquema fijo; el modelo cabe en un portatil con la cuantizacion Q4_K_M y puede ejecutarse por lotes en local.
- Normalizacion de tickets de soporte: se transforman correos y mensajes no estructurados en registros con categoria, prioridad, producto y descripcion, alimentando directamente una base de datos o un sistema de ticketing.
- Extraccion de datos de informes financieros: el modelo preserva importes, porcentajes y periodos tal como aparecen en el texto, lo que reduce el riesgo de errores de redondeo en pipelines de analitica.
- Enriquecimiento de catalogos de producto: a partir de descripciones libres se generan fichas con atributos definidos por esquema (marca, medidas, material, precio), con salida JSON lista para ingesta.
- Procesamiento en el borde con privacidad: al ejecutarse con Ollama o llama.cpp en hardware local, permite extraer datos de documentos sensibles sin enviarlos a una API externa, cumpliendo requisitos de residencia de datos.
- Generacion de esquemas OOD en integraciones nuevas: cuando aparece una fuente de datos con un esquema que el modelo no ha visto, el autor reporta un 97,29 % de EM, lo que lo hace util para incorporar rapidamente nuevas fuentes sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Comparacion indicada por el autor |
|---|---|---|
| Val EM | 97,67 % | +8,00 puntos sobre la referencia |
| Hard EM | 97,43 % | +2,00 puntos sobre la referencia |
| Strictly Unseen OOD Schema EM | 97,29 % | Supera a LLMs frontera 30x-160x mas grandes |
| Validez de esquema | 100,0 % | - |
| Validez matematica | 100,0 % | - |

No se detallan en la informacion disponible los nombres de los conjuntos de evaluacion, las referencias exactas de la comparacion ni los modelos frontera concretos empleados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,0 GB con Q4_K_M, 5,4 GB con Q5_K_M y 7,5 GB con Q8_0, mas el espacio necesario para el contexto (hasta 8192 tokens).
- GPU recomendadas: no disponibles de forma especifica; al ser GGUF, puede ejecutarse con offload parcial o total en GPU. Una RTX 4090 (24 GB) permite cargar cualquier cuantizacion con contexto completo; tarjetas de 8 GB como la RTX 3060 Ti o la RTX 4060 pueden alojar Q4_K_M y Q5_K_M integramente.
- Cabe en GPU de consumo: si, en todas las cuantizaciones ofrecidas; Q8_0 requiere al menos 8 GB de VRAM o RAM.
- Cabe en CPU: si, con llama.cpp u Ollama; Q4_K_M es la opcion recomendada por el autor para portatiles y dispositivos de borde.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con alternativas concretas de la misma categoria. El autor menciona que el modelo supera a LLMs frontera entre 30 y 160 veces mas grandes en las metricas de extraccion con esquema, pero no identifica los modelos comparados ni sus resultados. Se indica a continuacion lo que si puede compararse a nivel de especificaciones:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismExtract (GGUF) | 7.463.013.674 | 8192 (usado en el ejemplo) | Apache 2.0 | GGUF | 97,67 % Val EM; 97,43 % Hard EM; 97,29 % OOD EM |
| Alternativas de extraccion estructurada de ~7-8 B | no disponible | no disponible | no disponible | no disponible | no disponible |
| LLMs frontera 30x-160x mayores | no disponible | no disponible | no disponible | no disponible | inferiores segun el autor, sin cifras |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta verificado.
- Los benchmarks los reporta el propio autor; no se han publicado evaluaciones independientes ni se detallan los conjuntos de prueba.
- El contexto documentado en el ejemplo de arranque es de 8192 tokens; entradas mas largas pueden truncarse o degradar la extraccion.
- Riesgo de alucinacion en campos ausentes del texto de entrada: el modelo podria rellenar valores no presentes, algo especialmente delicado en extraccion de cifras.
- La invariancia matematica se ha evaluado en los conjuntos del autor; no hay garantia fuera de ese dominio.
- No se declaran capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la familia Gemma 4 subyacente si el modelo base impone restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin adopcion comunitaria documentada.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract

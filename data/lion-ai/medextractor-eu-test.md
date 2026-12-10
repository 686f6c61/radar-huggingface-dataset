# lion-ai/medextractor-eu-test

## Resumen

MedExtractor-EU es un modelo de extraccion de informacion clinica estructurada desarrollado por lion-ai, construido como un fine-tuning del modelo base google/gemma-4-E2B-it. Su tarea principal es el token-classification aplicado a la extraccion de esquemas (schema-extraction) sobre texto clinico y medico, es decir, identificar y etiquetar entidades y campos estructurados dentro de documentos sanitarios. El modelo esta disenado para operar en diez idiomas europeos (polaco, ingles, aleman, espanol, frances, italiano, neerlandes, checo, sueco y rumano), lo que lo posiciona como una herramienta multilingue orientada al ambito regulatorio y clinico de la Union Europea.

Con 4.633.770.241 parametros totales y un repositorio de 27,8 GB en formato safetensors, el modelo se distribuye bajo una licencia restrictiva etiquetada como "test-build-not-for-redistribution" y con acceso restringido (gated), lo que indica que se trata de una build de prueba no destinada a redistribucion ni, presumiblemente, a uso comercial sin autorizacion expresa. Su relevancia actual radica en la creciente demanda de sistemas que automaticen la estructuración de historiales clinicos y documentos medicos en entornos multilingues europeos, un nicho donde los modelos genericos no suelen ofrecer el nivel de especializacion ni la cobertura linguistica requerida.

La combinacion de un pipeline de token-classification con un modelo base de tipo Gemma 4 E2B sugiere un enfoque hibrido: se aprovecha la capacidad de representacion del modelo generativo subyacente y se especializa la cabeza de salida para etiquetado de secuencias. No obstante, la informacion publica disponible es limitada y muchos detalles tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de google/gemma-4-E2B-it) con cabeza de token-classification; codigo personalizado (custom_code) |
| Parametros totales | 4.633.770.241 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, en, de, es, fr, it, nl, cs, sv, ro |
| Licencia | test-build-not-for-redistribution (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un modelo de la familia Gemma 4 en su variante E2B (orientada a eficiencia). Sobre esta base, lion-ai ha aplicado un fine-tuning para convertir la salida generativa en una tarea de token-classification orientada a extraccion de esquemas clinicos. El pipeline declarado es token-classification y la tarea declarada es feature-extraction / information-extraction, lo que indica que el modelo produce etiquetas por token en lugar de texto libre. El repositorio incluye codigo personalizado (custom_code), lo que implica que la arquitectura exacta de la cabeza de clasificacion y el preprocesado requieren cargar modulos especificos del autor y no solo la clase estandar de transformers.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset clinico, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se detalla ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.) mas alla de la herencia del modelo base. Todos estos datos deben considerarse no disponibles a partir de la informacion proporcionada.

## Capacidades

- Extraccion de informacion clinica estructurada mediante token-classification (etiquetado de entidades y campos de esquema).
- Procesamiento de texto medico en diez idiomas europeos: polaco, ingles, aleman, espanol, frances, italiano, neerlandes, checo, sueco y rumano.
- Tarea de feature-extraction: el modelo puede emplearse para obtener representaciones vectoriales del texto clinico.
- Schema-extraction: identificacion de campos estructurados dentro de documentos sanitarios segun un esquema predefinido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Estructuracion de historiales clinicos: el modelo permite etiquetar campos como diagnostico, medicacion, dosis y antecedentes dentro de notas medicas en varios idiomas europeos, facilitando la migracion a bases de datos estructuradas.
- Extraccion de entidades en informes de laboratorio: identificacion de nombres de pruebas, valores numericos, unidades y rangos de referencia a partir de texto libre en ingles, aleman o espanol.
- Procesamiento multilingue de documentacion regulatoria sanitaria: al cubrir diez idiomas europeos, resulta adecuado para normalizar documentacion clinica de distintos estados miembros de la UE en un esquema comun.
- Enriquecimiento de sistemas de historia clinica electronica (HCE): integracion como componente de token-classification en pipelines de preprocesado que alimentan bases de datos clinicas.
- Analisis de ensayos clinicos y literatura medica: extraccion de criterios de inclusion/exclusion, variables de resultado y poblaciones de estudio a partir de abstracts y protocolos.
- Anonimizacion asistida de datos clinicos: el etiquetado por token permite localizar identificadores potenciales (nombres, fechas, localizaciones) antes de aplicar reglas de redaccion.
- Indexacion semantica de corpus medicos: uso de la salida de feature-extraction para construir indices vectoriales que permitan busqueda semantica sobre documentacion sanitaria multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.633.770.241 parametros, en precision completa (fp16/bf16) se requieren aproximadamente 9,3 GB solo para pesos; en cuantizacion de 8 bits unos 4,6 GB y en 4 bits unos 2,3 GB, sin contar overhead de activaciones y contexto.
- GPU recomendadas: para fp16, una GPU con al menos 16 GB (RTX 4090, A100 40 GB, H100). Para cuantizacion 4/8 bits, una RTX 3060 de 12 GB o superior podria ser suficiente, aunque no se confirma soporte de cuantizacion.
- Cabe en GPU de consumo: probablemente si en cuantizacion, dado el tamano de 4,6 B de parametros; en fp16 requiere GPUs de gama alta con 16 GB o mas.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; la presencia de custom_code puede limitar la compatibilidad con servidores de inferencia estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas plausibles de la misma categoria (extraccion de informacion clinica y modelos base de tamano similar), marcando como no disponible todo aquello que no se puede verificar.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedExtractor-EU (lion-ai) | 4,63 B | no disponible | 10 idiomas europeos | test-build-not-for-redistribution | Gated en Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de extraccion clinica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables directos con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: "test-build-not-for-redistribution" implica que no se permite redistribuir el modelo y, muy probablemente, restringe el uso comercial. Es imprescindible revisar los terminos completos antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion y puede limitar la reproducibilidad.
- Build de prueba: la etiqueta "test-build" sugiere que no es una version estable ni validada para produccion; puede contener comportamientos no documentados.
- Riesgo de alucinacion: aunque la tarea es de token-classification (menos propensa a generar texto libre que un modelo generativo), la herencia del modelo base y la falta de benchmarks impiden descartar errores de etiquetado en dominios clinicos.
- Sesgos conocidos: no disponible en la informacion proporcionada; los sesgos del modelo base Gemma 4 pueden propagarse al fine-tuning.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; la cobertura linguistica se limita a los diez idiomas declarados, sin soporte confirmado para otras lenguas.
- Dependencia de custom_code: requiere cargar codigo personalizado del autor, lo que puede complicar la auditoria de seguridad y la compatibilidad con herramientas estandar.
- Uso clinico: no debe emplearse como sustituto de validacion medica profesional; cualquier aplicacion en entornos sanitarios requiere evaluacion clinica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/medextractor-eu-test
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

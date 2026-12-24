# japan-opendata/japan-opendata

## Resumen

`japan-opendata/japan-opendata` es el repositorio paraguas de la organización Japan Open Data Lab (デタマチ), un proyecto que agrupa un catalogo de datos abiertos japoneses y un conjunto de modelos pequenos especializados en texto japones. El repositorio en Hugging Face no contiene pesos de un modelo generativo: su tarjeta es una pagina indice que apunta a 86 datasets publicos y a una familia de modelos discriminativos de tarea especifica (deteccion de PII, deteccion de inyeccion de prompts, deteccion de phishing, restauracion de puntuacion en transcripciones ASR, clasificacion de documentos, NER de direcciones, analisis de sentimiento, NLI, etc.).

El valor diferencial del proyecto es la trazabilidad: cada valor de los datasets se atribuye a una fuente oficial o internacional y se verifica por separado el estado de uso comercial de cada fuente. La tarjeta declara resultados medidos en conjuntos de test sellados para cada modelo, junto con las limitaciones conocidas, lo que facilita una evaluacion rapida antes de integrar cualquiera de ellos en produccion.

No hay informacion disponible sobre arquitectura, numero de parametros ni longitud de contexto del repositorio, ya que no es un checkpoint de modelo sino un indice de recursos. Para datos tecnicos concretos hay que consultar las tarjetas individuales de cada modelo y dataset enlazadas desde la pagina principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio indice, no es un checkpoint de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |
| Tamano del repositorio | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-11-09 |
| Actualizado | 2026-12-20 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura o proceso de entrenamiento en la tarjeta del repositorio `japan-opendata/japan-opendata`, porque este identificador no corresponde a un modelo entrenado sino a un indice de la organizacion. La tarjeta documenta en su lugar el catalogo de recursos: 86 datasets publicos (maestros de empresas con 5,8 M de corporaciones, financieros de cotizadas, inmobiliario de las 47 prefecturas, instalaciones medicas, demografia censal por municipio), poligonos geoespaciales en GeoParquet (3,35 M de edificios PLATEAU, zonas de riesgo de inundacion/sedimento/tsunami, 113 K areas postales con 97,79 % de cobertura estricta), maestros globales y una serie municipal de 1.741 municipios. Se menciona tambien un benchmark abierto propio ("Detamachi AI Open Benchmarks") que cubre 30 LLM de pesos abiertos con tareas estaticas y tareas MCP en vivo.

Los modelos listados por la organizacion son clasificadores y taggers pequenos de proposito especifico, no LLM generativos. Algunos ejemplos con metricas declaradas en la propia tarjeta: `ja-pii-ner-v1` (18 tipos de entidad, span F1 0,9770 en test retenido), `ja-injection-guard-v1` (tasa de deteccion de ataques 93,0 % con 0,44 % de falsos positivos), `ja-punct-restore-v1` (F1 de puntuacion 0,8881 en transcripciones ASR reales de FLEURS frente a 0,6062 de Whisper), `ja-doc-classify-v1` (precision de dominio 0,989 tras 5-6 % de rechazo), `ja-address-ner-v1` (span F1 0,998 con cero asignaciones erroneas de codigo), `ja-toxicity-guard-v1` (macro F1 0,975 con 7 etiquetas), `ja-sentiment-v1` (precision 0,994 en test sellado) y `ja-reading-tagger-v1` (precision por frase 0,935 frente a 0,931 del baseline de diccionario Sudachi). No se detalla en la tarjeta que pesos base, datos de entrenamiento ni tecnicas de ajuste se emplearon en cada uno.

## Capacidades

Las capacidades que documenta la tarjeta son las de un catalogo de modelos de tarea y de un indice de datasets, no las de un modelo conversacional:

- Deteccion de PII en japones con 18 tipos de entidad (`ja-pii-ner-v1`).
- Deteccion de inyeccion de prompts en japones como clasificacion de texto (`ja-injection-guard-v1`).
- Restauracion de puntuacion sobre transcripciones ASR en japones (`ja-punct-restore-v1`).
- Deteccion de phishing, fraude y spam en japones como scorer auxiliar de riesgo (`ja-phish-guard-v1`).
- Enrutado de documentos de negocio en japones con abstencio y marcado de alto riesgo (`ja-doc-classify-v1`).
- Deteccion de errores a nivel de span en texto japones (`ja-error-detect-v1`).
- Extraccion y normalizacion de direcciones japonesas en dos etapas con enlazado por diccionario (`ja-address-ner-v1`).
- Deteccion multietiqueta de toxicidad con 7 etiquetas para triaje de revision humana (`ja-toxicity-guard-v1`).
- Asignacion de lectura dependiente de contexto para homografos japoneses (`ja-reading-tagger-v1`).
- Clasificacion de polaridad de sentimiento en 3 clases (`ja-sentiment-v1`).
- Inferencia de lenguaje natural (NLI) en japones entrenado solo con datos sinteticos comercialmente limpios (`ja-nli-v1`).
- Catalogo de 86 datasets publicos con atribucion a fuente primaria y estado de uso comercial verificado por fuente.
- Suite de benchmarks abiertos reproducibles sobre 30 LLM de pesos abiertos ("Detamachi AI Open Benchmarks").
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la tarjeta indexada.

## Casos de uso

- Anonimizacion de documentos japoneses antes de pasar a un LLM externo: `ja-pii-ner-v1` identifica 18 tipos de entidad sobre el texto original y permite redactarlos por span antes de enviar la peticion al proveedor, reduciendo el riesgo de filtracion de datos personales en pipelines de RAG o de atencion al cliente.
- Defensa en profundidad frente a prompt injection en aplicaciones japonesas: `ja-injection-guard-v1` actua como filtro de entrada con 93,0 % de deteccion de ataques a un 0,44 % de falsos positivos, lo que permite bloquear intentos antes de que lleguen al modelo principal sin penalizar demasiado la experiencia de usuario.
- Postprocesado de transcripciones ASR: al alimentar `ja-punct-restore-v1` con la salida de Whisper (o de otro reconocedor) sobre japones, la F1 de puntuacion sube de 0,6062 a 0,8881 en transcripciones reales de FLEURS, lo que mejora la legibilidad y la precision de busquedas posteriores sobre la transcripcion.
- Enrutado de documentos de negocio en back office: `ja-doc-classify-v1` clasifica el dominio documental con 0,989 de precision tras rechazar un 5-6 % de casos inciertos, de modo que los documentos rechazados pueden ir a revision humana y los de alto riesgo se marcan con recall 0,94-0,975 para cola prioritaria.
- Normalizacion de direcciones japonesas en formularios y logistica: `ja-address-ner-v1` hace extraccion mas enlazado con diccionario hasta un span F1 de 0,998 y, en lugar de forzar un codigo postal o de area cuando hay ambiguedad, rechaza el caso, lo que evita asignaciones erroneas en datos maestros de clientes.
- Triaje de moderacion de comentarios japoneses: `ja-toxicity-guard-v1` puntua 7 etiquetas con macro F1 0,975 y cero falsos positivos sobre critica legitima, y deja los casos dudosos o de debate como zona de debilidad conocida para revision humana en lugar de accion automatica.
- Extraccion automatizada de datos macroeconomicomunicipales para analisis de mercado: los datasets maestros de empresas (5,8 M de corporaciones), financieros de cotizadas y la serie municipal de 1.741 municipios permiten cruzar actividad economica con datos censales y poligonos GeoParquet (PLATEAU, zonas de riesgo) para construir cuadros de mando sin negocion por fuente.
- Verificacion de sistemas RAG y agentes frente a benchmarks publicos: el "Detamachi AI Open Benchmarks" cubre 30 LLM de pesos abiertos con tareas estaticas y tareas MCP en vivo, util para reproducir la evaluacion de un candidato antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo generativo en el repositorio `japan-opendata/japan-opendata` (el repositorio no es un modelo). La tarjeta si reporta metricas de los modelos de tarea de la organizacion, que se recogen a continuacion tal y como aparecen publicadas:

| Modelo | Tarea | Metrica declarada en la tarjeta |
|---|---|---|
| ja-pii-ner-v1 | NER de PII (18 tipos) | span F1 0,9770 en test retenido |
| ja-injection-guard-v1 | Deteccion de prompt injection | 93,0 % de deteccion con 0,44 % de falsos positivos (test sellado) |
| ja-punct-restore-v1 | Restauracion de puntuacion ASR | F1 de puntuacion 0,8881 frente a 0,6062 de Whisper en FLEURS |
| ja-phish-guard-v1 | Phishing/fraude/spam | tasa de deteccion 1,0 y tasa de falsos positivos 0,0 a umbral 0,5 (test sellado) |
| ja-doc-classify-v1 | Enrutado de documentos | exactitud de dominio 0,989 tras 5-6 % de rechazo; recall de alto riesgo 0,94-0,975 |
| ja-error-detect-v1 | Deteccion de errores a nivel de span | exact-match F1 0,867; falsas alarmas auditadas 0,25 por 1.000 caracteres |
| ja-address-ner-v1 | NER y normalizacion de direcciones | span F1 0,998; cero asignaciones erroneas de codigo |
| ja-toxicity-guard-v1 | Toxicidad multietiqueta (7 etiquetas) | macro F1 0,975; cero falsos positivos sobre critica legitima |
| ja-reading-tagger-v1 | Lectura de homografos | exactitud por frase 0,935 frente a 0,931 de Sudachi; 0,72 frente a 0,56 en eval centrada en homografos |
| ja-sentiment-v1 | Sentimiento 3 clases | exactitud 0,994 en test sellado; 2 cambios de polaridad en 5.000 |
| ja-nli-v1 | NLI en japones | no disponible |

## Requisitos de hardware

- No se puede dimensionar la inferencia del repositorio principal `japan-opendata/japan-opendata` porque no contiene pesos: es un indice de datasets y de modelos individuales alojados en otros repositorios.
- Para los modelos de tarea enlazados desde la tarjeta no se especifica en la informacion disponible su numero de parametros ni, por tanto, la VRAM necesaria; en el caso de `ja-pii-ner-v1` se menciona una demo en navegador, lo que sugiere un tamano manejable en CPU/GPU de consumo, pero no es un dato publicado.
- No hay informacion disponible sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si los modelos caben en GPU de consumo.
- No hay informacion disponible sobre opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para estos modelos.
- No hay informacion disponible sobre latencia ni throughput.
- Para el procesamiento de los datasets, la tarjeta indica el uso de GeoParquet, formato columnar de bajo coste de lectura en disco y en Spark/Polars/DuckDB; no se detallan requisitos de memoria para los conjuntos mayores (por ejemplo, los 3,35 M de edificios PLATEAU o las 5,8 M de empresas).

## Comparativa con modelos similares

No hay informacion suficiente en la tarjeta para comparar `japan-opendata/japan-opendata` con modelos generativos equivalentes (no es un LLM). La comparativa posible es frente a los recursos japoneses de proposito similar que se mencionan en la propia tarjeta:

| Proyecto | Naturaleza | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| japan-opendata/japan-opendata | Indice de 86 datasets y 11+ modelos de tarea en japones | 0,0 GB de repo | no disponible | Publico en Hugging Face |
| japan-opendata/ja-pii-ner-v1 | NER de PII (18 entidades) | no disponible | no disponible | Publico, con demo en browser |
| japan-opendata/ja-injection-guard-v1 | Clasificador de inyeccion de prompts | no disponible | no disponible | Publico |
| Correlativos japoneses comparables (NLP, PII, toxicidad) | no disponible | no disponible | no disponible | no disponible |

La tarjeta menciona, sin dar cifras comparativas, que `ja-sentiment-v1` se presenta como "comercialmente limpio, a diferencia del descargado con mas descargas con licencia CC BY-SA", lo que implica un competidor de la misma tarea con licencia menos permisiva; su nombre no se cita en el texto proporcionado.

## Limitaciones y advertencias

- El repositorio no es un modelo: no tiene pesos, arquitectura ni tokenizer asociados; cualquier expectativa de usarlo como LLM generativo es incorrecta.
- No hay licencia declarada en la informacion disponible; hay que verificar la licencia aplicable en cada tarjeta de modelo y dataset antes de un uso comercial.
- Los idiomas soportados no estan declarados en la ficha del repositorio; los datasets y modelos auxiliares descritos son de Japon, pero no se garantiza cobertura de otros idiomas.
- Los riesgos de alucinacion de los modelos de tarea se traducen en falsos positivos o falsos negativos a nivel de entidad o etiqueta: la tarjeta reporta explicitamente falsas alarmas en `ja-error-detect-v1` (0,25 por 1.000 caracteres) y zonas debiles en `ja-toxicity-guard-v1` (texto tipo debate).
- `ja-doc-classify-v1` funciona con abstencio (5-6 % de rechazo); omitir ese umbral puede deteriorar la precision real.
- `ja-address-ner-v1` rechaza casos indecidibles en lugar de inventar codigos; hay que prever un flujo de revision para esos casos.
- La tarjeta menciona que el estado de uso comercial de cada dataset se verifica por fuente, pero no se lista el resultado de esa verificacion en el texto indexado; es obligatorio comprobarlo antes de redistribuir o integrar datos.
- La tarjeta se actualiza de forma periodica (ultima actualizacion 2026-12-20) y contiene cifras de evaluacion propias; no se han encontrado evaluaciones independientes en la busqueda web realizada.
- La busqueda web disponible solo devuelve resultados genericos sobre Japon (Wikipedia, Britannica, JNTO), sin informacion tecnica verificable adicional sobre este proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/japan-opendata/japan-opendata
- Sitio del proyecto: https://jpopendata.jp/
- Catalogo de datos en ingles: https://jpopendata.jp/en/data/
- Benchmark abierto "Detamachi AI Open Benchmarks": https://huggingface.co/datasets/japan-opendata/detamachi-ai-open-benchmarks
- Dataset "competition-knowledge-vault": https://huggingface.co/datasets/japan-opendata/competition-knowledge-vault
- Datasets maestros: https://huggingface.co/datasets/japan-opendata/japan_company_master, https://huggingface.co/datasets/japan-opendata/japan_listed_company_financials_master, https://huggingface.co/datasets/japan-opendata/japan_real_estate_all47_master, https://huggingface.co/datasets/japan-opendata/japan_medical_hospital_master, https://huggingface.co/datasets/japan-opendata/japan_census_town_demographics_master
- GeoParquet: https://huggingface.co/datasets/japan-opendata/japan-plateau-building-polygons, https://huggingface.co/datasets/japan-opendata/japan-hazard-polygons, https://huggingface.co/datasets/japan-opendata/japan-postal-code-polygons
- Maestros globales: https://huggingface.co/datasets/japan-opendata/world_master_v3, https://huggingface.co/datasets/japan-opendata/global_company_master, https://huggingface.co/datasets/japan-opendata/global_macro_economics_master
- Serie municipal de 1.741 municipios: https://huggingface.co/datasets/japan-opendata/japan-municipal-terrain-hydrology-1741
- Muestras gratuitas: https://huggingface.co/datasets/japan-opendata/japan-prefecture-behavior-consumption-sample, https://huggingface.co/datasets/japan-opendata/world-country-core-indicators-sample, https://huggingface.co/datasets/japan-opendata/new-corporations-tokyo-2026-11-sample
- Modelos de la organizacion: https://huggingface.co/japan-opendata/ja-pii-ner-v1, https://huggingface.co/japan-opendata/ja-injection-guard-v1, https://huggingface.co/japan-opendata/ja-punct-restore-v1, https://huggingface.co/japan-opendata/ja-phish-guard-v1, https://huggingface.co/japan-opendata/ja-doc-classify-v1, https://huggingface.co/japan-opendata/ja-error-detect-v1, https://huggingface.co/japan-opendata/ja-address-ner-v1, https://huggingface.co/japan-opendata/ja-toxicity-guard-v1, https://huggingface.co/japan-opendata/ja-reading-tagger-v1, https://huggingface.co/japan-opendata/ja-sentiment-v1, https://huggingface.co/japan-opendata/ja-nli-v1
- Demo en browser de deteccion de PII: https://huggingface.co/spaces/japan-opendata/ja-pii-ner-demo
- Datos sinteticos de entrenamiento de PII: https://huggingface.co/datasets/japan-opendata/ja-pii-synthetic-v1

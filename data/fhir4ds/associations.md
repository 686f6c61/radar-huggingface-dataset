# fhir4ds/associations

## Resumen

`fhir4ds/associations` es un paquete de datos clinicos de asociacion, no un modelo de lenguaje. Lo publica el autor `fhir4ds` como parte del ecosistema fhir4px (Pipeline 4) y su funcion es alimentar la capa de asociaciones de una aplicacion de paciente basada en FHIR. El contenido es un grafo determinista indexado por CID en el que cada CID ancla (farmaco, condicion, prueba de laboratorio, constante vital o procedimiento) apunta a un conjunto de conceptos asociados agrupados por bucket.

La relevancia tecnica esta en el diseno: no hay embeddings en el paquete principal, de modo que la coincidencia entre un item del paciente y los miembros de un bucket es una busqueda pura en diccionario o conjunto, con similitud 1.0 y sin coste de inferencia. Solo cuando un item no tiene CID resoluble se recurre a un fallback de embeddings (PubMedBERT de 768 dimensiones cuantizado a q8 en ONNX) incluido en el subdirectorio `centroids/`.

El repositorio ocupa aproximadamente 0,1 GB, se creo el 31 de octubre de 2026 y se actualizo el 16 de noviembre de 2026. No declara licencia, idiomas ni pipeline de Hugging Face, y no tiene descargas ni likes. Conviene tratarlo como un artefacto de datos versionado (formato `fhir4px_associations_v1`, version 2026-08-17) y no como un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: bundle de datos JSON (grafo determinista CID → conceptos por bucket) con fallback de embeddings ONNX |
| Parametros totales | No disponible (el fallback usa PubMedBERT q8 ONNX, 768 dimensiones; numero de parametros no indicado) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | q8 para el modelo ONNX de embeddings del fallback; el bundle principal no se cuantiza (gzip) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | JSON y JSON.GZ (formato `fhir4px_associations_v1`); ONNX q8 para el fallback de embeddings; modulo ESM JavaScript (`associations_resolver.js`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo neuronal entrenado de extremo a extremo, sino un corpus estructurado derivado del corpus de pares clinicos resueltos del equipo de datos estructurados: 28.550 pares con un 95,7 % de resolucion canonica. Se genera con los scripts `scripts/embedding_eval/build_association_centroids_v2.py` y `export_associations_hf.py` del repositorio fhir4px-model.

El esquema `fhir4px_associations_v1` contiene cuatro claves: `by_cid` (mapa de CID a clave de concepto), `by_name` (mapa de nombre en minusculas a CID), `concepts` (registro por clave con nombre y buckets) y metadatos de formato y version. Los CID ancla siguen el patron de los value sets canonicos de medterm4ds (`VAL-MED-RXNORM-6809` para metformina, `VAL-COND-SNOMED-*`, `VAL-LAB-LOINC-*`, `VAL-VIT-*`, `VAL-PROC-*`), y los CID de producto (`RXNORM:<code>` para variantes SCD, SBD y MIN) se mapean al registro del ingrediente correspondiente. Los buckets disponibles son `lab`, `vital`, `procedure`, `medication`, `condition` (eventos adversos) y `treats` (condiciones que trata el farmaco); cada miembro es un objeto con `cid` y `name`.

La innovacion tecnica es la resolucion en dos niveles: primero se traduce el codigo FHIR a CID ancla mediante los value sets canonicos y los crosswalks incluidos (`loinc_test_to_part` para convertir codigos ordenables como 4548-4 en partes LP, e `icd10_to_snomed` con puente por CUI y fallback por categoria), y despues la coincidencia es una operacion de pertenencia a conjunto. Los miembros de clase terapeutica ATC en los buckets de medicacion y vacunas vienen preexpandidos con los CID ancla de sus ingredientes, de modo que un farmaco concreto coincide directamente con su clase. El fallback de texto usa el bundle de embeddings de `joelmontavon/fhir4px-embeddings-onnx` (directorio `p4_centroids/`) o el endpoint `/api/associations` del servidor de modelos.

## Capacidades

- Resolucion determinista de asociaciones clinicas: dado un CID ancla, devuelve el conjunto de CID asociados por bucket con similitud 1.0 y sin inferencia.
- Normalizacion de codigos de laboratorio: convierte codigos de prueba ordenables LOINC en conjuntos de partes LP mediante el crosswalk incluido.
- Normalizacion de diagnosticos: traduce codigos ICD-10 de condicion a CID ancla SNOMED mediante puente por CUI, con fallback por categoria; los codigos ICD tambien funcionan directamente en `by_cid`.
- Mapeo de productos farmaceuticos: los CID `RXNORM:<code>` de variantes SCD, SBD y MIN resuelven al registro del ingrediente.
- Expansion de clases terapeuticas ATC: los miembros de clase en medicacion y vacunas incluyen los ingredientes, de modo que un farmaco especifico coincide con su clase.
- Fallback de texto sin CID: modulo ESM `associations_resolver.js` que usa embeddings PubMedBERT de 768 dimensiones (q8 ONNX) o el endpoint del servidor; permite inyectar un extractor de transformers.js propio para reutilizar un modelo ya cargado.
- Carga unica al inicio de la aplicacion: el bundle gzip de aproximadamente 0,9 MB se descomprime en memoria y se consulta como diccionario.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento de agente: es un artefacto de datos.

## Casos de uso

- Aplicacion de paciente con historial FHIR: al abrir la ficha de un paciente, el cliente carga `associations.json.gz` una vez y resuelve cada codigo del historial a un CID ancla para mostrar conceptos relacionados sin llamadas de red ni inferencia.
- Panel de resultados de laboratorio: se aplica `crosswalks/loinc_test_to_part` en la admision para que un codigo ordenable como 4548-4 coincida con los miembros indexados por partes LP (por ejemplo LP16413-4), evitando falsos negativos por granularidad de codificacion.
- Conciliacion de medicacion: los codigos de producto `RXNORM:<code>` de FHIR se resuelven directamente al ingrediente, lo que permite agrupar prescripciones, genericos y variantes comerciales bajo un mismo registro y comparar con el bucket `treats`.
- Deteccion de eventos adversos: el bucket `condition` permite contrastar los problemas activos del paciente con los eventos adversos asociados a cada farmaco de su lista, como apoyo a la revision farmacoterapeutica.
- Normalizacion de diagnosticos en la ingesta: `crosswalks/icd10_to_snomed` convierte codigos ICD-10 de condicion en CID ancla SNOMED para unificar la terminologia del historial antes de cualquier consulta.
- Busqueda de texto libre en entradas sin codigo: cuando un item no tiene CID (por ejemplo, texto introducido por el paciente), el resolver ESM calcula un embedding PubMedBERT q8 y busca el centroide mas cercano en el bundle `centroids/`.
- Herramienta de depuracion y auditoria: la version sin comprimir (`associations.json`, aproximadamente 10 MB) y `associations.meta.json` con version, recuentos y checksums permiten inspeccionar el contenido y verificar integridad en pipelines de validacion.
- Integracion en backend clinico: el endpoint `/api/associations` del servidor de modelos permite delegar la resolucion cuando el cliente no puede cargar el bundle completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la calidad del corpus de origen: 28.550 pares clinicos resueltos con un 95,7 % de resolucion canonica.

## Requisitos de hardware

- VRAM para el bundle principal: ninguna; es JSON descomprimido en memoria (aproximadamente 0,9 MB comprimido y 10 MB sin comprimir).
- VRAM para el fallback de embeddings: el modelo PubMedBERT q8 ONNX de 768 dimensiones es pequeno y cabe en CPU; no se especifica huella exacta de memoria.
- GPU recomendadas: no aplica para el bundle determinista; el fallback puede ejecutarse en CPU o en cualquier GPU consumer (RTX 3060 o superior) mediante ONNX Runtime o transformers.js en el navegador.
- Cabe en GPU consumer: si, el fallback; el bundle principal no requiere GPU.
- Opciones de despliegue: carga directa del JSON o JSON.GZ en la aplicacion cliente, modulo ESM `associations_resolver.js` con transformers.js, ONNX Runtime para el modelo de embeddings, o el endpoint `/api/associations` del servidor de modelos.
- Latencia y throughput: no disponibles de forma cuantificada; la coincidencia por CID es una busqueda en diccionario o conjunto (coste despreciable), y el fallback de embeddings anade el coste de una pasada de PubMedBERT por item de texto.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada artefactos comparables de asociacion clinica determinista indexados por CID; las alternativas habituales serian bases terminologicas (SNOMED CT, LOINC, RxNorm) o sistemas de expansion de value sets, pero no se aportan datos de parametros, contexto ni rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones; cualquier expectativa de inferencia general queda fuera de su alcance.
- Licencia no declarada: la ausencia de licencia impide asumir permisos de uso comercial o de redistribucion; es necesario contactar con el autor antes de integrarlo en produccion.
- Idiomas no declarados: el contenido es terminologia clinica en ingles por la naturaleza de SNOMED, LOINC y RxNorm, pero no se documenta cobertura idiomatica.
- Riesgo de contaminacion en `treats`: la propia model card advierte de posible sangrado residual de eventos adversos en versiones tempranas, marcado en `associations.meta.json`; los buckets deterministas (`lab`, `vital`, `procedure`, `medication`, `condition`) no se ven afectados.
- Dependencia de la calidad de la codificacion de entrada: sin CID resoluble, la precision cae al fallback de embeddings, con el consiguiente riesgo de falsos positivos por similitud semantica.
- Cobertura limitada al corpus de origen: 28.550 pares con 95,7 % de resolucion canonica implica que aproximadamente un 4,3 % de los pares no alcanzo resolucion canonica y puede faltar o estar mal mapeado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de asociaciones espurias derivadas de un mapeo incorrecto de codigos o de la expansion de clases ATC.
- Versionado critico: el bundle declara version 2026-08-17 y el repositorio se actualizo en noviembre de 2026; conviene fijar la version y verificar checksums en produccion.
- Sin garantias de soporte: cero descargas y cero likes en el momento de la consulta, sin documentacion externa ni issues publicos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fhir4ds/associations
- Bundle de embeddings de referencia: https://huggingface.co/joelmontavon/fhir4px-embeddings-onnx
- Repositorio del codigo de generacion (fhir4px-model): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponibles

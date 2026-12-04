# chikumyeon-team/chikumyeon-matching

## Resumen

Chikumyeon-matching es un sistema de dos modelos de clasificación tabular orientados a la resolución de entidades (entity matching) en el dominio sanitario japonés-coreano. Lo desarrolla el equipo chikumyeon-team para el chatbot de LINE "찍으면 안심" ("si haces una foto, tranquilo"), que permite a turistas japoneses en Corea identificar un hospital o un medicamento a partir de una fotografía. El modelo no procesa imágenes: recibe una línea de texto extraída por un VLM/OCR y devuelve el candidato oficial más probable junto con una decisión de confianza.

La pieza de hospitales emplea LightGBM con calibración isotónica para emparejar nombres de hospitales en japonés, inglés y coreano con un listado oficial de 2.640 clínicas de dermatología y cirugía estética de Seúl. La pieza de medicamentos usa CatBoost combinado con un modelo de confianza logístico, calibración isotónica y un diccionario de códigos de seguro de nueve dígitos para mapear nombres de fármacos coreanos (y su transliteración japonesa) contra 31.083 productos autorizados por el Ministerio de Seguridad de Alimentos y Medicamentos de Corea.

Es relevante por su enfoque pragmático: en lugar de un LLM generativo, apuesta por modelos de gradient boosting con lógica de decisión explícita (tarjetas de confirmación, candidatos, repregunta) y umbrales calibrados, lo que da latencias de unos 0,1 segundos en CPU y un comportamiento auditable. La versión pública v1.2.2 rebaja la precisión en hospitales del 96,2 % al 91,7 % al retirar 49 alias de nombres extranjeros procedentes de fuentes privadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles: LightGBM (hospitales) y CatBoost + regresión logística de confianza (medicamentos), con calibración isotónica |
| Parametros totales | no disponible (modelos de árboles; el tamaño del repo es 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de una línea de texto, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a gradient boosting) |
| Idiomas soportados | japonés, coreano, inglés |
| Licencia | other (code-mit-data-see-readme: código MIT, datos con condiciones propias) |
| Formato de pesos | no disponible (artefactos LightGBM/CatBoost; el repo no especifica extensión) |

## Arquitectura y entrenamiento

El sistema se compone de dos pipelines independientes. El de hospitales es un clasificador LightGBM sobre características tabulares derivadas del texto del anuncio o cartel (nombre en japonés, inglés o coreano) que se compara contra el listado del HIRA (Servicio de Revisión y Evaluación de Seguros de Salud de Corea). El de medicamentos es un CatBoost que se apoya en un modelo de confianza de regresión logística y en un diccionario de códigos de seguro de nueve dígitos que permite resolver directamente por código cuando está presente. Ambos aplican calibración isotónica para que la probabilidad devuelta sea interpretable y pueda usarse con umbrales fijos: 0,93 para confirmar hospitales y 0,915 para confirmar medicamentos.

No se detalla en la información disponible el volumen de tokens ni la composición exacta del dataset de entrenamiento, aunque sí se describe la cobertura de las listas de referencia (2.640 hospitales y 31.083 productos). La innovación destacable no es arquitectónica sino de producto: la salida se estructura en cuatro tarjetas (confirmar, confirmar marca, candidatos, repreguntar) y se añaden reglas de bloqueo que impiden confirmar cuando el nombre es un acrónimo de una o dos letras en inglés, cuando la especialidad queda fuera de alcance (oftalmología, odontología, medicina coreana, hospitales) o cuando la pista de sucursal no concuerda con la ubicación. La versión 1.2 añade además un módulo de conexión de ingredientes entre medicamentos japoneses y coreanos que normaliza sufijos de sal e hidrato (塩酸塩, 水和物) antes de comparar.

## Capacidades

- Emparejamiento de nombres de hospitales en japonés, inglés y coreano contra un listado oficial de 2.640 clínicas.
- Emparejamiento de nombres de medicamentos coreanos y de su transliteración japonesa contra 31.083 productos autorizados.
- Resolución directa por código de seguro de nueve dígitos cuando el texto lo incluye.
- Salida estructurada con probabilidad calibrada, top-1, hasta 20 candidatos y banderas de bloqueo (fuera de alcance, acrónimo corto, sucursal ambigua).
- Detección de cadenas hospitalarias con múltiples sucursales y devolución de la lista completa de sedes para preguntar cuál es.
- Recuperación de información farmacológica: eficacia, posología, precauciones, interacciones, efectos secundarios y conservación para medicamentos de venta libre con ficha en e약은요 (4.723 productos).
- Conexión de ingredientes japoneses (katakana y kanji) con ingredientes autorizados coreanos en inglés, con 50/50 aciertos en el conjunto de prueba de ingredientes frecuentes.
- Búsqueda de medicamentos coreanos similares por solapamiento de ingredientes (`similar_korean_drugs`) y comparación de composición (`compare_ingredients`).
- Generación de avisos fijos en japonés por tipo de precaución (edad mínima, somnolencia, alcohol, embarazo, lactancia, interacción, hígado/riñón, uso prolongado), sin traducción libre.
- No soporta tool calling genérico, agentes multi-paso ni razonamiento: es un clasificador de una sola pasada.
- No procesa imágenes ni audio: presupone texto ya extraído por OCR/VLM.

## Casos de uso

- Identificación de hospitales para turistas japoneses: el chatbot recibe el nombre leído de un cartel o anuncio y devuelve la ficha oficial de la clínica (dirección, especialidades, teléfono, web) cuando la probabilidad supera 0,93, lo que permite mostrar una tarjeta de confianza al usuario.
- Desambiguación de cadenas con varias sedes: cuando el nombre corresponde a una franquicia (por ejemplo, una clínica con múltiples sucursales en Gangnam y Hongdae), el modelo devuelve la tarjeta de "confirmar marca" con la lista de sedes para que el usuario elija.
- Verificación de medicamentos de venta libre coreanos: a partir del nombre en la caja o el sobre, el modelo localiza el producto, recupera su principio activo y muestra eficacia y precauciones en japonés, útil en farmacias de Seúl.
- Atención farmacéutica multilingüe: el módulo `similar_korean_drugs` permite, dada una lista de ingredientes japoneses, sugerir dos o tres medicamentos coreanos con composición solapada, siempre con el aviso de "consultar al farmacéutico antes de comprar".
- Comparación de composición entre un medicamento coreano dispensado y la caja japonesa que trae el paciente: `compare_ingredients` coteja ambos listados y detecta coincidencias y discrepancias.
- Integración en backend de chatbot: el paquete expone una API FastAPI (`examples/server.py`) con endpoints `POST /clinic` y `POST /drug`, pensada para ser invocada desde un bot Node.js de LINE.
- Procesamiento por lotes de anuncios o inventarios: la función `match_clinic` acepta listas y procesa varias consultas con mayor rendimiento que las llamadas individuales, adecuada para auditar catálogos de carteles.
- Filtrado previo en pipelines de OCR: dado que el modelo bloquea especialidades fuera de alcance y acrónimos demasiado cortos, puede usarse como validador antes de mostrar resultados al usuario final.

## Benchmarks y rendimiento

| Tarea | Conjunto de prueba | Acierto en primera respuesta | Acierto en top-20 | Confirmados / falsos positivos |
|---|---|---|---|---|
| Hospitales | 192 anuncios reales (interno, no público) | 143/156 (91,7 %) | 99 %+ | 84 / 2 |
| Hospitales (solo anuncios nuevos, v1.2.1) | interno v5, 30 casos | 27/27 (100 %) | no disponible | 15 / 0 |
| Medicamentos | 101 casos reales (caja, sobre, notación japonesa) | 73/76 (excluidos 5 ambiguos) | 100 % | 49 / 0 |
| Conexión de ingredientes ja→ko | 50 ingredientes frecuentes | 50/50 | no disponible | no disponible |

La latencia declarada es de aproximadamente 0,1 segundos por consulta en CPU y unos 5 segundos de carga inicial (`warmup`). No se han publicado resultados frente a MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM: no aplica; los modelos de gradient boosting se ejecutan en CPU. No se especifica el consumo de memoria RAM, aunque por el tamaño del repo (0,0 GB) y la naturaleza de LightGBM/CatBoost cabe esperar un consumo moderado, del orden de cientos de MB.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. No se documenta soporte GPU.
- Cabe en cualquier equipo de consumo: portátil, contenedor pequeño o instancia básica de cloud.
- Opciones de despliegue: el paquete `chikumyeon_match` se instala vía `pip` y `huggingface_hub`; se incluye un servidor FastAPI de ejemplo (`examples/server.py`) con endpoints `/clinic` y `/drug` para invocación desde Node.js.
- Latencia y throughput: ~0,1 s por consulta en CPU y ~5 s de arranque; el procesamiento por lotes con listas es más rápido que las llamadas individuales. No se publica throughput agregado.
- El repositorio requiere autenticación (`hf auth login`) con una cuenta invitada, lo que condiciona el despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chikumyeon-matching | Gradient boosting (LightGBM + CatBoost) para entity matching | no disponible | no aplica | other (código MIT, datos con condiciones) | Repo privado con invitación |
| LLM generativo con tool calling (p. ej. familia Qwen o Llama) | Transformer decoder | miles de millones | decenas de miles de tokens | Apache 2.0 / licencias comunitarias | Público en Hugging Face |
| Deduplicación / entity resolution clásica (Splink, recordlinkage) | Modelos probabilísticos o de boosting genéricos | no aplica | no aplica | MIT / BSD | Público en PyPI |

La comparación directa con LLM no es del todo justa: un LLM podría resolver el mismo emparejamiento con prompting, pero con mayor latencia, coste y menor determinismo, y sin la lógica de tarjetas ni los umbrales calibrados. Frente a librerías genéricas de entity resolution, la ventaja aquí es la integración de listas oficiales coreanas, el diccionario de códigos de seguro y las reglas de bloqueo específicas del dominio sanitario. No se dispone de comparaciones cuantitativas publicadas frente a estas alternativas.

## Limitaciones y advertencias

- Nombres con la misma pronunciación en japonés (por ejemplo, クリム para "clim" y "cream") no se pueden distinguir solo por el texto; uno de los dos falsos positivos documentados corresponde a este caso.
- Hospitales que han cambiado de nombre o con nombres conceptuales (por ejemplo, ダブルM → 민앤민) requieren registrar el alias manualmente.
- Los conjuntos de prueba internos v4 y v5 se han usado repetidamente durante el desarrollo, por lo que las cifras pueden estar ligeramente infladas respecto a anuncios nunca vistos.
- Los anuncios con varios hospitales en una sola imagen se tratan como un único nombre; hay que separarlos antes de la consulta.
- Medicamentos con nombre solo en kanji (牛黄清心元) o que se diferencian por una sola letra latina (판콜에스 frente a 판콜에이) solo se devuelven como candidatos.
- Los productos japoneses no están en el listado: la respuesta correcta es "repreguntar"; para ellos hay que usar el módulo de ingredientes.
- Los avisos fijos en japonés son un borrador pendiente de revisión por nativos; la eficacia de los medicamentos de prescripción solo está en coreano, con terminología médica.
- La conexión de ingredientes se ha validado con 50 ingredientes frecuentes; ingredientes raros o productos herbales pueden no conectarse o hacerlo mal, por lo que se recomienda revisión humana cuando la puntuación es baja.
- Privacidad: el modelo recibe texto plano; no se deben almacenar los nombres de medicamentos ni de hospitales consultados, ya que constituyen datos de salud. Se recomienda registrar solo la tarjeta y el tiempo de procesamiento.
- Licencia: el código es MIT, pero los datos tienen condiciones propias recogidas en el README; es necesario revisarlas antes de un uso comercial.
- El repositorio es de acceso restringido (requiere invitación) y no admite descarga anónima.
- No es un LLM: no genera texto libre, no razona en varios pasos y no soporta tool calling genérico; cualquier flujo conversacional debe construirse alrededor de sus salidas estructuradas.

## Enlaces

- Hugging Face: https://huggingface.co/chikumyeon-team/chikumyeon-matching
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.

# khoraiss/mitre-mapper-models

## Resumen

MITRE Mapper es un conjunto de artefactos de aprendizaje automatico supervisado orientados a ciberseguridad, concretamente a deteccion de intrusiones en red (NDR), mapeo a tacticas y tecnicas de MITRE ATT&CK y triaje automatizado en centros de operaciones de seguridad (SOC). Lo publica el usuario khoraiss en Hugging Face como repositorio complementario del proyecto open source `egemenkhorais/mitre_mapper`, un motor hibrido de NDR y triaje con IA.

No es un modelo de lenguaje ni una red neuronal profunda generativa: se trata de clasificadores tabulares y de texto entrenados con XGBoost y scikit-learn (TF-IDF) sobre caracteristicas extraidas de trafico de red, logs de Zeek (`conn.log`, `ssl.log`, DNS) y cargas HTTP. El repositorio agrupa seis artefactos `.joblib` con sus codificadores de etiquetas, esquemas de caracteristicas, matrices de confusion e informes de metricas en JSON.

Su relevancia radica en que ofrece deteccion de muy baja latencia (entre 0,09 ms y 1,0 ms por inferencia) y alto rendimiento (hasta 389.553 eventos por segundo en el kernel DNS), con precisiones declaradas entre el 94,22 % y el 99,67 % en conjuntos de validacion, todo bajo licencia MIT y sin incluir capturas de red reales ni datos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de clasificadores clasicos: XGBoost (arboles impulsados por gradiente) para caracteristicas tabulares y TF-IDF + scikit-learn para texto HTTP |
| Parametros totales | No disponible (no es un modelo neuronal; el tamano del repo es 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de clasificacion por evento, no secuenciales) |
| Tipos de cuantizacion | No disponible (artefactos `.joblib`; no se documenta cuantizacion) |
| Idiomas soportados | No disponible (procesa trafico de red y logs, no texto natural multilingue) |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`), con codificadores y esquemas auxiliares en JSON |
| Libreria | joblib |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-17 |

## Arquitectura y entrenamiento

El repositorio contiene seis modelos especializados por capa y protocolo. En la capa 1 (flujo de red) hay dos clasificadores XGBoost: `xgb_nfv2_model.joblib`, con 39 caracteristicas y 16 clases para NetFlow v2 a partir de PCAP y flujos, y `xgb_zeek_v2.joblib`, con 24 caracteristicas y 8 clases sobre `conn.log` de Zeek para NDR en vivo. En la capa 2 (aplicacion) se incluyen `http_zeek_tfidf_v2.joblib` (TF-IDF, 13 clases, explotaciones HTTP L7), `dns_zeek_detector_v2.joblib` (12 caracteristicas, 3 clases, deteccion de DGA, tunelizacion y exfiltracion), `ssl_zeek_detector_v2.joblib` (12 caracteristicas, 4 clases, con JA3, SNI y certificado) y `payload_attack_classifier_v2.joblib` como clasificador de respaldo de cargas HTTP.

Los artefactos auxiliares incluyen `label_encoder.joblib` y `feature_names.joblib` para el modelo NetFlow v2, informes completos de metricas y benchmarks en JSON, salidas de demostracion sinteticas en `demo_cache/` y hashes de integridad en `SHA256SUMS.txt`. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de calibracion o validacion cruzada; unicamente reporta metricas de holdout. No hay innovaciones de arquitectura declaradas mas alla del diseno por capas y protocolos.

## Capacidades

- Clasificacion de flujos de red en 16 categorias a partir de caracteristicas NetFlow v2 extraidas de PCAP.
- Deteccion en vivo sobre `conn.log` de Zeek con 8 clases de eventos de red.
- Deteccion de explotaciones HTTP en capa 7 mediante vectorizacion TF-IDF sobre 13 clases.
- Deteccion de dominios generados por algoritmo (DGA), tunelizacion DNS y exfiltracion en 3 clases.
- Analisis de TLS/SSL con caracteristicas JA3, SNI y certificado en 4 clases.
- Clasificador de respaldo de cargas HTTP de ataque.
- Mapeo a MITRE ATT&CK y soporte de triaje SOC segun el proyecto asociado.
- Inferencia de muy baja latencia (0,09 ms a 1,0 ms por evento) y alto rendimiento en lote.
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades multimodales.

## Casos de uso

- Deteccion de intrusiones en red en tiempo real: el modelo `xgb_zeek_v2.joblib` procesa eventos de `conn.log` a 54.181 eventos por segundo con 0,59 ms de latencia, lo que permite desplegarlo en un sensor NDR que clasifique conexiones sospechosas antes de que el analista revise la alerta.
- Analisis forense de capturas PCAP: `xgb_nfv2_model.joblib` clasifica flujos extraidos de PCAP en 16 categorias con 94,22 % de exactitud, util para triar grandes volumenes de trafico historico en investigaciones post-incidente.
- Deteccion de exfiltracion y tunelizacion DNS: el detector DNS procesa 389.553 eventos por segundo con 99,67 % de exactitud, adecuado para monitorizar resoluciones en un resolver corporativo o en un colector Zeek.
- Inspeccion de trafico cifrado sin descifrado: el detector TLS usa JA3, SNI y metadatos de certificado para clasificar conexiones en 4 clases con 99,33 % de exactitud, lo que permite detectar clientes maliciosos o C2 aun con TLS activo.
- Deteccion de explotaciones web en produccion: el clasificador TF-IDF HTTP analiza peticiones en 13 clases con 97,97 % de exactitud y 0,33 ms de latencia, integrable en un WAF o en un proxy inverso para bloquear o etiquetar intentos de explotacion.
- Triaje automatizado en SOC: combinando las capas 1 y 2, el motor puede asignar tecnicas MITRE ATT&CK a cada alerta y priorizar casos, reduciendo el volumen de alertas que llega al analista humano.
- Enriquecimiento de SIEM y pipelines de deteccion: los artefactos `joblib` se cargan desde Python con scikit-learn y XGBoost, por lo que pueden integrarse como etapa de puntuacion en un pipeline de ingestacion que ya procese logs de Zeek.
- Despliegue en entornos con recursos limitados: al no requerir GPU y ocupar un repositorio de 0.0 GB, los modelos pueden ejecutarse en contenedores pequenos o en equipos de analisis locales.

## Benchmarks y rendimiento

Metricas de holdout declaradas en la model card:

| Modelo | Capa / protocolo | Caracteristicas | Clases | Exactitud holdout | Macro F1 | Latencia (1x) |
|---|---|---|---|---|---|---|
| `xgb_nfv2_model.joblib` | Capa 1 NetFlow v2 (PCAP / flujo) | 39 | 16 | 94,22 % | 0,9310 | ~1,0 ms |
| `xgb_zeek_v2.joblib` | Capa 1 Zeek `conn.log` (NDR en vivo) | 24 | 8 | 99,51 % | 0,9800 | 0,59 ms |
| `http_zeek_tfidf_v2.joblib` | Capa 2 HTTP L7 (TF-IDF) | TF-IDF | 13 | 97,97 % | 0,9795 | 0,33 ms |
| `dns_zeek_detector_v2.joblib` | DNS DGA, tunelizacion y exfiltracion | 12 | 3 | 99,67 % | 0,9957 | 0,09 ms |
| `ssl_zeek_detector_v2.joblib` | TLS/SSL `ssl.log` (JA3/SNI/cert) | 12 | 4 | 99,33 % | 0,9935 | 0,12 ms |
| `payload_attack_classifier_v2.joblib` | Capa 2 carga HTTP (respaldo) | TF-IDF | No disponible | No disponible | No disponible | No disponible |

Rendimiento en lote (Apple Silicon, batch 128), segun `artifacts/benchmark_results.json`:

| Kernel | Throughput |
|---|---|
| Zeek `conn.log` XGBoost | 54.181 eventos/s |
| DNS XGBoost | 389.553 eventos/s |
| SSL/TLS XGBoost | 361.663 eventos/s |
| HTTP TF-IDF en lote | 19.783 eventos/s |

No se han publicado resultados de benchmarks comparativos frente a otros sistemas NDR en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos XGBoost y TF-IDF se ejecutan en CPU y no requieren GPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0.0 GB y los clasificadores son ligeros en memoria.
- Opciones de despliegue: carga directa con `joblib` y `scikit-learn`/`xgboost` en Python, o mediante `huggingface_hub.snapshot_download` con `allow_patterns=["artifacts/*.joblib", "models/*.joblib"]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: entre 0,09 ms y 1,0 ms por inferencia individual; hasta 389.553 eventos/s en el kernel DNS y 54.181 eventos/s en Zeek `conn.log` sobre Apple Silicon con batch 128.
- Verificacion de integridad: se recomienda ejecutar `shasum -a 256 -c SHA256SUMS.txt` tras la descarga.

## Comparativa con modelos similares

| Criterio | MITRE Mapper (este repo) | Modelos NDR comerciales (p. ej. Darktrace, Vectra) | Reglas Suricata / Zeek signatures |
|---|---|---|---|
| Tipo | Clasificadores XGBoost y TF-IDF | Plataformas propietarias con ML | Motores de firmas y reglas |
| Parametros / tamano | No aplica; repo de 0.0 GB | No disponible | No aplica |
| Contexto | No aplica (clasificacion por evento) | No disponible | No aplica |
| Rendimiento | 94,22 %-99,67 % de exactitud en holdout; hasta 389.553 eventos/s | No disponible publicamente | Depende de la firma; sin metricas comparables |
| Licencia | MIT | Propietaria | GPL / BSD segun proyecto |
| Disponibilidad | Publico en Hugging Face y GitHub | Comercial | Publico |
| Mapeo MITRE ATT&CK | Si, segun el proyecto asociado | Si | Parcial, mediante reglas etiquetadas |

No se dispone de datos publicos de benchmarks de los sistemas comerciales que permitan una comparacion numerica directa.

## Limitaciones y advertencias

- Las metricas de exactitud y F1 proceden de conjuntos de holdout no descritos en detalle; no se documenta la composicion del dataset, el volumen de entrenamiento ni el metodo de particion, por lo que la generalizacion a trafico real de otra organizacion no esta garantizada.
- No se documentan sesgos conocidos ni analisis de robustez frente a trafico adversarial, pese a que el proyecto asociado se describe como "adversarial-safe"; esa afirmacion no viene acompanada de evidencia en la model card.
- Riesgo de falsos positivos y negativos en protocolos no representados en el entrenamiento; los clasificadores dependen de un esquema fijo de caracteristicas (39, 24 o 12 segun el modelo) y fallaran si el extractor de caracteristicas cambia.
- El modelo de respaldo `payload_attack_classifier_v2.joblib` no publica metricas, por lo que su fiabilidad es desconocida.
- No hay soporte multilingue ni procesamiento de lenguaje natural; no debe usarse para tareas fuera de la clasificacion de eventos de red y cargas HTTP.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el autor no ofrece soporte ni garantias de idoneidad para produccion.
- Advertencia de seguridad del propio autor: cargar unicamente ficheros `joblib` de commits de confianza verificados contra `SHA256SUMS.txt`, ya que `joblib` puede deserializar objetos arbitrarios y ejecutar codigo.
- El repositorio no incluye capturas de red reales ni credenciales, pero los modelos se entrenaron con datos de terceros no identificados en la model card.
- Fecha de creacion y actualizacion en 2026-12-17, con 0 descargas y 1 like: el proyecto es muy reciente y carece de validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khoraiss/mitre-mapper-models
- Demo interactiva (Space): https://huggingface.co/spaces/khoraiss/mitre-mapper-showcase
- Proyecto en GitHub: https://github.com/egemenkhorais/mitre_mapper
- Documentacion de MITRE ATT&CK (referencia del dominio): https://attack.mitre.org/

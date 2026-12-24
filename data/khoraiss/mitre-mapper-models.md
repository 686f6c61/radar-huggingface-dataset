# khoraiss/mitre-mapper-models

## Resumen

`khoraiss/mitre-mapper-models` es un repositorio de artefactos de aprendizaje automatico clasico (no de un modelo de lenguaje) publicado por el usuario khoraiss. Contiene seis clasificadores tabulares serializados en formato joblib —cuatro basados en XGBoost y dos en TF-IDF con scikit-learn— que forman las capas de deteccion de **MorpheusAct** (`egemenkhorais/mitre_mapper`), un motor open source de Network Detection & Response (NDR), mapeo a MITRE ATT&CK y triaje SOC asistido por IA.

El repositorio cubre tres capas de analisis de red: Layer 1 (NetFlow v2 con 39 caracteristicas y 16 clases, y Zeek `conn.log` con 24 caracteristicas y 8 clases), Layer 2 (exploits HTTP a nivel 7 con TF-IDF y 13 clases, mas un clasificador de payload HTTP de respaldo) y detectores especificos para DNS (DGA, tunneling y exfiltracion, 3 clases) y TLS/SSL (JA3, SNI y certificados, 4 clases). Las metricas declaradas por el autor en holdout van del 94,22 % al 99,67 % de exactitud, con latencias por inferencia entre 0,09 y 1,0 ms.

Su relevancia ahora es practica: ofrece un pipeline NDR completo, ligero y desplegable en CPU, con modelos pequenos (macro F1 entre 0,9310 y 0,9957) que pueden ejecutarse en el borde de la red o en un SOC sin GPU, algo poco habitual frente a enfoques basados en LLM. El repositorio pesa 0,0 GB segun los metadatos de Hugging Face (tamano redondeado; los ficheros joblib individuales no se detallan), tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de clasificadores tabulares: XGBoost (gradient boosted trees) para NetFlow, Zeek conn, DNS y TLS; TF-IDF + scikit-learn para HTTP L7 |
| Parametros totales | No disponible (modelos de arboles y vectorizadores; no se publica numero de parametros ni de nodos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: modelos de clasificacion por evento, no secuenciales. El contexto lo determina la ventana de eventos que gestione el motor NDR |
| Tipos de cuantizacion | No disponible (artefactos joblib en precision nativa de scikit-learn/XGBoost; no hay variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no aplica: entrada tabular y texto de protocolo HTTP) |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`), con ficheros auxiliares `SHA256SUMS.txt`, informes JSON y fixtures JSON en `demo_cache/` |
| Libreria | joblib (según metadatos de Hugging Face) |
| Tarea (pipeline) | tabular-classification |
| Datasets asociados | `khoraiss/web-exploit-payloads-eval` |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Creado / actualizado | 2026-12-17 / 2026-12-23 |

Inventario de ficheros y metricas declaradas por el autor:

| Fichero | Capa / protocolo | Caracteristicas | Clases | Exactitud holdout | Macro F1 | Latencia (1x) |
|---|---|---|---|---|---|---|
| `artifacts/xgb_nfv2_model.joblib` | Layer 1 NetFlow v2 (PCAP / Flow) | 39 | 16 | 94,22 % | 0,9310 | ~1,0 ms |
| `artifacts/xgb_zeek_v2.joblib` | Layer 1 Zeek `conn.log` (NDR en vivo) | 24 | 8 | 99,45 % | 0,9764 | 0,60 ms |
| `models/http_zeek_tfidf_v2.joblib` | Layer 2 exploits HTTP L7 (TF-IDF) | TF-IDF | 13 | 97,97 % | 0,9795 | 0,33 ms |
| `models/dns_zeek_detector_v2.joblib` | DNS DGA, tunneling y exfiltracion | 12 | 3 | 99,67 % | 0,9957 | 0,09 ms |
| `models/ssl_zeek_detector_v2.joblib` | TLS/SSL `ssl.log` (JA3/SNI/certificado) | 12 | 4 | 99,33 % | 0,9935 | 0,12 ms |
| `models/payload_attack_classifier_v2.joblib` | Layer 2 payload HTTP (respaldo) | TF-IDF | No disponible | No disponible | No disponible | No disponible |

Encoders y esquemas incluidos: `artifacts/label_encoder.joblib` y `artifacts/feature_names.joblib` para `xgb_nfv2_model.joblib`, informes JSON de metricas y benchmarks en `artifacts/*.json`, salidas sinteticas de demostracion en `demo_cache/*.json` e hashes de integridad en `SHA256SUMS.txt`.

## Arquitectura y entrenamiento

El sistema es un ensamble por capas de modelos de clasificacion supervisada sobre caracteristicas extraidas de trafico de red. La capa 1 usa XGBoost sobre 39 caracteristicas derivadas de PCAP y flujos NetFlow v2 (16 clases) y sobre 24 caracteristicas de `conn.log` de Zeek (8 clases) para clasificacion de trafico y mapeo a tacticas o tecnicas MITRE ATT&CK. La capa 2 aborda carga util HTTP de nivel 7 mediante vectorizacion TF-IDF con modelos de scikit-learn (13 clases en el detector principal y un clasificador de payload de respaldo). Los detectores de DNS y TLS/SSL son tambien XGBoost, con 12 caracteristicas y 3 y 4 clases respectivamente, cubriendo DGA, tunneling, exfiltracion y atributos de TLS como JA3, SNI y certificado.

No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, el esquema de validacion (salvo referencias a holdout y a matrices de confusion), ni procesos de RLHF o DPO, que no aplican a este tipo de modelos. El repositorio incluye `artifacts/label_encoder.joblib` y `artifacts/feature_names.joblib` para reproducir el orden de caracteristicas y las etiquetas, y el autor declara que el entrenamiento se apoya en el dataset `khoraiss/web-exploit-payloads-eval` y que los artefactos no contienen capturas personales ni credenciales. Como innovacion tecnica, el diseno separa inferencia por protocolo en kernels independientes, lo que permite altas tasas de procesamiento en CPU y una latencia por evento inferior al milisegundo.

## Capacidades

- Clasificacion de flujos de red (NetFlow v2, 16 clases) y de conexiones Zeek (`conn.log`, 8 clases) para deteccion de intrusiones y mapeo a MITRE ATT&CK.
- Deteccion de exploits HTTP de nivel 7 mediante TF-IDF con 13 clases, mas un clasificador de payload HTTP de respaldo.
- Deteccion de dominios DGA, tunelizacion DNS y exfiltracion con tres clases.
- Analisis de TLS/SSL a partir de JA3, SNI y certificado con cuatro clases.
- Procesamiento de datos tabulares y texto de protocolo, no de lenguaje natural general.
- Encoders y esquemas de caracteristicas incluidos para integracion directa en el motor MorpheusAct.
- Informes JSON de metricas, matrices de confusion y hashes SHA-256 para verificacion de integridad.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: no es un modelo de lenguaje. Las etiquetas think no aparecen en la model card.

## Casos de uso

- Deteccion de intrusiones en red perimetral: los modelos `xgb_nfv2_model.joblib` y `xgb_zeek_v2.joblib` clasifican flujos y conexiones en lotes con latencias de ~1,0 ms y 0,60 ms por evento, adecuados para inspeccion en linea de trafico de un sensor NDR en CPU.
- Triaje SOC con mapeo MITRE ATT&CK: las 16 clases de NetFlow v2 y las 8 de `conn.log` permiten etiquetar eventos con tecnicas de la matriz, de modo que el motor MorpheusAct priorice alertas sin intervencion humana.
- Analisis retrospectivo de capturas PCAP: el extractor de NetFlow v2 procesa volcados historicos para clasificar incidentes ya ocurridos y generar informes en JSON.
- Monitorizacion de DNS para seguridad: `dns_zeek_detector_v2.joblib` detecta DGA, tunneling y exfiltracion con 0,09 ms de latencia y un throughput declarado de 389.553 eventos/s en Apple Silicon con lotes de 128, apto para resolvers de alto volumen.
- Inspeccion de sesiones TLS sospechosas: `ssl_zeek_detector_v2.joblib` analiza JA3, SNI y certificado (361.663 eventos/s) para identificar malware con cifrado propio o certificados anom alos sin descifrar el trafico.
- Deteccion de ataques web en aplicaciones expuestas: `http_zeek_tfidf_v2.joblib` clasifica payloads HTTP en 13 clases (19.783 eventos/s en lotes de 128) y puede insertarse como etapa previa al WAF o como complemento de firmas.
- Reproduccion de entornos de demostracion: los fixtures de `demo_cache/*.json` permiten levantar el showcase interactivo `khoraiss/mitre-mapper-showcase` con datos sinteticos y coste cero.
- Verificacion de cadena de suministro de modelos: los hashes de `SHA256SUMS.txt` permiten validar los ficheros joblib antes de cargarlos en produccion.

## Benchmarks y rendimiento

Metricas declaradas por el autor en la model card (conjuntos de holdout, sin detalle de particiones ni de tamaños muestrales):

| Modelo | Exactitud | Macro F1 | Latencia (1x) | Throughput (lotes de 128, Apple Silicon) |
|---|---|---|---|---|
| NetFlow v2 (16 clases) | 94,22 % | 0,9310 | ~1,0 ms | No disponible |
| Zeek `conn.log` v2 (8 clases) | 99,45 % | 0,9764 | 0,60 ms | 54.181 eventos/s |
| HTTP TF-IDF v2 (13 clases) | 97,97 % | 0,9795 | 0,33 ms | 19.783 eventos/s |
| DNS detector v2 (3 clases) | 99,67 % | 0,9957 | 0,09 ms | 389.553 eventos/s |
| TLS/SSL detector v2 (4 clases) | 99,33 % | 0,9935 | 0,12 ms | 361.663 eventos/s |
| Payload HTTP fallback | No disponible | No disponible | No disponible | No disponible |

No hay comparativas publicadas frente a otros modelos NDR en la informacion disponible. El autor incluye matrices de confusion en `artifacts/confusion_matrix.png` (NetFlow v2) y `artifacts/zeek_confusion_matrix.png` (Zeek v2), e informes completos en `artifacts/*.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; son modelos de arboles y vectorizadores TF-IDF que se ejecutan en CPU. El tamano exacto de los ficheros joblib no se detalla en la informacion disponible.
- GPU recomendadas: no se requieren. Los benchmarks se han medido en Apple Silicon, lo que confirma funcionamiento en CPU sin aceleracion.
- Ejecucion en GPU de consumo: no aplica; el despliegue natural es CPU, desde un portatil hasta un servidor de SOC.
- Opciones de despliegue: carga directa con joblib y scikit-learn/XGBoost dentro del motor MorpheusAct; descarga con `huggingface_hub.snapshot_download` filtrando `config.json`, `artifacts/*.joblib` y `models/*.joblib`; validacion con `shasum -a 256 -c SHA256SUMS.txt`; integracion en una imagen Docker del proyecto GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: 0,09-1,0 ms por evento en inferencia individual; 54.181 eventos/s (Zeek conn), 389.553 eventos/s (DNS), 361.663 eventos/s (TLS) y 19.783 eventos/s (HTTP TF-IDF) con lotes de 128 en Apple Silicon.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| khoraiss/mitre-mapper-models | Ensamble XGBoost + TF-IDF para NDR y mapeo MITRE ATT&CK | No disponible (arboles y vectorizadores) | No aplica (por evento) | Exactitud 94,22-99,67 % en holdout; 0,09-1,0 ms por evento | MIT | Hugging Face, GitHub, Space de demostracion |
| MorpheusAct (proyecto contenedor) | Motor NDR completo con LLM opcional | No disponible | No disponible | No disponible | Open source, licencia no especificada en la informacion | github.com/egemenkhorais/mitre_mapper |
| Modelos NDR basados en LLM (categoria generica) | LLM para analisis de logs | Miles de millones | Decenas de miles de tokens | No disponible | Variable | No disponible como referencia concreta |
| Detectores de firmas IDS (Suricata, Snort) | Reglas y heuristica | No aplica | No aplica | No disponible | GPL/BSD segun proyecto | Ampliamente desplegados |

No se han localizado en la informacion proporcionada modelos comparables con metricas publicadas en la misma tarea y tamano; la comparativa anterior es estructural, no numerica.

## Limitaciones y advertencias

- Sesgos: no se documentan, pero al ser modelos supervisados entrenados con un dataset propio (`khoraiss/web-exploit-payloads-eval`) su rendimiento puede degradarse frente a trafico no representado en el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos y falsos negativos; el macro F1 de NetFlow v2 (0,9310) es el mas bajo del conjunto, con 16 clases y 94,22 % de exactitud, por lo que esa capa debe tratarse con mayor cautela.
- Limitaciones de contexto e idioma: la entrada es tabular o texto de protocolo; no procesa lenguaje natural ni contenido semantico de payloads mas alla de TF-IDF. Los detectores de capa 2 dependen de la calidad de la extraccion previa de Zeek y de la tokenizacion TF-IDF.
- Restricciones de licencia: MIT en el repositorio de modelos, permisiva para uso comercial; el proyecto contenedor (MorpheusAct) no detalla licencia en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- Caveat de seguridad: el propio autor advierte de cargar solo ficheros `joblib` de commits de confianza verificados contra `SHA256SUMS.txt`, ya que joblib puede ejecutar codigo arbitrario al deserializar.
- Los datos de rendimiento (exactitud, F1, throughput) son declaraciones del autor sin particiones de holdout publicadas ni tamanos muestrales detallados, y el throughput se ha medido en Apple Silicon con lotes de 128, no en hardware de servidor.
- El proyecto tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta: poca validacion independiente de la comunidad.
- El repositorio figura con 0.0 GB de tamano en los metadatos y no se publica el numero de parametros ni de nodos de los arboles, lo que dificulta estimar recursos exactos y coste de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khoraiss/mitre-mapper-models
- Space de demostracion interactiva: https://huggingface.co/spaces/khoraiss/mitre-mapper-showcase
- Dataset de evaluacion: https://huggingface.co/datasets/khoraiss/web-exploit-payloads-eval
- Codigo fuente (MorpheusAct): https://github.com/egemenkhorais/mitre_mapper

# DailyDarkWeb/agentic-defense-pack

## Resumen

`agentic-defense-pack` no es un modelo de lenguaje, sino un paquete de contenido defensivo publicado por Daily Dark Web en Hugging Face bajo el identificador `DailyDarkWeb/agentic-defense-pack`. Reúne reglas de detección para motores de seguridad —Sigma, KQL, SPL de Splunk, Elastic Security, Suricata, Zeek y YARA— junto con un bundle STIX 2.1 de indicadores, un generador de señuelos aleatorizados para AWS, Azure, Entra ID, Microsoft 365 y OpenSearch, y muestras sintéticas anonimizadas de intrusiones simuladas.

El objetivo es cubrir el rastro que dejan los frameworks de ataque dirigidos por agentes de IA (ARTEX, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero, RedAmon, Xalgorix, Pentest Swarm AI y CLPZ). Las detecciones buscan nombres de framework en User-Agent HTTP, líneas de comandos de procesos y ficheros del host, además de patrones de abuso de credenciales en CloudTrail de AWS y en registros de Azure.

Es relevante ahora porque los equipos azules se enfrentan a frameworks de pentesting autónomos que automatizan reconocimiento, movimiento lateral y exfiltración; este paquete ofrece detección reproducible y validada con muestras de replay, algo poco frecuente en contenido comunitario de detección. El repositorio ocupa 0,0 GB y no contiene pesos de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de reglas de detección, no es un modelo de lenguaje |
| Parámetros totales | No aplica |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible (el contenido técnico de las reglas está en inglés) |
| Licencia | MIT (© 2026 Daily Dark Web) |
| Formato de pesos | No aplica; formatos presentes: Sigma (YAML), KQL, SPL, Lucene/ES\|QL, Suricata, Zeek notice script, YARA, STIX 2.1 JSON, Python |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento. La estructura del paquete es de catálogo y generación: `tools/catalog.py` actúa como fuente de verdad y `tools/generate.py` renderiza desde él las reglas Sigma, KQL, Splunk y Elastic, lo que garantiza consistencia entre motores. Un script `tools/validate.py` y una suite `pytest` en `tests/` parsean cada fichero de regla, comprueban la estructura de Sigma, STIX, Suricata y YARA, validan la higiene de marca y reproducen las muestras, contabilizando verdaderos positivos, falsos positivos y falsos negativos. Cada evento de muestra lista explícitamente las detecciones que debe activar, y cada correlación debe dispararse solo con la etiqueta del atacante.

La cobertura se organiza por superficie. En AWS CloudTrail se detectan acciones de claves de usuario IAM o sesiones de rol de instancia (excluyendo sesiones de IAM Identity Center): comandos y sesiones SSM, lecturas de Secrets Manager y de parámetros SSM descifrados, user data de EC2, mapeo de permisos, exposición de red, cambios de instance profile, claves de Instance Connect, compartición y exportación de snapshots, cambios de acceso en S3, suscripciones SNS, persistencia en IAM, tokens de federación, lecturas de registros de seguridad, desactivación de logging, uso de credenciales de rol de instancia desde fuera de AWS y actividad del usuario root. Incluye cuatro correlaciones: rociado de asunción de roles, cosecha de user data, cosecha de Secrets Manager y cosecha de parámetros SSM. En Azure se cubre el inicio de sesión de un service principal de despliegue robado, lecturas de Key Vault mediante clientes curl, Python o Go, listado de claves de almacenamiento o SAS, VM run command, credenciales de publicación, reglas de firewall, borrado de ajustes de diagnóstico y lecturas de estado de Terraform por clientes ajenos, con dos correlaciones: cosecha de 20 o más secretos distintos en una hora y una identidad rechazada en tres o más vaults. En web se detectan POST de revalidate/draft de Next.js, SSRF contra metadatos o loopback y path traversal con doble codificación o barra invertida. En endpoint, la escritura de ajustes de asistentes de IA o editores por parte de un proceso inesperado.

## Capacidades

- Detección de frameworks de ataque con agentes de IA mediante huellas de comportamiento en User-Agent, líneas de comandos y ficheros del host para 12 frameworks nombrados.
- Reglas Sigma con correlaciones para AWS CloudTrail (4 correlaciones), Azure (2 correlaciones), reglas web y manipulación de ajustes de asistentes o editores de código.
- Consultas de hunting KQL listas para Microsoft Sentinel y Defender XDR.
- Búsquedas SPL para Splunk con macros de ajuste `ddw_agentic_tuning`, `ddw_aws_cloudtrail`, `ddw_azure_keyvault` y `ddw_azure_storage`.
- Reglas de Elastic Security en Lucene y correlaciones ES|QL, con `field-mappings.json` para CloudTrail, registros de plataforma y Activity log.
- Reglas Suricata y notice script de Zeek.
- Reglas YARA para marcadores de framework y hooks sospechosos de configuración de asistentes.
- Bundle STIX 2.1 de indicadores comportamentales.
- Generador de señuelos aleatorizados para AWS, Azure, Entra ID, Microsoft 365 y OpenSearch, con reglas de alerta ElastAlert.
- Muestras sintéticas anonimizadas de replay: intrusión con clave AWS robada y SSM, intrusión con service principal de Azure robado y marcadores de framework.
- Herramientas de generación y validación (`generate.py`, `validate.py`) ejecutables con Python y `pytest`.

## Casos de uso

- **Despliegue en SIEM corporativo (Sentinel o Splunk):** importar las reglas Sigma y las consultas KQL o SPL correspondientes para detectar en tiempo casi real el uso de credenciales de rol de instancia de AWS desde fuera del perímetro o la lectura masiva de secretos, aprovechando las correlaciones incluidas para reducir el ruido.
- **Hunting proactivo en entornos cloud:** lanzar las consultas KQL de Sentinel y Defender XDR de forma programada para buscar acciones de reconocimiento y persistencia (cambios de instance profile, suscripciones SNS, creación de claves de Instance Connect) que suelen pasar desapercibidas en alertas puntuales.
- **Protección de estaciones de trabajo de desarrolladores que usan asistentes de IA:** las reglas de endpoint y las de YARA detectan la escritura de ajustes de asistentes o editores por procesos inesperados, cubriendo un vector de persistencia específico de entornos de desarrollo con agentes integrados.
- **Detección de superficie web en aplicaciones Next.js:** las reglas web cubren POST de revalidate o draft y SSRF contra metadatos o loopback, útiles en despliegues expuestos donde esos endpoints son objetivo habitual.
- **Ejercicios de validación y tuning de detecciones:** usar `tools/validate.py` y la suite `pytest` en CI para comprobar que cada regla parsea correctamente y que las muestras producen los verdaderos positivos esperados, contabilizando falsos positivos y negativos antes de promocionar una regla a producción.
- **Trampas activas con señuelos:** ejecutar `decoys/generate_decoys.py --out decoys/generated` para generar definiciones de señuelos aleatorizados con reglas ElastAlert; el generador solo escribe ficheros de definición, sin crear recursos en la nube ni credenciales operativas, de modo que el señuelo se despliega bajo control del operador.
- **Hunting en red con Suricata y Zeek:** incorporar las reglas Suricata y el notice script de Zeek para detectar tráfico asociado a los frameworks en el tramo de red, complementando la telemetría de endpoint y cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: no contiene pesos de modelo.
- Requisitos de cómputo mínimos: Python 3 para ejecutar `tools/generate.py`, `tools/validate.py` y `decoys/generate_decoys.py`, más `pytest` para la suite de tests en `tests/`.
- El repositorio ocupa 0,0 GB, por lo que el coste de almacenamiento es despreciable frente a un modelo de lenguaje.
- El despliegue efectivo de las detecciones depende de la plataforma de destino: Microsoft Sentinel o Defender XDR (KQL), Splunk (SPL y macros), Elastic Security (Lucene y ES|QL con `field-mappings.json`), Suricata, Zeek, YARA y ElastAlert para los señuelos.
- Latencia y throughput no aplican al paquete en sí; el rendimiento de detección vendrá determinado por el motor que consuma las reglas.

## Comparativa con modelos similares

| Aspecto | agentic-defense-pack (Daily Dark Web) | Repositorios públicos de reglas Sigma | Reglas comunitarias de YARA |
|---|---|---|---|
| Tipo de artefacto | Paquete multi-motor: Sigma, KQL, SPL, Elastic, Suricata, Zeek, YARA, STIX 2.1 | Colección de reglas Sigma | Reglas YARA individuales |
| Cobertura específica | Frameworks de ataque con agentes de IA, CloudTrail de AWS y Azure, ajustes de asistentes | Genérica por técnica | Genérica por familia de malware |
| Correlaciones incluidas | 4 en AWS, 2 en Azure | Depende del repositorio | No aplica |
| Muestras de replay | Sí, sintéticas y anonimizadas con expectativa de detección | No disponible en la información | No disponible en la información |
| Validador y tests | `tools/validate.py` y `pytest -q tests/` | No disponible en la información | No disponible en la información |
| Señuelos con ElastAlert | Sí, para AWS, Azure, Entra ID, Microsoft 365 y OpenSearch | No | No |
| Licencia | MIT | Habitualmente licencias permisivas, no verificadas aquí | No disponible en la información |
| Disponibilidad | Hugging Face, repo de 0,0 GB | Repositorios públicos | Repositorios públicos |

Los datos de los repositorios comparados no están disponibles en la información proporcionada; la tabla únicamente contrasta categorías de artefacto y características declaradas para el paquete principal.

## Limitaciones y advertencias

- Las detecciones de frameworks se basan en coincidencias de nombres públicos en User-Agent, líneas de comandos y ficheros de host: son marcadores de comportamiento, no prueba de compromiso, y deben ajustarse para herramientas legítimas que compartan nombre.
- El identificador de Hugging Face reporta 0 descargas y 0 likes, y el paquete se creó y actualizó el mismo día (2026-12-27), por lo que carece de validación externa y de exposición en producción.
- La cobertura de AWS excluye sesiones de IAM Identity Center; no se detectan intrusiones que operen exclusivamente por esa ruta.
- No hay idiomas declarados ni datos de sesgo, al no tratarse de un modelo de lenguaje; no hay riesgo de alucinación en el sentido habitual, pero sí de falsos positivos y falsos negativos debidos al ajuste de las reglas.
- El generador de señuelos solo escribe ficheros de definición: no crea recursos en la nube ni credenciales funcionales, de modo que no ofrece valor como trampa hasta que el operador despliega esos señuelos bajo su control.
- La licencia MIT es permisiva y no restringe el uso comercial, pero el uso está indicado para fines defensivos en sistemas propios o autorizados para monitorizar; los datos de muestra son sintéticos y anonimizados, no tráfico real.
- Los requisitos de plataforma para la sintaxis de las reglas (versiones de Sigma, Sentinel, Splunk, Elastic) no están especificados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DailyDarkWeb/agentic-defense-pack
- Daily Dark Web (X): https://x.com/DailyDarkWeb

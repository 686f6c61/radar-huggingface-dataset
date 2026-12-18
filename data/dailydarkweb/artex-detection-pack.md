# DailyDarkWeb/artex-detection-pack

## Resumen

`artex-detection-pack` no es un modelo de inteligencia artificial, sino un paquete de recursos de deteccion y caza de amenazas orientado a la seguridad defensiva (blue team) sobre Microsoft IIS. Lo publica Daily Dark Web en Hugging Face bajo licencia MIT y esta disenado para detectar compromisos y persistencia de tipo ARTEX en servidores IIS, combinando reglas Sigma, consultas KQL para Microsoft Defender XDR y Sentinel, consultas ES|QL para Elastic Security, firmas YARA, un playbook SOC/DFIR y un script PowerShell de auditoria de modulos IIS en modo solo lectura.

El pack cubre seis tematicas: instalacion y persistencia de modulos IIS (uso de `appcmd.exe`, modificaciones de `applicationHost.config`, DLL no firmadas cargadas por `w3wp.exe`, cambios en filtros ISAPI y `web.config`), ejecucion de procesos hijo desde el worker process (`w3wp.exe` lanzando shells, motores de scripting, utilidades de descubrimiento y descarga), recoleccion de credenciales y claves (`aspnet_regiis -pd`, extraccion de `machineKey`), anomalias en logs web, abuso de proxy/tunelado mediante ARR y automatizacion de alta cadencia.

Es relevante ahora porque aporta cobertura lista para usar frente a tecnicas de ataque documentadas en MITRE ATT&CK sobre una superficie (IIS) historicamente poco cubierta por reglas genericas, y porque se publica como material abierto y reutilizable para equipos SOC y DFIR. El repositorio tiene un tamano de 0,0 GB y no contiene pesos ni artefactos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de reglas y scripts de deteccion, no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT, Copyright (c) 2026 Daily Dark Web |
| Formato de pesos | No aplica (contenido en YAML, KQL, ES\|QL, YARA y PowerShell) |

## Arquitectura y entrenamiento

No es un modelo entrenado. El paquete se compone de artefactos de deteccion escritos desde cero por Daily Dark Web a partir de comportamiento publicamente documentado de IIS y de tacticas de MITRE ATT&CK. La estructura del repositorio es la siguiente:

- `rules/sigma/`: 22 reglas Sigma en YAML.
- `rules/kql/`: 13 consultas KQL para Microsoft Defender XDR y Microsoft Sentinel, sobre tablas `DeviceProcessEvents`, `DeviceFileEvents`, `DeviceImageLoadEvents`, `DeviceRegistryEvents`, `DeviceNetworkEvents` y `W3CIISLog`.
- `rules/esql/`: 12 consultas ES|QL para Elastic Security, sobre `logs-endpoint.events.*` y `logs-iis.access-*`.
- `rules/yara/`: 12 reglas YARA para modulos nativos IIS maliciosos, ensamblados .NET `IHttpModule` no autorizados, stubs de webshell/loader e inyeccion de configuracion o abuso de proxy.
- `playbook/ARTEX-SOC-DFIR-Playbook.md`: checklist de triaje SOC, recoleccion de evidencia, contencion, rotacion de credenciales y `machineKey`, erradicacion y verificacion de recuperacion.
- `scripts/Invoke-IISModuleAudit.ps1`: auditoria PowerShell de solo lectura de modulos IIS, firmas, rutas y cambios de configuracion, con salida por consola, JSON y CSV.
- `tests/`: validacion con pytest y comprobaciones de higiene.

Las reglas Sigma se convierten con `sigma-cli` a los backends soportados (por ejemplo, `microsoft_xdr` o `lucene`). Las reglas YARA se ejecutan con `yara -r` sobre rutas de escaneo. El script PowerShell requiere Windows PowerShell 5.1 o superior y se recomienda ejecutarlo en sesion elevada.

## Capacidades

- Deteccion de instalacion y persistencia de modulos IIS: `appcmd.exe` con acciones add/install/remove, cambios en `applicationHost.config` por procesos inesperados, DLL no firmadas o no estandar cargadas por `w3wp.exe`, cambios en el registro de filtros ISAPI, cambios en `web.config` y en request filtering.
- Deteccion de ejecucion desde el worker process: `w3wp.exe` lanzando shells, motores de scripting, herramientas de descubrimiento, utilidades de descarga, archivadores y utilidades de evasion de credenciales o defensas.
- Deteccion de recoleccion de credenciales y claves: `aspnet_regiis -pd`, salida en claro de `appcmd list`, acceso a ficheros de configuracion y extraccion de `machineKey`.
- Deteccion de anomalias en logs web: user agents de escaneres o librerias, scripts en carpetas de upload/temp, cadenas de comando en queries y beacons POST/HEAD hacia ficheros estaticos.
- Deteccion de proxy y tunelado: reconfiguracion del proxy ARR y conexiones salientes inusuales desde `w3wp.exe`.
- Deteccion de automatizacion de alta cadencia: rafagas de procesos hijo desde el contexto del worker de IIS.
- Soporte de multiples backends: Sigma (convertible a XDR, Lucene y otros), KQL (Defender XDR y Sentinel), ES|QL (Elastic Security) y YARA.
- Auditoria de solo lectura del estado de modulos IIS mediante PowerShell, con exportacion a JSON y CSV.
- Playbook operativo SOC/DFIR con fases de triaje, contencion, erradicacion y recuperacion.

## Casos de uso

- Monitorizacion continua en Microsoft Sentinel: desplegar las 13 consultas KQL como reglas analiticas sobre `DeviceProcessEvents`, `DeviceImageLoadEvents` y `W3CIISLog` para detectar persistencia de modulos IIS y ejecucion desde `w3wp.exe` en entornos con Defender for Endpoint.
- Caza de amenazas en Elastic Security: usar las 12 consultas ES|QL sobre `logs-endpoint.events.*` y `logs-iis.access-*` para buscar patrones de webshell, beacons y abuso de ARR en despliegues con Elastic Defend e integracion de IIS.
- Deteccion agnostica de SIEM: convertir las 22 reglas Sigma con `sigma-cli` a los backends propios (Splunk, QRadar, Elastic, XDR) para reutilizar la misma logica de deteccion en distintas plataformas.
- Analisis forense de servidores comprometidos: ejecutar `Invoke-IISModuleAudit.ps1` en el servidor afectado para inventariar modulos IIS, firmas, rutas y cambios recientes de configuracion, generando evidencia en JSON y CSV para el informe DFIR.
- Escaneo de artefactos y ficheros sospechosos: aplicar las 12 reglas YARA sobre directorios de aplicaciones IIS, carpetas de upload y binarios para identificar modulos nativos maliciosos, ensamblados `IHttpModule` no autorizados y stubs de webshell.
- Respuesta a incidentes guiada: seguir el playbook SOC/DFIR para estructurar triaje, recoleccion de evidencia, contencion, rotacion de credenciales y `machineKey`, erradicacion y verificacion de recuperacion tras un incidente ARTEX.
- Validacion y ajuste en laboratorio: ejecutar la bateria de tests con pytest (`pytest -q tests/`) para verificar sintaxis e higiene de las reglas antes de desplegarlas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica el calculo de VRAM: el paquete no contiene pesos ni requiere GPU para su uso principal.
- Las reglas Sigma, KQL y ES|QL se ejecutan en el SIEM o plataforma de deteccion correspondiente (Microsoft Defender XDR, Microsoft Sentinel, Elastic Security), cuyo dimensionamiento depende del volumen de telemetria del entorno.
- Las reglas YARA se ejecutan en CPU con `yara -r` sobre las rutas de escaneo; el coste depende del numero y tamano de ficheros analizados.
- El script PowerShell se ejecuta en el propio servidor IIS con Windows PowerShell 5.1 o superior; no requiere hardware adicional.
- Opciones de despliegue: `sigma-cli` para conversion de reglas, Microsoft Defender XDR Advanced Hunting o Sentinel Logs para KQL, Kibana Discover (modo ES|QL) o reglas ES|QL de Elastic Security, `yara` para firmas y PowerShell para auditoria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| artex-detection-pack | Pack de reglas y scripts (Sigma, KQL, ES\|QL, YARA, PowerShell) | Especifico de IIS y compromisos ARTEX | MIT | Hugging Face |
| SigmaHQ/sigma | Repositorio generico de reglas Sigma | Amplio, agnostico de plataforma | Detections license (no MIT) | GitHub |
| Elastic detection-rules | Reglas de deteccion para Elastic Security | Amplio, centrado en Elastic | Elastic License 2.0 | GitHub |
| YARA-Rules/rules | Repositorio generico de firmas YARA | Amplio, malware y familias | Apache 2.0 | GitHub |

La ventaja de `artex-detection-pack` frente a los repositorios genericos es la especializacion en IIS y en tecnicas ARTEX, con cobertura coordinada en cuatro lenguajes de deteccion mas playbook y script de auditoria. Su desventaja es el alcance reducido a esa superficie concreta.

## Limitaciones y advertencias

- Los falsos positivos son esperados: administradores, pipelines de despliegue, agentes de monitorizacion/APM, modulos IIS de terceros y escaneres de vulnerabilidad autorizados pueden coincidir con las detecciones. Es necesario establecer una linea base y ajustar allow-lists.
- Las reglas son experimentales: han sido validadas sintacticamente, pero no evaluadas contra telemetria de produccion de todos los entornos. Los nombres de campo (especialmente firmas y columnas de log de IIS) pueden requerir mapeo al esquema propio.
- Ninguna deteccion es completa: la ausencia de alertas no prueba la ausencia de compromiso.
- Uso defensivo unicamente, en sistemas propios o autorizados a monitorizar.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantia.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio no incluye pesos ni modelo; no debe interpretarse como un modelo de IA pese a estar alojado en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DailyDarkWeb/artex-detection-pack
- Perfil del autor en X: https://x.com/DailyDarkWeb
- Have I Been ARTEXed?: https://haveibeenartexed.com
- artex-tripwire: https://huggingface.co/DailyDarkWeb/artex-tripwire
- sigma-cli: https://github.com/SigmaHQ/sigma-cli

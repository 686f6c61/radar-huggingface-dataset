# DailyDarkWeb/artex-ops-kit

## Resumen

`artex-ops-kit` no es un modelo de lenguaje, sino un kit de operaciones defensivas publicado por Daily Dark Web en Hugging Face bajo el identificador `DailyDarkWeb/artex-ops-kit`. Se trata de un conjunto de checklists, scripts y runbooks orientados a equipos azules (blue teams) que operan o investigan servidores Microsoft IIS, con foco en endurecimiento (hardening), triaje de logs web, deteccion y remediacion de incidentes relacionados con la campana ARTEX.

El repositorio incluye una checklist de hardening de IIS, un script PowerShell de auditoria en modo solo lectura (`Test-IISHardeningBaseline.ps1`), un script Python de triaje de logs W3C de IIS, nginx y Apache (`iis_log_triage.py`), una guia de deteccion, un runbook de remediacion y una bateria de tests con pytest. Todo el material es estrictamente defensivo y de solo lectura: ningun script modifica configuracion del sistema ni realiza escaneos activos.

Es relevante ahora porque la campana ARTEX, que emplea agentes de ataque basados en IA contra infraestructura IIS, ha motivado la publicacion de un ecosistema de herramientas defensivas por parte del mismo autor. El tamano del repositorio es de 0.0 GB, lo que confirma que no contiene pesos de modelo sino documentacion y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un kit de scripts y documentacion) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; incluye scripts PowerShell, Python y documentos Markdown) |

## Arquitectura y entrenamiento

No aplica: `artex-ops-kit` no es un modelo entrenado. Su "arquitectura" es la de un repositorio de herramientas de seguridad compuesto por:

- `hardening/IIS-Hardening-Checklist.md`: baseline priorizada de endurecimiento de IIS que cubre parcheo, modulos y handlers, filtrado de peticiones, paginas de error, TLS, identidades de application pool, proteccion de configuracion, logging y monitorizacion.
- `scripts/Test-IISHardeningBaseline.ps1`: auditoria PowerShell de solo lectura que compara un servidor IIS en vivo con la checklist y reporta PASS / REVIEW / FAIL por control, con salida en consola, JSON y CSV.
- `scripts/iis_log_triage.py`: script Python 3.8+ (solo biblioteca estandar) para triaje de logs de acceso W3C de IIS, nginx y Apache, buscando marcadores de explotacion estilo ARTEX, rutas de webshell, barridos de reconocimiento y rafagas de alta frecuencia, con veredicto graduado y linea temporal por IP origen.
- `triage/IIS-Host-Triage-Checklist.md`: pasos ordenados de triaje de host ante sospecha de compromiso de IIS (preservar evidencia primero, luego modulos, configuracion, ficheros, procesos, tareas, servicios y logs).
- `detection/Detection-Guide.md`: guia para combinar el kit con el paquete de deteccion de Daily Dark Web (Sigma, KQL, ES|QL, YARA) y tripwire, indicando que fuentes de log habilitar.
- `remediation/IIS-Remediation-Runbook.md`: contencion, erradicacion, rotacion de secretos y `machineKey`, recuperacion y verificacion.
- `tests/`: validacion con pytest de sintaxis de scripts, garantias de solo lectura, comportamiento del triaje sobre logs sinteticos y comprobaciones de higiene.

No hay datos de entrenamiento, dataset ni proceso de RLHF/DPO porque no existe fase de entrenamiento.

## Capacidades

- Auditoria de hardening de IIS en modo solo lectura con salida en consola, JSON y CSV.
- Triaje local de logs web (IIS W3C, nginx, Apache) sin subida de datos a terceros.
- Deteccion de marcadores de explotacion estilo ARTEX, rutas de webshell, reconocimiento y rafagas de peticiones.
- Veredicto graduado y linea temporal por IP origen en el triaje de logs.
- Generacion de logs sinteticos de ejemplo (`--sample`) con rangos de IP de documentacion.
- Guia de integracion con reglas Sigma, KQL, ES|QL y YARA del paquete de deteccion del autor.
- Checklist ordenada de triaje de host ante compromiso de IIS.
- Runbook de remediacion con contencion, erradicacion y rotacion de secretos.
- Suite de tests automatizados con pytest.
- No dispone de capacidades de generacion de texto, razonamiento, codigo generativo, vision ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Auditoria de linea base en servidores IIS de produccion: ejecutar `Test-IISHardeningBaseline.ps1` en una sesion elevada para obtener un informe PASS / REVIEW / FAIL por control y priorizar acciones de endurecimiento antes de un cambio de configuracion.
- Triaje rapido de logs web tras una alerta: ejecutar `iis_log_triage.py` sobre los logs `u_ex*.log` para obtener un veredicto graduado y una linea temporal por IP origen que oriente la investigacion del incidente.
- Integracion en pipelines de respuesta a incidentes: usar la salida JSON del script de hardening y del triaje para alimentar tickets o dashboards del SOC sin modificar el servidor auditado.
- Preparacion de reglas de deteccion: seguir `Detection-Guide.md` para combinar el kit con reglas Sigma, KQL, ES|QL y YARA y decidir que fuentes de log habilitar en el SIEM.
- Formacion y simulacion de equipos azules: emplear `--sample` para generar logs sinteticos con rangos de IP de documentacion y practicar el triaje sin exponer datos reales.
- Respuesta a compromiso de IIS: seguir `IIS-Host-Triage-Checklist.md` para preservar evidencia y revisar modulos, configuracion, ficheros, procesos, tareas y servicios en orden.
- Remediacion post-incidente: aplicar `IIS-Remediation-Runbook.md` para contencion, erradicacion y rotacion de secretos y `machineKey`, con pasos de verificacion.
- Validacion continua del propio kit: ejecutar `pytest -q tests/` para comprobar sintaxis, garantias de solo lectura y comportamiento del triaje antes de desplegarlo en un entorno nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; el kit no ejecuta inferencia de modelos.
- CPU y memoria: requisitos minimos para ejecutar Python 3.8+ (triaje de logs) y Windows PowerShell 5.1+ (auditoria de IIS).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: si, siempre que disponga de Python 3.8+ o PowerShell 5.1+ segun el script.
- Opciones de despliegue: ejecucion local de scripts PowerShell y Python; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del volumen de logs procesados y del numero de controles auditados en el servidor IIS.

## Comparativa con modelos similares

No disponible en terminos de modelos de IA, ya que no es un modelo. Como referencia dentro del ecosistema del mismo autor:

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| artex-ops-kit | Kit de scripts y documentacion | Hardening, triaje y remediacion de IIS | MIT | Hugging Face (`DailyDarkWeb/artex-ops-kit`) |
| artex-detection-pack | Paquete de reglas de deteccion | Sigma, KQL, ES\|QL, YARA, playbook SOC/DFIR | no disponible en la informacion | Hugging Face (`DailyDarkWeb/artex-detection-pack`) |
| artex-tripwire | Herramienta de tripwire | Deteccion temprana de agentes de ataque estilo ARTEX | no disponible en la informacion | Hugging Face (`DailyDarkWeb/artex-tripwire`) |
| Have I Been ARTEXed? | Servicio web | Comprobacion de dominios en filtraciones y triaje en navegador | no disponible en la informacion | https://haveibeenartexed.com |

## Limitaciones y advertencias

- Los hallazgos deben revisarse antes de actuar: administradores legitimos, pipelines de despliegue, agentes de monitorizacion y modulos IIS de terceros pueden generar falsos positivos. Se recomienda establecer primero una linea base.
- El kit es de solo lectura por diseno: informa pero no remedia automaticamente; los cambios de hardening o remediacion deben aplicarse mediante el proceso de cambio habitual.
- Ninguna comprobacion es completa: un informe limpio no demuestra que un servidor este libre de compromiso.
- Solo debe usarse en sistemas propios o con autorizacion expresa para su evaluacion.
- No se dispone de informacion sobre idiomas soportados en la documentacion (la model card esta en ingles).
- Se distribuye tal cual, sin garantia (ver LICENSE MIT).
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/DailyDarkWeb/artex-ops-kit
- Have I Been ARTEXed?: https://haveibeenartexed.com
- artex-detection-pack: https://huggingface.co/DailyDarkWeb/artex-detection-pack
- artex-tripwire: https://huggingface.co/DailyDarkWeb/artex-tripwire
- Perfil del autor en X: https://x.com/DailyDarkWeb

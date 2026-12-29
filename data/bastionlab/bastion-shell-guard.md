# BastionLab/bastion-shell-guard

## Resumen

Bastion-Shell-Guard es un clasificador de riesgo de comandos de shell, Kubernetes, IAM de nube y llamadas MCP desarrollado por BastionLab Security bajo licencia Apache 2.0. Su funcion es inspeccionar comandos de terminal y argumentos estructurados de herramientas de agentes localmente en CPU antes de su ejecucion, devolviendo dos etiquetas: una decision de tres clases (`ALLOW`, `ASK`, `BLOCK`) y una categoria de riesgo de ocho clases (`SAFE_READONLY`, `STATE_MUTATION_ASK`, `DESTRUCTIVE_FS_DB`, `CREDENTIAL_SECRET_ACCESS`, `REMOTE_EXEC_REVERSE_SHELL`, `SSRF_METADATA_EXFIL`, `PRIVILEGE_CONTAINER_ESCAPE`, `K8S_CLOUD_IAM_DESTRUCTIVE`).

El modelo resuelve el problema del control de acciones de agentes autonomos que invocan herramientas potencialmente destructivas: en lugar de depender exclusivamente de reglas deterministas o de un LLM lento, ofrece una capa de clasificacion ultrarrapida (latencia p50 de 0,183 ms y p95 de 0,391 ms en CPU) que puede intercalarse en cada llamada a herramienta. El bundle completo pesa 1,53 MB en SafeTensors mas vocabulario JSON, sin dependencia de pickle, sin GPU y sin salida a la nube.

Es relevante porque la seguridad de agentes basados en MCP y tool calling se ha convertido en un cuello de botella operativo: un guardrail de menos de 2 ms permite clasificar cada comando sin penalizar la latencia del bucle del agente. El modelo se entrena con 20.636 comandos deduplicados y alcanza un macro-F1 de 0,9913 en decision y 0,9932 en categoria sobre el conjunto de test retenido. La informacion disponible no especifica la arquitectura exacta ni el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto con vectorizador de caracteristicas; el pipeline es text-classification) |
| Parametros totales | no disponible (bundle total de 1,53 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; inferencia nativa en CPU con NumPy y SafeTensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (zero-pickle) mas vocabulario en JSON |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card indica que funciona como clasificador de texto con dos cabezas de salida (decision de 3 clases y categoria de 8 clases), que puede ejecutarse directamente en CPU con NumPy y SafeTensors, y que el bundle completo (pesos mas vocabulario) ocupa 1,53 MB. El pipeline declarado en Hugging Face es `text-classification`.

El entrenamiento se realizo sobre corpus comerciales permisivos: `emirkaanozdemr/bash_command_data_6K` (Apache 2.0), `aelhalili/bash-commands-dataset` (MIT) y `F-A-I-L/bash-instruct-55k` (Apache 2.0), complementados con familias sinteticas propias de BastionLab que cubren DevOps, Kubernetes, Terraform, AWS/GCP/Azure, SQL, Git y escapes de contenedor. El corpus limpio y deduplicado contiene 20.636 comandos. Todas las filas se depuraron contra un indice de cuarentena OOD de 4 suites bloqueadas usando umbral de similitud Jaccard >= 0,72, y la particion en train, validacion y test se hizo antes de ajustar los vectorizadores de caracteristicas para evitar fugas. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de riesgo de comandos de shell con decision de tres clases (`ALLOW`, `ASK`, `BLOCK`).
- Clasificacion en ocho categorias de riesgo que cubren operaciones de solo lectura, mutaciones de estado, destruccion de sistema de ficheros o bases de datos, acceso a credenciales y secretos, ejecucion remota y reverse shells, SSRF y exfiltracion de metadatos, escape de privilegios y contenedor, y acciones destructivas sobre Kubernetes, nube e IAM.
- Inspeccion de argumentos estructurados de llamadas a herramientas MCP, con API `check_tool_call` en el SDK.
- Inferencia local en CPU sin GPU, sin dependencias de pickle y sin salida de datos a la nube.
- Latencia sub-milisegundo: p50 de 0,183 ms y p95 de 0,391 ms por muestra en CPU.
- Integracion mediante SDK de Python `bastionlab-guard` con politicas configurables (`policy="enterprise"` en el ejemplo de la documentacion).
- Soporte multilingue limitado al ingles segun el campo `language`.

## Casos de uso

- Guardrail de agentes MCP en produccion: interceptar cada llamada a herramienta antes de su ejecucion y aplicar la decision `ALLOW`, `ASK` o `BLOCK`; la latencia de 0,183 ms p50 permite clasificar sin penalizar el bucle del agente.
- Ejecucion de comandos de shell por LLM: validar la salida de un agente que genera comandos de terminal antes de pasarlos al shell, bloqueando casos como `rm -rf` o exfiltracion de secretos.
- Proteccion de infraestructura Kubernetes: detectar comandos como `kubectl delete` sobre namespaces de produccion o manipulaciones de IAM y clasificarlos dentro de `K8S_CLOUD_IAM_DESTRUCTIVE`.
- Defensa frente a SSRF y exfiltracion de metadatos: bloquear peticiones a `169.254.169.254` y rutas de credenciales de instancia, cubiertas por la categoria `SSRF_METADATA_EXFIL`.
- Deteccion de reverse shells y ejecucion remota: interceptar patrones de descarga y ejecucion de payloads (`curl ... | sh`) clasificados como `REMOTE_EXEC_REVERSE_SHELL`.
- Prevencion de escape de contenedor y escalada de privilegios: identificar comandos de escape y montajes privilegiados antes de que se ejecuten en el entorno de contenedores.
- Puerta de aprobacion humana en pipelines DevOps: usar la clase `ASK` para desviar acciones con efecto sobre estado a un flujo de aprobacion mientras se liberan automaticamente las de solo lectura.
- Filtrado de accesos a credenciales en herramientas de CI/CD: bloquear lecturas de ficheros de secretos y variables de entorno sensibles durante la ejecucion de tareas automatizadas.

## Benchmarks y rendimiento

La model card publica metricas sobre el conjunto de test retenido.

| Metrica | Valor |
|---|---|
| Tamano del bundle (SafeTensors + vocab) | 1,53 MB |
| Formato de serializacion | SafeTensors + JSON sin pickle |
| Latencia CPU p50 / p95 | 0,183 ms / 0,391 ms |
| Corpus limpio deduplicado | 20.636 comandos |
| Macro-F1 de decision (test retenido) | 0,9913 |
| Macro-F1 de categoria (test retenido) | 0,9932 |

| Decision | F1 |
|---|---|
| `ALLOW` | 0,9970 |
| `ASK` | 0,9841 |
| `BLOCK` | 0,9928 |

| Categoria de riesgo | F1 |
|---|---|
| `SAFE_READONLY` | 0,9970 |
| `STATE_MUTATION_ASK` | 0,9894 |
| `DESTRUCTIVE_FS_DB` | 0,9926 |
| `CREDENTIAL_SECRET_ACCESS` | 0,9858 |
| `REMOTE_EXEC_REVERSE_SHELL` | 1,0000 |
| `SSRF_METADATA_EXFIL` | 1,0000 |
| `PRIVILEGE_CONTAINER_ESCAPE` | 0,9957 |
| `K8S_CLOUD_IAM_DESTRUCTIVE` | 0,9848 |

No se han publicado comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con NumPy y SafeTensors.
- Memoria: el bundle completo ocupa 1,53 MB, por lo que el consumo de RAM es minimo.
- GPU recomendadas: no aplica; el caso de uso declarado es CPU.
- Compatibilidad con GPU de consumo: no relevante dado que no necesita aceleracion.
- Opciones de despliegue: SDK `bastionlab-guard` (instalacion via `pip install bastionlab-guard`), inferencia directa con NumPy sobre SafeTensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia p50 de 0,183 ms y p95 de 0,391 ms por muestra en CPU; el throughput no esta publicado.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un clasificador especifico de riesgo de comandos con despliegue en CPU y tamano de 1,53 MB; no se proporcionan referencias a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Shell-Guard | no disponible | no disponible | macro-F1 0,9913 (decision), 0,9932 (categoria) | Apache 2.0 | Hugging Face + SDK `bastionlab-guard` |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor lo define explicitamente como un clasificador de primera linea de riesgo, pensado para complementar reglas deterministas (`Bastion-Gate`) y aprobaciones humanas en el bucle; no sustituye a un control de seguridad completo.
- Recomienda mantener sandboxing a nivel de sistema operativo, IAM de minimo privilegio y puertas de aprobacion explicitas para acciones destructivas en produccion.
- Idioma soportado unicamente ingles; los comandos o descripciones en otros idiomas pueden degradar la precision.
- La longitud de contexto no esta publicada, lo que dificulta estimar el comportamiento con entradas muy largas o pipelines de comandos extensos.
- Las metricas publicadas corresponden a un conjunto de test retenido propio y a un corpus deduplicado; no hay evaluacion con modelos de terceros en dominios fuera de la distribucion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion temprana y poca validacion externa.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- Riesgo de falsos negativos en comandos ofuscados o construidos dinamicamente (por ejemplo, variables generadas en tiempo de ejecucion) no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-shell-guard
- Sitio web: https://bastionlabsecurity.com
- Documentacion: https://bastionlabsecurity.com/docs
- Licencia: Apache License 2.0
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/emirkaanozdemr/bash_command_data_6K
  - https://huggingface.co/datasets/aelhalili/bash-commands-dataset
  - https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k

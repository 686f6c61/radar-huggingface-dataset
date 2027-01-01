# BastionLab/bastion-shell-guard

## Resumen

Bastion-Shell-Guard es un clasificador de riesgo de comandos de shell, Kubernetes, IAM en la nube y argumentos de herramientas MCP, desarrollado por BastionLab Security y publicado bajo licencia Apache 2.0. Su funcion es inspeccionar localmente, en CPU y antes de la ejecucion, los comandos y argumentos estructurados que emite un agente, devolviendo una decision en tres clases (`ALLOW`, `ASK`, `BLOCK`) y una categoria de riesgo en ocho clases. Resuelve un problema concreto de seguridad en sistemas basados en agentes: la evaluacion preventiva de acciones potencialmente destructivas antes de que toquen el sistema operativo o la nube.

El modelo se distribuye como clasificador ligerisimo (bundle de 1,53 MB en safetensors mas JSON, sin pickle) con inferencia en CPU y latencia declarada de 0,183 ms en p50 y 0,391 ms en p95 por muestra. La arquitectura exacta (transformer o clasificador lineal sobre caracteristicas) no esta detallada en la informacion disponible; el uso de NumPy puro en el SDK sugiere un pipeline de vectorizacion mas clasificador de baja complejidad. Su relevancia actual radica en que encaja como guardrail de primera linea, complementario a reglas deterministas y aprobaciones humanas, con cero dependencia de GPU y cero salida a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto sobre features; inferencia en NumPy puro) |
| Parametros totales | No disponible (bundle de pesos y vocabulario: 1,53 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por comando individual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; bundle distribuido en 1,53 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + JSON (zero-pickle) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del clasificador; se describe como un clasificador rapido con inferencia en CPU usando NumPy y SafeTensors, sin serializacion mediante pickle. El modelo produce dos salidas: una decision de 3 clases (`ALLOW`, `ASK`, `BLOCK`) y una categoria de riesgo de 8 clases (`SAFE_READONLY`, `STATE_MUTATION_ASK`, `DESTRUCTIVE_FS_DB`, `CREDENTIAL_SECRET_ACCESS`, `REMOTE_EXEC_REVERSE_SHELL`, `SSRF_METADATA_EXFIL`, `PRIVILEGE_CONTAINER_ESCAPE`, `K8S_CLOUD_IAM_DESTRUCTIVE`).

El entrenamiento se realizo sobre un corpus limpio y deduplicado de 20.636 comandos, compuesto por datasets de permisos comerciales (`emirkaanozdemr/bash_command_data_6K`, `aelhalili/bash-commands-dataset`, `F-A-I-L/bash-instruct-55k`) y familias sinteticas propias de DevOps, Kubernetes, Terraform, AWS/GCP/Azure, SQL, Git y contenedores. Se aplico una cuarentena OOD con indice de cuatro suites (Jaccard >= 0,72) y el particionado train/validation/test se hizo antes del ajuste de los vectorizadores. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion de riesgo de comandos de shell, Kubernetes, IAM en la nube y argumentos de herramientas MCP.
- Salida de decision en 3 clases (`ALLOW`, `ASK`, `BLOCK`) y categoria de riesgo en 8 clases.
- Deteccion de categorias especificas: acceso a credenciales, exfiltracion via SSRF/metadata, escape de privilegios y contenedores, destruccion en Kubernetes/cloud IAM, y ejecucion remota/reverse shell.
- Ejecucion local en CPU sin GPU y sin salida a la nube.
- Integracion como guardrail de agentes mediante el SDK `bastionlab-guard` y puntuacion directa con `BastionShellGuard.score`.
- Soporte de politicas nominales (por ejemplo, `policy="enterprise"`) en la API del SDK.
- Sin capacidades de generacion de texto, razonamiento generativo, vision ni audio.

## Casos de uso

- Proteccion de agentes que ejecutan comandos: antes de que un agente de IA ejecute una llamada a herramienta de shell, el modelo puntua el comando y bloquea o escala a aprobacion humana, con latencia sub-milisegundo compatible con llamadas sincronas.
- Guardrail de acciones en Kubernetes: detectar `kubectl delete`, cambios destructivos o accesos IAM peligrosos antes de lanzarlos contra un cluster en produccion.
- Prevencion de exfiltracion via metadata de nube: marcar comandos como `curl` hacia `169.254.169.254` o rutas de credenciales como `SSRF_METADATA_EXFIL` o `CREDENTIAL_SECRET_ACCESS` y aplicar `BLOCK`.
- Defensa frente a reverse shells y ejecucion remota: interceptar patrones de ejecucion remota antes de que lleguen a un runtime con acceso a red.
- Filtrado de argumentos de herramientas MCP: clasificar los parametros estructurados que recibe un servidor MCP desde un agente antes de la ejecucion.
- Puerta de aprobacion humana en pipelines DevOps: usar la clase `ASK` para desviar operaciones que requieren revision, integrante de un flujo determinista `Bastion-Gate`.
- Auditoria y triaje de actividad de agentes: registrar categorias de riesgo por comando para analitica de seguridad sin coste de GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Conjunto | Metrica | Valor | Verificado |
|---|---|---:|---|
| Held-out command test split (n=2.720) | Decision Macro-F1 | 0,9689 | No |
| Held-out command test split (n=2.720) | 8-Class Category Macro-F1 | 0,9581 | No |

Ademas, la model card reporta metricas adicionales en su tabla de prestaciones (no incluidas en el model-index): Decision Macro-F1 de 0,9913 y Category Macro-F1 de 0,9932 en el test held-out. Tambien detalla F1 por clase: decision `ALLOW` 0,9970, `ASK` 0,9841, `BLOCK` 0,9928; categorias `SAFE_READONLY` 0,9970, `STATE_MUTATION_ASK` 0,9894, `DESTRUCTIVE_FS_DB` 0,9926, `CREDENTIAL_SECRET_ACCESS` 0,9858, `REMOTE_EXEC_REVERSE_SHELL` 1,0000, `SSRF_METADATA_EXFIL` 1,0000, `PRIVILEGE_CONTAINER_ESCAPE` 0,9957, `K8S_CLOUD_IAM_DESTRUCTIVE` 0,9848. No hay benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; inferencia en CPU (zero GPU). Bundle de pesos y vocabulario de 1,53 MB.
- GPU recomendadas: ninguna necesaria; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier portatil o contenedor: RAM despreciable respecto al tamano del bundle.
- Despliegue: SDK `bastionlab-guard` (`pip install bastionlab-guard`) o uso directo con `BastionShellGuard` sobre NumPy + SafeTensors.
- Latencia declarada: 0,183 ms p50 y 0,391 ms p95 por muestra en CPU.
- Throughput: no disponible explicitamente (derivable de la latencia p50/p95 para lotes de una muestra).

## Comparativa con modelos similares

No hay informacion sobre modelos comparables en la documentacion proporcionada. Bastion-Shell-Guard es un clasificador especifico de riesgo de comandos; no se dispone de datos de benchmarks frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Shell-Guard | No disponible (bundle 1,53 MB) | No disponible | Decision Macro-F1 0,9689 (model-index, no verificado) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan analisis de sesgos; el modelo se entrena con datos de comandos y familias sinteticas, por lo que su cobertura depende de la similitud con esos patrones.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en falsos negativos o positivos; el autor indica que debe usarse como primera linea junto a reglas deterministas y aprobaciones humanas.
- Contexto e idioma: soporta solo ingles (`en`) y clasifica comandos individuales; no hay informacion sobre comandos largos o multicomando.
- Licencia: Apache 2.0 permite uso comercial con atribucion y avisos correspondientes.
- Caveats de produccion: el autor recomienda aplicar siempre aprobaciones explicitas para acciones destructivas en produccion, ademas de sandboxing a nivel de sistema operativo y IAM de minimo privilegio.
- Las metricas del model-index figuran como `verified: false`; las cifras adicionales de la model card (0,9913 / 0,9932) difieren de las del model-index (0,9689 / 0,9581), por lo que conviene verificar el split y la metodologia antes de citarlas.
- No se especifica la arquitectura interna del clasificador, lo que dificulta evaluar su comportamiento fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/BastionLab/bastion-shell-guard
- Web: https://bastionlabsecurity.com
- Documentacion: https://bastionlabsecurity.com/docs
- Banner: https://huggingface.co/BastionLab/bastion-shell-guard/resolve/main/assets/bastion-shell-guard-banner.png

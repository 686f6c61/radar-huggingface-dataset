# davolu/modcluster-cloud-iac-auditor

## Resumen

ModCluster Cloud, DevOps & IaC Auditor v1 es un conjunto de cuatro modelos especializados y compactos (int8, aproximadamente 5,5 MB cada uno) publicados por el usuario davolu en Hugging Face. Su propósito es auditar de forma offline, línea por línea, ficheros de infraestructura como código: Terraform, Dockerfile, YAML de Kubernetes, políticas IAM y pipelines de GitHub Actions o GitLab CI. Cada especialista cubre un dominio concreto (seguridad en Terraform, escaneo de Docker y Kubernetes, auditoría de IAM y endurecimiento de CI/CD) y devuelve etiquetas de hallazgos de seguridad.

La relevancia del proyecto radica en su enfoque ligero y orientado a CPU: no son modelos generativos de lenguaje, sino clasificadores de secuencias entrenados sobre representaciones de texto de configuración, lo que permite ejecutar la auditoría en entornos sin GPU y sin conexión a red. El repositorio incluye pesos en formato `*.int8.safetensors`, un `manifest.json` con configuración de arquitectura, umbrales congelados, hashes SHA-256 y benchmarks, además de `tokenizer.json`, `SUMMARY.json` y resultados de evaluación por modelo.

Conviene señalar que las métricas publicadas miden el acuerdo con etiquetadores deterministas basados en reglas sobre repositorios retenidos, no con una verdad de referencia auditada por humanos. El código de carga y el servicio viven en un repositorio privado del autor, por lo que la reproducibilidad completa de la inferencia no está garantizada desde el repositorio público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (CNN 1D dilatada) para Terraform y CI/CD; BiGRU de 2 capas para Docker/Kubernetes e IAM |
| Parametros totales | no disponible (pesos int8 de aproximadamente 5,5 MB por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (el dominio son ficheros de configuración, mayoritariamente en inglés técnico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`*.int8.safetensors`) |

## Arquitectura y entrenamiento

El conjunto agrupa cuatro clasificadores de secuencia independientes. Dos de ellos emplean una TCN con convoluciones 1D dilatadas (`iac-terraform-security` e `iac-cicd-hardener`), una arquitectura adecuada para capturar dependencias locales y de medio alcance en líneas de configuración sin necesidad de mecanismos de atención. Los otros dos usan una BiGRU de dos capas (`iac-docker-k8s-scanner` e `iac-iam-auditor`), que modela el contexto bidireccional de la secuencia de entrada. Todos los pesos están cuantizados a int8, lo que explica el tamaño reducido de cada fichero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; en un clasificador de este tipo no serían de esperar. Sí se indica explícitamente que las etiquetas provienen de etiquetadores deterministas basados en reglas, de modo que el entrenamiento y la evaluación se apoyan en esas reglas aplicadas a repositorios retenidos. El `manifest.json` del repositorio recoge la configuración de arquitectura, umbrales congelados, hashes SHA-256 y benchmarks, y `SUMMARY.json` documenta los benchmarks verificados y el contrato de API.

## Capacidades

- Auditoría de seguridad de Terraform: acceso público, ingress abierto, almacenamiento sin cifrar, secretos embebidos y ausencia de logging.
- Escaneo de Dockerfile y YAML de Kubernetes: usuario root, contenedores privilegiados, uso de hostPath, límites de recursos ausentes, etiqueta `latest` y secretos expuestos.
- Auditoría de políticas IAM: administrador con comodín, comodines de servicio, escalada de privilegios, principal demasiado amplio y ausencia de MFA.
- Endurecimiento de CI/CD: inyección de scripts, acciones sin versionar, checkout con `pull_request_target`, tokens filtrados y permisos `write-all`.
- Clasificación línea por línea de ficheros de configuración, offline y en CPU.
- No es un modelo generativo: no produce texto libre, no razona en lenguaje natural y no dispone de tool calling ni de modo de razonamiento.

## Casos de uso

- Puerta de calidad en CI/CD: ejecutar los cuatro especialistas como paso previo al merge para bloquear pull requests que introduzcan configuraciones inseguras en Terraform, Docker, Kubernetes, IAM o pipelines, aprovechando su tamaño reducido (aproximadamente 5,5 MB por modelo) para correr en runners sin GPU.
- Auditoría de repositorios heredados: escanear de forma masiva y offline un conjunto de repositorios para inventariar hallazgos de seguridad sin enviar código a servicios externos, algo relevante en entornos con requisitos de confidencialidad.
- Revisión de políticas IAM antes de despliegue: detectar permisos comodín y escaladas de privilegios en ficheros de IAM antes de aplicarlos, reduciendo el riesgo de sobreconcesión.
- Endurecimiento de pipelines de GitHub Actions y GitLab CI: identificar acciones sin fijar por SHA, patrones de `pull_request_target` con checkout y permisos `write-all` que amplían la superficie de ataque.
- Validación de manifiestos de Kubernetes en preproducción: comprobar que los despliegues no usan usuario root, contenedores privilegiados ni hostPath antes de llegar al clúster.
- Formación y concienciación de equipos DevOps: usar los hallazgos etiquetados por línea como material didáctico para explicar patrones inseguros concretos en configuraciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona `manifest.json` con benchmarks y `SUMMARY.json` con benchmarks verificados, así como resultados por modelo en `results/`, pero las cifras concretas no aparecen en la información proporcionada. Además, las métricas, cuando se publiquen, miden acuerdo con etiquetadores deterministas basados en reglas sobre repositorios retenidos, no con una verdad de referencia auditada por humanos.

## Requisitos de hardware

- VRAM estimada: 0 GB; los modelos están diseñados para ejecutarse en CPU con pesos int8 de aproximadamente 5,5 MB cada uno.
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente para la inferencia.
- Cabe en GPU de consumo: sí, aunque no es su escenario objetivo; también cabe en CPU de bajo consumo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el código de carga y el servicio residen en el repositorio privado `davolu/modcluster-cloud-iac-auditor` (`app/iac_auditor/engine.py`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModCluster Cloud IaC Auditor v1 | 4 clasificadores TCN/BiGRU int8 | aproximadamente 5,5 MB por modelo | no disponible | Apache-2.0 | Pesos públicos; código de carga privado |
| Herramientas SAST basadas en reglas (p. ej. Checkov, Trivy, Semgrep) | Analizadores deterministas | no aplica | no aplica | Varía (Apache-2.0, MIT, etc.) | Públicas y ampliamente adoptadas |
| Modelos generativos de código (p. ej. familias de 7B) | LLM | miles de millones | decenas de miles de tokens | Varía | Públicas |

La comparación con modelos de lenguaje generativos no es directa: este conjunto no genera texto ni razona, sino que clasifica líneas de configuración. Frente a analizadores SAST deterministas, la diferencia es que aquí las etiquetas de entrenamiento provienen precisamente de reglas deterministas, por lo que la ventaja frente a esas herramientas no está cuantificada en la información disponible.

## Limitaciones y advertencias

- Las métricas miden acuerdo con etiquetadores deterministas basados en reglas, no con auditorías humanas; pueden heredar los sesgos y puntos ciegos de esas reglas.
- El código de carga y el servicio están en un repositorio privado, lo que dificulta reproducir la inferencia solo con el repositorio público.
- No se documentan la longitud de contexto soportada ni el preprocesado exacto, lo que limita saber cómo se tratan ficheros muy largos.
- No es un modelo generativo: no explica los hallazgos en lenguaje natural ni propone parches.
- El soporte de idiomas no está declarado; el dominio son ficheros de configuración, mayoritariamente en inglés técnico.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de la licencia en producción.
- Riesgo de falsos positivos y negativos derivado de umbrales congelados en `manifest.json`; no se publican tasas de error en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-cloud-iac-auditor
- Repositorio GitHub (privado según la model card): https://github.com/davolu/modcluster-cloud-iac-auditor

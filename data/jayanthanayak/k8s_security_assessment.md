# JayanthaNayak/k8s_security_assessment

## Resumen

`JayanthaNayak/k8s_security_assessment` no es un modelo de lenguaje, sino un artefacto empaquetado con `joblib` (0,2 GB en el repositorio) que forma parte de la "Kubernetes ML Security Assessment Platform v2.0.0 Commercial Suite", una plataforma de seguridad cloud-native que combina análisis estático de manifiestos de Kubernetes, inspección de capas de imágenes de contenedor, detección de anomalías en telemetría de runtime y enforcement mediante webhooks de admisión.

Según la model card, el paquete agrupa varios componentes de machine learning: un ensamblado de *stacking* Ridge con pesos 0,92 XGBoost, 0,08 Random Forest y 0,0002 de un modelo sintético ("Model 11"), junto con un detector no supervisado de anomalías basado en GMM e Isolation Forest ("Model 12") y actualización bayesiana Beta-Binomial para gestionar incertidumbre epistémica. El objetivo declarado es puntuar el riesgo de cargas de trabajo en Kubernetes entre 0 y 100 y aplicar un veto determinista que limita la puntuación a 35,0 ante exploits críticos.

Su relevancia es limitada desde el punto de vista de evaluación de modelos: no hay información sobre arquitectura de red neuronal, parámetros, contexto, idiomas ni formatos de pesos convencionales, por lo que debe tratarse como un artefacto de seguridad especializado y no como un modelo fundacional. Cualquier uso en producción exige validación independiente de las afirmaciones de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Artefacto de machine learning clásico empaquetado con joblib; la model card declara un ensamblado de stacking Ridge (XGBoost + Random Forest + modelo sintético) y un detector de anomalías GMM + Isolation Forest. No se describe una red neuronal ni un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no se distribuyen pesos en formatos cuantizados; el paquete se distribuye en joblib) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; el repositorio citado en la model card muestra un badge Apache-2.0 |
| Formato de pesos | joblib |

## Arquitectura y entrenamiento

La model card describe un sistema de seguridad híbrido con cuatro bloques: ingestión de telemetría (manifiestos de Kubernetes, imágenes de contenedor en streaming con `docker save` en memoria y métricas de Prometheus), motores de amenazas (escáner AST propio con 56 reglas, desempaquetador de capas en Python puro para Debian/Ubuntu/Alpine, base de datos SQLite embebida con 349+ CVE y detector de anomalías "Model 12"), inteligencia de ML (ensamblado Ridge dinámico "Model 11" con pesos declarados 0,92 XGBoost, 0,08 Random Forest y 0,0002 sintético, más actualización bayesiana Beta-Binomial y veto de exploits catastróficos) y enforcement (CLI `k8s-sec`, webhooks de admisión validante y mutante, consola web y chart de Helm v2.0.0).

Se mencionan análisis AST puro en Python con latencias de 2 a 8 ms por carga de trabajo, un motor de DAG de rutas de ataque entre recursos, detección de secretos por entropía de Shannon (H > 3,8) y exportación de SBOM en CycloneDX v1.5 y SPDX v2.3. No se aportan detalles sobre el conjunto de datos de entrenamiento, número de muestras, proceso de generación de etiquetas, validación cruzada ni metodología de entrenamiento del ensamblado o del detector de anomalías, por lo que no es posible evaluar la reproducibilidad ni la robustez estadística de los modelos.

## Capacidades

- Puntuación de riesgo de manifiestos de Kubernetes mediante un ensamblado supervisado con pesos declarados (XGBoost, Random Forest y un modelo sintético).
- Veto determinista de exploits críticos: limita la puntuación de riesgo a 35,0/100 ante contenedores privilegiados, namespaces del host o capacidades peligrosas.
- Escaneo estático AST con 56 reglas sobre siete planos de seguridad, con detección de secretos por entropía de Shannon.
- Inspección de capas de imagen de contenedor y generación de SBOM en CycloneDX v1.5 y SPDX v2.3.
- Detección no supervisada de anomalías de runtime sobre métricas de Prometheus (CPU, memoria, red).
- Trazado de rutas de ataque multi-salto y cálculo de "blast radius" en el rango [0,0, 100,0].
- Auditoría de typosquatting en cadenas de suministro mediante distancia de Levenshtein (d ≤ 2).
- Enforcement en clúster mediante Validating Admission Webhook (HTTP 403) y Mutating Admission Webhook con parches RFC 6902.
- Mapeo de cumplimiento normativo a PCI-DSS v4.0, SOC 2 Type II, HIPAA, ISO/IEC 27001:2022 y NIST SP 800-190.
- No se declaran capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso propias de un LLM.

## Casos de uso

- Puerta de calidad de seguridad en CI/CD: el escáner AST y la base de datos SQLite de CVE se ejecutan en cada *pull request* antes del despliegue, rechazando manifiestos con secretos, privilegios elevados o imágenes vulnerables.
- Admisión en tiempo real en clúster: los webhooks validante y mutante interceptan la creación de pods, aplican el veto a 35,0/100 y parchean automáticamente configuraciones inseguras antes de que el pod arranque.
- Auditoría de imágenes en entornos con restricciones de red: el cliente OCI v2 y el desempaquetador en Python puro permiten inspeccionar capas y SBOM sin demonio Docker ni acceso a internet.
- Detección de anomalías de comportamiento en producción: el modelo GMM + Isolation Forest consume métricas de Prometheus para alertar de picos de CPU, memoria o red compatibles con criptominería o exfiltración.
- Cumplimiento normativo y auditoría: la generación de certificados de auditoría y el mapeo a PCI-DSS, SOC 2, HIPAA, ISO 27001 y NIST 800-190 sirven para justificar controles ante revisores externos.
- Gestión de vulnerabilidades de la cadena de suministro: la exportación a CycloneDX y SPDX y la sincronización con OSV.dev permiten integrar hallazgos en plataformas corporativas de gestión de vulnerabilidades.
- Priorización de riesgos por rutas de ataque: el motor de DAG identifica rutas Ingress → Service → Pod → ServiceAccount → RBAC → Secret y prioriza remediaciones según el blast radius calculado.

## Benchmarks y rendimiento

| Métrica declarada | Valor | Fuente |
|---|---|---|
| Tests automáticos | 702 superados | Badge de la model card |
| "Model 11" zero-shot | 100 % de precisión declarada | Badge de la model card |
| Falsos negativos en exploits críticos | 0,0 % declarado | Model card |
| Latencia del escáner AST | 2 a 8 ms por carga de trabajo | Model card |
| Latencia del desempaquetador de capas | < 600 ms | Model card |
| Consultas CVE | < 1 ms sobre 349+ CVE indexadas | Model card |
| Generalización zero-shot | 10 charts de Helm de terceros (GitLab, Prometheus, Cert-Manager, Vault, entre otros) | Model card |

No se han publicado resultados en benchmarks estándar de modelos (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje. Las cifras anteriores son afirmaciones del autor sin metodología pública ni evaluación independiente.

## Requisitos de hardware

- El paquete ocupa 0,2 GB en el repositorio; la inferencia de XGBoost, Random Forest, GMM e Isolation Forest sobre unas decenas de características se ejecuta en CPU sin GPU.
- No se requiere VRAM dedicada ni GPU de clase A100, H100 o RTX 4090.
- Cualquier CPU de propósito general es suficiente; no se declaran requisitos mínimos de memoria RAM, pero el desempaquetado de imágenes en memoria (`BytesIO`) puede requerir varios GB para imágenes grandes.
- Opciones de despliegue: el artefacto se carga con la librería `joblib` desde Python 3.10 o superior, según los badges de la model card; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- El despliegue completo de la plataforma se ofrece como chart de Helm v2.0.0 con webhooks y consola web en el puerto 8080; no se publican cifras de latencia o throughput del proceso de inferencia más allá de las del escáner AST y el desempaquetador.

## Comparativa con modelos similares

| Modelo o herramienta | Naturaleza | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| JayanthaNayak/k8s_security_assessment | Ensamblado ML clásico + plataforma de seguridad | no disponible | no disponible | no disponible en la ficha (badge Apache-2.0 en el repositorio) | 0 descargas, 1 like; afirmaciones sin validación externa |
| Kubescape | Escáner de configuración de Kubernetes basado en reglas | no aplica | no aplica | Apache-2.0 | Proyecto CNCF, ampliamente auditado |
| Trivy | Escáner de vulnerabilidades de imágenes y configuraciones | no aplica | no aplica | Apache-2.0 | Mantenido por Aqua Security, base de datos de CVE pública |
| OPA Gatekeeper / Kyverno | Motores de políticas para admisión en Kubernetes | no aplica | no aplica | Apache-2.0 | Enfoque basado en políticas declarativas, sin ML |

La comparación directa es limitada porque no existen modelos de la misma categoría con especificaciones publicadas; las alternativas son herramientas de seguridad basadas en reglas o en bases de datos de vulnerabilidades, no artefactos de machine learning.

## Limitaciones y advertencias

- La model card contiene afirmaciones superlativas no verificadas (100 % de precisión zero-shot, 0,0 % de falsos negativos, "1000x a 3000x más rápido que Kubescape o Trivy"); no se documenta la metodología de evaluación ni el conjunto de prueba.
- No se describe el conjunto de entrenamiento ni el proceso de etiquetado, por lo que el riesgo de sobreajuste a los datos del autor es alto y desconocido.
- No hay información sobre sesgos, dominio de aplicación ni comportamiento fuera de los manifiestos Helm de Kubernetes.
- Riesgo de falsos positivos y negativos en producción: el veto determinista a 35,0 puede bloquear despliegues legítimos con contenedores privilegiados o capacidades necesarias.
- La licencia no está declarada en la ficha de Hugging Face; el badge de Apache-2.0 en el repositorio no es un consentimiento explícito para el uso comercial del artefacto en Hugging Face.
- El artefacto se empaqueta con `joblib`, lo que introduce un riesgo de seguridad al deserializar código arbitrario: debe cargarse únicamente en entornos aislados y desde fuentes fiables.
- El repositorio tiene 0 descargas y un único like; no existe validación de la comunidad ni auditoría de terceros.
- Los webhooks de admisión, si se despliegan, tienen acceso de escritura a la creación de pods en el clúster y requieren la misma revisión de seguridad que cualquier componente con privilegios elevados.
- No hay idiomas, contexto ni formato de pesos aplicables, por lo que cualquier integración debe tratar el artefacto como una librería de puntuación, no como un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/JayanthaNayak/k8s_security_assessment
- Repositorio y GitHub Actions citados en la model card: https://github.com/Jayanthanayak/K8S-security-assessment
- Workflow de CI Security Gate: https://github.com/Jayanthanayak/K8S-security-assessment/actions/workflows/k8s_security_gate.yml
- OSV.dev (fuente de sincronización de CVE): https://osv.dev
- CycloneDX: https://cyclonedx.org
- SPDX: https://spdx.dev

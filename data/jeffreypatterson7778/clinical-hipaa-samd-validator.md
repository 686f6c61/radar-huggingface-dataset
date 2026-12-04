# JeffreyPatterson7778/clinical-hipaa-samd-validator

## Resumen

clinical-hipaa-samd-validator es un repositorio publicado en Hugging Face por el usuario JeffreyPatterson7778 que no contiene un modelo de aprendizaje automatico entrenado, sino un conjunto de artefactos de gobernanza, cumplimiento normativo y gestion de riesgos orientados a sistemas de IA clinica. El paquete incluye una carta de gobernanza ejecutiva, un validador en Python para la redaccion de identificadores protegidos (PHI) con escalado a supervision humana, una muestra de auditoria en JSON y una matriz de trazabilidad de riesgos para entornos de historia clinica electronica, radiologia y sepsis.

El escenario descrito en la model card es el de un sistema hospitalario multi-centro que despliega modelos de resumen clinico NLP y triaje radiologico bajo la regla de seguridad HIPAA (45 CFR Part 164), la guia de Software as a Medical Device (SaMD) con Plan de Control de Cambios Predeterminado (PCCP) de la FDA y el marco NIST AI RMF 1.0. No se declara ninguna arquitectura de red neuronal, numero de parametros ni ventana de contexto, ya que el repositorio no aloja pesos de modelo.

Su relevancia actual radica en que ofrece plantillas operativas reutilizables para equipos que necesitan documentar controles de cumplimiento antes de poner en produccion modelos clinicos: umbrales de deriva, criterios de escalado humano y trazabilidad de peligros regulatorios. Es, por tanto, material de referencia para GRC (governance, risk and compliance) mas que un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (artefactos PDF, Markdown, Python y JSON/CSV) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo que describir: el repositorio agrupa documentos de gobernanza y codigo auxiliar. El componente tecnico principal es `phi_redaction_hitl_validator.py`, un pipeline en Python que elimina identificadores HIPAA (SSN, MRN, DOB, PHONE, EMAIL) y enruta patologias criticas a medicos adjuntos cuando la confianza del modelo evaluado cae por debajo de 0,92. El umbral de deriva PCCP queda fijado en un maximo del 2,0 % segun la carta de gobernanza.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. La matriz `clinical_samd_risk_matrix.csv` mapea flujos de trabajo de EHR, radiologia y sepsis a controles regulatorios, mientras que `clinical_governance_audit_sample.json` sirve como ejemplo de registro de auditoria. No se declara ninguna innovacion en decodificacion, atencion o inferencia.

## Capacidades

- Validacion de redaccion de PHI: deteccion y eliminacion automatizada de identificadores HIPAA (SSN, MRN, DOB, PHONE, EMAIL) en textos clinicos.
- Escalado humano en el bucle (HITL): enrutamiento de casos criticos a personal medico cuando la confianza del modelo es inferior a 0,92.
- Gobernanza documental: carta ejecutiva con politicas de Safe Harbor HIPAA y puertas de control de deriva PCCP.
- Trazabilidad de riesgos: matriz CSV que vincula flujos clinicos a controles regulatorios.
- Auditoria: esquema JSON de ejemplo para registrar eventos de validacion y escalado.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling propios, al no contener pesos de modelo.
- Multilingue: no disponible.

## Casos de uso

- Preprocesamiento de notas clinicas antes de enviarlas a un LLM: el validador elimina identificadores PHI y deja el texto listo para resumen automatico sin exponer datos personales.
- Puerta de calidad en pipelines de triaje radiologico: cuando la confianza del modelo cae por debajo de 0,92, el script deriva el estudio a un radiologo adjunto en lugar de automatizar el diagnostico.
- Documentacion de cumplimiento para auditorias HIPAA: la carta de gobernanza y la matriz de riesgos sirven como evidencia de controles ante revisores internos o externos.
- Registro de cambios de modelo bajo PCCP: el umbral de deriva del 2,0 % permite definir criterios objetivos para aprobar o bloquear actualizaciones de un modelo SaMD.
- Formacion de equipos de GRC en salud: los artefactos sirven como plantilla para disenar flujos de escalado y trazabilidad en nuevos despliegues clinicos.
- Integracion en CI/CD de modelos clinicos: el validador y el esquema JSON pueden ejecutarse como pruebas automatizadas que bloqueen despliegues si aparecen PHI sin redactar.
- Auditoria de registros historicos: el JSON de muestra permite reconstruir que casos fueron escalados y con que nivel de confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos de modelo.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: el script Python puede ejecutarse en cualquier entorno con interprete de Python; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-hipaa-samd-validator | Artefactos de gobernanza y validacion PHI | no disponible | no disponible | MIT | Hugging Face |
| Microsoft Presidio | Biblioteca de anonimizacion de PII/PHI | no aplica | no aplica | MIT | GitHub |
| Philter | Herramienta de redaccion de PHI clinica | no aplica | no aplica | MIT | GitHub |
| NIST AI RMF Playbook | Guia de gestion de riesgos de IA | no aplica | no aplica | Dominio publico | Web NIST |

La comparacion es aproximada: los tres alternativos son herramientas o guias consolidadas, mientras que este repositorio combina plantillas documentales con un script de validacion especifico para HIPAA y SaMD.

## Limitaciones y advertencias

- No es un modelo de IA: no puede generar texto, razonar ni clasificar contenido por si mismo; solo aporta plantillas y un script de validacion.
- El script de redaccion de PHI se basa en reglas y patrones; puede fallar ante formatos de identificadores no previstos o texto libre ambiguo.
- No se han publicado evaluaciones de precision o recall del validador, por lo que su eficacia en produccion es desconocida.
- El umbral de confianza de 0,92 y el limite de deriva del 2,0 % son valores de ejemplo definidos por el autor, no validados clinicamente.
- Riesgo de alucinacion: no aplica al no haber modelo generativo, pero los documentos de gobernanza no sustituyen una revision legal o regulatoria formal.
- Licencia MIT: permite uso comercial y modificacion, pero no exime del cumplimiento de HIPAA, FDA u otras normativas aplicables.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, sin evidencia de uso o mantenimiento por parte de la comunidad.
- No se declaran idiomas soportados; los documentos estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/JeffreyPatterson7778/clinical-hipaa-samd-validator
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

# JeffreyPatterson7778/logistics-nist-ai-rmf-governance

## Resumen

`JeffreyPatterson7778/logistics-nist-ai-rmf-governance` no es un modelo de lenguaje, sino un repositorio de artefactos de gobernanza de IA publicado en Hugging Face bajo licencia MIT. Contiene documentación y plantillas orientadas a un escenario empresarial concreto: un operador nacional de transporte y gestión de flotas que despliega modelos de enrutamiento predictivo, telemática de seguridad del conductor y asistentes generativos de manifiestos en corredores operativos de alto riesgo. El paquete busca alinear esos despliegues con el NIST AI Risk Management Framework 1.0, la norma ISO/IEC 42001 y las obligaciones del Reglamento Europeo de IA para sistemas de transporte de alto riesgo.

Los artefactos entregados son un charter de gobernanza (en PDF y Markdown) y un registro cuantitativo de riesgos en CSV. El charter define puertas de pre-despliegue con umbrales de impacto dispar (Disparate Impact Ratio >= 0,80), límites de deriva en tiempo real (soft-cap del 15 %) y un mecanismo de parada de emergencia (kill-switch) en tres fases con rollback en menos de 120 segundos. El registro CSV mapea modelos de telemática, optimización de rutas y clasificación de materiales peligrosos a las funciones MAP, MEASURE y MANAGE del NIST AI RMF, a los artículos 9 a 15 del Reglamento Europeo de IA y a los controles del Anexo A de ISO 42001.

Es relevante ahora porque la combinación de obligaciones regulatorias (Reglamento Europeo de IA, ISO 42001) con marcos voluntarios (NIST AI RMF) exige plantillas operativas concretas, y este repositorio ofrece una propuesta de estructura documental. No obstante, el repositorio no incluye pesos, código ejecutable ni pipeline declarado, por lo que su utilidad es exclusivamente documental y de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un conjunto de artefactos de gobernanza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | no disponible (artefactos en PDF, Markdown y CSV) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado. Su "arquitectura" es un conjunto de documentos de gobernanza estructurados en dos piezas. El charter establece la política de nivel directivo con tres controles principales: una puerta de pre-despliegue que verifica el linaje del dataset y ejecuta pruebas de equidad, bloqueando cualquier modelo con un Disparate Impact Ratio inferior a 0,80; un umbral de deriva en tiempo real del 15 % como soft-cap; y un kill-switch automatizado en tres fases que escala desde una limitación de la API al 50 % (fase 1), pasando por aislamiento en modo sombra (fase 2), hasta el corte total del endpoint con fallback determinista en menos de 120 segundos (fase 3).

El registro de riesgos en CSV ofrece una matriz cuantitativa que cruza tres tipos de modelos (telemática de flota, optimización de rutas y clasificación de materiales peligrosos) con las funciones del NIST AI RMF, los artículos 9 a 15 del Reglamento Europeo de IA y los controles del Anexo A de ISO 42001. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no existe un modelo subyacente. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Producción de documentación de gobernanza de IA alineada con NIST AI RMF 1.0, ISO/IEC 42001 y el Reglamento Europeo de IA.
- Definición de puertas de pre-despliegue con criterios cuantitativos de equidad (Disparate Impact Ratio >= 0,80) y verificación de linaje de datos.
- Especificación de umbrales de deriva en producción (soft-cap del 15 %) y de un kill-switch en tres fases con rollback inferior a 120 segundos.
- Mapeo de riesgos de modelos de flota, rutas y materiales peligrosos a funciones MAP, MEASURE y MANAGE del NIST AI RMF.
- Trazabilidad regulatoria a artículos 9 a 15 del Reglamento Europeo de IA y a controles del Anexo A de ISO 42001.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Elaboración de un charter de gobernanza de IA para un operador logístico: el repositorio sirve como plantilla directiva para definir políticas de despliegue, umbrales de equidad y mecanismos de parada de emergencia en flotas con modelos predictivos.
- Registro de riesgos regulatorio: el CSV puede adaptarse como base para un registro corporativo que cruce modelos internos con requisitos del Reglamento Europeo de IA e ISO 42001.
- Diseño de puertas de pre-despliegue en MLOps: los criterios de Disparate Impact Ratio y verificación de linaje pueden incorporarse como checks automatizados en pipelines de CI/CD antes de promover un modelo a producción.
- Planificación de respuesta ante incidentes: la escalada en tres fases del kill-switch (limitación al 50 %, modo sombra, corte total) sirve como referencia para runbooks de operaciones de IA en entornos de alto riesgo.
- Auditoría interna de sistemas de telemática y seguridad del conductor: el mapeo a funciones del NIST AI RMF facilita la recolección de evidencias para revisiones de cumplimiento.
- Formación y concienciación de equipos de GRC: los artefactos pueden usarse como material didáctico para explicar cómo se traducen marcos regulatorios en controles operativos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni código ejecutable, por lo que no requiere VRAM ni GPU.
- El consumo de recursos se limita al almacenamiento de los artefactos (PDF, Markdown y CSV) y a las herramientas ofimáticas o de control de versiones para consultarlos.
- No procede despliegue en vLLM, llama.cpp, Ollama ni TGI.
- No hay datos de latencia ni throughput porque no existe inferencia.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Marcos cubiertos | Licencia | Pesos |
|---|---|---|---|---|
| logistics-nist-ai-rmf-governance | Charter y registro de riesgos | NIST AI RMF 1.0, ISO 42001, Reglamento Europeo de IA | MIT | No |
| Plantillas de la NIST AI RMF Playbook | Guías y plantillas | NIST AI RMF | Dominio público (gubernamental) | No |
| Repositorios de referencia ISO/IEC 42001 | Documentación de controles | ISO 42001 | Comercial (norma de pago) | No |
| Repositorios de model cards y system cards | Documentación de modelos | Variable | Variable | No |

No se dispone de información sobre modelos comparables directos en la información proporcionada; la comparación anterior se basa en categorías generales de artefactos de gobernanza, no en datos verificados de repositorios concretos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni código ejecutable; cualquier expectativa de inferencia es infundada.
- No hay evidencia de validación externa de los umbrales propuestos (0,80 de Disparate Impact Ratio, 15 % de deriva, 120 segundos de rollback); son valores de diseño, no resultados empíricos.
- El escenario descrito es genérico y de ejemplo; su traslación a un operador real requiere adaptación jurídica y técnica por parte de equipos cualificados.
- La licencia MIT permite uso comercial y modificación, pero no garantiza idoneidad regulatoria; la conformidad con el Reglamento Europeo de IA o ISO 42001 exige auditoría independiente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin señales de adopción ni mantenimiento por parte de la comunidad.
- No se declaran idiomas soportados ni pipeline, lo que limita la integración automatizada con herramientas de Hugging Face.
- Riesgo de alucinación no aplica al no haber modelo generativo, pero sí existe riesgo de sobreconfianza en la plantilla si se adopta sin revisión crítica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JeffreyPatterson7778/logistics-nist-ai-rmf-governance
- NIST AI Risk Management Framework 1.0: https://www.nist.gov/itl/ai-risk-management-framework
- ISO/IEC 42001 (sistemas de gestión de IA): https://www.iso.org/standard/42001
- Reglamento Europeo de IA (Reglamento (UE) 2024/1689): https://eur-lex.europa.eu/eli/reg/2024/1689/oj

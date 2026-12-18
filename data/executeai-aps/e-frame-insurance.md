# ExecuteAI-ApS/E-Frame-Insurance

## Resumen

E-Frame Insurance es un modelo de lenguaje especializado en el sector asegurador, desarrollado por la empresa danesa ExecuteAI ApS. Según su model card, se presenta como una "fundación de IA para suscripción, siniestros y cumplimiento de Solvency II", construida sobre el motor base ExecuteAI-1 PRO y entrenada en la infraestructura EuroHPC LUMI-G (Finlandia). El modelo está orientado a tareas de triaje de siniestros, verificación de redacción de pólizas, soporte a la suscripción y cumplimiento normativo DORA/Solvency II, con integración de herramientas actuariales deterministas.

El repositorio de Hugging Face no contiene los pesos del modelo: se describe explícitamente como una "ficha ejecutiva de producto y referencia de verificación criptográfica". Los pesos residen exclusivamente en infraestructura europea (LUMI-G/LUMI-O en Finlandia y custodia cifrada en Dinamarca) y se entregan mediante despliegue on-premise o en enclaves de nube privada europea. El modelo soporta cinco idiomas (inglés, danés, sueco, noruego y finés) y se distribuye bajo una licencia propietaria denominada executeai-sovereign-enterprise-license.

La relevancia del modelo radica en su enfoque de "soberanía de datos" orientado a cumplir con el GDPR (capítulo V, Schrems II), el EU AI Act (artículos 12, 14 y 15), DORA, NIS2 y la inmunidad frente al US CLOUD Act, un nicho con demanda creciente entre aseguradoras y entidades financieras europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica que se basa en el motor ExecuteAI-1 PRO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, danes, sueco, noruego, fines |
| Licencia | executeai-sovereign-enterprise-license (propietaria) |
| Formato de pesos | no disponible en Hugging Face; el unico artefacto listado es `eframe_insurance_sovereign_layer.pt` (31,52 MB) con huella SHA3-384 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, atencion, número de capas, etc.). Solo indica que se construye en tres capas: (1) una capa base "ExecuteAI-1 PRO" preentrenada en EuroHPC LUMI-G con 55.000+ horas de GPU asignadas sobre marcos estatutarios europeos y nórdicos; (2) una capa de cumplimiento determinista y zero-trust que aplica registros de auditoría WORM con SHA3-384, puertas de aprobación humana (EU AI Act art. 14), defensa frente a inyección indirecta de prompts adaptativa (k=1..15) y controles criptográficos post-cuánticos NIST FIPS 203/204; y (3) capas de adaptación privadas entrenadas dentro de la infraestructura del cliente.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento especializado en dominio asegurador (suscripción, siniestros, redacción de pólizas).
- Verificación de redacción de pólizas y cumplimiento normativo (Solvency II, IDD, DORA, EU AI Act Anexo III, GDPR cap. V).
- Integración de herramientas actuariales deterministas mediante llamadas MCP/API a motores de cálculo aprobados por la empresa.
- Soporte multilingüe en inglés, danés, sueco, noruego y finés.
- Registros de auditoría inmutables WORM con huellas SHA3-384.
- Puertas de aprobación humana (human-in-the-loop) para decisiones sensibles.
- Controles criptográficos post-cuánticos (NIST FIPS 203 ML-KEM y FIPS 204 ML-DSA).
- Defensa frente a inyección indirecta de prompts (adaptativa, k=1..15).
- Preparación para despliegue en air-gap y RBAC estricto.
- No se documenta soporte explícito de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá de lo indicado.

## Casos de uso

- Triaje de siniestros: el modelo clasifica y prioriza reclamaciones entrantes combinando su conocimiento del dominio asegurador con llamadas deterministas a motores de cálculo aprobados, manteniendo trazabilidad mediante registros WORM.
- Verificación de redacción de pólizas: revisa cláusulas y condiciones frente a marcos regulatorios (Solvency II, IDD) y marca desviaciones para revisión humana antes de la emisión.
- Soporte a la suscripción: asiste a suscriptores con análisis de riesgos y coberturas, con puertas de aprobación humana obligatorias para decisiones finales conforme al EU AI Act art. 14.
- Cumplimiento DORA/NIS2: genera y mantiene evidencia auditable de decisiones y controles de seguridad, con huellas SHA3-384 verificables por auditores internos y externos.
- Atención al cliente en aseguradoras nórdicas: conversaciones multilingües (danés, sueco, noruego, finés, inglés) en entornos on-premise sin llamadas a APIs externas, cumpliendo con residencia de datos europea.
- Despliegue en enclaves soberanos: aseguradoras sujetas a Schrems II y al US CLOUD Act pueden operar el modelo íntegramente en su propia infraestructura o en nube privada europea, sin que ningún peso cruce jurisdicción estadounidense.
- Adaptación corporativa privada: la capa 3 permite entrenar adaptaciones con conocimiento interno y políticas dinámicas de la empresa dentro de su propia infraestructura, garantizando propiedad intelectual y residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo ni el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica despliegue on-premise o en enclave de nube privada europea, con preparación para air-gap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El único artefacto con tamaño documentado es `eframe_insurance_sovereign_layer.pt` (31,52 MB), que corresponde a una capa de adaptación soberana, no al modelo completo.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (modelos de dominio asegurador o modelos soberanos europeos). Los datos públicos de la model card no incluyen parámetros, contexto ni benchmarks que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| E-Frame Insurance | no disponible | no disponible | Propietaria (executeai-sovereign-enterprise-license) | Solo on-premise / enclave EU; pesos no alojados en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos del modelo no están disponibles públicamente en Hugging Face; el repositorio es únicamente una ficha de producto y referencia de verificación criptográfica.
- La licencia es propietaria (executeai-sovereign-enterprise-license); el uso comercial requiere acuerdo con ExecuteAI ApS y está sujeto a los términos publicados en su sitio web.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre marcos regulatorios europeos y nórdicos, su comportamiento fuera de ese dominio o en otros idiomas distintos de los cinco soportados no está garantizado.
- Riesgo de alucinación no cuantificado; la model card no publica evaluaciones de fiabilidad ni benchmarks.
- La ausencia de datos sobre arquitectura, parámetros y contexto impide estimar requisitos de hardware, latencia y coste de despliegue.
- El despliegue está restringido a infraestructura europea soberana; no se contempla uso en nubes estadounidenses por diseño.
- Las afirmaciones sobre cumplimiento normativo (EU AI Act, DORA, NIS2, Schrems II) provienen de la documentación del propio proveedor y no han sido verificadas de forma independiente en la información disponible.
- El modelo está orientado a un dominio muy específico (seguros y cumplimiento regulatorio); su uso fuera de ese ámbito no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Insurance
- Página oficial del producto: https://www.executeai.software/e-frame/insurance/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai
- Contacto: Steffen Kirkegaard, CEO, ExecuteAI ApS (steffen@executeai.software)

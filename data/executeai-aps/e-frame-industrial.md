# ExecuteAI-ApS/E-Frame-Industrial

## Resumen

E-Frame Industrial es un modelo fundacional de IA soberana europea orientado a fabricación, ERP, control de calidad (QA) y síntesis de licitaciones (RFQ/tenders), desarrollado por ExecuteAI ApS. Según la model card, se entrena sobre el supercomputador EuroHPC LUMI-G (Finlandia) como adaptación del motor base ExecuteAI-1 PRO, con el objetivo de mantener CAD, BOMs y propiedad intelectual de ingeniería estrictamente dentro de la infraestructura del cliente.

El repositorio de Hugging Face no aloja pesos: se describe como una hoja de producto ejecutiva y referencia de verificación criptográfica. Los pesos se distribuyen exclusivamente en infraestructura soberana europea (LUMI-G/LUMI-O en Finlandia y custodia cifrada en Dinamarca) y en despliegues on-premise del cliente. La propuesta de valor es el cumplimiento normativo (GDPR cap. V, EU AI Act, DORA, NIS2, CRA) y la inmunidad frente al US CLOUD Act, con controles post-cuánticos NIST FIPS 203/204.

No se publican datos de arquitectura, número de parámetros, longitud de contexto ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (other) |
| Formato de pesos | no disponible (los pesos no se alojan en Hugging Face) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (transformer, MoE, SSM o híbrida) ni el número de parámetros. Se indica que el modelo deriva del motor fundacional ExecuteAI-1 PRO, preentrenado por ExecuteAI sobre marcos estatutarios europeos y nórdicos, con una asignación declarada de más de 55.000 GPU-horas en EuroHPC LUMI-G.

El entrenamiento se organiza en tres capas según el autor: (1) fundación soberana en LUMI-G; (2) un arnés determinista de cumplimiento y zero-trust que impone registros de auditoría inmutables SHA3-384 WORM (EU AI Act Art. 12), puertas de aprobación humana (Art. 14), defensa frente a inyección indirecta de prompts adaptativa (k=1..15), controles post-cuánticos NIST FIPS 203/204 y llamadas deterministas MCP/API a motores de cálculo aprobados; y (3) capas de adaptación privadas entrenadas dentro de la infraestructura del cliente. No se especifican datos de RLHF, DPO, composición del dataset ni innovaciones de decodificación.

## Capacidades

- Síntesis técnica de RFQ y licitaciones.
- Asistencia en QA y procedimientos operativos estándar (SOP).
- Automatización gobernada de ERP y cadena de suministro.
- Llamadas deterministas MCP/API a motores de cálculo empresariales aprobados.
- Soporte multilingüe en inglés, danés, sueco, noruego y finés.
- Controles de seguridad integrados: RBAC estricto, registros de auditoría SHA3-384 WORM, puertas de aprobación humana y criptografía post-cuántica (ML-KEM, ML-DSA).
- Preparación para despliegue en entornos air-gap con aislamiento por hardware.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá de las llamadas MCP/API mencionadas.

## Casos de uso

- Síntesis de licitaciones y RFQ técnicas: el modelo genera borradores de respuesta técnica a partir de documentación interna del cliente, manteniendo CAD y BOMs dentro del enclave on-premise y registrando cada paso en auditoría WORM para trazabilidad conforme al EU AI Act.
- Asistencia en QA y SOP en planta: consulta y redacción de procedimientos operativos con puertas de aprobación humana obligatorias antes de publicar cambios, adecuado por el arnés determinista y el RBAC.
- Automatización de ERP y cadena de suministro: orquesta llamadas MCP/API a motores de cálculo aprobados (planificación, inventario, costes) sin exponer datos a APIs externas, gracias al modelo de entrega 100% soberano.
- Despliegue en entornos regulados (DORA/NIS2): organizaciones financieras o industriales sujetas a NIS2 y DORA pueden ejecutar el modelo en air-gap con controles post-cuánticos FIPS 203/204 y registros de auditoría inmutables.
- Adaptación corporativa privada: la capa 3 permite entrenar adaptaciones sobre conocimiento interno y políticas dinámicas dentro de la infraestructura del cliente, garantizando residencia de datos y propiedad de IP.
- Defensa frente a inyección de prompts en flujos documentales: el arnés con defensa de inyección indirecta (k=1..15) es adecuado para pipelines que ingieren documentos externos de proveedores o licitaciones.
- Custodia y verificación de cadena de suministro: la huella SHA3-384 publicada por el autor permite verificar integridad de artefactos en la cadena de suministro conforme al EU AI Act Art. 15.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible; el entrenamiento se realizó en EuroHPC LUMI-G (GPU AMD MI250X), pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en enclave de nube privada europea; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (IA industrial soberana europea) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los pesos no están disponibles públicamente en Hugging Face; el acceso requiere contratación con ExecuteAI ApS y entrega en infraestructura soberana.
- Estado del modelo: "finalizando en EuroHPC LUMI-G" a fecha 18 de diciembre de 2026; la huella SHA3-384 de verificación aún no se ha publicado.
- Licencia propietaria (executeai-sovereign-enterprise-license): restricciones de uso comercial, redistribución y despliegue no detalladas en la información disponible; consultar el enlace de licencia.
- Cobertura lingüística limitada a cinco idiomas (en, da, sv, no, fi); no se declara soporte de español.
- No se publican parámetros, contexto, benchmarks ni evaluación de sesgos; el riesgo de alucinación no está cuantificado.
- Las afirmaciones de cumplimiento normativo (EU AI Act, GDPR, DORA, NIS2, CRA) y de inmunidad al US CLOUD Act provienen del autor y no están verificadas de forma independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Industrial
- Página de producto: https://www.executeai.software/e-frame/industrial/
- Licencia: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai
- Contacto: steffen@executeai.software

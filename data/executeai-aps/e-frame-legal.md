# ExecuteAI-ApS/E-Frame-Legal

## Resumen

E-Frame Legal es una capa de adaptación soberana para razonamiento jurídico, due diligence de fusiones y adquisiciones (M&A) y cumplimiento regulatorio, desarrollada por ExecuteAI ApS sobre el motor fundacional propietario ExecuteAI-1 PRO. El modelo se ha entrenado en la infraestructura europea EuroHPC LUMI-G (Finlandia) y se distribuye exclusivamente en entornos on-premise o enclaves privados de la UE, sin alojar pesos en plataformas bajo jurisdicción estadounidense.

El repositorio de Hugging Face actúa únicamente como ficha de producto y referencia de verificación criptográfica: no contiene pesos, checkpoints ni binarios de adaptación. La arquitectura combina el modelo base con un arnés determinista de cumplimiento que aplica controles del Reglamento de IA de la UE, registro de auditoría inmutable SHA3-384, puertas de aprobación humana y defensa frente a inyección indirecta de prompts.

Su relevancia actual radica en la demanda empresarial de soluciones de IA que cumplan con GDPR (capítulo V, Schrems II), DORA, NIS2 y el Reglamento de IA de la UE, con controles criptográficos post-cuánticos NIST FIPS 203 y FIPS 204.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (capa de adaptación sobre el motor propietario ExecuteAI-1 PRO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria; enlace en la model card) |
| Formato de pesos | no disponible (los pesos no se alojan en Hugging Face; el artefacto verificado es `eframe_legal_sovereign_layer.pt`, 31,52 MB) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de tres capas: una capa fundacional preentrenada por ExecuteAI en EuroHPC LUMI-G sobre corpus estatutarios europeos y nórdicos (más de 55.000 horas de GPU asignadas), una capa intermedia de cumplimiento determinista y confianza cero, y capas de adaptación empresarial entrenadas dentro de la infraestructura del cliente. El motor base se denomina ExecuteAI-1 PRO y la capa de adaptación específica para el ámbito legal es `eframe_legal_sovereign_layer.pt`.

El arnés determinista aplica registro de auditoría WORM con SHA3-384 (artículo 12 del Reglamento de IA de la UE), puertas de aprobación humana (artículo 14), defensa frente a inyección indirecta de prompts adaptativa v2 con valores k=1..15, controles post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), control de acceso basado en roles y llamadas deterministas vía MCP/API a motores de cálculo empresariales aprobados. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Redacción y revisión de contratos (contract redlining) en contextos jurídicos.
- Due diligence de M&A sobre salas de datos virtuales (VDR).
- Investigación estatutaria verificada con trazabilidad documental.
- Aislamiento por asunto (matter-isolated) para preservar el privilegio abogado-cliente.
- Llamadas deterministas a motores de cálculo y APIs empresariales aprobadas vía MCP.
- Registro de auditoría inmutable SHA3-384 con trazabilidad para auditores.
- Puertas de aprobación humana en flujos de decisión sensibles.
- Defensa frente a inyección indirecta de prompts (versión adaptativa v2, k=1..15).
- Soporte multilingüe en inglés, danés, sueco, noruego y finés.
- Controles criptográficos post-cuánticos (ML-KEM, ML-DSA).
- Capacidad de despliegue en air-gap y en enclaves privados de la UE.

## Casos de uso

- Revisión de contratos en despachos jurídicos: la capa de adaptación permite señalar cláusulas de riesgo y proponer redlines dentro de un enclave aislado por asunto, manteniendo el privilegio abogado-cliente y sin exportar datos a la nube estadounidense.
- Due diligence de M&A: análisis de salas de datos virtuales (VDR) con registro de auditoría SHA3-384 por cada consulta, de modo que el equipo legal pueda demostrar trazabilidad ante reguladores y auditores.
- Cumplimiento del Reglamento de IA de la UE: despliegue de un asistente jurídico interno que aplica puertas de aprobación humana (artículo 14) y registros WORM (artículo 12) en cada decisión automatizada.
- Investigación estatutaria en el sector financiero bajo DORA: consulta de normativa europea y nórdica con llamadas deterministas a motores de cálculo aprobados para métricas de riesgo operacional.
- Respuesta a incidentes NIS2: clasificación y resumen de notificaciones regulatorias con controles RBAC y separación por asunto, evitando la fuga de datos entre expedientes.
- Asesoría legal interna en banca y seguros: adaptación de capas privadas con conocimiento corporativo y políticas internas dentro de la infraestructura del cliente, garantizando residencia de datos al 100 %.
- Auditoría de cadena de suministro de IA: verificación de la huella SHA3-384 de `eframe_legal_sovereign_layer.pt` (33.054.643 bytes) por parte de CISO y auditores antes del despliegue on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del motor base ExecuteAI-1 PRO no se especifica en la información proporcionada).
- GPU recomendadas: no disponible; el entrenamiento se realizó en EuroHPC LUMI-G (Finlandia), pero no se detallan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: on-premise o enclave privado de la UE; llamadas deterministas vía MCP/API; preparación para air-gap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con modelos alternativos de la misma categoría (razonamiento jurídico soberano con cumplimiento del Reglamento de IA de la UE). La información proporcionada no incluye parámetros, contexto ni resultados de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los pesos no están disponibles en Hugging Face: el repositorio es solo una ficha de producto y referencia de verificación criptográfica. El acceso requiere contratación con ExecuteAI ApS.
- Licencia propietaria (`executeai-sovereign-enterprise-license`): el uso comercial está sujeto a los términos del enlace oficial de licencia; no se trata de una licencia open source.
- Idiomas limitados a en, da, sv, no y fi; no se declara soporte para español ni otros idiomas.
- No se han publicado datos de arquitectura, número de parámetros, longitud de contexto ni benchmarks, lo que impide evaluar el rendimiento de forma independiente.
- Riesgo de alucinación en razonamiento jurídico: no se documentan tasas de error ni mecanismos de verificación de citas estatutarias más allá de la trazabilidad de auditoría.
- Sesgos conocidos: no disponibles.
- La eficacia de los controles de seguridad (defensa frente a inyección indirecta de prompts, controles post-cuánticos) no está respaldada por resultados públicos de evaluación.
- Restricciones de jurisdicción: el diseño excluye deliberadamente el alojamiento de pesos en plataformas estadounidenses, lo que limita las opciones de despliegue a infraestructura europea o del cliente.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Legal
- Página oficial del producto: https://www.executeai.software/e-frame/legal/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto directo: steffen@executeai.software (Steffen Kirkegaard, CEO, ExecuteAI ApS)

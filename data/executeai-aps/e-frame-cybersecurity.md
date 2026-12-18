# ExecuteAI-ApS/E-Frame-Cybersecurity

## Resumen

E-Frame Cybersecurity es un modelo de la empresa danesa ExecuteAI ApS orientado a inteligencia de operaciones de seguridad (SOC), triaje de alertas, remediación de CVE y cumplimiento normativo europeo (NIS2, DORA, CRA, EU AI Act). Según la model card, se construye sobre un motor fundacional denominado ExecuteAI-1 PRO, entrenado en la infraestructura de supercomputación europea EuroHPC LUMI-G (Finlandia) con más de 55.000 horas de GPU asignadas.

El repositorio de Hugging Face no contiene pesos: se describe explícitamente como una ficha de producto ejecutiva y referencia de verificación criptográfica. Los pesos permanecen, según el autor, exclusivamente en infraestructura soberana europea (LUMI-O y custodia cifrada en Dinamarca) y se entregan en despliegues on-premise o enclaves privados en la UE. La propuesta diferencial es la soberanía de datos y el cumplimiento regulatorio europeo, junto con defensas frente a inyección indirecta de prompts adaptativa (k=1..15) y controles post-cuánticos NIST FIPS 203/204.

La información técnica disponible es muy limitada: no se publican arquitectura, número de parámetros, longitud de contexto ni resultados de benchmarks. La ficha refleja únicamente lo que el autor declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria, "other") |
| Formato de pesos | no disponible (no se alojan pesos en Hugging Face) |

## Arquitectura y entrenamiento

No se especifica la arquitectura del modelo (transformer, MoE, híbrida u otra). La model card describe una estructura de tres capas: una capa fundacional preentrenada por ExecuteAI sobre marcos estatutarios europeos y nórdicos en EuroHPC LUMI-G; una capa determinista de cumplimiento y zero-trust que impone registros de auditoría inmutables SHA3-384 (WORM), puertas de aprobación humana conforme al artículo 14 del EU AI Act, defensa frente a inyección indirecta de prompts adaptativa (k=1..15), controles criptográficos post-cuánticos NIST FIPS 203/204 y llamadas deterministas MCP/API a motores de cálculo empresariales aprobados; y una capa de adaptación privada del cliente entrenada dentro de su propia infraestructura.

No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se indica el mecanismo de atención ni innovaciones de decodificación. El estado declarado en la model card es "finalizando en EuroHPC LUMI-G (18 de diciembre de 2026)", con la capa Cyber y el núcleo IPI v2 marcados como completados, y la huella de verificación SHA3-384 pendiente de publicación.

## Capacidades

- Inteligencia de operaciones de seguridad: triaje de alertas SOC y priorización de incidentes.
- Aceleración de remediación de CVE.
- Detección y bloqueo de Shadow AI.
- Defensa frente a inyección indirecta de prompts adaptativa (k=1..15).
- Registros de auditoría encadenados por hash SHA3-384 con cumplimiento del artículo 12 del EU AI Act.
- Puertas de aprobación humana (artículo 14 del EU AI Act).
- Llamadas deterministas MCP/API a motores de cálculo empresariales aprobados.
- Controles criptográficos post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), con RBAC estricto y preparación para air-gap.
- Soporte multilingüe en inglés, danés, sueco, noruego y finés.
- No se declaran capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá de lo anterior.

## Casos de uso

- Triaje de alertas SOC: el modelo se integraría en el flujo de un centro de operaciones de seguridad para clasificar y priorizar alertas entrantes, reduciendo el tiempo de respuesta humano y generando telemetría de incidentes conforme al artículo 21 de NIS2 (ventana de 24 horas).
- Remediación de CVE: uso en pipelines de gestión de vulnerabilidades para priorizar parches y generar recomendaciones de mitigación, aprovechando las llamadas deterministas a motores de cálculo aprobados.
- Cumplimiento DORA y NIS2: generación de evidencias auditables con registros WORM SHA3-384 y puertas de aprobación humana, adecuado para entornos regulados que exigen trazabilidad inmutable.
- Detección de Shadow AI: monitorización de uso no autorizado de herramientas de IA en la organización, con bloqueo de inyección indirecta de prompts en flujos corporativos.
- Despliegue en entornos air-gapped: gracias a la entrega on-premise sin telemetría ni llamadas a API externas, encaja en infraestructuras críticas con requisitos de residencia de datos estrictos (GDPR capítulo V, inmunidad al CLOUD Act estadounidense).
- Adaptación privada por cliente: la capa 3 permite entrenar adaptaciones dentro de la infraestructura del cliente con conocimiento interno y políticas corporativas dinámicas, manteniendo la propiedad intelectual y la residencia de datos.
- Preparación post-cuántica: uso en arquitecturas que requieren controles criptográficos NIST FIPS 203/204 en la cadena de suministro de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega soberana on-premise o en enclave de nube privada europea; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Se cita preparación para air-gap y llamadas deterministas MCP/API.
- Latencia y throughput: no disponible.
- Infraestructura de entrenamiento declarada: EuroHPC LUMI-G / LUMI-O (CSC, Finlandia), con más de 55.000 horas de GPU asignadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No hay pesos descargables en Hugging Face: el repositorio es solo una ficha de producto y referencia de verificación; el acceso requiere contratación con el proveedor.
- No se publican arquitectura, parámetros, contexto ni benchmarks, lo que impide evaluar el rendimiento de forma independiente.
- La huella de verificación SHA3-384 está pendiente de publicación según la propia model card; el estado del entrenamiento se declara como "finalizando".
- Licencia propietaria (executeai-sovereign-enterprise-license): el uso comercial está sujeto a los términos del proveedor, no a una licencia abierta.
- Cobertura lingüística limitada a cinco idiomas (en, da, sv, no, fi); no se declara soporte para castellano.
- Riesgo de alucinación no evaluado ni documentado; en un dominio de seguridad y cumplimiento regulatorio, la verificación humana y las puertas de aprobación declaradas resultan imprescindibles.
- Sesgos conocidos: no disponible.
- Las afirmaciones de cumplimiento (GDPR, EU AI Act, DORA, NIS2, SOC 2 Type II, ISO 27001) son declaraciones del autor y no se acompañan de certificaciones verificables en la información disponible.
- Dependencia de un único proveedor para pesos, actualizaciones y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Cybersecurity
- Página de producto: https://www.executeai.software/e-frame/cybersecurity/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub de ExecuteAI: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai
- Contacto: steffen@executeai.software (Steffen Kirkegaard, CEO, ExecuteAI ApS)

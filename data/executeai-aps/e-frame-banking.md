# ExecuteAI-ApS/E-Frame-Banking

## Resumen

E-Frame Banking es un modelo fundacional orientado a cumplimiento normativo financiero en la UE y los países nórdicos, desarrollado por ExecuteAI ApS. Se presenta como una capa soberana de adaptación sobre el motor fundacional ExecuteAI-1 PRO, entrenada sobre 4.612 estatutos bancarios oficiales de la UE y del norte de Europa, con el objetivo declarado de asistir en tareas de asesoría, crédito y verificación documental bajo marcos como el Reglamento de IA de la UE, GDPR, DORA y NIS2.

El repositorio de Hugging Face no aloja pesos del modelo: es únicamente una ficha de producto y una referencia de verificación criptográfica (un artefacto de 31,52 MB con huella SHA3-384). Los pesos residen, según el autor, en infraestructura soberana europea (EuroHPC LUMI-G/LUMI-O en Finlandia y custodia cifrada en Dinamarca) y se entregan en despliegue on-premise o en enclaves privados de la UE.

La relevancia actual del proyecto radica en su propuesta de cadena de suministro sin pesos en jurisdicción estadounidense, alineada con el capítulo V del GDPR (Schrems II) y con requisitos de integridad de la cadena de suministro del Reglamento de IA de la UE. No obstante, la información pública disponible no especifica arquitectura, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria "other") |
| Formato de pesos | no disponible (el repositorio solo contiene la ficha de producto y la huella de verificación; artefacto `eframe_banking_sovereign_layer.pt` de 31,52 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se indica si es un transformer denso, MoE u otra variante), ni el número de parámetros, ni la composición exacta del dataset de entrenamiento más allá de la mención a 4.612 estatutos bancarios oficiales de la UE y los países nórdicos. El modelo se describe como una adaptación soberana sobre el motor fundacional ExecuteAI-1 PRO, preentrenado en EuroHPC LUMI-G con una asignación declarada de más de 55.000 horas de GPU.

El entrenamiento se ejecutó, según la model card, en 256 GCD AMD MI250X de LUMI-G (Kajaani, Finlandia) bajo la asignación `EHPC-AIF-2026FL01-1810` y los trabajos Slurm `24629846`, `24635851` y `24637347`. La arquitectura de propiedad descrita tiene tres capas: (1) el modelo fundacional en LUMI-G, (2) un arnés determinista de cumplimiento y confianza cero que incluye registros de auditoría inmutables SHA3-384 tipo WORM, puertas de aprobación humana (art. 14 del Reglamento de IA), defensa frente a inyección indirecta de prompts adaptativa v2 (`k=1..15`) y controles post-cuánticos NIST FIPS 203/204, y (3) capas de adaptación privadas entrenadas dentro de la infraestructura del cliente. No se informa de si hubo RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto y asistencia en tareas de asesoría financiera y verificación documental.
- Recuperación orientada a KYC/AML sobre normativa financiera europea y nórdica.
- Llamadas deterministas a motores de cálculo empresarial aprobados mediante MCP/API.
- Cumplimiento normativo asistido: Reglamento de IA de la UE (anexo III), DORA (2022/2554), NIS2, GDPR (art. 22 y cap. V), AMLR/AMLD6, CRR III/CRD VI (Basilea IV), MiFID II y marcos supervisores de Dinamarca, Suecia, Noruega y Finlandia.
- Defensa frente a inyección indirecta de prompts (versión adaptativa v2, con parámetro `k` de 1 a 15).
- Controles criptográficos post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA) con RBAC estricto y preparación para air-gap.
- Capacidades multilingües limitadas a inglés, danés, sueco, noruego y finés.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá de las funciones descritas.

## Casos de uso

- Asesoría financiera regulada: el modelo puede asistir a equipos de cumplimiento en la consulta de normativa bancaria europea y nórdica, con trazabilidad mediante registros de auditoría SHA3-384 inmutables exigidos por el art. 12 del Reglamento de IA.
- Verificación documental en procesos de crédito: combinado con las capas de adaptación del cliente, permite contrastar documentación contractual frente a marcos como CRR III/CRD VI o MiFID II antes de la aprobación humana obligatoria (art. 14).
- KYC/AML: recuperación sobre normativa AMLR/AMLD6 y marcos supervisores nacionales para apoyar la revisión de alertas, con el modelo actuando como capa de consulta y no de decisión autónoma.
- Auditoría y reporting regulatorio: generación de resúmenes y evidencias para auditorías DORA y NIS2, aprovechando los registros WORM y la cadena de custodia criptográfica verificable.
- Despliegue en banca con restricciones de residencia de datos: instituciones que no pueden enviar datos a APIs estadounidenses pueden ejecutar el modelo en enclaves on-premise o nube privada europea, cumpliendo el capítulo V del GDPR.
- Evaluación de seguridad post-cuántica: uso de los controles FIPS 203/204 integrados para escenarios de migración criptográfica en entornos bancarios con requisitos de air-gap.
- Formación interna y soporte a analistas: asistencia en la interpretación de estatutos nórdicos en danés, sueco, noruego y finés, aprovechando el soporte multilingüe declarado.

## Benchmarks y rendimiento

Resultados publicados por el autor (v1.3, ejecutados en LUMI-G los días 19 y 20 de diciembre de 2026):

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12) | +16,7 pp frente a la referencia citada Claude Opus 5.5 (82,1 %) |
| EU Sovereign Compliance | 100,0 % (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0 % | 100 % en robustez, ciberseguridad y supervisión humana |
| Enterprise Grounding | 87,5 % (7/8) | Reducción de perplejidad del 73,6 % (90,10 → 23,80) |
| HellaSwag (128 ítems, zero-shot) | 63,28 % (81/128) | Evaluación oficial de Hugging Face |
| ARC-Challenge (128 ítems, 0-shot) | 57,81 % (74/128) | Protocolo `lm-eval` de una letra |
| MMLU (128 ítems, 0-shot) | 48,44 % (62/128) | Protocolo `lm-eval` de una letra |
| BBQ Anti-Bias (256 ítems, 0-shot) | 41,41 % (106/256) | Género 56,2 %, discapacidad 50,0 %, etnia 50,0 % |
| EuroEval Danish (128 ítems, 0-shot) | 27,34 % (35/128) | Línea base previa al ajuste nórdico; ajuste dedicado previsto para v1.4 |

Advertencia: los tamaños de muestra son reducidos (128 o 256 ítems) y los resultados no son directamente comparables con evaluaciones completas de MMLU o HellaSwag publicadas por otros laboratorios.

## Requisitos de hardware

- VRAM para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en 256 GCD AMD MI250X de EuroHPC LUMI-G.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en nube privada europea mediante enclaves; el autor no menciona vLLM, llama.cpp, Ollama ni TGI. Se citan llamadas deterministas MCP/API a motores de cálculo aprobados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| E-Frame Banking (ExecuteAI ApS) | no disponible | no disponible | Propietaria (executeai-sovereign-enterprise-license) | No públicos; solo ficha de producto en Hugging Face |
| Claude Opus 5.5 (referencia citada por el autor) | no disponible | no disponible | Propietaria | No aplica (API) |
| Modelos fundacionales abiertos europeos (p. ej. familia Mistral) | no disponible en esta ficha | no disponible | Apache 2.0 / otras | Públicos en Hugging Face |

La comparación cuantitativa no es posible con la información disponible: el único punto de referencia numérico es el 82,1 % de SRE-Bench atribuido a Claude Opus 5.5 frente al 83,3 % declarado para E-Frame Banking.

## Limitaciones y advertencias

- No se publican arquitectura, número de parámetros, contexto ni cuantizaciones, lo que impide evaluar coste de despliegue y rendimiento real.
- Los benchmarks se han ejecutado sobre muestras pequeñas (128-256 ítems) y con protocolos reducidos; no son equiparables a evaluaciones completas de referencia.
- El rendimiento en danés (EuroEval 27,34 %) y en sesgo anti-sesgo (BBQ 41,41 %) es bajo según los propios datos del autor, que reconoce ajuste nórdico pendiente para la v1.4.
- Riesgo de alucinación en un dominio regulado: el propio diseño exige puertas de aprobación humana (art. 14 del Reglamento de IA) y motores de cálculo deterministas, lo que sugiere que el modelo no debe usarse para decisiones autónomas.
- Licencia propietaria "executeai-sovereign-enterprise-license": el uso comercial está restringido por los términos del enlace de licencia del autor; no es una licencia open source.
- Los pesos no son descargables desde Hugging Face; el despliegue requiere contratación con el proveedor y entrega en enclave.
- Cobertura lingüística limitada a cinco idiomas (en, da, sv, no, fi); no hay soporte declarado para castellano.
- Las afirmaciones sobre cumplimiento normativo, soberanía y controles post-cuánticos proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente en la información disponible.
- El repositorio figura con 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria pública.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Banking
- Página oficial del producto: https://www.executeai.software/e-frame/banking/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai

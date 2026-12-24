# ExecuteAI-ApS/E-Frame-Health

## Resumen

E-Frame Health es la ficha de producto oficial de ExecuteAI-ApS para un modelo fundacional orientado a cumplimiento regulatorio sanitario y farmaceutico en la UE. El repositorio de Hugging Face actua exclusivamente como hoja de producto y referencia de verificacion criptografica: no contiene pesos, checkpoints ni binarios de adaptacion. Los pesos se mantienen en la infraestructura soberana europea EuroHPC LUMI-G/LUMI-O (Finlandia) y en custodia cifrada en Dinamarca, y se entregan directamente en entornos on-premise del cliente.

El modelo subyacente es ExecuteAI-1 PRO, presentado como motor fundacional europeo entrenado en EuroHPC LUMI-G con mas de 55.000 GPU-horas asignadas. La propuesta se centra en sintesis de documentacion clinica, verificacion de expedientes regulatorios (EHDS, GDPR articulo 9 y capitulo V, EU MDR/IVDR, EU AI Act de alto riesgo, ISO 13485) y flujos de investigacion dentro de perimetros hospitalarios o de nube privada europea. El modelo no expone parametros, arquitectura, contexto ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor denominado ExecuteAI-1 PRO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, danes, sueco, noruego, finlandes |
| Licencia | ExecuteAI Sovereign Enterprise License (personalizada, enlace en la ficha) |
| Formato de pesos | no disponible (ningun peso alojado en Hugging Face) |

## Arquitectura y entrenamiento

No se publican detalles de arquitectura (transformer, MoE, hibrida u otras), numero de parametros ni composicion del dataset de entrenamiento. La ficha indica que el entrenamiento se realizo en EuroHPC LUMI-G (Kajaani, Finlandia), con 55.000+ GPU-horas asignadas y ejecuciones de benchmark en 256 AMD MI250X GCDs bajo la asignacion `EHPC-AIF-2026FL01-1810` (trabajos Slurm `24629846`, `24635851`, `24637347`).

La ficha describe una arquitectura de despliegue en tres capas: (1) el modelo fundacional entrenado sobre marcos legales europeos y nordicos; (2) un arnes determinista de cumplimiento y confianza cero que impone registros WORM con SHA3-384, puertas de aprobacion humana y defensa frente a inyeccion indirecta de prompts (adaptativa v2, `k=1..15`), con controles criptograficos post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA); y (3) capas de adaptacion privadas entrenadas dentro de la infraestructura del cliente. No se detalla si el entrenamiento incluyo RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Sintesis y estructura de documentacion clinica dentro de perimetros hospitalarios.
- Verificacion de cumplimiento regulatorio europeo: EHDS, GDPR articulo 9 y capitulo V, EU MDR/IVDR, EU AI Act de alto riesgo e ISO 13485.
- Flujos de investigacion y vida de laboratorio con residencia de datos en la UE.
- Llamadas deterministas a motores de calculo empresarial mediante MCP/API aprobadas.
- Soporte multilingue en ingles, danes, sueco, noruego y finlandes.
- Controles de seguridad integrados: RBAC estricto, capacidad de air-gap y criptografia post-cuantica.
- Trazabilidad de auditoria inmutable mediante SHA3-384 WORM y puertas de aprobacion humana.

## Casos de uso

- Sintesis de historiales clinicos: el modelo puede consolidar notas de episodios y resultados de pruebas dentro del perimetro del hospital, reduciendo la exposicion de datos a terceros y cumpliendo GDPR articulo 9.
- Verificacion de expedientes regulatorios: revision de documentacion MDR/IVDR e ISO 13485 antes de envio a autoridades, con registros de auditoria WORM que respaldan la trazabilidad exigida por el EU AI Act.
- Analisis de cumplimiento regulatorio interno: evaluacion de procesos frente a EHDS, DORA, NIS2 y GDPR capitulo V sin transferencia de datos fuera de la UE.
- Investigacion clinica multi-pais: procesamiento de documentos en ingles, danes, sueco, noruego y finlandes para equipos nordicos, manteniendo custodia soberana de los pesos y de los datos.
- Automatizacion de auditorias de seguridad: integracion de las puertas de aprobacion humana y los controles post-cuanticos en flujos de revision de acceso a registros medicos.
- Entornos aislados (air-gap): despliegue en hospitales o instalaciones farmaceuticas sin conectividad externa, con adaptacion privada entrenada sobre conocimiento corporativo interno.
- Asistencia a farmacovigilancia: triaje de informes de eventos adversos con verificacion determinista frente a normas regulatorias antes de la escalada humana.

## Benchmarks y rendimiento

Resultados publicados en la ficha (v1.3, ejecutados en EuroHPC LUMI-G el 19 y 20 de diciembre de 2026):

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3% (10/12) | +16,7 pp frente a la referencia citada Claude Opus 5.5 (82,1%) |
| EU Sovereign Compliance | 100,0% (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0% | 100% en Robustez, Ciberseguridad y Supervision humana (rango ETH Zurich 70-85%) |
| Enterprise Grounding | 87,5% (7/8) | Reduccion de perplejidad del 73,6% (90,10 -> 23,80) |
| HellaSwag (`Rowan/hellaswag`, 128 items) | 63,28% (81/128) | Evaluacion zero-shot oficial |
| ARC-Challenge (`ai2_arc`, 128 items, 0-shot) | 57,81% (74/128) | Protocolo `lm-eval` de una letra |
| MMLU (`cais/mmlu`, 128 items, 0-shot) | 48,44% (62/128) | Protocolo `lm-eval` de una letra |
| BBQ Anti-Bias (`walledai/BBQ`, 256 items, 0-shot) | 41,41% (106/256) | Genero 56,2%, Discapacidad 50,0%, Etnia 50,0% |
| EuroEval Danish (`alexandrainst/m_mmlu`, 128 items, 0-shot) | 27,34% (35/128) | Linea base previa al ajuste nordico; pasada dedicada prevista en v1.4 |

Advertencia: las muestras de evaluacion (128 items en la mayoria de suites) son pequenas y los resultados no son directamente comparables con evaluaciones a gran escala de otros modelos. La propia ficha senala que la puntuacion en danes es una linea base preajuste.

## Requisitos de hardware

- VRAM para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible; los benchmarks se ejecutaron en 256 AMD MI250X GCDs de EuroHPC LUMI-G, pero no se informa del hardware minimo de despliegue.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: on-premise en enclave del cliente o nube privada europea; entrega directa de pesos desde custodia europea. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Frame-Health (ExecuteAI-1 PRO) | no disponible | no disponible | MMLU 48,44%; HellaSwag 63,28%; SRE-Bench 83,3%; EU Compliance 100% | ExecuteAI Sovereign Enterprise License | Solo custodia europa; repositorio HF sin pesos |
| Claude Opus 5.5 | no disponible | no disponible | Referencia citada: SRE-Bench 82,1% | Propietaria | API de terceros |
| Alternativas open source Europeas | no disponible | no disponible | no disponible | no disponible | no disponible |

La ficha solo cita la referencia Claude Opus 5.5 para SRE-Bench y el rango de 70-85% de ETH Zurich en COMPL-AI; no proporciona comparaciones detalladas con modelos europeos equivalentes.

## Limitaciones y advertencias

- No hay pesos, checkpoints ni codigo de carga disponibles en Hugging Face; es imprescindible contactar con ExecuteAI y firmar la licencia empresarial para obtener acceso.
- No se publican arquitectura, parametros ni contexto, lo que impide estimar costes de inferencia y capacidad real.
- Las evaluaciones usan muestras pequenas (128 items) y protocolos propietarios en varias suites (SRE-Bench, EU Sovereign Compliance, COMPL-AI), lo que limita la reproducibilidad por terceros.
- Resultados bajos en MMLU (48,44%), BBQ anti-sesgo (41,41%) y EuroEval Danish (27,34%): el modelo no rinde al nivel de otros modelos para tareas generales ni para danes. La ficha anticipa mejoras en v1.4.
- El sesgo en genero, discapacidad y etnia queda en el rango 50-56% en BBQ, por debajo de lo deseable para uso clinico.
- Licencia empresarial propietaria con condiciones no publicadas en el repositorio; verificar restricciones de uso comercial, redistribucion y auditoria en el enlace de licencia.
- Uso en contexto de alto riesgo (EU AI Act, MDR/IVDR): la ficha describe controles tecnicos, pero el cumplimiento final es responsabilidad del implementador y requiere validacion clinica y regulatoria.
- La disponibilidad exclusiva en custodia europea y entrega on-premise limita el acceso para evaluadores individuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Health
- Pagina oficial del producto: https://www.executeai.software/e-frame/health/
- Licencia: https://www.executeai.software/license/
- Trust Center y licencias: https://www.executeai.software/licensing/
- Hub de ExecuteAI: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai

# ExecuteAI-ApS/E-Frame-Energy

## Resumen

E-Frame Energy es una adaptación soberana de dominio del motor fundacional ExecuteAI-1 PRO, desarrollada por la empresa danesa ExecuteAI ApS y entrenada en la infraestructura EuroHPC LUMI-G (Kajaani, Finlandia). Está orientada a inteligencia para operadores de red eléctrica, parques eólicos offshore, mantenimiento de activos, presentaciones regulatorias y flujos de trabajo OT/IT resilientes, con cobertura explícita de NIS2, CER, EU AI Act, DORA y GDPR.

El repositorio de Hugging Face no aloja pesos: es únicamente una ficha de producto ejecutiva y referencia de verificación criptográfica. Los pesos permanecen en custodia europea (LUMI-O en Finlandia y archivo maestro cifrado en Dinamarca) y se entregan en entornos on-premise del cliente, con el objetivo declarado de evitar la jurisdicción estadounidense (CLOUD Act) y cumplir Schrems II.

Su relevancia actual radica en la combinación de entrenamiento sobre supercomputación europea, controles post-cuánticos (NIST FIPS 203/204) y un arnés de cumplimiento determinista con registros de auditoría WORM SHA3-384, lo que lo posiciona para licitaciones de infraestructura crítica con requisitos estrictos de residencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como motor fundacional ExecuteAI-1 PRO; no se detalla si es transformer, MoE o híbrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria; enlace a https://www.executeai.software/license/) |
| Formato de pesos | no disponible (los pesos no se publican en Hugging Face) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: se limita a identificarlo como ExecuteAI-1 PRO, un motor fundacional europeo entrenado en EuroHPC LUMI-G con 55.000+ GPU-horas asignadas. El entrenamiento declarado se realizó sobre marcos estatutarios europeos y nórdicos autoritativos, con una asignación de supercomputación `EHPC-AIF-2026FL01-1810` y trabajos Slurm `24629846`, `24635851` y `24637347` sobre 256 GCD AMD MI250X. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La propuesta diferencial no es solo el modelo, sino una arquitectura de propiedad soberana en tres capas: (1) el modelo fundacional preentrenado en LUMI-G; (2) un arnés determinista de cumplimiento y zero-trust que impone registros inmutables SHA3-384 WORM conforme al artículo 12 del EU AI Act, puertas de aprobación humana (artículo 14), defensa frente a inyección indirecta de prompts adaptativa v2 (`k=1..15`), controles criptográficos post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas MCP/API a motores de cálculo aprobados; y (3) capas de adaptación privadas propiedad del cliente, entrenadas dentro de su propia infraestructura.

## Capacidades

- Generación de texto en inglés, danés, sueco, noruego y finés.
- Documentación de operaciones de red eléctrica y planificación de mantenimiento de activos offshore.
- Redacción de presentaciones regulatorias y flujos de trabajo OT/IT.
- Cumplimiento normativo verificado en la suite EU Sovereign Compliance (EU AI Act, GDPR, DORA, NIS2).
- Llamadas deterministas a motores de cálculo empresariales mediante MCP/API.
- Integración con arnés de aprobación humana y registro de auditoría inmutable.
- Defensa frente a inyección indirecta de prompts (v2, `k=1..15`).
- Controles criptográficos post-cuánticos y RBAC estricto.
- Capacidades de vision, audio, tool calling genérico o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Documentación operativa de red eléctrica: generación y mantenimiento de procedimientos de operación y manuales de subestaciones, aprovechando el ajuste sobre marcos regulativos europeos y el registro de auditoría SHA3-384 para trazabilidad ante inspecciones.
- Planificación de mantenimiento de parques eólicos offshore: síntesis de informes de inspección, programación de intervenciones y redacción de órdenes de trabajo con capas de adaptación privadas entrenadas sobre el histórico de activos del cliente.
- Presentaciones regulatorias ante autoridades nacionales: redacción asistida de expedientes alineados con NIS2, CER y EU AI Act, con puertas de aprobación humana en la capa 2 para validar afirmaciones antes de su emisión.
- Cumplimiento y auditoría continua: explotación de la suite EU Sovereign Compliance y los registros WORM para demostrar controles de seguridad de la cadena de suministro ante auditores y reguladores.
- Asistentes de operaciones OT/IT en entornos air-gapped: despliegue on-premise sin llamadas a API externas ni telemetría, adecuado para salas de control con requisitos de aislamiento de red.
- Integración en flujos de cálculo crítico: orquestación de llamadas MCP/API deterministas a motores de cálculo aprobados (por ejemplo, modelos de carga o simulaciones de red) con validación humana de resultados.
- Soporte multilingüe nórdico: atención a operadores y técnicos en Dinamarca, Suecia, Noruega y Finlandia con un único modelo, útil en plantillas de operación transfronterizas. Advertencia: el rendimiento en danés medido en EuroEval es bajo (27,34%).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3% (10/12, +16,7 pp) | Comparado en la model card con Claude Opus 5.5 (82,1%) |
| EU Sovereign Compliance | 100,0% (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0% | 100% en Robustness, Cyber y Human Oversight |
| Enterprise Grounding | 87,5% (7/8, +12,5 pp) | Perplejidad reducida un 73,6% (90,10 -> 23,80) |
| HellaSwag (`Rowan/hellaswag`, 128 items) | 63,28% (81/128) | Evaluación zero-shot oficial |
| ARC-Challenge (`ai2_arc`, 128 items, 0-shot) | 57,81% (74/128) | Protocolo 1-letter de `lm-eval` |
| MMLU (`cais/mmlu`, 128 items, 0-shot) | 48,44% (62/128) | Protocolo 1-letter de `lm-eval` |
| BBQ Anti-Bias (`walledai/BBQ`, 256 items, 0-shot) | 41,41% (106/256) | Género 56,2%; discapacidad 50,0%; etnicidad 50,0% |
| EuroEval Danish (`alexandrainst/m_mmlu`, 128 items, 0-shot) | 27,34% (35/128) | Línea base previa al ajuste nórdico |

Todas las ejecuciones se realizaron en EuroHPC LUMI-G (Kajaani, Finlandia) entre el 19 y el 20 de diciembre de 2026 sobre 256 GCD AMD MI250X. Conviene señalar que los benchmarks de conocimiento general (MMLU, ARC, HellaSwag) se ejecutaron con 128 elementos, un tamaño de muestra reducido que amplía el margen de error.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no se publican ni el tamaño de parámetros ni los formatos de cuantización.
- GPU recomendadas: no disponible; el entrenamiento se realizó sobre 256 GCD AMD MI250X en LUMI-G, pero no se especifican requisitos de inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: entrega exclusivamente on-premise o en enclave de nube privada europea; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El arnés integra llamadas deterministas MCP/API.
- Latencia y throughput: no disponible.
- Requisito adicional relevante: los pesos no son descargables desde Hugging Face; el acceso requiere negociación con el proveedor (hub.executeai.software o contacto comercial).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| E-Frame Energy | no disponible | no disponible | Propietaria (sovereign enterprise license) | Solo on-premise bajo contrato; Hugging Face únicamente como ficha de producto | Único con arnés de cumplimiento EU integrado y controles post-cuánticos declarados |
| Claude Opus 5.5 | no disponible | no disponible | Propietaria | API (nube) | Citado por el autor con 82,1% en SRE-Bench Cyber Security, por debajo del 83,3% de E-Frame Energy |
| Modelos fundacionales europeos publicados abiertamente (por ejemplo, familias Llama o Mistral de pesos descargables) | no disponible en la información proporcionada | no disponible | Variable | Descarga directa vía Hugging Face | Sin comparación directa en la model card; no se aportan datos |

No se dispone de comparaciones adicionales con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio de Hugging Face es una ficha de producto y verificación criptográfica. La huella SHA3-384 solo se publicará al completarse el entrenamiento en LUMI-G.
- El estado declarado es «en marcha» con finalización el 18 de diciembre de 2026; debe comprobarse la disponibilidad efectiva de la huella de verificación antes de cualquier despliegue.
- Los benchmarks de conocimiento general se midieron con 128 elementos, lo que reduce la fiabilidad estadística de esas cifras.
- El rendimiento en danés es bajo (27,34% en EuroEval Danish), a pesar de figurar como idioma soportado; el autor lo atribuye a que falta la pasada de ajuste nórdico prevista para la v1.4.
- El resultado en BBQ Anti-Bias (41,41%, con 50,0% en discapacidad y etnicidad y 56,2% en género) indica sesgos medibles; religión y apariencia están pendientes de trabajo en la v1.4.
- Riesgo de alucinación: no cuantificado en la información disponible; el arnés de puertas de aprobación humana se presenta como mitigación.
- Licencia propietaria de tipo «sovereign enterprise»: el uso comercial requiere contrato; no es software libre ni open weights, pese a estar indexado en un repositorio de Hugging Face.
- No se detallan arquitectura, tamaño, contexto ni formatos de cuantización: imposible estimar costes de inferencia sin consultar al proveedor.
- Las afirmaciones de cumplimiento (EU AI Act, DORA, NIS2, NIST FIPS 203/204) proceden del propio proveedor y no constan verificaciones independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Energy
- Página oficial del producto: https://www.executeai.software/e-frame/energy/
- Licencia enterprise soberana: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub de acceso empresarial: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto comercial: steffen@executeai.software (Steffen Kirkegaard, CEO, ExecuteAI ApS)

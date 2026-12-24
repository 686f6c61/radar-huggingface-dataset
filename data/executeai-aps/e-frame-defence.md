# ExecuteAI-ApS/E-Frame-Defence

## Resumen
E-Frame Defence es una ficha de producto soberano de IA desarrollada por ExecuteAI ApS (Dinamarca), construida sobre el motor base ExecuteAI-1 PRO. La model card no publica pesos, checkpoints ni arquitectura, y describe el repositorio de Hugging Face exclusivamente como hoja de producto y referencia de verificacion criptografica. El modelo se orienta a entornos clasificados, defensa, cumplimiento normativo europeo (EU AI Act, GDPR, DORA, NIS2) y despliegue en enclaves air-gapped sin telemetria ni llamadas a APIs extranjeras.

El entrenamiento se atribuye a EuroHPC LUMI-G (Finlandia) con 55.000+ horas de GPU asignadas, y el repositorio declara cinco idiomas: ingles, danes, sueco, noruego y finlandes. No se han publicado parametros, longitud de contexto, cuantizaciones ni formato de pesos en la informacion disponible.

Su relevancia actual radica en la propuesta de custodia soberana de pesos exclusivamente en infraestructura europea, con controles criptograficos post-cuanticos NIST FIPS 203 y 204 y auditoria inmutable SHA3-384, aunque la documentacion disponible no permite verificar tecnicamente el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica "ExecuteAI-1 PRO" como motor base, sin detallar arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, danes, sueco, noruego y finlandes |
| Licencia | ExecuteAI Sovereign Enterprise License (no es SPDX estandar) |
| Formato de pesos | No disponible (los pesos no se alojan en Hugging Face) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo. Indica que el motor base es ExecuteAI-1 PRO, entrenado por ExecuteAI sobre marcos normativos europeos y nordicos, con 55.000+ horas de GPU asignadas en EuroHPC LUMI-G (Kajaani, Finlandia), bajo la asignacion `EHPC-AIF-2026FL01-1810` y los trabajos Slurm `24629846`, `24635851` y `24637347`.

La documentacion presenta una arquitectura en tres capas: una capa de fundacion en LUMI-G, una capa determinista de cumplimiento y zero-trust que incluye registros de auditoria WORM SHA3-384, puertas de aprobacion humana (Art. 14), defensa frente a prompt injection indirecta adaptativa (`k=1..15`), controles post-cuanticos FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA) y llamadas deterministas MCP/API a motores de calculo empresariales; y una tercera capa de adaptacion privada entrenada en la infraestructura del cliente. No se indica composicion del dataset, numero de tokens ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto en ingles, danes, sueco, noruego y finlandes.
- Sintesis de inteligencia clasificada y apoyo a la toma de decisiones en defensa, segun la model card.
- Cumplimiento normativo: evaluaciones declaradas sobre EU AI Act, GDPR, DORA y NIS2.
- Ciberseguridad: prueba SRE-Bench Cyber Security declarada en 83,3% (10/12).
- Razonamiento con groundings empresariales, evaluado en Enterprise Grounding con 87,5% (7/8).
- Llamadas deterministas a herramientas y APIs via MCP en un arnes de ejecucion controlado.
- Operacion en enclaves air-gapped sin conectividad externa ni telemetria.
- Controles criptograficos post-cuanticos FIPS 203 y 204.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Cumplimiento normativo europeo automatizado: el arnes determinista valida y registra decisiones frente a EU AI Act, GDPR, DORA y NIS2 con logs WORM SHA3-384, adecuado para organizaciones que necesiten trazabilidad de auditoria en produccion.
- Defensa y sector publico en enclave aislado: la entrega on-premise sin conectividad externa permite desplegar en redes clasificadas donde no se admite trafico saliente.
- Sintesis de inteligencia y analisis documental bilingue nordico: cobertura de danes, sueco, noruego, finlandes e ingles para documentacion regulatoria y de defensa en esos idiomas.
- Evaluacion de proveedores y cadena de suministro: aplicacion de puertas de aprobacion humana y llamadas deterministas a calculos de compliance en procesos de procurement.
- Seguridad critica (NIS2): integracion en infraestructuras criticas con controles RBAC, post-cuanticos y registro inmutable de acciones del modelo.
- Despliegue en cloud privado europeo: custodia de pesos en LUMI-O y archivo cifrado en Dinamarca, con adaptacion privada entrenada dentro de la infraestructura del cliente.
- Asistencia en tareas empresariales multilingues en los cinco idiomas soportados, siempre que el arnes de cumplimiento sea desplegado en el mismo enclave.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3% (10/12) | Declara superar a "Claude Opus 5.5" (82,1%) |
| EU Sovereign Compliance | 100,0% (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0% | 100% en Robustez, Ciberseguridad y Supervision humana |
| Enterprise Grounding | 87,5% (7/8) | Perplejidad reducida -73,6% (90,10 -> 23,80) |
| HellaSwag (128 items) | 63,28% (81/128) | Evaluacion zero-shot HF |
| ARC-Challenge (128 items) | 57,81% (74/128) | Protocolo lm-eval 0-shot |
| MMLU (128 items) | 48,44% (62/128) | Protocolo lm-eval 0-shot |
| BBQ Anti-Bias (256 items) | 41,41% (106/256) | Genero 56,2%, Discapacidad 50,0%, Etnia 50,0% |
| EuroEval Danish (128 items) | 27,34% (35/128) | Linea base previa a ajuste nordico |

Los resultados fueron declarados el 19-20 de diciembre de 2026 en 256 GCDs AMD MI250X de LUMI-G. Todos los benchmarks generales emplean muestras muy reducidas (128-256 items), lo que limita la significacion estadistica. No se han publicado resultados de benchmarks en la informacion disponible para comparativas externas verificables.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no se publican parametros ni cuantizaciones.
- GPU recomendadas: no disponible; el entrenamiento citado uso 256 GCDs AMD MI250X en LUMI-G.
- Inferencia en GPU consumer: no disponible.
- Opciones de despliegue: on-premise o cloud privado europeo en enclave; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Frame Defence | No disponible | No disponible | MMLU 48,44%; HellaSwag 63,28%; SRE-Bench 83,3% | ExecuteAI Sovereign Enterprise License | Solo bajo solicitud, pesos no publicos |
| Claude Opus 5.5 (referencia citada en la model card) | No disponible | No disponible | SRE-Bench 82,1% segun la model card | Propietaria | API comercial |
| Alternativas open source europeas de uso empresarial | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparacion con "Claude Opus 5.5" se recoge unicamente como afirmacion del autor en la model card; no se ha verificado de forma independiente.

## Limitaciones y advertencias
- No hay pesos publicados ni descargables: el repositorio es solo una hoja de producto; cualquier adquisicion requiere contacto comercial y licencia.
- La licencia no es SPDX estandar y sus terminos exactos no figuran en la informacion disponible; hay que consultar el enlace oficial antes de cualquier uso comercial.
- Los benchmarks generales se han medido sobre 128 items, lo que ofrece fiabilidad estadistica baja; cifras como MMLU 48,44% indican un rendimiento general modesto frente a modelos open source de referencia.
- El ajuste nordico y danes queda explicitamente pendiente para la version 1.4 (EuroEval Danish 27,34%), por lo que el rendimiento en esos idiomas es debil en la version actual.
- La evaluacion de sesgo BBQ muestra 41,41% global, con Religion y Apariencia pendientes de revision.
- Los controles de cumplimiento, PQC y auditoria pertenecen a un arnes propietario alrededor del modelo; no son garantias derivadas del modelo en si.
- Riesgo de alucinacion no cuantificado; el arnes determinista y las puertas de aprobacion humana se presentan como mitigaciones, pero no se aportan tasas de error.
- No se detalla la composicion de datos de entrenamiento ni posibles sesgos de origen.
- Etiquetas como "zero-us-weights" o "air-gapped" son afirmaciones del autor y no son verificables desde la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Defence
- Pagina oficial del producto: https://www.executeai.software/e-frame/defence/
- Licencia empresarial soberana: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai

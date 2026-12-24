# ExecuteAI-ApS/E-Frame-Industrial

## Resumen
E-Frame-Industrial es una "ficha de producto ejecutiva" alojada en Hugging Face por ExecuteAI ApS (Dinamarca) que describe una supuesta fundación de IA soberana europea orientada a manufactura, ERP, aseguramiento de calidad (QA) y licitaciones técnicas. Segun la model card, el modelo se apoya en "ExecuteAI-1 PRO" y se entrena en la infraestructura EuroHPC LUMI-G (Kajaani, Finlandia) sobre GPUs AMD MI250X, con 55.000 horas de GPU asignadas.

El repositorio no contiene pesos: el autor indica que es solo una referencia de verificación criptográfica y que los pesos permanecen en custodia europea (LUMI-O y archivo cifrado en Dinamarca). La propuesta se centra en el cumplimiento normativo europeo (AI Act, GDPR capítulo V, DORA, NIS2, CRA) y en controles post-cuánticos (FIPS 203/204).

Relevante para desarrolladores e investigadores porque plantea un modelo de distribución "soberano" sin pesos publicados, lo que condiciona por completo la evaluación técnica independiente. No se detallan arquitectura, número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), danes (da), sueco (sv), noruego (no), finlandes (fi) |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia "other", enlace: https://www.executeai.software/license/) |
| Formato de pesos | No disponible: no se publican pesos en Hugging Face ni en nubes bajo jurisdiccion estadounidense |

## Arquitectura y entrenamiento
La model card no especifica arquitectura (transformer, MoE, SSM ni hibrida), ni numero de tokens de entrenamiento, ni composicion del dataset. Indica que la pre-formacion se realiza sobre "autoritativos marcos estatutarios de la UE y los paises nordicos" en EuroHPC LUMI-G con 256 GCD AMD MI250X, bajo la asignacion `EHPC-AIF-2026FL01-1810` (trabajos Slurm `24629846`, `24635851`, `24637347`). No se menciona si hay RLHF o DPO.

El autor describe una arquitectura en tres capas: (1) fundacion en LUMI-G; (2) arnes deterministico de cumplimiento y confianza cero con registros inmutables WORM SHA3-384 (AI Act Art. 12), puertas de aprobacion humana (Art. 14), defensa frente a inyeccion indirecta de prompt y controles post-cuanticos NIST FIPS 203/204; y (3) capas de adaptacion empresarial entrenadas dentro de la infraestructura del cliente. Se menciona un "gatekeeper automatizado de cumplimiento" y un fingerprint SHA3-384 que se publicara al finalizar el entrenamiento (fecha indicada: 18 de diciembre de 2026). No se detalla ninguna innovacion algorítmica concreta (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Generacion de texto y sintesis de RFQ y pliegos de licitacion tecnicos (segun el autor).
- Asistencia en QA y procedimientos operativos estandar (SOP).
- Automatizacion gobernada de ERP y cadena de suministro.
- Llamadas deterministicas a motores de calculo empresarial aprobados via MCP/API.
- Cumplimiento normativo europeo como capacidad declarada: EU AI Act, GDPR cap. V, DORA, NIS2, CRA, ISO 9001/27001.
- Milla extra en seguridad: defensa frente a inyeccion indirecta de prompt, controles RBAC y preparacion para air-gap.
- Multilinguee limitado a en, da, sv, no y fi.
- No se declaran capacidades de vision, audio, tool calling generico, razonamiento multi-paso autonomo ni modo "thinking".

## Casos de uso
- Sintesis de respuestas a RFQ y pliegos de licitacion tecnicos: segun el autor, el modelo se orienta a redactar respuestas tecnicas manteniendo CAD, BOMs y propiedad intelectual dentro del perimetro del cliente. Adecuado si se confirman las metricas de "Enterprise Grounding" (87,5 % declarado).
- Asistencia en documentacion QA y SOP: generacion y revision de procedimientos operativos con registros auditables WORM SHA3-384, alineado con requisitos del AI Act Art. 12.
- Automatizacion gobernada de ERP: integracion via MCP/API con motores de calculo empresarial aprobados, con human-in-the-loop (Art. 14) para acciones criticas.
- Revision de cumplimiento regulatorio europeo: el modelo se declara capaz de asistir en evaluaciones de AI Act, GDPR, DORA y NIS2 (benchmark "EU Sovereign Compliance" 100 % declarado).
- Escenarios regulados con requisitos de residencia de datos estricta (sector publico, defensa, industria critica): despliegue on-premise o en enclave privado europeo sin llamadas a APIs externas ni telemetria.
- Entornos air-gapped: gracias a la entrega directa en enclave del cliente y los controles post-cuanticos (FIPS 203/204), seria candidato donde no se admite trafico saliente.
- Adaptacion a politicas corporativas: la capa 3 permite entrenar adaptadores locales con conocimiento interno y politicas dinamicas sin salir de la infraestructura del cliente.

Cada uno de estos casos depende de que el proveedor entregue efectivamente los pesos, cuyo acceso no esta disponible publicamente.

## Benchmarks y rendimiento

Los siguientes resultados los publica el autor en la model card; no se ha podido verificar de forma independiente dado que los pesos no son publicos. Las ejecuciones se declaran en LUMI-G (16-20 de diciembre de 2026, 256 GCD MI250X).

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12) | El autor lo compara con "Claude Opus 5.5" (82,1 %) |
| EU Sovereign Compliance | 100,0 % (8/8) | AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0 % | Robustez, ciberseguridad y supervision humana 100 % |
| Enterprise Grounding | 87,5 % (7/8) | Perplejidad -73,6 % (90,10 -> 23,80) |
| HellaSwag (128 items) | 63,28 % (81/128) | Evaluacion zero-shot oficial de Hugging Face |
| ARC-Challenge (128 items, 0-shot) | 57,81 % (74/128) | Protocolo lm-eval, 1 letra |
| MMLU (128 items, 0-shot) | 48,44 % (62/128) | Protocolo lm-eval, 1 letra |
| BBQ Anti-Bias (256 items, 0-shot) | 41,41 % (106/256) | Genero 56,2 %, discapacidad 50 %, etnicidad 50 % |
| EuroEval Danish (128 items, 0-shot) | 27,34 % (35/128) | Baseline previa al ajuste nordico (v1.4 pendiente) |

Observaciones: los tamanos de muestra son muy pequenos (128 items para MMLU/ARC/HellaSwag/EuroEval), lo que anade alta varianza; MMLU 48,44 % y ARC-Challenge 57,81 % quedan por debajo o cerca del azar en tareas de opcion multiple de 4 opciones.

## Requisitos de hardware
- VRAM para inferencia: no disponible (no se publican parametros ni pesos).
- GPU recomendadas: no disponible.
- Compatible con GPU de consumo: no disponible.
- Opciones de despliegue: el autor solo contempla entrega on-premise o enclave privado europeo (LUMI-G/LUMI-O y archivo cifrado en Dinamarca); no se menciona vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible.
- Para reproducir los benchmarks declarados el autor empleo 256 AMD MI250X GCD (LUMI-G); esa cifra no implica requisito de inferencia.

## Comparativa con modelos similares
No se dispone de datos verificables de modelos comparables de la misma categoria (fundaciones soberanas europeas con licencia propietaria y sin pesos publicos). El propio autor menciona "Claude Opus 5.5" (82,1 % en SRE-Bench) como referencia en su tabla, pero no como alternativa tecnica equivalente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Frame-Industrial | no disponible | no disponible | Solo benchmarks propios (ver seccion) | ExecuteAI Sovereign Enterprise License | Sin pesos publicos; solo ficha |
| Claude Opus 5.5 (referencia citada por el autor) | no disponible | no disponible | SRE-Bench 82,1 % | Propietaria | API gestionada |

## Limitaciones y advertencias
- No hay pesos descargables en Hugging Face ni en ninguna nube; el repositorio es unicamente una ficha de producto. No es posible verificar, replicar ni auditar de forma independiente los resultados declarados.
- La licencia es propietaria ("executeai-sovereign-enterprise-license") y no se han detallado condiciones de uso comercial en la informacion disponible; hay que consultar https://www.executeai.software/license/.
- El autor declara que el estado del modelo es "finalizando" (18-12-2026); el fingerprint SHA3-384 aun no esta publicado.
- Los benchmarks con 128 items son pequenos y ruidosos; resultados como MMLU 48,44 % o ARC-Challenge 57,81 % sugieren capacidades generales modestas o una evaluacion atipica.
- El benchmark de sesgo BBQAnti-Bias 41,41 % y las cifras de genero/etnicidad/religion (56,2 %, 50 %, 50 %) indican sesgos no resueltos; el autor declara ajuste para v1.4.
- EuroEval Danish 27,34 % es muy bajo; el autor reconoce que es un baseline previo al ajuste nordico, lo que limita el uso en danes hoy.
- Cobertura linguistica limitada a 5 idiomas (en, da, sv, no, fi); sin espanol.
- Riesgo de alucinacion no evaluado en la informacion disponible; las metricas de "Enterprise Grounding" (87,5 %) no sustituyen una evaluacion de fidelidad general.
- En la tabla de benchmarks se cita "Claude Opus 5.5" como referencia: ese nombre no concuerda con nomenclaturas publicas de Anthropic; conviene tratarlo con cautela.
- No se detalla arquitectura, tamano, contexto ni datos de entrenamiento, lo que impide dimensionar el despliegue en produccion.
- Los controles IA Act/GDPR/DORA/NIS2/CRA y las funciones post-cuanticas FIPS 203/204 se declaran, pero no se acompana evidencia verificable externa (por ejemplo, informes de auditoria o certificaciones).

## Enlaces
- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Industrial
- Pagina oficial del producto: https://www.executeai.software/e-frame/industrial/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub de ExecuteAI: https://hub.executeai.software
- Reserva de sesion tecnica: https://executeai.neetocal.com/meet-executeai
- Contacto: Steffen Kirkegaard (CEO, ExecuteAI ApS), steffen@executeai.software

# ExecuteAI-ApS/E-Frame-Government

## Resumen

E-Frame Government es la ficha de producto (no un repositorio de pesos) de un modelo fundacional orientado al sector publico europeo, desarrollado por ExecuteAI ApS (Dinamarca) y entrenado sobre la infraestructura de supercomputacion EuroHPC LUMI-G en Finlandia. El modelo se presenta como una solucion de IA soberana para administracion publica, con enfasis en cumplimiento normativo (EU AI Act, GDPR, DORA, NIS2, eIDAS 2), auditabilidad de expedientes administrativos y residencia estricta de datos en la UE.

La informacion disponible indica que el motor base es "ExecuteAI-1 PRO", una suite de modelos fundacionales europeos, sobre la que se construyen dos capas adicionales: un arnes determinista de cumplimiento (registros WORM con SHA3-384, puertas de aprobacion humana, defensa frente a inyeccion indirecta de prompts y controles criptograficos post-cuanticos NIST FIPS 203/204) y capas de adaptacion privadas entrenadas dentro de la infraestructura del cliente. El modelo soporta cinco idiomas (ingles, danes, sueco, noruego y finlandes) y se distribuye exclusivamente en modo on-premise o enclave privado europeo.

Es relevante ahora porque la entrada en vigor escalonada del EU AI Act y las exigencias de soberania de datos estan empujando a las administraciones publicas europeas a buscar alternativas a APIs de proveedores estadounidenses. Sin embargo, la ficha disponible no publica parametros, arquitectura ni resultados de benchmarks, por lo que la evaluacion tecnica independiente no es posible con los datos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor solo indica "ExecuteAI-1 PRO" como motor fundacional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria; enlace: https://www.executeai.software/license/) |
| Formato de pesos | no disponible (el autor declara que no se publican pesos en Hugging Face ni en ninguna nube bajo jurisdiccion estadounidense) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: no se indica si es un transformer denso, un MoE, un modelo hibrido ni sus dimensiones. El unico dato de entrenamiento es que el modelo se entreno en EuroHPC LUMI-G (Finlandia) con 55.000+ horas de GPU asignadas, sobre marcos estatutarios europeos y nordicos. No se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacada por el autor no es arquitectonica sino de gobernanza: una "arquitectura de propiedad soberana en tres capas". La capa 1 es el modelo fundacional entrenado en LUMI-G; la capa 2 es un arnes determinista de cumplimiento que impone registros de auditoria inmutables (SHA3-384, WORM), puertas de aprobacion humana segun el articulo 14 del EU AI Act, defensa frente a inyeccion indirecta de prompts (parametro k=1..15) y controles criptograficos post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA); la capa 3 son capas de adaptacion entrenadas dentro de la infraestructura del cliente. El autor menciona tambien llamadas deterministas MCP/API a motores de calculo empresariales aprobados, pero no detalla el mecanismo de integracion.

## Capacidades

- Generacion de texto y procesamiento de documentacion administrativa en cinco idiomas: ingles, danes, sueco, noruego y finlandes.
- Preparacion de expedientes de ciudadanos y evaluacion de licitaciones publicas, segun la descripcion del producto.
- Auditabilidad de actuaciones administrativas y acceso a informacion publica (FOI), con registros inmutables SHA3-384.
- Integracion con motores de calculo empresariales aprobados mediante llamadas deterministas MCP/API.
- Defensa frente a inyeccion indirecta de prompts (parametro k=1..15, segun el autor).
- Puertas de aprobacion humana (human-in-the-loop) conforme al articulo 14 del EU AI Act.
- Controles criptograficos post-cuanticos NIST FIPS 203 y FIPS 204, con RBAC estricto y preparacion para despliegue air-gap.
- No se documentan capacidades de vision, audio, razonamiento multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Preparacion de expedientes de ciudadanos en administracion publica: el modelo esta disenado para asistir en la tramitacion de casos con trazabilidad completa y registros WORM, lo que encaja con las obligaciones de auditabilidad del EU AI Act en servicios publicos de alto riesgo (Anexo III).
- Evaluacion de licitaciones publicas: la descripcion del producto menciona explicitamente la evaluacion de contratos publicos bajo la Directiva 2014/24/EU, con puertas de aprobacion humana para las decisiones finales.
- Atencion multilingue en administraciones nordicas: el soporte de danes, sueco, noruego y finlandes permite atender a ciudadanos en su lengua oficial dentro de un mismo despliegue, algo relevante en regiones con varias lenguas oficiales.
- Archivo inmutable de decisiones administrativas: los registros SHA3-384 WORM permiten conservar evidencia verificable de cada interaccion, util para inspecciones y recursos administrativos.
- Cumplimiento normativo en sector financiero y energetico bajo DORA y NIS2: el modelo declara cobertura de estos marcos, por lo que encaja en entornos regulados que exigen residencia de datos en la UE y controles de cadena de suministro.
- Despliegue en enclaves air-gapped de defensa o administracion central: la entrega on-premise sin telemetria ni llamadas a APIs externas permite operar en redes aisladas con requisitos de soberania estrictos.
- Adaptacion a conocimiento interno de cada organismo: la capa 3 permite entrenar adaptaciones con politicas corporativas y conocimiento interno dentro de la infraestructura del cliente, manteniendo la propiedad intelectual y la residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco publica el numero de parametros, por lo que no es posible contextualizar el rendimiento frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible. El entrenamiento se realizo en EuroHPC LUMI-G (GPU AMD MI250X), pero no se indican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el autor declara entrega exclusivamente on-premise o en enclave de nube privada europea, con preparacion para air-gap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| E-Frame Government | no disponible | no disponible | en, da, sv, no, fi | Propietaria (executeai-sovereign-enterprise-license) | No publicos; solo custodia en la UE |
| Modelos fundacionales abiertos europeos (p. ej. familia Mistral) | variable | variable | multilingue | Apache 2.0 o similar | Publicos en Hugging Face |
| Modelos abiertos nordicos (p. ej. familia Poro, Viking) | variable | variable | nordicos y en | Abiertas en su mayoria | Publicos en Hugging Face |

La comparacion es limitada porque E-Frame Government no publica parametros ni contexto. Frente a los modelos abiertos europeos y nordicos, su diferencia principal no es tecnica sino de gobernanza: residencia estricta en la UE, ausencia de pesos en jurisdiccion estadounidense y un arnes de cumplimiento regulatorio integrado. A cambio, no permite evaluacion independiente ni despliegue comunitario sin acuerdo comercial.

## Limitaciones y advertencias

- Ausencia total de datos tecnicos publicos: no hay parametros, arquitectura, contexto ni benchmarks, lo que impide verificar las afirmaciones del autor de forma independiente.
- Los pesos no estan disponibles en Hugging Face: el repositorio es solo una ficha de producto y referencia de verificacion criptografica. Cualquier uso real requiere contratacion con ExecuteAI ApS.
- La huella SHA3-384 de verificacion no estaba publicada en el momento de la consulta; el autor indica que se publicara al finalizar el entrenamiento.
- Licencia propietaria con terminos no detallados en la informacion disponible; hay que revisar https://www.executeai.software/license/ antes de cualquier uso comercial.
- Riesgo de alucinacion no evaluado: no hay datos publicos sobre tasas de error, calibracion ni comportamiento en dominios fuera de la administracion publica.
- Cobertura linguistica limitada a cinco idiomas (en, da, sv, no, fi); no se declara soporte de castellano ni de otras lenguas oficiales de la UE.
- Las afirmaciones de cumplimiento (EU AI Act, GDPR, DORA, NIS2, eIDAS 2) son declaraciones del proveedor; no se aporta certificacion de terceros en la informacion disponible.
- El estado del modelo es "finalizando entrenamiento" a fecha de la ultima actualizacion (18 de diciembre de 2026), por lo que no consta como producto disponible en produccion.
- Dependencia de un unico proveedor y de infraestructura europea concreta (LUMI-G/LUMI-O), lo que puede afectar a la portabilidad y a los planes de continuidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Government
- Pagina oficial del producto: https://www.executeai.software/e-frame/government/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto: Steffen Kirkegaard, CEO, ExecuteAI ApS (steffen@executeai.software)

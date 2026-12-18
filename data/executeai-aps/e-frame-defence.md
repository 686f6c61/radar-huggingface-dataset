# ExecuteAI-ApS/E-Frame-Defence

## Resumen

E-Frame Defence es un modelo de IA soberano europeo presentado por ExecuteAI ApS (Dinamarca), orientado a entornos air-gapped, defensa, inteligencia clasificada y cumplimiento normativo estricto (EU AI Act, GDPR, DORA, NIS2). Segun la model card, esta construido sobre el motor fundacional ExecuteAI-1 PRO, entrenado en la infraestructura EuroHPC LUMI-G/LUMI-O en Finlandia con 55.000+ horas de GPU asignadas, y disenado explicitamente para operar sin conectividad externa ni telemetria.

Es relevante ahora porque propone un modelo de custodia soberana en el que los pesos nunca se alojan en infraestructura bajo jurisdiccion estadounidense, evitando riesgos derivados del US CLOUD Act y de las transferencias internacionales de datos (Schrems II). El repositorio de Hugging Face actua unicamente como ficha de producto y referencia de verificacion criptografica: no contiene pesos, checkpoints ni binarios.

No obstante, la informacion disponible es muy limitada en terminos tecnicos: no se publican parametros, arquitectura concreta, longitud de contexto ni benchmarks, y el propio repositorio indica que el entrenamiento finalizaba el 18 de diciembre de 2026, por lo que el estado de produccion debe verificarse directamente con el proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional ExecuteAI-1 PRO; arquitectura interna no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), danes (da), sueco (sv), noruego (no), finlandes (fi) |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia propietaria "other") |
| Formato de pesos | No disponible (los pesos no se alojan en Hugging Face; custodia en EuroHPC LUMI-O y archivo cifrado en Dinamarca) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de tres capas. La capa 1 es un modelo fundacional entrenado por ExecuteAI sobre marcos estatutarios europeos y nordicos, ejecutado en EuroHPC LUMI-G (Finlandia) con 55.000+ horas de GPU. La capa 2 es un harness determinista de cumplimiento y confianza cero que aplica controles criptograficos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), registros de auditoria inmutables SHA3-384 WORM (articulo 12 del EU AI Act), puertas de aprobacion humana (articulo 14) y defensa frente a inyeccion indirecta de prompts adaptativa v2. La capa 3 son capas de adaptacion privadas entrenadas dentro de la infraestructura del cliente.

No se especifica la arquitectura interna del transformer (tipo, atencion, decodificacion especulativa, etc.), ni el numero de tokens de entrenamiento, ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se publican detalles sobre el proceso de alineamiento. La innovacion destacada es el modelo de custodia soberana y el harness de compliance, no una innovacion arquitectonica concreta.

## Capacidades

- Generacion de texto y sintesis de inteligencia clasificada en entornos air-gapped.
- Cumplimiento normativo integrado: EU AI Act (articulos 12 y 14), GDPR, DORA, NIS2, CMMC e ISO 27001 segun la model card.
- Seguridad post-cuantica con NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA).
- Defensa frente a inyeccion indirecta de prompts (Adaptive Indirect Prompt Injection v2, k=1..15).
- Llamadas deterministas a motores de calculo empresarial aprobados mediante MCP/API.
- Control de acceso basado en roles (RBAC) y preparacion para aislamiento hardware air-gap.
- Soporte multilingue en cinco idiomas: ingles, danes, sueco, noruego y finlandes.
- Human-in-the-loop con puertas de aprobacion humana obligatorias.
- No se mencionan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Sintesis de inteligencia clasificada en enclaves air-gapped: el modelo opera sin conectividad externa ni telemetria, lo que permite procesar documentos clasificados dentro de la infraestructura del cliente sin exposicion de datos.
- Logistica de flota y defensa: la capa de adaptacion privada permite entrenar sobre conocimiento interno del cliente manteniendo la residencia de datos al 100 %.
- Cumplimiento de contratacion publica de defensa: el harness de la capa 2 genera registros de auditoria inmutables SHA3-384 WORM, facilitando la trazabilidad exigida por el EU AI Act articulo 12.
- Infraestructura critica NIS2: despliegue on-premise con controles post-cuanticos FIPS 203/204 para proteger comunicaciones y firmas frente a amenazas futuras.
- Atencion a entidades financieras bajo DORA: el modelo puede integrarse en flujos con aprobacion humana obligatoria (articulo 14) y RBAC estricto.
- Entornos multilingues nordicos: cobertura de danes, sueco, noruego y finlandes para administraciones publicas y empresas de la region.
- Analisis de documentos regulatorios europeos: entrenado sobre marcos estatutarios de la UE y nordicos, adecuado para consultas sobre normativa interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica entrega exclusivamente on-premise o en enclave de nube privada europea, con cero llamadas a API externas y cero telemetria. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos tecnicos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con modelos de la misma categoria. La propuesta de valor de E-Frame Defence es la custodia soberana y el cumplimiento normativo, aspectos que no son comparables con modelos abiertos convencionales en terminos de parametros o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| E-Frame Defence | No disponible | No disponible | ExecuteAI Sovereign Enterprise License | Solo custodia EU (no en HF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no estan disponibles en Hugging Face ni en ninguna nube bajo jurisdiccion estadounidense; el repositorio es solo una ficha de producto y referencia de verificacion criptografica.
- No se publican parametros, arquitectura, contexto ni benchmarks, lo que impide una evaluacion tecnica independiente.
- La huella SHA3-384 de verificacion se publicaria "al completar" el entrenamiento (fecha indicada: 18 de diciembre de 2026), por lo que el estado de produccion debe confirmarse con el proveedor.
- La licencia es propietaria (ExecuteAI Sovereign Enterprise License) y las condiciones de uso comercial no se detallan en la informacion disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo incluye puertas de aprobacion humana y llamadas deterministas a motores de calculo, pero no se aportan metricas de fiabilidad.
- Cobertura linguistica limitada a cinco idiomas (ingles y nordicos); no se menciona espanol.
- El enfasis en "zero US weights" y cumplimiento normativo es una afirmacion del proveedor no verificada de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Defence
- Pagina oficial del producto: https://www.executeai.software/e-frame/defence/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Licensing & Trust Center: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai
- Contacto: steffen@executeai.software (Steffen Kirkegaard, CEO, ExecuteAI ApS)

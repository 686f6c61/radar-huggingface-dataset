# ExecuteAI-ApS/E-Frame-Health

## Resumen

E-Frame Health es la ficha de producto de un modelo fundacional de IA para el ambito sanitario, farmaceutico y de cumplimiento del Espacio Europeo de Datos Sanitarios (EHDS), desarrollado por ExecuteAI ApS (Dinamarca). El modelo se presenta como una suite soberana europea, con el motor fundacional ExecuteAI-1 PRO, entrenada en la infraestructura de supercomputacion EuroHPC LUMI-G (CSC, Finlandia) y custodiada exclusivamente en territorio de la UE.

El repositorio de Hugging Face no contiene pesos: es unicamente una hoja de producto ejecutiva y referencia de verificacion criptografica. Los pesos se entregan en entornos on-premise del cliente o en enclaves de nube privada europea, con el objetivo de cumplir GDPR (capitulo V, Schrems II), el Reglamento de IA de la UE (articulo 15), DORA, NIS2 y evitar la exposicion al CLOUD Act estadounidense.

El modelo se orienta a sintesis de documentacion clinica, verificacion de presentaciones regulatorias y flujos de investigacion dentro de perimetros hospitalarios o soberanos de la UE. No se publican parametros, arquitectura ni datos de entrenamiento concretos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, danes, sueco, noruego, finlandes |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria de ExecuteAI) |
| Formato de pesos | no disponible (los pesos no se alojan en Hugging Face) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo (transformer, MoE, hibrida u otra) en la informacion proporcionada. El autor indica que el motor fundacional es ExecuteAI-1 PRO, preentrenado en EuroHPC LUMI-G con 55.000+ horas de GPU asignadas, sobre marcos estatutarios autoritativos de la UE y los paises nordicos.

El sistema se describe en tres capas: (1) el modelo fundacional preentrenado en LUMI-G; (2) un arnes determinista de cumplimiento y confianza cero que aplica registros de auditoria inmutables SHA3-384 WORM (articulo 12 del Reglamento de IA), puertas de aprobacion humana (articulo 14), defensa frente a inyeccion indirecta de prompts adaptativa v2 (k=1..15), controles post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas MCP/API a motores de calculo empresariales aprobados; y (3) capas de adaptacion privadas del cliente, entrenadas dentro de su propia infraestructura.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de documentacion clinica dentro de perimetros hospitalarios o soberanos de la UE.
- Verificacion de presentaciones regulatorias y flujos de investigacion en ciencias de la vida.
- Cumplimiento normativo: EHDS, GDPR articulos 9 y capitulo V, EU MDR/IVDR, controles de alto riesgo del Reglamento de IA, ISO 13485.
- Controles de seguridad de confianza cero y post-cuanticos (NIST FIPS 203 y FIPS 204) con RBAC estricto y preparacion para air-gap.
- Llamadas deterministas MCP/API a motores de calculo empresariales aprobados.
- Registros de auditoria inmutables SHA3-384 WORM y puertas de aprobacion humana.
- Soporte multilingue en ingles, danes, sueco, noruego y finlandes.
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido mas alla de lo descrito.

## Casos de uso

- Sintesis de documentacion clinica en hospitales: el modelo genera resumenes y documentos clinicos dentro del perimetro del hospital, sin transferir datos de pacientes fuera de la infraestructura, lo que encaja con GDPR articulo 9 y el EHDS.
- Verificacion de presentaciones regulatorias farmaceuticas: revision y comprobacion de expedientes regulatorios (MDR/IVDR) con registros de auditoria inmutables SHA3-384 que facilitan la trazabilidad exigida por el Reglamento de IA.
- Flujos de investigacion en ciencias de la vida: analisis y redaccion de documentacion de investigacion en entornos air-gap o de nube privada europea, manteniendo la residencia de datos en la UE.
- Cumplimiento DORA y NIS2 en entidades financieras y sanitarias: el arnes de cumplimiento y los controles post-cuanticos permiten desplegar el modelo en entornos regulados con requisitos de integridad de cadena de suministro.
- Despliegue on-premise en entornos sanitarios con requisitos de soberania: entrega directa de pesos en enclaves del cliente, sin llamadas API externas ni telemetria, adecuado para organizaciones sujetas a restricciones de transferencia internacional.
- Adaptacion empresarial privada: la capa 3 permite entrenar capas de adaptacion con conocimiento interno y politicas corporativas dentro de la infraestructura del cliente, preservando la propiedad intelectual y la residencia de datos.
- Atencion multilingue en paises nordicos: cobertura de ingles, danes, sueco, noruego y finlandes para documentacion clinica y regulatoria en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en enclave de nube privada europea; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Infraestructura de entrenamiento: EuroHPC LUMI-G / LUMI-O (CSC, Finlandia), con 55.000+ horas de GPU.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo, por lo que no es posible establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa de la misma categoria (IA sanitaria con enfasis en soberania y cumplimiento europeo):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| E-Frame Health (ExecuteAI) | no disponible | no disponible | propietaria (executeai-sovereign-enterprise-license) | solo on-premise en la UE; no alojados en Hugging Face |
| Alternativas de IA sanitaria open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni checkpoints: es solo una hoja de producto y referencia de verificacion criptografica. No es posible descargar ni evaluar el modelo directamente.
- No se publican parametros, arquitectura, longitud de contexto ni cuantizaciones, lo que impide estimar requisitos de hardware y rendimiento.
- La huella de verificacion SHA3-384 se indica como pendiente de publicacion al cierre del entrenamiento; la informacion disponible no confirma su publicacion efectiva.
- La licencia es propietaria (executeai-sovereign-enterprise-license); el uso comercial requiere acceso a traves de ExecuteAI Hub y aceptacion de los terminos de la licencia.
- El acceso se gestiona mediante contacto comercial y briefing de seguridad, no mediante descarga abierta.
- Riesgo de alucinacion en documentacion clinica y regulatoria: no se aportan datos de evaluacion que lo cuantifiquen; el arnes de cumplimiento incluye puertas de aprobacion humana, pero no se detallan metricas.
- Cobertura linguistica limitada a cinco idiomas (ingles, danes, sueco, noruego y finlandes); no se menciona soporte de castellano.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes en la informacion disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Health
- Pagina oficial del producto: https://www.executeai.software/e-frame/health/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai

# ExecuteAI-ApS/ExecuteAI-1-PRO

## Resumen

ExecuteAI-1 PRO es un modelo fundacional empresarial presentado por la empresa danesa ExecuteAI ApS como una "suite soberana europea" orientada a entornos regulados. Segun la model card, el modelo se ha entrenado en la infraestructura de supercomputacion europea EuroHPC LUMI-G (Finlandia) con mas de 55.000 horas de GPU asignadas, y su proposito declarado es ofrecer una alternativa a modelos de proveedores estadounidenses para empresas sujetas a normativa europea como el Reglamento de IA de la UE, el RGPD, DORA o NIS2.

El punto mas destacable de la ficha es que el repositorio de Hugging Face no contiene los pesos del modelo: segun el propio autor, se trata unicamente de una hoja de producto ejecutiva y una referencia de verificacion criptografica. Los pesos permanecen en custodia soberana europea (LUMI-O en Finlandia y un archivo cifrado en Dinamarca) y se entregan directamente en despliegues on-premise o en nubes privadas de la UE. No se publican datos de arquitectura, numero de parametros, longitud de contexto ni resultados de benchmarks.

La relevancia actual del modelo reside en su propuesta de cumplimiento normativo y seguridad (defensa frente a inyeccion indirecta de prompts, controles criptograficos post-cuanticos NIST FIPS 203/204 y trazas de auditoria WORM con SHA3-384), mas que en caracteristicas tecnicas verificables, que no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), danes (da), sueco (sv), noruego (no), finlandes (fi) |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia propietaria "other") |
| Formato de pesos | no disponible (los pesos no se alojan en Hugging Face) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo (transformer, MoE, hibrida u otra), ni el numero de parametros, ni la composicion del dataset de entrenamiento. Lo unico que se indica es que el preentrenamiento se realizo en EuroHPC LUMI-G, con una asignacion declarada de mas de 55.000 horas de GPU, y que el modelo se ha entrenado sobre "marcos estatutarios autoritativos de la UE y nordicos".

El autor describe una arquitectura de propiedad en tres capas: una capa fundacional preentrenada en LUMI-G; una capa intermedia de cumplimiento determinista y confianza cero que aplica trazas de auditoria inmutables SHA3-384 tipo WORM (articulo 12 del Reglamento de IA de la UE), puertas de aprobacion humana (articulo 14), defensa frente a inyeccion indirecta de prompts adaptativa v2 con valores de k de 1 a 15, controles post-cuanticos NIST FIPS 203/204 y llamadas deterministas MCP/API a motores de calculo empresariales aprobados; y una tercera capa de adaptacion privada entrenada dentro de la infraestructura del cliente. No se detalla si hubo RLHF, DPO u otras tecnicas de alineacion, ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, danes, sueco, noruego y finlandes, segun los idiomas declarados en la model card.
- Razonamiento y cumplimiento normativo orientado a marcos europeos (Reglamento de IA de la UE, RGPD, DORA, NIS2, SOC 2 Type II).
- Defensa frente a inyeccion indirecta de prompts (Adaptive IPI v2, k de 1 a 15).
- Trazas de auditoria inmutables con SHA3-384 en formato WORM.
- Puertas de aprobacion humana deterministas para acciones sensibles.
- Integracion mediante llamadas deterministas MCP/API a motores de calculo empresariales aprobados.
- Controles criptograficos post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA).
- Soporte declarado de RBAC estricto y preparacion para despliegue en entornos aislados (air-gap).
- Capas de adaptacion privadas entrenables dentro de la infraestructura del cliente.
- No se declaran capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Cumplimiento normativo en banca y seguros: el modelo puede integrarse en flujos de decision sujetos a DORA y al Reglamento de IA de la UE, con trazas de auditoria WORM SHA3-384 que permiten reconstruir cada decision para inspectores y reguladores.
- Atencion al cliente en administraciones publicas nordicas: los idiomas declarados (danes, sueco, noruego, finlandes e ingles) permiten desplegar asistentes multilingues en entornos on-premise sin enviar datos a APIs externas, cumpliendo el capitulo V del RGPD.
- Revision documental en entornos sanitarios o legales: el despliegue en air-gap y la ausencia de telemetria permiten procesar documentos sensibles dentro de la infraestructura del cliente, con aprobacion humana obligatoria antes de acciones irreversibles.
- Automatizacion de calculos empresariales regulados: mediante llamadas deterministas MCP/API a motores de calculo aprobados, el modelo puede orquestar calculos financieros o fiscales sin que el LLM invente cifras.
- Defensa frente a inyeccion de prompts en agentes empresariales: la capa Adaptive IPI v2 (k de 1 a 15) esta pensada para agentes que consumen contenido externo (correos, documentos, paginas web) y necesitan mitigar ataques de inyeccion indirecta.
- Adaptacion corporativa con propiedad intelectual propia: la capa 3 permite entrenar adaptaciones privadas sobre conocimiento interno y politicas dinamicas de la empresa dentro de su propia infraestructura, manteniendo la residencia y propiedad de los datos.
- Preparacion post-cuantica en infraestructura critica: los controles NIST FIPS 203/204 permiten desplegar el modelo en organizaciones que exigen migracion criptografica resistente a computacion cuantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni formatos de cuantizacion).
- GPU recomendadas: no disponible. El entrenamiento se realizo en EuroHPC LUMI-G (GPU AMD MI250X), pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica entrega on-premise o en nube privada de la UE, con preparacion para air-gap. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| ExecuteAI-1 PRO | no disponible | no disponible | ExecuteAI Sovereign Enterprise License (propietaria) | No publicos; custodia europea y entrega on-premise |
| Llama 3.1 70B | 70B | 128K | Llama Community License | Publicos en Hugging Face |
| Mistral Large 2 | 123B | 128K | Mistral Research/Commercial | Pesos bajo solicitud |
| Qwen 2.5 72B | 72B | 128K | Apache 2.0 (segun variante) | Publicos en Hugging Face |

La comparativa es aproximada: ExecuteAI-1 PRO no publica parametros ni contexto, por lo que no es posible establecer una comparacion tecnica directa con alternativas de la misma categoria. La diferencia principal es de modelo de distribucion y cumplimiento normativo, no de especificaciones verificables.

## Limitaciones y advertencias

- No hay pesos descargables en Hugging Face: el repositorio es solo una hoja de producto y referencia de verificacion criptografica. La evaluacion independiente del modelo no es posible con la informacion publicada.
- No se publican arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.
- La huella de verificacion SHA3-384 no estaba publicada en el momento de redactar esta ficha; la model card indica que se publicara al completar el entrenamiento.
- La licencia es propietaria y especifica para empresas; las condiciones de uso comercial, redistribucion y auditoria deben consultarse en el enlace oficial de licencia.
- El soporte linguistico se limita a cinco idiomas (ingles, danes, sueco, noruego y finlandes); no se declara espanol ni otros idiomas de la UE.
- Riesgo de alucinacion: no se aportan datos de evaluacion; en un modelo sin benchmarks publicos el riesgo no puede acotarse.
- Las afirmaciones de cumplimiento (Reglamento de IA de la UE, DORA, NIS2, SOC 2 Type II) son declaraciones del proveedor y no se acompanan de certificaciones o auditorias verificables en la informacion disponible.
- El acceso requiere contacto comercial con el proveedor; no hay API publica ni descarga directa.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ExecuteAI-ApS/ExecuteAI-1-PRO
- Pagina oficial del producto: https://www.executeai.software/e-frame/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub de ExecuteAI: https://hub.executeai.software
- Reserva de briefing: https://executeai.neetocal.com/meet-executeai
- Contacto: steffen@executeai.software

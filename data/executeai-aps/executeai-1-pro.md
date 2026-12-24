# ExecuteAI-ApS/ExecuteAI-1-PRO

## Resumen

ExecuteAI-1 PRO es una "suite de modelos fundacionales soberanos europeos" comercializada por ExecuteAI ApS (Dinamarca) y presentada como entrenada en la infraestructura EuroHPC LUMI-G (Finlandia). El modelo se posiciona para empresas reguladas de la UE, con enfasis en cumplimiento normativo (EU AI Act, GDPR, DORA, NIS2), custodia soberana de pesos y controles criptograficos post-cuanticos. No se publican datos de arquitectura, numero de parametros ni longitud de contexto en la informacion disponible.

El repositorio de Hugging Face no contiene pesos: la model card lo describe explicitamente como una "ficha de producto ejecutiva y referencia de verificacion criptografica", con los pesos alojados exclusivamente en infraestructura europea (LUMI-G/LUMI-O y custodia en Dinamarca) y entregados en despliegues on-premise. La licencia es propietaria (`executeai-sovereign-enterprise-license`).

Su relevancia actual es principalmente comercial y regulatoria: propone una alternativa de IA "sin pesos en jurisdiccion estadounidense" frente a modelos de proveedores US, con una capa de cumplimiento determinista y adaptacion privada por cliente. Los datos tecnicos verificables son escasos y proceden casi por completo de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, danes, sueco, noruego, finlandes |
| Licencia | ExecuteAI Sovereign Enterprise License (propietaria, `other`) |
| Formato de pesos | No disponible (los pesos no se publican en Hugging Face) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo (transformer, MoE, hibrido u otra), el numero de parametros ni la composicion del dataset. Lo unico que se indica es que el preentrenamiento se realizo en EuroHPC LUMI-G (Finlandia) con una asignacion de 55.000+ horas de GPU, sobre "marcos estatutarios autoritativos de la UE y nordicos", y que los benchmarks se ejecutaron en 256 GCD AMD MI250X (empleando las gasto-slurm `24629846`, `24635851` y `24637347`).

Como innovaciones tecnicas, la model card describe una arquitectura de tres capas: (1) el modelo fundacional preentrenado en LUMI-G; (2) un "harness" determinista de cumplimiento con registros de auditoria inmutables SHA3-384 (WORM), puertas de aprobacion humana (Art. 14), defensa frente a inyeccion indirecta de prompts ("Adaptive Indirect Prompt Injection v2", k=1..15), controles post-cuanticos NIST FIPS 203/204 y llamadas MCP/API deterministas a motores de calculo aprobados; y (3) capas de adaptacion privadas entrenadas en la infraestructura del cliente. No se especifica si hubo RLHF, DPO u otro metodo de alineamiento.

## Capacidades

- Generacion de texto y respuestas en ingles, danes, sueco, noruego y finlandes.
- Enfoque declarado en cumplimiento normativo europeo (EU AI Act, GDPR, DORA, NIS2) con guardrails deterministas y trazabilidad de auditoria.
- Soporte de llamadas deterministas MCP/API a motores de calculo empresariales aprobados (segun la model card).
- Controles de seguridad post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA) con RBAC estricto.
- Defensa frente a inyeccion indirecta de prompts ("Adaptive Indirect Prompt Injection v2", k=1..15).
- Adaptacion privada por cliente (Internal Business Knowledge y politicas corporativas dinamicas) entrenada en la infraestructura del cliente.
- Preparacion para entornos air-gap y despliegue on-premise o cloud privada europea.
- No se detalla soporte de tool calling generico, razonamiento multi-paso, vision, audio ni modo "thinking".

## Casos de uso

- Cumplimiento normativo automatizado en banca y seguros: el modelo puede usarse como capa de generacion con guardrails deterministas y registros WORM SHA3-384 para trazabilidad ante auditores bajo EU AI Act y DORA; encaja en entornos donde el despliegue on-premise es requisito.
- Atencion al cliente en mercados nordicos: cobertura de danes, sueco, noruego, finlandes e ingles permite atender usuarios en su idioma en empresas con obligaciones de residencia de datos en la UE.
- Onboarding y consulta de politicas corporativas internas: la capa de adaptacion privada (Layer 3) entrenada con conocimiento interno de la empresa permite responder sobre procedimientos y politicas sin exponer datos fuera de la infraestructura del cliente.
- Analisis de documentos regulatorios en el sector publico europeo: el enfoque en marcos legales UE/nordicos y la ausencia de llamadas a APIs extranjeras lo hace adecuado para administraciones con requisitos estrictos de soberania.
- Despliegues air-gapped en defensa o infraestructuras criticas: la preparacion para entornos aislados y la verificación criptografica de cadena de suministro permiten operar en instalaciones sin conexion a internet ni proveedores externos.
- Evaluacion de seguridad frente a inyeccion de prompts: la defensa Adaptive IPI v2 y las metricas de SRE-Bench publicadas permiten usar el modelo como referencia en pruebas de red-teaming corporativo.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no son verificables con pesos publicos.

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12) | La model card lo compara con "Claude Opus 5.5" (82,1 %); no verificable |
| EU Sovereign Compliance | 100,0 % (8/8) | EU AI Act, GDPR, DORA, NIS2; metrica propia |
| COMPL-AI EU 6-Pillars | 75,0 % | 100 % en Robustness, Cyber y Human Oversight |
| Enterprise Grounding | 87,5 % (7/8) | Reduccion de perplejidad del 73,6 % (90,10 -> 23,80) |
| HellaSwag (128 items, 0-shot) | 63,28 % (81/128) | Evaluacion estandar HF |
| ARC-Challenge (128 items, 0-shot) | 57,81 % (74/128) | Protocolo lm-eval |
| MMLU (128 items, 0-shot) | 48,44 % (62/128) | Protocolo lm-eval |
| BBQ Anti-Bias (256 items, 0-shot) | 41,41 % (106/256) | Genero 56,2 %, Discapacidad 50,0 %, Etnia 50,0 % |
| EuroEval Danish (128 items, 0-shot) | 27,34 % (35/128) | Baseline previo al ajuste nordico |

Nota: los resultados en HellaSwag, ARC-Challenge, MMLU y EuroEval Danish con 128 items y 0-shot son evaluaciones muy reducidas y no equivalen a los valores estandar de esos benchmarks publicados por otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamano del modelo no publicado).
- GPU de entrenamiento: 256 AMD MI250X GCD en EuroHPC LUMI-G (Finlandia).
- GPU recomendadas para inferencia: no disponible; la model card menciona despliegue on-premise o cloud privada UE en "enclaves" cliente.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: on-premise o cloud privada europea; no se mencionan vLLM, llama.cpp, Ollama ni TGI y los pesos no estan disponibles para descarga.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| ExecuteAI-1 PRO | No disponible | No disponible | Propietaria (Sovereign Enterprise License) | No (solo custodia UE) |
| Modelos open source de la UE (p. ej. familias Mistral, EuroLLM) | No disponible en esta ficha | No disponible en esta ficha | Generalmente abiertas (Apache 2.0 o similar) | Si, descargables |
| GPT-4 / Claude (proveedores US) | No disponible | No disponible | Comercial SaaS | No |

La comparativa directa no es posible: la model card compara SRE-Bench con "Claude Opus 5.5" (82,1 %) pero no aporta datos de arquitectura ni de contexto. No hay informacion suficiente en la fuente para alinear el modelo con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No se publican pesos, arquitectura, parametros ni contexto: no es posible evaluar el modelo de forma independiente.
- Las etiquetas de "evaluaciones verificadas" en SRE-Bench, COMPL-AI y Enterprise Grounding son metricas definidas por el propio autor y no se pueden reproducir.
- Los resultados en benchmarks publicos (MMLU 48,44 %, ARC-Challenge 57,81 %, EuroEval Danish 27,34 %) son bajos y se calcularon sobre 128 items en 0-shot, por lo que tienen alta varianza y no representan el rendimiento estandar.
- La model card admite que el soporte nordico/danes esta pendiente de ajuste en v1.4, lo que sugiere cobertura limitada en esos idiomas.
- Licencia propietaria: implica negociacion comercial y restricciones de uso; revisar el enlace de licencia antes de cualquier despliegue.
- La referencia a "Claude Opus 5.5" y a benchmarks como SRE-Bench no tienen multiples fuentes independientes; deben tratarse como observaciones del vendedor.
- El repositorio de Hugging Face no contiene artefactos descargables; cualquier evaluacion practica requiere contacto comercial con ExecuteAI ApS.
- El pipeline de Hugging Face figura como "no disponible", por lo que no hay demo ni inferencia directa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExecuteAI-ApS/ExecuteAI-1-PRO
- Licencia: https://www.executeai.software/license/
- Pagina del producto E-Frame: https://www.executeai.software/e-frame/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub de acceso (registro): https://hub.executeai.software
- Contacto comercial: https://executeai.neetocal.com/meet-executeai

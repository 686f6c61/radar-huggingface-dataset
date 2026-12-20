# heartandkarma/prior-auth-triage-1.5b-GGUF

## Resumen

prior-auth-triage-1.5b-GGUF es un ajuste fino mediante LoRA de Qwen2.5-1.5B-Instruct, desarrollado por heartandkarma, que convierte un caso sintetico de autorizacion previa (prior authorization) de seguros medicos estadounidenses en un unico objeto JSON estricto con cuatro campos: veredicto, criterios faltantes, citas de politica CMS (NCD/LCD) y bandera de seguridad del paciente. El objetivo es ofrecer una linea base pequena, local y con esquema bloqueado para pipelines de triaje de autorizacion previa, ejecutable en CPU mediante llama.cpp u Ollama.

El modelo se distribuye en cuantizaciones GGUF Q4_K_M (aproximadamente 986 MB) y Q8_0 (aproximadamente 1646,6 MB), con 1.543.714.304 parametros en los metadatos del Hub. La licencia es Apache-2.0 tanto para los pesos base, el adaptador como los datos. Esta entrenado exclusivamente con casos 100 % sinteticos generados por LLM y revisados mediante consenso ciego de dos modelos, por lo que el propio autor lo describe como artefacto de evaluacion y prototipado, no como dispositivo medico ni herramienta para decisiones de cobertura en produccion.

Su relevancia actual radica en que la automatizacion de autorizaciones previas es uno de los flujos administrativos con mayor friccion en el sistema sanitario estadounidense, y la mayoria del tooling publico disponible consiste en modelos generales grandes sin disciplina de esquema o en APIs cerradas. Este modelo propone una alternativa pequena, offline y puntuable contra un benchmark publico de 200 casos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (aproximadamente 986,0 MB), Q8_0 (aproximadamente 1646,6 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct y aplica un ajuste fino LoRA para una tarea de generacion de texto estructurada: dado un caso sintetico de autorizacion previa, producir un JSON estricto con los campos `verdict` (valores posibles: `approve`, `deny_medical_necessity`, `pend_missing_docs`, `appeal_overturn`), `missing_criteria` (hasta 3 criterios de politica incumplidos), `cms_policy_citations` (identificadores NCD/LCD suministrados en el caso) y `patient_safety_flag` (verdadero cuando denegar o retrasar la solicitud implica riesgo para el paciente, por via de urgencia, contraindicacion documentada o excepcion de terapia escalonada).

Los datos de entrenamiento son 100 % sinteticos, generados por LLM y verificados mediante consenso ciego de dos modelos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor advierte explicitamente que los objetivos de entrenamiento son sinteticos, por lo que cualquier metrica refleja el techo del generador y no la precision en el mundo real. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con salida JSON estricta y esquema fijo de cuatro campos para triaje de autorizacion previa.
- Clasificacion en cuatro clases de veredicto: aprobacion, denegacion por necesidad medica, pendiente por documentacion faltante y revocacion por apelacion.
- Identificacion de hasta tres criterios de politica incumplidos.
- Extraccion de citas de politica CMS (NCD/LCD) a partir de los identificadores suministrados en el caso.
- Marcado de seguridad del paciente (`patient_safety_flag`) para vias de urgencia, contraindicaciones o excepciones de terapia escalonada.
- Ejecucion local en CPU mediante llama.cpp y Ollama.
- Capacidad multilingue: limitada a ingles (`en`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de pipelines de triaje de autorizacion previa: el modelo transforma cada caso sintetico en un JSON con veredicto y citas de politica, lo que permite construir y probar el flujo completo de orquestacion sin depender de APIs cerradas.
- Arneses de evaluacion y puertas de CI: al producir salida JSON estricta y determinista con decodificacion greedy, puede integrarse en tests automatizados que verifiquen que un cambio en el pipeline no rompe el esquema ni el veredicto esperado sobre los 200 casos publicados.
- Generacion de datos etiquetados para entrenamiento: el modelo puede servir como etiquetador preliminar de casos sinteticos adicionales, siempre que se revise su salida, para ampliar corpus de autorizacion previa.
- Demostraciones offline en entornos sanitarios restringidos: al caber en CPU y no requerir conexion a internet, permite ensenar el flujo de triaje en entornos con politicas de datos estrictas sin exponer informacion real.
- Analisis comparativo de modelos pequenos: forma parte de una suite de trece auditores GGUF de 1.5B (base frente a ajustado) puntuados fila a fila en el 13-Model Arena, lo que facilita comparar el efecto del ajuste fino en una tarea concreta.
- Clasificacion rapida de documentos de reclamaciones: en un pipeline de preprocesado, puede asignar un veredicto preliminar y una bandera de seguridad a cada solicitud para priorizar la revision humana, dado su bajo coste de inferencia en Q4_K_M.
- Integracion via servidor MCP: el registro de solo lectura `org.amberprotocol/eval-bench` permite a clientes MCP consultar los resultados del benchmark asociado, util para agentes que necesiten verificar metricas antes de desplegar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Dataset |
|---|---|---|
| Exact verdict accuracy | 0,99 | PriorAuthBench held-out 200 (zero-leakage) |
| Verdict macro-F1 | 0,99 | PriorAuthBench held-out 200 (zero-leakage) |

Advertencia del propio autor: no se publica ninguna cifra de precision para este checkpoint concreto; los objetivos de entrenamiento son sinteticos, por lo que cualquier puntuacion refleja el techo del generador y no la precision en el mundo real. Las cifras de referencia del benchmark insignia (90,0 % de veredicto exacto frente a 42,7 % sin ajuste, macro-F1 de 88,7 y 13/13 dominios sobre 2600 filas retenidas) se publican en `amber-enterprise-auditor-3b-GGUF`, no en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M y aproximadamente 1,7 GB en Q8_0, segun los tamanos de fichero publicados.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU con llama.cpp u Ollama, por lo que cualquier GPU consumer con al menos 2 GB de VRAM puede alojarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prior-auth-triage-1.5b-GGUF | 1,54B | no disponible | 0,99 accuracy / 0,99 macro-F1 (declarado, no verificado) | apache-2.0 | GGUF en Hugging Face |
| amber-enterprise-auditor-3b-GGUF | no disponible (3B por nombre) | no disponible | 90,0 % veredicto exacto, macro-F1 88,7, 13/13 dominios (2600 filas retenidas) | no disponible | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | 42,7 % veredicto exacto sin ajuste (segun la model card) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con casos 100 % sinteticos: nunca ha visto un registro de paciente real, un PDF de politica de aseguradora real ni una carta de denegacion real.
- No es un dispositivo medico ni asesoramiento clinico; no debe usarse para gestion de utilizacion en vivo ni para decisiones de cobertura.
- Toda salida debe tratarse como texto no verificado; requiere revision por un revisor clinico licenciado o el programa de cumplimiento correspondiente.
- Riesgo de alucinacion en citas de politica y criterios faltantes, agravado por el entrenamiento sintetico.
- Sesgos conocidos: no disponibles.
- Limitacion de idioma: solo ingles (`en`).
- Restricciones de licencia: pesos, adaptador y datos son Apache-2.0; sin embargo, los casos etiquetados retenidos, el grader determinista y el desglose por veredicto se venden por separado (59 USD en USDC), por lo que los pesos gratuitos no permiten medir la precision de riesgo de denegacion.
- Caveat de produccion: el propio autor indica que no se publica cifra de precision para este checkpoint y recomienda re-ejecutarlo sobre documentos propios anonimizados antes de confiar en el.
- La model card incluye contenido promocional y de pago (checkout en USDC, bundles de evaluacion) que no forma parte de las capacidades tecnicas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/prior-auth-triage-1.5b-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/heartandkarma/prior-auth-claims-eval-200-sample
- Arena de benchmark 13 modelos: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- API pay-per-request: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Bundle de evaluacion (pago): https://amberprotocol.org/pay/pack-prior-auth-eval
- Mega-bundle de evaluacion (pago): https://amberprotocol.org/pay/eval-mega-bundle-199

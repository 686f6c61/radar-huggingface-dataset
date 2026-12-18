# hirundo-io/activationguard-qwen4-35b-a3b-cyber

## Resumen

ActivationGuard Qwen4 35B A3B Cyber es un modelo derivado de Qwen/Qwen4-35B-A3B desarrollado por hirundo-io, orientado a funciones de guardrail de seguridad en el ambito de ciberseguridad. Se trata de un fine-tune del modelo base Qwen4-35B-A3B, que por su nomenclatura corresponde a una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, aunque la model card publica no detalla estas cifras. El modelo se distribuye bajo acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones de la licencia `hirundo-activationguard-guard-license` antes de la descarga.

El interes de este lanzamiento radica en la combinacion de un modelo base de gran escala con una capa de "activation guard" especifica para dominios de ciberseguridad, un patron emergente para construir sistemas de moderacion y filtrado de contenido malicioso (phishing, malware, ingenieria social, explotacion) en pipelines de produccion. La integracion declarada con vLLM sugiere que el modelo esta pensado para servir como componente de inferencia de baja latencia dentro de arquitecturas de guardrail en linea.

No obstante, la informacion publica disponible es muy limitada: el repositorio figura con 0 GB de tamano, 0 descargas y 0 likes, no se especifican idiomas soportados ni pipeline, y la model card no aporta detalles sobre datos de entrenamiento, benchmarks ni cuantizaciones. Cualquier evaluacion debe considerarse preliminar hasta que el autor publique documentacion tecnica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B, presumiblemente transformer MoE) |
| Parametros totales | no disponible (denominacion del base: 35B) |
| Parametros activos | no disponible (denominacion del base: A3B, ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (acceso restringido) |
| Formato de pesos | no disponible (repo con 0 GB publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Por la nomenclatura del modelo base (Qwen4-35B-A3B) cabe inferir una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pero se trata de una inferencia basada en el nombre y no de un dato confirmado por el autor.

Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre el mecanismo concreto de "activation guard" (posiblemente intervencion sobre activaciones internas o cabezas de clasificacion adicionales para detectar contenido malicioso). La unica pista tecnica es la etiqueta `vllm`, que indica compatibilidad declarada con el motor de inferencia vLLM.

## Capacidades

- Clasificacion o filtrado de contenido relacionado con ciberseguridad (guardrail), segun la denominacion `cyber` y `guardrail` del modelo.
- Generacion de texto heredada del modelo base Qwen4-35B-A3B (capacidades concretas no documentadas).
- Integracion con vLLM para despliegue en servidor de inferencia.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Moderacion de contenido en plataformas de bug bounty y foros de seguridad: el modelo podria actuar como filtro previo para detectar solicitudes de explotacion, payloads de malware o instrucciones de ataque antes de que lleguen a un LLM generalista o a un revisor humano.
- Guardrail en pipelines de agentes autonomos: integrado via vLLM, puede evaluar las salidas de un agente antes de ejecutar acciones sensibles (comandos shell, peticiones HTTP, modificaciones de ficheros) y bloquear aquellas con indicios de uso malicioso.
- Filtrado de correo y mensajeria corporativa: clasificacion de intentos de phishing, ingenieria social o exfiltracion de credenciales en bandejas de entrada empresariales, con latencia baja gracias al despliegue en vLLM.
- Proteccion de APIs de generacion de codigo: interceptar sugerencias de codigo que contengan backdoors, ofuscacion maliciosa o tecnicas de evasion antes de mostrarlas al desarrollador.
- Analisis de logs y alertas SOC: uso como capa de triaje para priorizar incidentes y descartar falsos positivos en flujos de deteccion, siempre que se valide su precision con datos propios.
- Cumplimiento normativo y auditoria: registro de decisiones de bloqueo en entornos regulados donde se exige trazabilidad de las politicas de moderacion aplicadas a contenido generado por IA.
- Evaluacion de red teaming: uso como juez automatico para puntuar la peligrosidad de prompts y respuestas en ejercicios de seguridad ofensiva controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa para un modelo MoE de 35B totales y ~3B activos, la inferencia en precision bf16 requeriria del orden de 70 GB de VRAM (pesos completos), mientras que cuantizaciones de 8 bits o 4 bits reducirian el requisito a ~35 GB y ~18-20 GB respectivamente; estos calculos son estimaciones basadas en el tamano nominal y no en datos confirmados del autor.
- GPU recomendadas: no disponible. Por tamano, un despliegue en bf16 encajaria en A100 80GB, H100 80GB o H200; en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) si el formato de pesos lo permite.
- Cabe en GPU consumer: no confirmado; potencialmente en RTX 4090 o RTX 5090 con cuantizacion agresiva, sujeto a que el autor publique pesos en formatos compatibles (GGUF, AWQ, GPTQ).
- Opciones de despliegue: vLLM (declarado en las etiquetas). Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hirundo-io/activationguard-qwen4-35b-a3b-cyber | no disponible (base 35B/A3B) | no disponible | hirundo-activationguard-guard-license (gated) | Restringida, requiere aceptar condiciones |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (segun denominacion) | no disponible | no disponible | Publico en Hugging Face |
| Llama Guard (familia de guardrails de Meta) | 8B / 405B segun variante | no disponible | Llama Community License | Publica con registro |
| Granite Guardian (IBM) | 2B / 8B | no disponible | Apache 2.0 | Publica |

La comparativa con modelos de guardrail comerciales es aproximada: no se dispone de datos de rendimiento del modelo de hirundo-io que permitan establecer diferencias cuantitativas frente a Llama Guard o Granite Guardian.

## Limitaciones y advertencias

- La informacion publica es minima: sin model card detallada, sin benchmarks, sin idiomas declarados y con un repositorio de 0 GB, no es posible validar el comportamiento real del modelo.
- El acceso esta restringido (gated) y la licencia `hirundo-activationguard-guard-license` no ha sido analizada en detalle; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Al ser un fine-tune especializado en ciberseguridad, existe riesgo de sesgo hacia falsos positivos en contenido legitimo de seguridad (investigacion, pentesting autorizado, educacion).
- Riesgo de alucinacion y de clasificacion erronea inherente a los modelos de lenguaje; no debe usarse como unico mecanismo de seguridad en produccion.
- No se ha confirmado el soporte multilingue; el comportamiento en castellano es desconocido.
- La dependencia de un modelo base Qwen4 implica heredar las limitaciones y sesgos de dicho base, no documentadas aqui.
- El estado del repositorio (0 descargas, 0 likes, creado en diciembre de 2026) sugiere un lanzamiento muy reciente o poco adoptado; la madurez del proyecto es baja.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

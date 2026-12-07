# mradermacher/Qwen3-14B-Antic-GGUF

## Resumen

Qwen3-14B-Antic-GGUF es la versión cuantizada en formato GGUF del modelo Rumiii/Qwen3-14B-Antic, un ajuste fino de Qwen3-14B orientado a tareas de agente, uso de herramientas y planificación multi-paso. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para el ecosistema llama.cpp, y se distribuye bajo licencia Apache 2.0. El modelo base hereda la arquitectura transformer densa de Qwen3 con 14.768.307.200 parámetros.

El propósito del ajuste es especializar un modelo de 14B en flujos agénticos: llamadas a funciones, generación de JSON estructurado y descomposición de tareas en varios pasos. El dataset utilizado, Qapdex/agentic-foresight-actions-2k, apunta a entrenamiento supervisado sobre trayectorias de acciones y previsión de consecuencias, lo que sitúa al modelo en la categoría de asistentes para automatización de tareas más que en la de chat generalista.

La relevancia práctica de esta ficha radica en que ofrece el modelo en cuantizaciones que van de 5,9 GB (Q2_K) a 15,8 GB (Q8_0), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama, algo imposible con los pesos completos en safetensors. Es una opción a considerar cuando se necesita un modelo local con capacidades de tool calling y no se dispone de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 102 GB con todos los quants); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-14B original, que emplea una arquitectura transformer densa (no MoE) con atención estándar y las innovaciones propias de la familia Qwen3, como el modo de razonamiento con etiquetas think. El ajuste se realizó con Unsloth, según las etiquetas del repositorio, sobre el dataset Qapdex/agentic-foresight-actions-2k, compuesto por 2.000 ejemplos orientados a acciones agénticas y previsión de consecuencias. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal del ajuste es la especialización en trayectorias de agente: el modelo está entrenado para emitir llamadas a herramientas en JSON, planificar secuencias de acciones y anticipar el resultado de cada paso. La cuantización de mradermacher se ha generado con la herramienta de cuantización estática (quantize_version 2) y ofrece tanto quants estándar como quants ponderados por imatrix en un repositorio separado (Qwen3-14B-Antic-i1-GGUF). No se han documentado innovaciones adicionales a nivel de atención o decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen3-14B base.
- Modo de razonamiento con etiquetas think (thinking mode) propio de la familia Qwen3.
- Tool calling y function calling: el ajuste está específicamente entrenado para emitir llamadas a herramientas estructuradas.
- Generación de JSON estructurado para integración en pipelines.
- Planificación multi-paso y descomposición de tareas en secuencias de acciones.
- Previsión de acciones (foresight): anticipar consecuencias de cada paso en una trayectoria agéntica.
- Automatización de tareas dentro de flujos de agente.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (`en`).

## Casos de uso

- Automatización de tareas de back-office: el modelo puede descomponer un proceso administrativo en pasos, emitir llamadas a APIs internas en JSON y anticipar el resultado de cada acción, lo que encaja con su entrenamiento en trayectorias agénticas.
- Orquestación de agentes en local: al estar disponible en GGUF, se puede ejecutar con llama.cpp u Ollama en una estación de trabajo y actuar como planificador de un agente multi-paso sin depender de la nube.
- Generación de llamadas a funciones en pipelines de CI/CD: su especialización en tool calling permite integrarlo como paso que traduce lenguaje natural a invocaciones de herramientas estructuradas.
- Asistentes de operaciones con razonamiento explícito: el modo think permite auditar la cadena de razonamiento antes de ejecutar una acción, útil en entornos donde se requiere trazabilidad.
- Prototipado de agentes en hardware de consumo: con cuantizaciones Q4_K_M de 9,1 GB cabe en GPUs de 12-16 GB, lo que facilita iterar sobre diseños de agente sin infraestructura dedicada.
- Extracción de datos estructurados: la generación de JSON fiable permite usarlo para convertir texto libre en registros estructurados dentro de un ETL.
- Evaluación de políticas de acción: el componente de foresight permite simular consecuencias de decisiones antes de aplicarlas en un sistema real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación agéntica, y el modelo base tampoco aporta cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB. Hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) o A100/H100; para Q4_K_M, una RTX 4070 Ti Super, RTX 4080 o RTX 3090 (16-24 GB); para Q2_K o Q3_K_S, GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 16 GB o más; las cuantizaciones Q2-Q4 caben en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`. Para los pesos safetensors del modelo base, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-Antic (este) | 14,8B | no disponible | Agente, tool calling, JSON | Apache 2.0 | GGUF, safetensors |
| Qwen3-14B (base) | 14,8B | no disponible | Chat y razonamiento general | Apache 2.0 | safetensors, GGUF |
| Qwen3-14B-Antic-i1-GGUF | 14,8B | no disponible | Igual, con quants imatrix | Apache 2.0 | GGUF (imatrix) |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al Qwen3-14B base, este ajuste añade especialización agéntica a costa de un dominio lingüístico declarado únicamente en inglés; frente a la variante i1-GGUF, la diferencia es el método de cuantización (estática frente a ponderada por imatrix), que suele ofrecer mejor calidad por tamaño en los quants bajos.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado y probablemente sea inferior al de modelos multilingües.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3-14B, hereda los sesgos del corpus de entrenamiento original, no auditados en esta ficha.
- Alucinación: el ajuste sobre un dataset de 2.000 ejemplos puede aumentar la confianza en trayectorias de acción plausibles pero incorrectas; conviene validar las llamadas a herramientas antes de ejecutarlas.
- Contexto: no se dispone del dato de longitud de contexto en la información proporcionada; hay que verificar la configuración del modelo base antes de usarlo con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-14B y del dataset de ajuste por si imponen restricciones adicionales.
- Producción: el ajuste es pequeño (2.000 ejemplos) y no hay benchmarks publicados; no se recomienda desplegarlo en producción crítica sin una evaluación propia sobre el dominio objetivo.
- Cuantizaciones bajas: Q2_K y Q3_K_M degradan la calidad según las propias notas del publicador; para uso agéntico se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-14B-Antic-GGUF
- Modelo base: https://huggingface.co/Rumiii/Qwen3-14B-Antic
- Quants imatrix: https://huggingface.co/mradermacher/Qwen3-14B-Antic-i1-GGUF
- Página de descargas del publicador: https://hf.tst.eu/model#Qwen3-14B-Antic-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Qapdex/agentic-foresight-actions-2k
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

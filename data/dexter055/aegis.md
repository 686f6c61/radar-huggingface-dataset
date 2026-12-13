# Dexter055/AEGIS

## Resumen

AEGIS (version 2.3.0) es un modelo presentado por el autor Dexter055 como un "cerebro" orientado a tareas de programacion agentica y operaciones de IT, construido sobre un framework propio denominado QAI (Quantum-Frame-work). Segun la model card, combina un modelo causal base de tipo Mixture of Experts (MoE) con dimensiones internas muy reducidas (d192 en el core y d128 en los expertos), un router aprendido basado en TF-IDF y un modulo verificador. El conjunto se distribuye como un "bundle firmado" que incluye funciones de logica y herramientas, no solo pesos.

La propuesta del autor no es tanto un modelo de lenguaje de gran escala como un sistema compuesto con mecanismos de auto-mejora: un meta-modelo interno ejecuta ciclos de estudiante (ingesta de datos, reentrenamiento, evaluacion con puerta de benchmark y absorcion o rollback) y un "motor de contradicciones" que poda fragmentos de conocimiento erroneos. Esto lo situa en la categoria de agentes autocontenidos mas que en la de LLM genericos comparables a la familia Llama o Qwen.

La relevancia potencial reside en su enfoque de honestidad y verificacion (puerta de honestidad, verificar-antes-de-absorber, guardas de alcance y de recursos), poco habituales en modelos abiertos. Sin embargo, la informacion publica disponible es muy escasa: el repositorio ocupa 0.0 GB, no declara licencia, idiomas ni pipeline, y no hay pesos ni tarjetas tecnicas detalladas mas alla del README. Cualquier evaluacion debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE: core causal-LM (d192) + expertos (code/chat/plan/it-security, d128) + router TF-IDF aprendido + verificador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (se menciona un "signed bundle" con funciones @qai.logic, sin detallar formato) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un Mixture of Experts con un modelo causal base de dimension 192 y varios expertos especializados de dimension 128 (code, chat, plan, it-security). El enrutamiento se realiza mediante un router aprendido basado en TF-IDF, y se anade un verificador como componente separado. Las dimensiones indicadas son extremadamente pequenas para un LLM convencional, lo que sugiere que el sistema se apoya mas en la orquestacion de herramientas y en los componentes logicos del bundle que en la capacidad bruta del modelo neuronal.

El entrenamiento se describe de forma cualitativa: ciclos de estudiante gestionados por un meta-modelo interno que ingieren datos frescos, reentrenan, pasan una puerta de benchmark y deciden absorber o revertir (rollback). Tambien se menciona un motor de contradicciones que elimina clips de conocimiento defectuosos. No se especifican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El codigo y el registro de construccion se remiten al repositorio de GitHub en la rama `aegis-project`, pero no se aportan cifras verificables en la informacion disponible.

## Capacidades

- Generacion de codigo y asistencia a programacion, con un experto dedicado (`code`) y un bucle de codigo ("code loop") segun la model card.
- Razonamiento y planificacion multi-paso mediante el experto `plan`.
- Conversacion general a traves del experto `chat`.
- Seguridad informatica y operaciones de IT con un experto especifico (`it-security`).
- Uso de herramientas integradas en el bundle: ejecucion de codigo en sandbox, herramientas de log, JWT y hash.
- Mecanismos de honestidad y verificacion: puerta de honestidad, verificar-antes-de-absorber, guarda de alcance y guarda de recursos.
- Auto-mejora mediante ciclos de estudiante con puerta de benchmark y rollback.
- Soporte de tool calling / function calling a traves de las funciones `@qai.logic` del bundle firmado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en entornos controlados: el experto `code` y el bucle de codigo permiten iterar sobre propuestas de codigo y validarlas con la ejecucion en sandbox incluida en el bundle, lo que encaja en tareas de generacion y prueba de fragmentos.
- Automatizacion de tareas de IT y seguridad: el experto `it-security` junto con las herramientas de JWT, hash y analisis de logs puede emplearse para revisar configuraciones, validar tokens o inspeccionar trazas en pipelines internos.
- Agente de planificacion de tareas multi-paso: el experto `plan` y la guarda de alcance permiten descomponer objetivos y limitar acciones fuera de dominio, util en orquestacion de flujos operativos.
- Verificacion de respuestas en atencion tecnica: la puerta de honestidad y el verificador pueden usarse para marcar respuestas de baja confianza antes de mostrarlas a un usuario final.
- Curacion de conocimiento interno: el motor de contradicciones y el ciclo de absorcion/rollback permiten mantener una base de fragmentos de conocimiento depurada en entornos de documentacion tecnica.
- Prototipado de agentes autocontenidos: al distribuirse como bundle firmado con herramientas incluidas, sirve para experimentar con agentes que ejecutan codigo y validan resultados sin depender de servicios externos.
- Evaluacion de mecanismos de auto-mejora: util para investigadores que quieran estudiar ciclos de reentrenamiento con puerta de benchmark y rollback en un sistema pequeno y controlable.

## Benchmarks y rendimiento

La model card menciona la existencia de evaluaciones (HumanEval-164 con pass@1 aislado en subproceso, suite del framework con HumanEval-15, MMLU-30 y GSM8K-20, y sondas de honestidad a nivel de decision) y remite a `benchmark_history.json` en el repositorio. Sin embargo, no se proporcionan los resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Las dimensiones declaradas (d192 y d128) son muy reducidas, pero al no publicarse el numero de parametros ni el formato de pesos no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; por las dimensiones descritas seria plausible, pero no hay confirmacion.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El sistema se distribuye como bundle firmado con funciones `@qai.logic`, lo que sugiere un runtime propio del framework QAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa fiable. AEGIS no es un LLM generico al uso, sino un sistema compuesto con expertos de dimensiones minimas y orquestacion de herramientas, por lo que no es directamente comparable con modelos de la misma categoria de tamano. Los unicos elementos de referencia serian frameworks de agentes (por ejemplo, sistemas basados en orquestacion de herramientas sobre LLMs) o modelos MoE abiertos, pero sin parametros, contexto ni benchmarks publicados la comparacion no puede sustentarse.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AEGIS (Dexter055) | no disponible | no disponible | no disponible | repositorio HF sin pesos declarados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de licencia declarada: impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Repositorio de 0.0 GB: no se confirma la presencia de pesos, tokenizador o configuracion en el propio repositorio de Hugging Face.
- Sin datos de parametros, contexto ni idiomas: imposible dimensionar el modelo o planificar su integracion.
- Benchmarks no publicados numericamente: las afirmaciones sobre HumanEval, MMLU o GSM8K no son verificables con la informacion disponible.
- Riesgo de alucinacion: aunque se menciona una puerta de honestidad y un verificador, no hay evidencia publica de su eficacia.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Dependencia del framework QAI: el sistema parece requerir el runtime y las funciones `@qai.logic` del bundle firmado, lo que puede limitar la portabilidad y la auditoria independiente.
- Madurez: proyecto con muy poca traccion publica (0 descargas, 1 like) y sin pipeline declarado; tratarlo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Dexter055/AEGIS
- Repositorio de codigo y registro de construccion: https://github.com/Dexter-cal/Quantum-Frame-work (rama `aegis-project`)

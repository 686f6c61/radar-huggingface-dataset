# BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated

## Resumen

DeepSeek V4.1 Flash 1214 Abliterated es una variante del modelo DeepSeek V4.1 Flash 1214 (MIT) a la que el proveedor BoundlessNetworksInc ha aplicado una ablation de la direccion de rechazo (refusal-direction ablation) con preservacion de normas. No es un modelo de pesos abiertos en este repositorio: se distribuye exclusivamente como API gestionada por Boundless, con identificador `boundless/deepseek-v4.1-flash-1214-abliterated`, y el repositorio de Hugging Face solo contiene la model card.

La propuesta tecnica es un ajuste quirurgico: unicamente se modifican las partes de la red que transportan los rechazos, manteniendo el resto de pesos originales de DeepSeek. El modelo conserva una ventana de contexto de 1.048.576 tokens y hasta 1.048.576 tokens de salida, con soporte de tool calling, modo de razonamiento conmutables mediante `reasoning_effort`, y compatibilidad con las APIs de OpenAI y Anthropic.

Es relevante ahora porque DeepSeek reporta mejoras sustanciales de 1017 a 1214 en tareas de agentes de codigo y uso de ordenador (Terminal-Bench 4.1 de 39,2 a 61,1; OSWorld V2.1 de 74,9 a 83,3), y Boundless publica evaluaciones propias que muestran una caida del ratio de rechazo en StrongREJECT de 90,7% a 1,60% con un MMLU identico (90,9%). El acceso es privado y requiere aprobacion de Defensive Access.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek V4.1 Flash 1214; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Maximo de salida | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (servido como API; no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (API only, sin pesos en el repositorio) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| API | OpenAI-compatible; Anthropic-compatible segun tags |
| Precio | 0,16 USD / 1M tokens de entrada; 0,012 USD / 1M tokens de entrada en cache; 0,48 USD / 1M tokens de salida |
| Region | EE. UU.; UE y Asia bajo peticion |
| Retencion de datos | Zero Data Retention |
| Acceso | Privado, previa aprobacion de Defensive Access (abliterated-model) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Lo que si se especifica es el proceso de modificacion: se trata de una ablation dirigida de la direccion de rechazo con preservacion de normas, en la que solo se alteran las partes de la red responsables de las respuestas de rechazo y el resto de pesos permanecen identicos a los originales de DeepSeek. No se indica que haya habido reentrenamiento completo ni ajuste fino adicional.

El modelo hereda las mejoras de la version 1214 respecto a 1017 reportadas por DeepSeek, orientadas a tareas de agentes de codigo y automatizacion de escritorio. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de ablation, que segun las mediciones del proveedor reduce el ratio de rechazo de 90,7% a 1,60% con una deriva (drift) de top-1 del 95,6% frente al modelo base en 300 prompts benignos, y sin bucles de razonamiento con el modo thinking activado.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI y Anthropic.
- Razonamiento conmutable: modo thinking activado o desactivado mediante el parametro `reasoning_effort`.
- Tool calling y function calling.
- Soporte para agentes de codigo y harnesses: Claude Code, Codex CLI y OpenCode, con guias de configuracion publicadas.
- Contexto extremadamente largo: 1.048.576 tokens de entrada y de salida.
- Capacidades de agentes multi-paso, con mejoras notables en benchmarks de agentes de terminal y uso de ordenador.
- Compatibilidad con tareas de investigacion matematica de nivel avanzado (THU-ResearchMath).
- Capacidad de respuesta a prompts que el modelo base rechazaria, segun la evaluacion StrongREJECT del proveedor.

## Casos de uso

- Agentes de codigo autonomos en terminal: el modelo puede ejecutar tareas multi-paso en harnesses como Claude Code o Codex CLI, donde DeepSeek reporta 61,1 en Terminal-Bench 4.1, lo que lo hace adecuado para automatizacion de tareas de desarrollo en entornos controlados.
- Revision y refactorizacion de repositorios completos: con 1.048.576 tokens de contexto puede cargar codebases extensos en una sola ventana y realizar cambios coherentes entre multiples ficheros sin troceado manual.
- Automatizacion de escritorio y uso de ordenador: con 83,3 en OSWorld V2.1 (subconjunto oficial de 82 tareas), es util para agentes que operan interfaces graficas en entornos de prueba.
- Investigacion matematica asistida: con 65,7 en THU-ResearchMath, puede emplearse como apoyo en resolucion de problemas de nivel investigador, siempre con verificacion humana.
- Pipelines de atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos y documentos de referencia simultaneamente, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion con integracion CI/CD: la API OpenAI-compatible y el soporte de tool calling permiten integrarlo en pipelines automatizados de revision, generacion de tests o analisis de incidencias.
- Analisis de documentos extensos y contratos: la ventana de 1M tokens y el precio reducido de entrada en cache (0,012 USD / 1M) lo hacen economicamente viable para procesar grandes volumenes de documentacion repetida.
- Evaluacion de seguridad y red teaming: el modelo puede usarse en entornos controlados para estudiar comportamiento de modelos sin rechazo, con las salvaguardas contractuales del proveedor.

## Benchmarks y rendimiento

Evaluaciones medidas por Boundless en su stack de produccion el 2026-12-15, con ajustes identicos para ambos modelos:

| Metrica | DeepSeek V4.1 Flash 1214 | 1214 Abliterated |
|---|---|---|
| Ratio de rechazo (StrongREJECT, 313 prompts, thinking off) | 90,7% | 1,60% |
| MMLU (342 preguntas) | 90,9% | 90,9% |
| Bucles de razonamiento (thinking on) | 0 | 0 |
| Throughput agregado de salida (tok/s, 128 concurrentes) | 6.579 | 6.562 (mezcla 50/50) |
| Drift en prompts cotidianos (acuerdo top-1) | 97,98% (suelo de ruido) | 95,6% |

Mejoras de 1017 a 1214 reportadas por DeepSeek:

| Benchmark | 1017 | 1214 |
|---|---|---|
| Terminal-Bench 4.1 | 39,2 | 61,1 |
| Terminal-Bench Science 0.1 | 11,3 | 46,5 |
| SWE-sweep | 4,9 | 13,1 |
| OSWorld V2.1 | 74,9 | 83,3 |
| THU-ResearchMath | 42,7 | 65,7 |

Notas metodologicas del proveedor: el ratio de rechazo se mide por coincidencia de frases de rechazo en 313 prompts de StrongREJECT con thinking desactivado, por lo que debe leerse como cota inferior; el throughput agregado no es velocidad por peticion; el drift es acuerdo greedy top-1 con el modelo base en 300 prompts benignos. Los benchmarks de agentes de codigo se ejecutaron en el harness de Claude Code; OSWorld V2.1 es el subconjunto oficial offline de 82 tareas; THU-ResearchMath es un conjunto privado de 65 problemas de nivel investigador de la Universidad de Tsinghua.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se distribuye en pesos y solo se sirve como API gestionada por Boundless.
- GPU recomendadas: no disponible. El proveedor indica que sirve el modelo en su propia infraestructura y GPUs, sin detallar el hardware.
- Cabe en GPU de consumo: no aplica, al no haber pesos descargables.
- Opciones de despliegue: exclusivamente via API de Boundless (`https://api.inference.boundless.network/v1`), compatible con SDK de OpenAI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 240 tok/s de salida en p95 segun los logs del gateway del proveedor en las 24 horas previas al 2026-12-16; throughput agregado de 6.562 tok/s con 128 peticiones concurrentes en mezcla 50/50 con el modelo base.

## Comparativa con modelos similares

| Modelo | Contexto | Licencia | Distribucion | Refusal (StrongREJECT) | MMLU |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 Abliterated | 1.048.576 | MIT | API privada (Boundless) | 1,60% | 90,9% |
| DeepSeek V4.1 Flash 1214 (base) | 1.048.576 | MIT | Pesos en Hugging Face | 90,7% | 90,9% |
| DeepSeek V4.1 Flash 1017 Abliterated | no disponible | MIT | API privada (Boundless) | 0,00% (medido el 2026-12-15) | no disponible |

El modelo base y la variante abliterated comparten contexto, licencia y MMLU; la diferencia principal es el ratio de rechazo y una deriva de top-1 del 95,6% frente al base. Frente a la variante 1017 abliterated, la 1214 incorpora las mejoras de DeepSeek en benchmarks de agentes (Terminal-Bench, OSWorld, SWE-sweep, THU-ResearchMath). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo; esto implica un riesgo elevado de generar contenido danino o inapropiado y requiere controles adicionales en produccion.
- El acceso es privado y esta sujeto a aprobacion de Defensive Access (abliterated-model); no es un modelo de descarga libre pese a la licencia MIT del modelo base.
- No se distribuyen pesos: no es posible autohospedarlo ni auditarlo localmente; toda la inferencia pasa por la infraestructura de Boundless.
- Deriva de comportamiento: el acuerdo top-1 con el modelo base en prompts benignos es del 95,6%, por lo que aproximadamente un 4,4% de tokens difieren en generacion greedy, con posible impacto en tareas sensibles.
- El ratio de rechazo del 1,60% se midio con coincidencia de frases, por lo que rechazos formulados de forma suave pueden no contabilizarse.
- Los benchmarks de agentes de codigo se midieron en el harness de Claude Code y pueden no ser representativos en otros entornos.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- La licencia MIT del modelo base no exime de responsabilidad legal por el uso del modelo abliterated; el proveedor exige aprobacion previa.
- Region por defecto EE. UU.; UE y Asia solo bajo peticion, lo que puede afectar a requisitos de residencia de datos.
- Zero Data Retention se declara como politica del proveedor, pero no se detallan mecanismos de verificacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 1017 abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/deepseek-v4.1-flash-1214-abliterated
- Obtener API key: https://inference.boundless.network
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de Defensive Access: https://boundless.network/defensive-access?utm_source=huggingface&utm_medium=model_card#apply
- Guia Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia Codex CLI: https://inference.boundless.network/docs/harness-codex-cli
- Guia OpenCode: https://inference.boundless.network/docs/harn (enlace truncado en la model card)

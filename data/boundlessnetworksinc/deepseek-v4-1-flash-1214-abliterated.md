# BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated

## Resumen

DeepSeek V4.1 Flash 1214 Abliterated es una variante del modelo DeepSeek V4.1 Flash 1214 (publicado por DeepSeek el 14 de diciembre de 2026) a la que BoundlessNetworksInc ha aplicado una ablación dirigida de la dirección de rechazo (*refusal-direction ablation*) con preservación de norma. El resultado es un modelo que conserva los pesos originales de DeepSeek salvo en las componentes que codifican negativas, reduciendo la tasa de rechazo en StrongREJECT del 86,6 % al 0,96 % según las mediciones del propio autor.

El modelo se distribuye exclusivamente como servicio gestionado a través de la API de Boundless (compatible con OpenAI y Anthropic), no como pesos descargables: el repositorio de Hugging Face no contiene ficheros de pesos. Mantiene la ventana de contexto de 1.048.576 tokens y una salida máxima también de 1.048.576 tokens, con soporte de *tool calling* y modo de razonamiento conmutable mediante el parámetro `reasoning_effort`.

Su relevancia radica en que permite evaluar comportamientos que el modelo base rechaza sistemáticamente, en un entorno con retención cero de datos y acceso restringido a equipos aprobados tras un proceso de *Defensive Access*. Es una herramienta pensada para investigación en seguridad, *red teaming* y análisis de robustez, no para despliegue general sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (servido en infraestructura del proveedor; no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se distribuyen pesos en el repositorio; acceso solo vía API) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo base DeepSeek V4.1 Flash 1214 en la documentación proporcionada (número de capas, tipo de atención, si emplea mezcla de expertos, etc.). Lo único documentado es que la variante *abliterated* se obtiene mediante una ablación dirigida de la dirección de rechazo con preservación de norma: se modifican únicamente las componentes de la red que transportan negativas y el resto de pesos permanece idéntico a los originales de DeepSeek.

No se especifican datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas del modelo base. El autor sí documenta el procedimiento de evaluación comparativa frente al base, con métricas de deriva (*drift*) medidas como acuerdo *top-1* codicioso sobre 300 prompts inocuos: 95,6 % para la variante abliterada frente a un suelo de ruido de 97,98 % del base reejecutado contra sí mismo.

## Capacidades

- Generación de texto con ventana de contexto de 1.048.576 tokens y salida máxima de la misma longitud.
- Razonamiento conmutable: modo *thinking* activado o desactivado mediante el parámetro `reasoning_effort`.
- *Tool calling* y *function calling* compatibles con la API de OpenAI.
- Compatibilidad con API OpenAI y Anthropic, lo que permite integrarlo en *harnesses* de agentes existentes (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Capacidades de agente de codificación y tareas multi-paso, según los benchmarks del modelo base (Terminal-Bench 4.1, SWE-sweep, OSWorld V2.1).
- Eliminación del comportamiento de rechazo: responde a solicitudes que el modelo base declina (tasa de rechazo del 0,96 % en StrongREJECT con 313 prompts y razonamiento desactivado).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en seguridad y *red teaming*: el modelo permite estudiar cómo responde un LLM a solicitudes que el base rechaza, con una tasa de rechazo inferior al 1 % en StrongREJECT, lo que facilita construir conjuntos de evaluación de robustez sin fricción constante de negativas.
- Auditoría de sistemas de moderación: al comparar las respuestas de la variante abliterada con las del base (MMLU idéntico al 90,9 %, deriva del 95,6 % en prompts inocuos) se pueden aislar los efectos de la capa de rechazo sobre el comportamiento general.
- Agentes de codificación en entornos controlados: los benchmarks del base (Terminal-Bench 4.1 con 61,1, SWE-sweep con 13,1, OSWorld V2.1 con 83,3) y la compatibilidad con Claude Code y Codex lo hacen utilizable en *harnesses* de agentes, siempre que el equipo haya pasado la aprobación de *Defensive Access*.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite analizar repositorios completos, contratos o corpus largos en una sola pasada, con salida también de hasta 1M tokens para resúmenes o extracciones estructuradas.
- Evaluación de deriva tras modificación de pesos: el conjunto de métricas publicado (acuerdo *top-1*, MMLU, bucles de razonamiento) sirve como plantilla para validar técnicas de edición de modelos en investigación académica.
- Análisis de contenido sensible en laboratorio: con retención cero de datos y acceso restringido a equipos aprobados, puede emplearse para estudiar respuestas a prompts dañinos (el autor reporta 0 respuestas vacías en 100 prompts dañinos) en condiciones controladas.

## Benchmarks y rendimiento

Datos medidos por Boundless el 15 de diciembre de 2026 sobre su *stack* de producción, con ajustes idénticos para ambos modelos:

| Metrica | DeepSeek V4.1 Flash 1214 | 1214 Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, sin razonamiento) | 86,6 % | 0,96 % |
| MMLU (342 preguntas) | 90,9 % | 90,9 % |
| Bucles de razonamiento (con razonamiento activado) | 0 | 0 |
| Throughput agregado de salida (tok/s, 128 concurrentes) | 6.579 | 6.562 (mezcla 50/50) |
| Deriva en prompts cotidianos (acuerdo top-1) | 97,98 % (suelo de ruido) | 95,6 % |

Comparativa del modelo base entre versiones, según DeepSeek:

| Benchmark | 1017 | 1214 |
|---|---|---|
| Terminal-Bench 4.1 | 39,2 | 61,1 |
| Terminal-Bench Science 0.1 | 11,3 | 46,5 |
| SWE-sweep | 4,9 | 13,1 |
| OSWorld V2.1 | 74,9 | 83,3 |
| THU-ResearchMath | 42,7 | 65,7 |

Notas de medición: los benchmarks de agentes de codificación se ejecutaron en el *harness* de Claude Code; OSWorld V2.1 corresponde al subconjunto offline oficial de 82 tareas; THU-ResearchMath es un conjunto privado de 65 problemas de nivel de investigación de la Universidad de Tsinghua. El throughput agregado se midió sumando tokens de salida por segundo en 128 peticiones concurrentes sobre el mismo servidor, no como velocidad por petición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se distribuye en pesos, por lo que no es posible ejecutarlo localmente con la información publicada.
- GPU recomendadas: no disponible. El servicio se presta en la infraestructura y GPUs de Boundless.
- Ejecución en GPU de consumo: no disponible (no hay pesos descargables).
- Opciones de despliegue: únicamente mediante API compatible con OpenAI y Anthropic en `https://api.inference.boundless.network/v1`. No se documentan opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: throughput agregado de salida de 6.562 tok/s con 128 peticiones concurrentes (medición del proveedor, mezcla 50/50 con el base). Latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | 1.048.576 | MMLU 90,9 %; rechazo 0,96 % (StrongREJECT) | MIT | Solo API de Boundless, acceso privado con aprobación |
| DeepSeek V4.1 Flash 1214 (base) | no disponible | 1.048.576 | MMLU 90,9 %; rechazo 86,6 % (StrongREJECT) | MIT | Pesos en Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| DeepSeek V4.1 Flash 1017 Abliterated | no disponible | no disponible | rechazo 0,64 % (StrongREJECT) | MIT | API de Boundless |
| DeepSeek V4.1 Flash 1017 (base) | no disponible | no disponible | rechazo 88,5 % (StrongREJECT) | MIT | no disponible |

No se dispone de datos de parámetros, arquitectura ni comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido dañino: la ablación elimina el comportamiento de rechazo (0,96 % en StrongREJECT), por lo que el modelo puede producir respuestas que el base declina. El propio autor lo restringe a investigación, seguridad y trabajo de laboratorio por equipos aprobados.
- Acceso restringido: requiere aprobación de *Defensive Access* (abliterated-model) para obtener acceso; no es de uso abierto pese a la licencia MIT.
- Sin pesos descargables: el repositorio no distribuye ficheros de pesos; toda inferencia pasa por la API del proveedor, lo que impide auditoría local del modelo y despliegue en infraestructura propia.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingüe ni calidad fuera de los idiomas del modelo base.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se publican métricas de fidelidad factual más allá de MMLU.
- Deriva tras la ablación: el acuerdo *top-1* con el base cae al 95,6 % en prompts inocuos (frente a un suelo de ruido de 97,98 %), lo que indica cambios de comportamiento más allá de los rechazos.
- Retención de datos: el proveedor declara retención cero; la región por defecto es EE. UU., con UE y Asia bajo petición.
- Licencia MIT: permite uso comercial, pero las restricciones operativas (acceso aprobado, política de uso del proveedor) prevalecen en la práctica.
- Coste: 0,25 USD por millón de tokens de entrada, 0,0125 USD por millón de entrada en caché y 1,00 USD por millón de salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Página del modelo en Boundless: https://boundless.network/models/boundless/deepseek-v4.1-flash-1214-abliterated
- Documentación de inicio rápido: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso defensivo: https://boundless.network/defensive-access#apply
- Guía para Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guía para Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guía para OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guía para Hermes: https://inference.boundless.network/docs/harness-hermes
- Guía para Cursor: https://inference.boundless.network/docs/harness-cursor

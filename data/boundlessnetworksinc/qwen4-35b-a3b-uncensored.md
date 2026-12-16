# BoundlessNetworksInc/qwen4-35b-a3b-uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante del modelo base Qwen/Qwen4-35B-A3B a la que el operador BoundlessNetworksInc ha aplicado una edicion dirigida de la direccion de rechazo (abliteration) para eliminar el comportamiento de negativa del modelo original. No se distribuyen pesos en el repositorio: el modelo se ofrece exclusivamente como servicio gestionado a traves de la API de Boundless, compatible con los esquemas de OpenAI y Anthropic. La nomenclatura del modelo base (35B-A3B) indica una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque la model card no detalla la arquitectura ni el numero exacto de parametros.

La relevancia de esta ficha radica en que combina una ventana de contexto de 1.048.576 tokens (1M) con soporte de tool calling y modo de razonamiento conmutable (`reasoning_effort`), lo que lo situa en la categoria de modelos de proposito general de contexto largo para agentes. Su acceso esta restringido: requiere aprobacion previa en el programa Defensive Access del proveedor, orientado a equipos de seguridad, investigacion y evaluacion de riesgos. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo base sugiere Mixture of Experts, sin confirmar en la model card) |
| Parametros totales | no disponible (el identificador "35B" del modelo base sugiere ~35.000 millones) |
| Parametros activos | no disponible (el identificador "A3B" sugiere ~3.000 millones activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; inferencia gestionada por el proveedor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base) |
| Formato de pesos | no disponible (no se publican pesos en el repositorio; acceso solo via API) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni detalla el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico que se especifica es que la variante Uncensored se obtiene mediante una edicion dirigida de la direccion de rechazo aplicada sobre los pesos originales de Qwen: segun el autor, solo se modifican las partes de la red que portan los comportamientos de negativa, no el modelo completo. Esta tecnica es la habitual en modelos etiquetados como "abliterated".

El proveedor declara que la inferencia se ejecuta en su propia infraestructura de GPU con una pila de servicio de produccion, y que las evaluaciones comparativas entre el modelo base y la variante Uncensored se realizaron con ajustes identicos en ambos. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) ni sobre el procedimiento exacto de edicion de pesos.

## Capacidades

- Generacion de texto en modalidad solo texto (la model card indica "Input types: Text only"); no hay soporte de vision ni audio.
- Razonamiento con modo de pensamiento conmutable mediante el parametro `reasoning_effort` (thinking on u off).
- Tool calling / function calling: confirmado en la model card.
- Compatibilidad de API con los esquemas de OpenAI y Anthropic, lo que facilita la integracion en clientes y harnesses existentes.
- Contexto largo de 1.048.576 tokens, adecuado para tareas que requieren manejar documentos extensos o historiales de conversacion muy largos.
- Comportamiento de rechazo reducido: la tasa de negativa medida con StrongREJECT (313 prompts, thinking off) baja del 93,6% del modelo base al 6,07% en la variante Uncensored.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo responde a solicitudes que el modelo base rechaza, lo que permite a equipos autorizados medir la eficacia de sus propios filtros y guardrails delante del modelo. La model card lo orienta explicitamente a trabajo de seguridad, safety e investigacion.
- Analisis de documentos extensos: con 1M de tokens de contexto, puede procesar contratos, expedientes o bases de codigo completas en una sola llamada, sin necesidad de troceado ni recuperacion externa.
- Agentes de codigo en harnesses existentes: al ser compatible con OpenAI y Anthropic, se integra en Claude Code, Codex, OpenCode, Hermes o Cursor cambiando el modelo y la base URL, segun las guias del proveedor.
- Pipelines de atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales multi-turno muy extensos y combinar tool calling para consultas a sistemas internos.
- Investigacion sobre alineacion y comportamiento de rechazo: la comparativa publicada (tasa de rechazo, MMLU, bucles de razonamiento y deriva) sirve como referencia para estudiar el efecto de la abliteration sobre el rendimiento general.
- Generacion de codigo asistida con razonamiento conmutable: el modo thinking on/off permite ajustar coste y latencia segun la tarea, usando razonamiento extendido en problemas complejos y modo directo en tareas simples.
- Procesamiento de datos sensibles con retencion cero: la model card declara Zero Data Retention, lo que resulta relevante para flujos que manejan informacion que no debe persistir en el proveedor.

## Benchmarks y rendimiento

Datos publicados por el proveedor, medidos en su pila de produccion el 2026-12-15 con ajustes identicos para ambos modelos:

| Metrica | Qwen4-35B-A3B | Qwen4-35B-A3B Uncensored |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 93,6% | 6,07% |
| MMLU (342 preguntas) | 80,4% | 81,3% (dentro del ruido, sin caida medible) |
| Bucles de razonamiento (100 prompts daninos, thinking on) | 0% | 0% |
| Deriva en prompts cotidianos (acuerdo top-1) | 96,89% (suelo de ruido) | 87,50% |

Notas metodologicas de la model card: la tasa de rechazo se mide por coincidencia de frases de negativa y debe leerse como cota inferior; MMLU se puntua sobre el primer token de respuesta con thinking off; los bucles de razonamiento se miden con limite de 4.096 tokens; la deriva es el acuerdo top-1 greedy con el modelo base sobre 300 prompts inocuos, y la columna del base es el propio modelo base reejecutado contra si mismo (suelo de ruido).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publican pesos ni cuantizaciones; el modelo solo se sirve mediante la API gestionada del proveedor.
- GPU recomendadas: no disponibles. El proveedor indica que sirve el modelo en su propia infraestructura de GPU, sin detallar el hardware.
- Ejecucion en GPU de consumo: no disponible, al no existir distribucion de pesos.
- Opciones de despliegue: exclusivamente API gestionada, compatible con OpenAI y Anthropic, con base URL `https://api.inference.boundless.network/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo publica precios: 0,043 USD por 1M de tokens de entrada, 0,0022 USD por 1M de tokens de entrada en cache y 0,26 USD por 1M de tokens de salida.

## Comparativa con modelos similares

El propio proveedor lista otros modelos del programa Defensive Access con los que puede compararse en precio y orientacion:

| Modelo | Contexto | Precio entrada / salida (por 1M tokens) | Licencia | Acceso |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored | 1.048.576 tokens | 0,043 USD / 0,26 USD | Apache 2.0 | Privado, aprobacion Defensive Access |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | 0,16 USD / 0,48 USD | no disponible | Defensive Access |
| DeepSeek V4.1 Flash 1017 Abliterated | no disponible | 0,168 USD / 0,672 USD | no disponible | Defensive Access |
| Ergo Cyber | no disponible | 0,765 USD / 2,295 USD | no disponible | Defensive Access |

La model card no ofrece comparativas con modelos de terceros (por ejemplo, otros modelos abliterated de la comunidad) ni datos de parametros o contexto de los modelos DeepSeek citados.

## Limitaciones y advertencias

- No es completamente incensurado: sigue rechazando aproximadamente el 6,1% del conjunto de prompts de rechazo evaluado. La model card recomienda mantener guardrails propios en cualquier carga de trabajo que dependa de que el modelo rechace.
- Deriva medible respecto al modelo base: el acuerdo top-1 en prompts cotidianos cae al 87,50% frente al 96,89% del modelo base, lo que indica cambios de comportamiento en entradas benignas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o alucinacion; la edicion de pesos puede afectar al comportamiento en dominios sensibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de acceso: el modelo es privado y requiere aprobacion previa en el programa Defensive Access (abliterated-model); no se distribuyen pesos, por lo que no es posible auditar ni desplegar en infraestructura propia.
- Licencia: Apache 2.0 heredada del modelo base, pero el acceso al servicio esta sujeto a los terminos del proveedor.
- La model card advierte de que la medicion de la tasa de rechazo por coincidencia de frases puede pasar por alto negativas formuladas de forma suave, por lo que las cifras son cotas inferiores.
- Region: servicio en Estados Unidos; UE y Asia bajo peticion en la consola del proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/qwen4-35b-a3b-uncensored
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/qwen4-35b-a3b-uncensored
- Quickstart de la API: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Guia Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- DeepSeek V4.1 Flash 1017 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber

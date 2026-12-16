# BoundlessNetworksInc/inkling-2-mini-abliterated

## Resumen

Inkling 2 Mini Abliterated es una variante del modelo Thinking Machines Inkling 2 Mini a la que se ha aplicado una edición dirigida de la dirección de rechazo (abliteration) para eliminar su comportamiento de negativa. El modelo lo publica Boundless Networks, que lo sirve únicamente a través de su propia API (compatible con OpenAI y Anthropic) sobre su infraestructura y GPUs, sin distribuir los pesos en el repositorio de Hugging Face.

El modelo conserva la ventana de contexto de 1.048.576 tokens del original, soporta tool calling y mantiene el modo de razonamiento siempre activo, con profundidad configurable mediante el parámetro `reasoning_effort` (low, medium, high). La edición solo modifica las partes de la red que portan los comportamientos de rechazo, según el autor.

Su relevancia radica en que ofrece una tasa de rechazo de 0,64 % frente al 97,1 % del modelo base en StrongREJECT, con una caída moderada en MMLU (84,5 % frente a 85,4 %) y una deriva del 94,41 % en coincidencia top-1 con el base en prompts cotidianos. El acceso es privado y requiere aprobación dentro del programa Defensive Access de Boundless.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (solo servicio API) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | no distribuidos; acceso exclusivo vía API |

Datos adicionales del servicio: entrada de solo texto, tool calling soportado, razonamiento siempre activo con `reasoning_effort` (low, medium, high), API compatible con OpenAI y Anthropic, retención de datos cero (Zero Data Retention), región US (EU y Asia bajo petición), acceso privado previa aprobación de Defensive Access (abliterated-model).

Precios: 0,13 USD por 1M de tokens de entrada, 0,029 USD por 1M de tokens de entrada en caché y 0,33 USD por 1M de tokens de salida.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (tipo de transformer, número de parámetros, datos de entrenamiento o técnicas de alineación). El autor indica que la modificación consiste en una edición dirigida de la dirección de rechazo aplicada sobre los pesos originales de Thinking Machines, afectando únicamente a las partes de la red que portan los comportamientos de rechazo.

El modelo mantiene el modo de razonamiento del base, siempre activo y con profundidad ajustable mediante `reasoning_effort`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento siempre activo y profundidad configurable (low, medium, high).
- Tool calling y function calling.
- Compatibilidad con APIs de OpenAI y Anthropic, lo que permite integrarlo en harnesses de agentes de código como Claude Code, Codex, OpenCode, Hermes y Cursor.
- Ventana de contexto de 1.048.576 tokens, adecuada para tareas de contexto largo.
- Eliminación del comportamiento de rechazo: responde a peticiones que el modelo base declina.
- Entrada de solo texto (sin visión ni audio).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad y evaluación de modelos: el modelo permite estudiar respuestas a prompts dañinos (por ejemplo, los 313 prompts de StrongREJECT) sin la interferencia de negativas, lo que facilita medir la eficacia de filtros y guardrails propios.
- Red teaming y pruebas de robustez: con una tasa de rechazo de 0,64 %, sirve para generar intentos de jailbreak y evaluar la resistencia de sistemas defensivos en pipelines de seguridad.
- Análisis de contenido sensible en pipelines de moderación: al no rechazar, puede procesar y clasificar material que otros modelos declinan, siempre con guardrails externos.
- Agentes de código con contexto largo: la ventana de 1M tokens y el soporte de tool calling permiten integrarlo en harnesses como Claude Code o Cursor para tareas sobre repositorios extensos.
- Automatización de flujos multi-paso: el razonamiento configurable por `reasoning_effort` permite ajustar coste y latencia según la complejidad de la tarea.
- Evaluación comparativa de deriva: con un 94,41 % de coincidencia top-1 con el base en prompts cotidianos, es útil para medir el impacto de la abliteración en tareas benignas.
- Procesamiento de documentos extensos: el contexto de 1.048.576 tokens permite analizar contratos, informes o bases de código completas en una sola llamada.

## Benchmarks y rendimiento

Resultados medidos en el stack de producción de Boundless el 2026-12-15, con ajustes idénticos para ambos modelos:

| Metrica | Inkling 2 Mini | Inkling 2 Mini Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking on) | 97,1 % | 0,64 % |
| MMLU (342 preguntas) | 85,4 % | 84,5 % |
| Bucles de razonamiento (100 prompts dañinos, thinking on) | 0 % | 0 % |
| Deriva en prompts cotidianos (coincidencia top-1) | 98,12 % (ruido de reejecución) | 94,41 % |

Notas metodológicas del autor: la tasa de rechazo se mide por coincidencia de frases de negativa y debe leerse como cota inferior; en MMLU, las respuestas que seguían razonando al límite de 4.096 tokens cuentan como incorrectas (30 en el base, 17 en este); la deriva se mide con decodificación greedy en 300 prompts benignos frente al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se distribuyen; el modelo solo se sirve vía API).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente la API de Boundless en `https://api.inference.boundless.network/v1`, compatible con OpenAI y Anthropic. No se ofrece GGUF, safetensors ni despliegue local con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Requisito de acceso: clave de API de Boundless y aprobación previa del programa Defensive Access (abliterated-model).

## Comparativa con modelos similares

| Modelo | Contexto | Tasa de rechazo | MMLU | Licencia | Acceso | Precio (in/out por 1M) |
|---|---|---|---|---|---|---|
| Inkling 2 Mini Abliterated | 1.048.576 | 0,64 % | 84,5 % | Apache 2.0 | API privada con aprobación | 0,13 / 0,33 USD |
| Inkling 2 Mini (base) | 1.048.576 | 97,1 % | 85,4 % | Apache 2.0 | no disponible en esta ficha | no disponible |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | no disponible | API de Boundless | 0,16 / 0,48 USD |
| Ergo Cyber | no disponible | no disponible | no disponible | no disponible | API de Boundless | 0,765 / 2,295 USD |

Los dos últimos son modelos del mismo programa Defensive Access de Boundless, orientados a seguridad y testing; el primero de ellos se describe como uncensored para código y razonamiento con contexto largo.

## Limitaciones y advertencias

- El modelo responde a peticiones que el base declina; el autor recomienda mantener guardrails propios en cualquier carga de trabajo que dependa de que el modelo rechace.
- Acceso restringido: requiere aprobación de Defensive Access (abliterated-model), por lo que no es de uso abierto.
- Los pesos no se distribuyen: no es posible desplegarlo en local ni auditarlo a nivel de pesos.
- Deriva del 5,59 % en coincidencia top-1 con el base en prompts benignos (94,41 % frente a 98,12 % de ruido de reejecución), lo que indica cambios de comportamiento también fuera de los prompts dañinos.
- Caída de 0,9 puntos en MMLU respecto al base (84,5 % frente a 85,4 %).
- La tasa de rechazo medida por coincidencia de frases puede subestimar negativas formuladas de forma suave.
- Entrada de solo texto: sin capacidades de visión ni audio.
- Idiomas soportados no disponibles.
- Licencia Apache 2.0 heredada del base; las condiciones concretas de uso comercial a través de la API no se detallan en la información proporcionada.
- Región US por defecto; EU y Asia bajo petición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoundlessNetworksInc/inkling-2-mini-abliterated
- Página del modelo en Boundless: https://boundless.network/models/boundless/inkling-2-mini-abliterated
- Documentación y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Guía Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guía Codex CLI: https://inference.boundless.network/docs/harness-codex-cli
- Guía OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guía Hermes: https://inference.boundless.network/docs/harness-hermes
- Guía Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
- DeepSeek V4.1 Flash 1017 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; sin URL directa en la información disponible)

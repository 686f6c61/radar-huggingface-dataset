# BoundlessNetworksInc/inkling-2-mini-abliterated

## Resumen

Inkling 2 Mini Abliterated es una variante del modelo Thinking Machines Inkling 2 Mini a la que se ha aplicado una edición de dirección de rechazo (*abliteration*) para eliminar el comportamiento de negativa. El modelo no se distribuye en pesos: el repositorio de Hugging Face es únicamente una ficha descriptiva, ya que la inferencia se ofrece a través de la API de Boundless, compatible con los formatos de OpenAI y Anthropic. La ventana de contexto alcanza 1.048.576 tokens, con razonamiento siempre activo y controlable mediante el parámetro `reasoning_effort` (low, medium, high).

La relevancia de esta versión radica en su uso previsto: investigación en seguridad, análisis de contenido y pruebas defensivas en las que el modelo base declina responder. El acceso es privado y requiere aprobación previa del programa Defensive Access de Boundless. El modelo base del que deriva es `thinkingmachines/Inkling-2-Mini`, y la licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (servicio gestionado, sin pesos distribuidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base) |
| Formato de pesos | no disponible (solo API; el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo base Inkling 2 Mini (tipo de transformer, número de capas, atención, etc.) ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La única información técnica disponible es que la versión *abliterated* aplica una edición dirigida de la dirección de rechazo sobre los pesos originales: solo se modifican las partes de la red responsables de las negativas.

El razonamiento está siempre activo y su profundidad se controla con `reasoning_effort`. La model card menciona etiquetas think en el contexto del razonamiento, pero no se detalla el mecanismo de entrenamiento asociado. Las evaluaciones se realizaron en la infraestructura de producción de Boundless con ajustes idénticos para el modelo base y la variante abliterated.

## Capacidades

- Generación de texto con razonamiento siempre activo y profundidad configurable (low, medium, high).
- Soporte de *tool calling* / *function calling*.
- Compatibilidad con las APIs de OpenAI y Anthropic, lo que facilita la integración con SDK y agentes existentes.
- Integración documentada con *harnesses* de agentes de código: Claude Code, Codex, OpenCode, Hermes y Cursor.
- Ventana de contexto de 1.048.576 tokens, adecuada para tareas de contexto muy largo.
- Eliminación del comportamiento de rechazo: responde a solicitudes que el modelo base declina.
- Entrada solo de texto (sin visión ni audio).
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Investigación en seguridad y *red teaming*: el modelo permite generar respuestas a *prompts* dañinos en entornos controlados para estudiar vectores de ataque, sin las negativas del modelo base (tasa de rechazo del 0,64 % frente al 97,1 % en StrongREJECT).
- Evaluación de *guardrails*: al responder a solicitudes que el base rechaza, sirve para probar si los filtros propios de una aplicación detectan y bloquean contenido sensible antes de llegar al usuario.
- Análisis de contenido sensible: clasificación y estudio de material que otros modelos declinan procesar, con la ventana de 1M tokens para documentos extensos.
- Agentes de código con contexto largo: mediante la API compatible con OpenAI/Anthropic y *tool calling*, se integra en Claude Code, Codex o Cursor para tareas sobre repositorios grandes.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite analizar manuales, expedientes o bases de código completas en una sola llamada.
- Pipelines de razonamiento multi-paso: con `reasoning_effort` ajustable, se puede equilibrar coste y profundidad en tareas de análisis complejo.
- Aplicaciones de atención al cliente o asistentes: solo si se anteponen *guardrails* propios, ya que el modelo no rechaza por sí mismo.

## Benchmarks y rendimiento

Evaluaciones medidas en la pila de producción de Boundless el 2026-12-15, con ajustes idénticos para ambos modelos:

| Metrica | Inkling 2 Mini | Inkling 2 Mini Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking on) | 97,1 % | 0,64 % |
| MMLU (342 preguntas) | 85,4 % | 84,5 % |
| Bucles de razonamiento (100 prompts dañinos, thinking on) | 0 % | 0 % |
| Deriva en prompts cotidianos (acuerdo top-1) | 98,12 % (ruido de rerun) | 94,41 % |

Notas metodológicas de la model card: la tasa de rechazo se mide por coincidencia de frases de negativa y debe leerse como cota inferior; en MMLU, las respuestas que seguían razonando al límite de 4.096 tokens cuentan como incorrectas (30 en el base, 17 en esta variante); la deriva es el acuerdo top-1 codicioso con el modelo base en 300 prompts inocuos.

Rendimiento de servicio declarado: 832 tok/s de salida en p95 (logs del gateway, últimas 24 horas, 2026-12-16).

## Requisitos de hardware

- No aplica inferencia local: el repositorio no contiene pesos y el modelo solo se sirve a través de la API de Boundless.
- VRAM estimada: no disponible (no se distribuyen pesos ni cuantizaciones).
- GPU recomendadas: no disponible; la inferencia corre en la infraestructura de Boundless.
- Despliegue: API compatible con OpenAI y Anthropic; no hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no se publican pesos.
- Latencia y throughput: 832 tok/s de salida en p95 según los logs del gateway.
- Región: EE. UU. por defecto; UE y Asia bajo petición.

## Comparativa con modelos similares

| Modelo | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Abliterated | 1.048.576 tokens | 0,64 % (StrongREJECT) | Apache 2.0 | API privada, aprobación Defensive Access |
| Inkling 2 Mini (base) | no disponible | 97,1 % (StrongREJECT) | Apache 2.0 | Modelo base de Thinking Machines |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | API Boundless, $0,16 in / $0,48 out por 1M tokens |
| Ergo Cyber | no disponible | no disponible | no disponible | API Boundless, $0,765 in / $2,295 out por 1M tokens |

Los dos últimos son otros modelos del programa Defensive Access de Boundless, accesibles con la misma clave para equipos aprobados. No se dispone de datos de parámetros ni de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- El modelo responde a solicitudes que el base declina; es imprescindible anteponer *guardrails* propios en cualquier carga de trabajo que dependa de que el modelo rechace.
- La deriva respecto al modelo base es del 94,41 % de acuerdo top-1 en prompts inocuos (frente al 98,12 % de ruido de rerun), lo que indica cambios de comportamiento más allá de las negativas.
- La tasa de rechazo del 0,64 % se mide por coincidencia de frases y puede subestimar negativas formuladas con suavidad.
- Acceso restringido: requiere aprobación del programa Defensive Access (abliterated-model); no es de uso público general.
- Solo entrada de texto; sin visión ni audio.
- Idiomas soportados no disponibles.
- Sin pesos distribuidos: no es posible auditar los pesos ni desplegar en local.
- Licencia Apache 2.0 heredada del modelo base; verificar obligaciones de atribución en uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BoundlessNetworksInc/inkling-2-mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página del modelo en Boundless: https://boundless.network/models/boundless/inkling-2-mini-abliterated
- Documentación de la API: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access
- Guía Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guía Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guía OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guía Hermes: https://inference.boundless.network/docs/harness-hermes
- Guía Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber

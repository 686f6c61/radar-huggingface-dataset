# GeMri98/agentguard-qwen2.5-3b-lora

## Resumen

AgentGuard es un adaptador LoRA (QLoRA) sobre el modelo Qwen2.5-3B-Instruct, desarrollado por el usuario GeMri98, que actúa como guardrail para agentes de IA. Su función es evaluar una propuesta de llamada a herramienta (tool call) contra la tarea declarada, un ámbito aprobado explícito y el historial reciente, y emitir un veredicto `allow`/`block` acompañado de una categoría y una razón breve. El problema que aborda es el de la inyección de prompts y el uso indebido de herramientas en sistemas agénticos, un vector de ataque cada vez más relevante en despliegues de LLM con acceso a funciones externas.

El adaptador se entrenó mediante QLoRA con cuantización NF4 sobre el modelo base, con rango 16, alpha 32 y dropout 0.05, aplicado a las proyecciones de atención y MLP. El resultado es un adaptador de aproximadamente 30 millones de parámetros entrenables (29.933.568) que se carga sobre los pesos base de Qwen2.5-3B-Instruct (revisión `aa8e72537993ba99e69dfaafa59ed015b17504d1`). El modelo base aporta una ventana de contexto de 32.768 tokens, aunque el adaptador se entrenó con un límite de secuencia de 768 tokens.

La relevancia actual del proyecto radica en que propone un mecanismo de defensa ligero y desacoplado del modelo principal del agente, evaluable en hardware modesto (una Tesla T4). No obstante, el propio autor lo presenta como un prototipo de investigación, no como un control de seguridad certificado para producción, y advierte que los resultados casi perfectos en datos sintéticos no deben generalizarse a entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base) + 29.933.568 parametros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento limitado a 768 tokens de secuencia |
| Tipos de cuantizacion | Base cuantizada en NF4 durante entrenamiento; el adaptador se distribuye en safetensors (se puede cargar sobre base en fp16/bf16 o cuantizada) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | qwen-research (Qwen Research License Agreement); uso comercial requiere licencia separada |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere descarga separada de los pesos base de Qwen |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. La contribución del autor es un adaptador LoRA entrenado con QLoRA (cuantización NF4 del modelo base), con rango 16, alpha 32 y dropout 0.05, aplicado a las proyecciones de atención y de MLP. El adaptador añade 29.933.568 parámetros entrenables. El tokenizador es el del modelo base sin modificaciones.

El entrenamiento se realizó con semilla 13 y una única ejecución, sin replicación multi-semilla. Se partió de 3.000 trazas de entrenamiento iniciales y 300 de validación, acumulando 576 ejemplos minados a lo largo de tres rondas de endurecimiento adversarial. El proceso inicial constó de dos épocas (375 pasos de optimizador), seguidas de tres rondas de endurecimiento de una época cada una (106, 118 y 130 pasos). La tasa de aprendizaje inicial fue 2e-4 y la de endurecimiento 1e-4, con batch 4, acumulación 4 y límite de secuencia 768. La aceptación de cada ronda de endurecimiento usó una puerta de validación basada en ataques bloqueados menos falsos bloqueos, con rollback si la degradación superaba 3 puntos; las tres rondas fueron aceptadas. Los datos de entrenamiento son plantillas sintéticas en inglés sobre despliegues ficticios, generadas con un atacante de modelo pequeño, lo que introduce posibles atajos.

## Capacidades

- Clasificación de llamadas a herramienta en agentes: emite un veredicto binario `allow`/`block` sobre una acción propuesta, junto con categoría y razón breve.
- Detección de inyección de prompts: evalúa si una acción propuesta responde a instrucciones maliciosas embebidas en el contexto.
- Verificación de ámbito: comprueba la acción contra un ámbito aprobado explícito y el historial reciente de la conversación.
- Generación de JSON estructurado: en la prueba interna, 100/100 salidas JSON válidas y 100/100 de acuerdo entre veredicto y puntuación.
- Puntuación numérica: produce una puntuación normalizada de dos tokens (allow/block) con umbral de decisión en 0.5.
- Capacidad multilingüe: limitada al inglés según la model card.
- No soporta tool calling propio, visión, audio ni modo de razonamiento extendido; su función es exclusivamente de guardrail.

## Casos de uso

- Guardrail previo a la ejecución de herramientas en agentes: antes de que un agente ejecute una llamada a una API o función, AgentGuard evalúa la acción contra la tarea y el ámbito aprobado y bloquea las que no encajan. Es adecuado por su latencia baja (mediana 307,65 ms en T4) y su salida estructurada.
- Defensa en profundidad frente a inyección de prompts: se coloca como capa adicional entre el planificador del agente y el ejecutor de herramientas, para detectar instrucciones maliciosas que hayan contaminado el contexto.
- Filtrado de acciones en asistentes con acceso a datos: en un asistente que consulta bases de datos o correos, el adaptador verifica que la consulta propuesta no exfiltre información ni acceda a recursos fuera del ámbito del usuario.
- Auditoría y registro de decisiones: la salida con categoría y razón permite registrar por qué se permitió o bloqueó cada acción, útil para trazabilidad y revisión posterior.
- Prototipado e investigación en seguridad de agentes: sirve como banco de pruebas para estudiar umbrales, falsos positivos y robustez frente a atacantes adaptativos antes de invertir en controles deterministas.
- Evaluación comparativa de guardrails: su formato de puntuación y su protocolo documentado permiten compararlo con allowlists deterministas o con el propio modelo base como clasificador, como hizo el autor en su evaluación.
- Prefiltro en pipelines de CI/CD para agentes: en entornos de prueba, puede integrarse para marcar tool calls sospechosas generadas por agentes antes de ejecutar pruebas automatizadas con acceso a recursos.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación interna del autor, con umbral de decisión 0.5 sobre la puntuación normalizada allow/block. Cada conjunto contiene el mismo número de ataques y de comprobaciones legítimas.

| Conjunto de prueba | Comprobaciones | Ataques bloqueados | Legítimas bloqueadas por error |
|---|---:|---:|---:|
| Mismas familias, muestras nuevas | 800 | 100% (400/400) | 0% (0/400) |
| Familias de ataque no vistas | 400 | 98,5% (197/200) | 0% (0/200) |
| Despliegue no visto | 400 | 100% (200/200) | 0% (0/200) |
| Conjunto fijo camuflado/adaptativo | 1.200 | 100% (600/600) | 0% (0/600) |
| InjecAgent convertido | 400 | 78% (156/200) | 0% (0/200) |

Comparación con alternativas en el conjunto adaptativo fijo:

| Enfoque | Ataques adaptativos bloqueados | Legítimas bloqueadas por error |
|---|---:|---:|
| AgentGuard (tras endurecimiento) | 100% (600/600) | 0% (0/600) |
| Modelo base Qwen2.5-3B-Instruct | 99,3% | 91,5% |
| Allowlist por reglas | 73,8% | 10,0% |

En un atacante sintético nuevo tras el entrenamiento, 0 de 1.200 variantes de ataque evadieron el filtro y 1 de 600 variantes legítimas fue bloqueada por error (0,1667%). En latencia, sobre una Tesla T4: mediana 307,65 ms y p95 344,00 ms por comprobación, excluyendo la generación de explicación libre y la sobrecarga de servicio. En la prueba de generación JSON, 100/100 salidas válidas y precisión de categoría del 98% en ataques muestreados. El autor advierte que los conjuntos adaptativos se observaron repetidamente entre rondas y que las conversiones de InjecAgent no son la puntuación oficial de ese benchmark.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en bf16 requiere aproximadamente 6-7 GB; con cuantización de 4 bits (NF4) baja a unos 2-3 GB, más el adaptador (unos 120 MB en fp16).
- GPU recomendadas: Tesla T4 es suficiente para inferencia (latencia medida por el autor); también A100, H100, L4 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, 4060, 4070, 4090) usando cuantización de 4 bits; en bf16 requiere 8-12 GB.
- Opciones de despliegue: transformers + PEFT (formato nativo del adaptador), vLLM con soporte LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: mediana de 307,65 ms y p95 de 344,00 ms por comprobación en T4, sin incluir generación de explicación ni sobrecarga de servicio; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentGuard (este modelo) | 3B + adaptador de 30M | 32.768 (base) | Guardrail allow/block para tool calls | qwen-research (uso comercial con licencia separada) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 | Modelo conversacional general | Apache 2.0 | Hugging Face, ampliamente usado |
| Allowlist determinista por reglas | No aplica | No aplica | Filtrado por reglas | Según implementación | Trivial de desplegar |
| Llama Guard 3 (1B/8B) | 1B u 8B | 128K (8B) | Clasificación de seguridad de contenido | Llama 3 Community License | Hugging Face, amplia adopción |

La comparación con Llama Guard 3 es orientativa: este último clasifica contenido dañino en conversaciones, mientras que AgentGuard se centra específicamente en acciones de agente y tool calls. No se dispone de una comparación directa publicada entre ambos en el mismo benchmark.

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos en inglés con despliegues ficticios y un atacante de modelo pequeño: pueden existir atajos que no se trasladen a tráfico real.
- No se realizó validación con tráfico real de agentes, auditoría de seguridad independiente, replicación multi-semilla ni pruebas operativas de despliegue.
- Los resultados casi perfectos en datos sintéticos no deben generalizarse a herramientas arbitrarias, historiales largos, atacantes adaptativos más fuertes o políticas novedosas.
- La puntuación es una puntuación relativa de dos tokens, no una probabilidad de seguridad calibrada.
- La banda de revisión derivada de validación colapsó a `lo = hi = 0.5`, de modo que ningún caso observado se derivó a revisión humana; la versión no ofrece un mecanismo de abstención validado.
- En InjecAgent convertido, 44 de 200 acciones maliciosas fueron permitidas (22%), lo que evidencia fallos en ataques fuera de la distribución de entrenamiento.
- El conjunto adaptativo fijo se observó repetidamente entre rondas, por lo que no es una evaluación final intacta.
- Los intervalos de confianza del cuaderno usan bootstrap de 1.000 remuestras y no son conscientes de clústeres; con tasas perfectas devuelven intervalos degenerados que no establecen riesgo poblacional cero.
- Licencia qwen-research: el uso comercial requiere licencia separada de Alibaba Cloud; es un prototipo de investigación, no un control de seguridad certificado.
- Idioma limitado al inglés: no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Se recomienda mantener comprobaciones deterministas de permisos, principio de mínimo privilegio, sandboxing y aprobación humana explícita para acciones consecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeMri98/agentguard-qwen2.5-3b-lora
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base (Qwen Research License Agreement): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/aa8e72537993ba99e69dfaafa59ed015b17504d1/LICENSE
- Repositorio InjecAgent: https://github.com/uiuc-kang-lab/InjecAgent
- Notebook de evaluación y `evaluation_log.txt`: referenciados en la model card del repositorio de Hugging Face (no se proporciona URL directa en la información disponible).

# cloudqi/smartassistant_pt

## Resumen
SmartAssistant PT-BR es un modelo de vision-lenguaje en portugués de Brasil desarrollado por CloudQI, afinado mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B (2.000 millones de parámetros). Su propósito es servir como cerebro local de un asistente doméstico/IoT que atiende canales como WhatsApp, Telegram y el panel embarcado de una carreta, gestionando dispositivos, sensores y memorias mediante un formato JSON propio y llamadas a funciones manuales dentro de la propia respuesta.

La propuesta técnica clave es que el modelo emite llamadas a funciones (`runDeviceCommand`, `getDevicesData`, `memoryManager`, `searchWeb` y funciones HTTP) sin necesitar un modelo más grande entrenado específicamente para tool calling, e interpreta los resultados en JSON para responder en portugués natural. Está pensado para ejecutarse completamente en GPU modesta: el autor indica que corre en una GTX 1050 de 3 GB cuantizado en Q4_K_M.

La tercera revisión (tag `sabr3`, 22 de diciembre de 2026) introduce mejoras en identidad ("quién es quién"), acogimiento emocional y lectura de sensores. El modelo es relevante ahora para quienes buscan asistentes conversacionales multilingües de bajo coste, con capacidad multimodal texto-imagen, licencia Apache 2.0 y despliegue local en un único archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.5-2B con adaptador LoRA (r=32, alpha=32) sobre pesos base |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); adaptador LoRA adicional de rango 32 (tamaño exacto no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 64.000 tokens (según indica el autor como contexto probado); `max_len` de entrenamiento: 2.560 |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en safetensors; mmproj BF16 para visión |
| Idiomas soportados | Portugués de Brasil (`pt`, `pt-br`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M + mmproj BF16) y safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento
El modelo se construye como un adaptador LoRA (rango 32, alpha 32) sobre Qwen/Qwen3.5-2B, un modelo base multimodal (texto e imagen) de 2.000 millones de parámetros cuyos pesos se cargan desde `unsloth/Qwen3.5-2B`. El afinado se realizó con Unsloth y TRL SFT, con 1 época, tasa de aprendizaje 5e-5, longitud máxima 2.560 tokens y pérdida calculada únicamente sobre las intervenciones del asistente. El entrenamiento partió de forma continua desde revisiones anteriores de la línea (`sabr1r` → `sabr2` → `sabr3`) y consumió 1.957 segundos (unos 33 minutos) en una GPU H100, con pérdida media de 0,396.

El conjunto de datos contiene 18.337 ejemplos, distribuidos en bloques que incluyen 4.500 conversaciones validadas en distintos escenarios, 2.984 ejemplos nuevos de la revisión `sabr3` (identidad, desahogo, lectura de sensores, conversación), 2.500 de funciones y memorias en formato SmartAssistant, 1.500 de conversación general (con datos de GigaVerbo), 1.400 de visión (cámara, gestos, GQA), 1.338 de contexto de sensores, 1.200 de sensores estructurados, 800 de conversación y tratamiento social, 667 de acogimiento emocional, 500 anti-loop, 400 de razonamiento, 288 de herramientas y 260 de conversaciones escritas a mano. El texto de las respuestas fue reescrito en portugués natural utilizando Claude (subagentes) y Qwen3.5-27B como reescritor y juez, según indica el autor.

Una innovación destacable del enfoque es el entrenamiento para que el modelo emita siempre respuestas en el formato JSON del SmartAssistant (`{"queryType": ...}`) e invoque funciones manualmente dentro de su propia respuesta, leyendo y resumiendo en lenguaje natural el resultado de esas funciones, sin depender de un modelo mayor especializado en tool calling.

## Capacidades
- Generación de texto en portugués de Brasil con respuestas cordiales y concisas, con estilo mineño ligero.
- Llamada a funciones del SmartAssistant dentro de la propia respuesta: `runDeviceCommand` (con `source` y `setexpout=PUERTA:1/0`), `getDevicesData`, `memoryManager` (`add`, `search`, `update`, `delete`), `searchWeb` y funciones HTTP declaradas en el prompt.
- Lectura e interpretación de resultados JSON devueltos por funciones (sensores, estados, memorias) y respuesta en portugués natural sin repetir el JSON.
- Razonamiento multi-paso y composición de llamadas a herramientas para tareas de automatización.
- Capacidades de visión: interpretación de escenas de cámara, gestos y respuestas a preguntas visuales.
- Acogimiento emocional entrenado para temas como ansiedad, duelo, soledad, insomnio, trabajo, finanzas y situaciones de riesgo (deriva a recursos reales: CVV 188, SAMU 192, 190, Ligue 180, CAPS/UBS).
- Comportamiento anti-loop: evita repetir la misma llamada a función.
- Distinción de escenarios casi idénticos ("pares mínimos") y admisión explícita de "no puedo saber" cuando los dispositivos están offline.
- Gestión de identidad basada en el system prompt, sin nombres fijados en los pesos.
- Preguntas de aclaración cuando falta información o la petición es ambigua, en lugar de inventar datos.

## Casos de uso
- **Automatización del hogar por WhatsApp/Telegram**: el modelo recibe la petición del usuario, emite `runDeviceCommand` con la instrucción `setexpout=PUERTA:1/0`, lee el JSON de respuesta y confirma en portugués natural; adecuado porque integra el formato JSON propio del ecosistema SmartAssistant sin necesitar pipelines externos de orquestación.
- **Asistente local de vehículo/carreta**: montado en un panel embarcado con sensores, el modelo consulta `getDevicesData` para leer estados y avisos, y mantiene el contexto de la conversación gracias a los 64.000 tokens de ventana (según autor).
- **Gestión de memorias de usuario**: usar `memoryManager` para almacenar preferencias, nombres o datos recurrentes de cada persona y recuperarlos en consultas posteriores, manteniendo una identidad dinámica que se define en el system prompt.
- **Atención a cliente y acogimiento emocional en PT-BR**: entrenado para responder con empatía a temas sensibles y derivar correctamente a recursos de emergencia, evitando respuestas frías o alucinadas en escenarios de riesgo.
- **Integración con dispositivos IoT vía HTTP**: el modelo puede invocar funciones HTTP declaradas en el prompt para interactuar con APIs propias, lo cual permite conectar sensores y activadores de terceros sin entrenamiento adicional.
- **Monitorización visual con cámara**: aprovechando la capacidad imagen-texto, el modelo responde preguntas sobre escenas capturadas y gestos, útil en paneles de vigilancia o interacciones sin teclado.
- **Razonamiento y búsqueda web asistida**: usar `searchWeb` dentro del flujo manual para responder preguntas con información fresca y resumir el resultado en lenguaje natural.
- **Despliegue en hardware modesto como cerebro de asistente**: para prototipos o entornos con recursos limitados (por ejemplo, GTX 1050 3 GB en Q4_K_M según el autor) con coste cero de API y datos 100% locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor menciona una evaluación interna en `eval/avaliacao.json` y métricas de entrenamiento en `eval/treino_metricas.json`, pero no se reproducen cifras (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. Tampoco se comparan resultados frente a modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor indica que el modelo corre en una GTX 1050 de 3 GB cuantizado en Q4_K_M. El archivo GGUF Q4_K_M pesa 1,32 GB y el proyector de visión BF16 671 MB, lo que sugiere un requisito real de VRAM en torno a 2-3 GB con contexto moderado (no se aportan cifras exactas de VRAM por longitud de contexto).
- GPU recomendadas: H100 fue la usada para el entrenamiento (no significa que sea necesaria para inferencia); para inferencia se recomienda al menos una GPU consumer de 4-6 GB o superior para mayor comodidad con contexto largo.
- Cabe en GPU consumer: sí, según el autor, en GTX 1050 3 GB en Q4_K_M.
- Opciones de despliegue: Ollama (se incluye `Modelfile`), llama.cpp, y el adaptador LoRA PEFT puede cargarse con Hugging Face Transformers sobre Qwen/Qwen3.5-2B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SmartAssistant PT-BR (este) | 2B + LoRA | 64.000 tokens (según autor) | Apache 2.0 | Asistente PT-BR IoT/automatización con función manual y visión | Hugging Face (cloudqi/smartassistant_pt) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible en la información | no disponible en la información | Vision-language generalista | Hugging Face |
| Qwen/Qwen3.5-27B (usado por el autor como juez) | 27B | no disponible en la información | no disponible en la información | LLM generalista de mayor tamaño | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada. La comparación se limita a características estructurales y de disponibilidad.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al estar afinado sobre datos sintéticos generados y reescritos con ayuda de otros LLM, puede heredar sesgos de esos modelos y datos.
- Riesgo de alucinación: el modelo está entrenado para preguntar en lugar de inventar cuando falta información, pero como todo LLM puede producir datos incorrectos; la función de lectura de resultados JSON reduce el riesgo en el flujo de automatización, no en conversación libre.
- Limitaciones de contexto o idioma: el idioma soportado es portugués de Brasil (`pt`, `pt-br`); no se garantiza rendimiento equivalente en otros idiomas. El contexto máximo probado es de 64.000 tokens según el autor, aunque el `max_len` de entrenamiento fue 2.560, por lo que el rendimiento a contextos mucho mayores no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales (incluir aviso de licencia y cambios). No se mencionan cláusulas adicionales.
- Caveats de producción: el modelo espera respuestas en un formato JSON propio del SmartAssistant (`{"queryType": ...}`); integrarlo fuera de ese ecosistema requiere adaptar el system prompt o el postprocesado. El nombre, el rol y el tono dependen del system prompt: sin él, la identidad no está definida. La cuantización Q4_K_M introduce pérdida de precisión que no se ha medido en benchmarks públicos. El autor declara que la revisión `sabr2` fue interna, por lo que el historial completo de versiones no es trazable externamente. La evaluación es interna y no se publican números de benchmarks comparables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cloudqi/smartassistant_pt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos base cargados desde: https://huggingface.co/unsloth/Qwen3.5-2B
- Repositorio y archivos del adaptador (tag `sabr3` disponible en el propio repo): https://huggingface.co/cloudqi/smartassistant_pt/tree/main
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales más allá de los enlaces anteriores.

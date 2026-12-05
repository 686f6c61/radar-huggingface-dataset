# faradailab/guard-liquid-d1

## Resumen

FaradAiGuard Liquid d1-3B Security Decision SLM es un modelo de decisión especializado en seguridad, desarrollado por FaradAiLab a partir del modelo base LiquidAI/d1-3B. Su función no es generar texto libre, sino emitir un veredicto estructurado (ALLOW o BLOCK) con una puntuación de riesgo, una justificación técnica y, cuando procede, un identificador CWE. Está pensado como componente de una capa de política de seguridad (policy enforcement) dentro de pipelines y agentes.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M) y está preconfigurado con un Modelfile para Ollama, de modo que puede ejecutarse con un único comando sin compilación ni configuración local. Su diseño se apoya en el modelo base d1 de Liquid AI, del que hereda una arquitectura de tipo no autorregresivo, y añade lo que el autor denomina Root Intent Isolation junto con una puntuación de amenaza en un único paso forward.

Es relevante porque propone un patrón distinto al del LLM generativo convencional para tareas de clasificación de seguridad: salida restringida por gramática GBNF, JSON estrictamente validado y una latencia potencialmente baja al no requerir decodificación token a token. La información pública disponible es escasa: no se detallan datos de entrenamiento, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva, derivada de LiquidAI/d1-3B (arquitectura exacta del base no detallada en la informacion disponible) |
| Parametros totales | 2.697.198.592 (aproximadamente 2,7 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (guard-liquid-d1.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B-GGUF, un modelo de aproximadamente 2,7 mil millones de parámetros. La model card describe el resultado como un modelo de decisión no autorregresivo con Root Intent Isolation y puntuación de amenaza en un solo paso forward. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para la tarea de seguridad.

La innovación técnica destacable es la restricción de la salida mediante una gramática GBNF preconfigurada en el Modelfile de Ollama, que fuerza un esquema JSON cerrado con cuatro campos (verdict, risk_score, reason, cwe). Esto elimina la variabilidad de formato típica de los LLM generativos y facilita el consumo programático del resultado. No se detallan en la información disponible otras innovaciones como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Clasificación de seguridad binaria: emite un veredicto ALLOW o BLOCK sobre la entrada evaluada.
- Puntuación de riesgo: devuelve un risk_score continuo entre 0.0 y 1.0.
- Justificación técnica: genera un campo reason con una explicación breve de seguridad.
- Mapeo a CWE: incluye un campo cwe con el identificador correspondiente o cadena vacía.
- Salida estructurada garantizada: JSON validado mediante gramática GBNF, sin texto adicional.
- Integración con Ollama: ejecución directa mediante el comando indicado en la model card.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere uso a través de la infraestructura de inferencia de Hugging Face.
- Modelo conversacional: la etiqueta conversational indica soporte de formato de diálogo, aunque la tarea principal es de decisión.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Filtrado de prompts en produccion: colocar el modelo delante de un LLM generativo para clasificar cada petición entrante como ALLOW o BLOCK antes de reenviarla, usando el risk_score para definir umbrales y el campo cwe para registrar la categoría de amenaza.
- Moderacion de contenido en aplicaciones de chat: evaluar mensajes de usuario en tiempo real y bloquear aquellos que superen un umbral de riesgo, aprovechando la salida JSON estricta para integrarla directamente en la lógica de la aplicación.
- Guardrail en pipelines de agentes: intercalar el modelo como paso de validación entre la salida de un agente y la ejecución de una herramienta, de modo que las acciones con riesgo alto se detengan antes de tener efecto.
- Analisis de seguridad en CI/CD: procesar descripciones de cambios, mensajes de commit o fragmentos de código en un pipeline y marcar automáticamente los que se clasifiquen como sospechosos, con el CWE asociado como etiqueta para el revisor.
- Enrutamiento de alertas en SOC: usar el risk_score como señal de triaje para priorizar eventos de seguridad y derivar los de mayor puntuación a revisión humana, reduciendo el volumen de alertas que llega a los analistas.
- Despliegue en entornos con recursos limitados: al distribuirse en GGUF Q4_K_M y ejecutarse con Ollama, puede correr en estaciones de trabajo o servidores modestos sin GPU dedicada de gran capacidad, lo que facilita su uso como componente local de seguridad.
- Evaluacion de contenido generado: clasificar respuestas de un modelo antes de mostrarlas al usuario final, bloqueando aquellas que el modelo de guardia considere de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M y aproximadamente 2,7 mil millones de parámetros, la estimación razonable ronda los 2 GB de pesos, más overhead de contexto y runtime; el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 6-8 GB de VRAM o más debería poder alojarlo; no se dispone de cifras oficiales.
- Cabe en GPU consumer: sí, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: Ollama es la vía documentada (ollama run hf.co/faradailab/guard-liquid-d1:latest). También es compatible con llama.cpp por el formato GGUF; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El diseño no autorregresivo y de un solo paso forward sugiere latencia baja, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| faradailab/guard-liquid-d1 | ~2,7 B | No disponible | Clasificacion de seguridad con salida JSON | Apache 2.0 | GGUF |
| LiquidAI/d1-3B (base) | ~3 B | No disponible | Modelo generativo general | No disponible en la informacion | GGUF |
| Modelos guardrail genericos de la misma categoria | No disponible | No disponible | Clasificacion o moderacion | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Información muy escasa: no se documentan datos de entrenamiento, idiomas, contexto ni evaluación, lo que dificulta estimar su fiabilidad real.
- Riesgo de alucinación y falsos positivos/negativos: al ser un modelo de decisión, un veredicto incorrecto puede bloquear tráfico legítimo o dejar pasar amenazas; requiere validación con un conjunto propio antes de producción.
- Sesgos desconocidos: al no publicarse la composición del dataset, no es posible evaluar sesgos por idioma, dominio o tipo de entrada.
- Cobertura de idiomas no confirmada: la model card no indica qué idiomas soporta; no debe asumirse un rendimiento multilingüe.
- Dependencia del esquema GBNF: la salida estricta depende de que el runtime respete la gramática; fuera de Ollama o llama.cpp con la configuración adecuada, el formato puede no garantizarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base LiquidAI/d1-3B, cuya licencia no se detalla en la información disponible.
- Madurez: con 110 descargas y 0 likes en el momento de la consulta, es un modelo reciente y con poca validación comunitaria; no se recomienda como única capa de seguridad.
- Fecha de creación en el Hub (2026-10-29) y actualización (2026-11-03): el proyecto parece muy reciente, sin historial de versiones estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faradailab/guard-liquid-d1
- Repositorio del proyecto: https://github.com/FaradAiLab/FaradAiGuard
- Modelo base: https://huggingface.co/LiquidAI/d1-3B-GGUF

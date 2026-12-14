# GyrTech/saif-0.8b-r3

## Resumen

Saif 0.8B r3 es un modelo de decisión tipada desarrollado por GyrTech, construido como un merge de varios modelos de decisión entrenados de forma independiente sobre el backbone Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo al uso, no produce texto: recibe un estado (un correo, un ticket, una factura, un log de chat, una traza de agente o una fila tabular) junto con una o varias preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas para cada opción en un único forward pass.

El modelo tiene 752.393.024 parámetros (aproximadamente 0,8B), usa una arquitectura Qwen3.5 de 24 capas con 1024 dimensiones ocultas y embeddings de salida atados en bfloat16, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors. Su relevancia radica en que propone un paradigma distinto al de los LLM generativos: en lugar de generar una respuesta en lenguaje natural que luego hay que parsear, expone directamente logits sobre códigos de opción de un solo token, lo que simplifica la integración en pipelines de clasificación y toma de decisiones automatizada.

El autor reporta una puntuación de 57,38 en el panel público de Decision Index 0.3 (puntuación bruta 68,32 sobre 140.178 peticiones puntuadas) usando el motor de decisión incluido en el propio repositorio. El modelo está etiquetado como `text-classification` en el Hub y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (24 capas, 1024 dimensiones ocultas, embeddings de salida atados) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone Qwen/Qwen3.5-0.8B, un transformer de 24 capas con 1024 dimensiones ocultas y embeddings de salida atados, distribuido en bfloat16. Sobre esa base, GyrTech aplica técnicas avanzadas de merging —concretamente extrapolación de vectores de tarea que amplifica la contribución combinada de todas las fuentes más allá de un promedio simple— para fusionar varios modelos de decisión entrenados de forma independiente en un único modelo. Todos los modelos upstream combinados son Apache-2.0 y se acreditan en el archivo NOTICE del repositorio.

El modelo no se ha entrenado para generar texto libre: emite logits de modelado de lenguaje que un motor de decisión externo convierte en decisiones. El motor incluido en el repositorio (`engine/saif_di_panel_engine.py`) renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. No se trunca nada y ninguna opción se descarta: un prompt que exceda el contexto del modelo se reporta como no soportado en lugar de responderse. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni el uso de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación y toma de decisiones tipada: recibe un estado (correo, ticket, factura, log de chat, traza de agente o fila tabular) y una o varias preguntas de tipo `choice` o `noul`, devolviendo probabilidades calibradas por opción en un único forward pass.
- Puntuación por logits de opción: cada opción se evalúa mediante el logit de su código de un solo token en la última posición del prompt.
- Procesamiento de contexto completo: las capas de atención completa leen todo el prompt; los prompts que exceden la ventana se marcan como no soportados.
- No genera texto libre: el modelo emite logits de modelado de lenguaje y requiere el motor de decisión incluido para producir decisiones.
- Soporte monolingüe: solo inglés.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` en el Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con categorías (facturación, técnico, cuenta, etc.) y devuelve probabilidades por categoría en un solo forward pass, lo que permite enrutar automáticamente sin generar texto intermedio.
- Clasificación de correos entrantes: usando el cuerpo y los metadatos del correo como estado, se pregunta por la intención o el departamento destinatario; las probabilidades calibradas facilitan umbrales de confianza y escalado a revisión humana.
- Validación de facturas y documentos tabulares: una fila tabular o los campos extraídos de una factura se pasan como estado y el modelo puntúa opciones como aprobada, rechazada o requiere revisión, integrándose en pipelines de cuentas a pagar.
- Enrutamiento dentro de trazas de agente: la traza de un agente (secuencia de pasos y observaciones) se usa como estado para decidir la siguiente acción entre un conjunto cerrado de opciones, aprovechando que el modelo no necesita generar la acción en texto.
- Análisis de logs de chat para moderación o etiquetado: el log de conversación se evalúa con preguntas `choice` sobre categorías de contenido o calidad, devolviendo distribuciones de probabilidad directamente consumibles por un sistema de scoring.
- Evaluación automatizada de paneles de decisión: el modelo y su motor incluido permiten reproducir la ejecución del panel público de Decision Index 0.3 con 140.178 peticiones puntuadas, útil para benchmarking interno de sistemas de decisión.
- Señal auxiliar en pipelines de LLM generativos: las probabilidades del modelo pueden actuar como verificador o clasificador previo antes de invocar un modelo generativo más grande, reduciendo coste en casos de decisión cerrada.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Decision Index 0.3, panel publico (motor propio) | 57.38 |
| Puntuacion bruta | 68.32 |
| Peticiones puntuadas | 140,178 (`complete: true`) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La puntuación de Decision Index 0.3 es una ejecución propia del autor con el motor incluido en el repositorio, y no se ofrece comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 1,5 GB; el repositorio completo pesa 1,5 GB. La VRAM total depende del contexto y del motor de decisión, pero debería ser cómodamente inferior a 4 GB en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para los pesos; el autor no especifica GPU concretas. Una RTX 4090, A100 o H100 ejecutarían el modelo con holgura, aunque el modelo es lo bastante pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer con 4 GB o más de VRAM (por ejemplo, RTX 3060 en adelante), aunque no se documentan pruebas concretas.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`, `dtype="bfloat16"`, `device_map="cuda"`) y ejecución mediante el motor de decisión del repositorio con el comando `python -m decision_index run --engine saif_di_panel_engine:Qwen35SoupEngine`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El autor reporta 140.178 peticiones puntuadas en la ejecución del panel, pero sin tiempos asociados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GyrTech/saif-0.8b-r3 | 752.393.024 | No disponible | Merge de modelos de decision, salida por logits de opcion | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-0.8B (modelo base) | No disponible en la informacion | No disponible | LLM generativo | No disponible en la informacion | Hugging Face |
| Otros modelos de decision de ~0,8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, enfoque y licencia. No se conocen alternativas directas de decisión tipada con las que contrastar resultados.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma `en`, por lo que no se recomienda su uso en castellano u otros idiomas sin validación previa.
- No genera texto: cualquier uso que requiera una respuesta en lenguaje natural necesita un modelo generativo adicional; el modelo solo produce logits de opción.
- Requiere motor externo: los logits de modelado de lenguaje no se convierten en decisiones sin el motor de decisión incluido en el repositorio (`engine/saif_di_panel_engine.py`), cuyo comportamiento está documentado en su docstring y en el campo `provenance`.
- Sin calibración explícita: no se incluyen archivos de calibración ni de temperatura; las probabilidades son un softmax plano sobre los códigos de opción, lo que puede afectar a la fiabilidad de los umbrales de confianza.
- Hereda sesgos: al ser un merge de modelos existentes, hereda su comportamiento, incluidos los sesgos que estos arrastren.
- Licencia y términos upstream: la licencia Apache-2.0 cubre los pesos, pero los modelos upstream de decisión se listan en NOTICE y sus términos, si difieren, se aplican a las partes derivadas de ellos.
- Contexto no documentado: no se indica la longitud máxima de contexto; los prompts que la excedan se reportan como no soportados en lugar de responderse, lo que puede provocar fallos silenciosos si no se gestiona esa respuesta.
- Adopción nula en el momento de la consulta: el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Sin datos de entrenamiento: no se documentan tokens de entrenamiento, composición del dataset ni proceso de alineación, lo que limita la evaluación de riesgos de alucinación o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GyrTech/saif-0.8b-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del motor de Decision Index: https://github.com/apolinario/decision-index
- Archivo NOTICE del modelo: https://huggingface.co/GyrTech/saif-0.8b-r3/blob/main/NOTICE
- Licencia del modelo: https://huggingface.co/GyrTech/saif-0.8b-r3/blob/main/LICENSE

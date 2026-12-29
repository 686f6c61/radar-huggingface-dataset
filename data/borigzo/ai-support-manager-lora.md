# borigzo/ai-support-manager-lora

## Resumen

`borigzo/ai-support-manager-lora` es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario borigzo sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` de Alibaba Qwen. No es un modelo completo: es un conjunto de pesos de ajuste fino (unos 33 millones de parámetros entrenables, el 0,81 % del total) que transforma la salida del modelo base en un flujo estructurado de gestión de tickets de atención al cliente para una empresa ficticia con dos departamentos (microcréditos y pagos en terminales). Ante cada mensaje del cliente, el modelo devuelve un JSON con los campos `department`, `category`, `priority`, `sentiment`, `recommended_action` y `response`.

Se trata de un proyecto formativo (Capstone del módulo de fine-tuning) entrenado con datos 100 % sintéticos generados manualmente con ayuda de un asistente de IA, en un único idioma: ruso. Su interés práctico reside en que ejemplifica el patrón habitual de adaptación ligera de un LLM pequeño (4 B) a una tarea vertical muy acotada con muy pocos datos (448 filas de entrenamiento, 224 mensajes distintos) y en que publica métricas honestas comparando base y adaptador en un conjunto de test de 110 casos.

El adaptador solo funciona correctamente si se aplica el prompt de sistema del proyecto (que enumera los valores permitidos de cada campo y las reglas de la empresa) y, según su autor, debe ir acompañado de reglas de código (escalado y validación de importes); no está pensado para sustituir a un operador humano ni para decisiones financieras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507; capas lineales de atención y MLP |
| Parametros totales | No disponible en el adaptador (repo de 0,1 GB); el modelo base Qwen3-4B ronda los 4 000 M |
| Parametros activos | No aplica (modelo denso, no MoE). LoRA entrenable: ≈33 M (0,81 %) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_length=2048`); contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se carga sobre el base en bfloat16 (según el ejemplo de la model card). Otros formatos (GGUF, AWQ) no disponibles |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrenó con QLoRA sobre `Qwen/Qwen3-4B-Instruct-2507`: la base se cargó cuantizada en 4-bit NF4 y se añadieron adaptadores LoRA con rango `r=16`, `alpha=32`, `dropout=0.05` en todas las capas lineales de atención y MLP, lo que da aproximadamente 33 millones de pesos entrenables (0,81 % del modelo base). El entrenamiento duró 3 épocas con tasa de aprendizaje `2e-4`, planificador coseno, batch efectivo de 16 y `max_length=2048`, calculando la pérdida únicamente sobre la respuesta (no sobre el prompt). Se ejecutó en una GPU T4 de Google Colab.

Como la pérdida de validación empeoraba tras la primera época (sobreajuste), se conservó el checkpoint de la época 1 (`load_best_model_at_end`). Los datos son completamente sintéticos: 448 filas (224 mensajes distintos) en entrenamiento, 50 en validación y 110 en test, particionados por situación y no por fila para evitar solapamiento de frases entre train y val/test. Una limitación reconocida por el autor es que los textos y las etiquetas los produjo una sola persona sin revisión por un segundo anotador.

## Capacidades

- Generación de texto en ruso orientada a la conversación de atención al cliente.
- Clasificación estructurada de cada consulta en JSON con departamento, categoría, prioridad, sentimiento, acción recomendada y borrador de respuesta.
- Priorización de tickets entre dos departamentos (microcréditos y pagos por terminal).
- Reglas empresariales implícitas inyectadas mediante prompt de sistema (valores permitidos por campo).
- Generación de borradores de respuesta al cliente para revisión del operador.
- Sin capacidades conocidas de tool calling, function calling, razonamiento multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Enrutado automático de tickets entre departamentos: el adaptador alcanza 92,7 % de acierto de departamento frente al 80,9 % del base sin adaptar, y puede colocarse delante de un sistema de ticketing para asignar cada mensaje al equipo correcto en un flujo de una sola pasada.
- Clasificación y priorización triage: mejora el acierto de prioridad del 56,4 % (base) al 81,8 % (adaptador), lo que permite ordenar la cola de soporte por urgencia con reglas de apoyo en código.
- Borrador de respuestas para operadores: el campo `response` ofrece un texto inicial que el agente humano revisa antes de enviarlo; el acierto de formato del adaptador es del 100 % (frente al 90,9 % del base).
- Análisis de sentimiento por consulta: 89,1 % de acierto, útil para detectar clientes insatisfechos y etiquetar métricas agregadas de soporte.
- Detección de escalado a humano: el campo `recommended_action` sugiere cuándo implica a un operador; en combinación con reglas en código permite controlar las escalaciones (5 escalaciones perdidas y 20 extrañas sobre 110 casos frente a 7 y 14 del base).
- Prototipado o evaluación de pipelines de soporte financiero en ruso: sirve como ejemplo reproducible de fine-tuning LoRA sobre Qwen3-4B con un dataset mínimo (448 filas), ideal para demostrar el flujo completo antes de invertir en datos reales y en un modelo más grande.
- Evaluación interna de clasificación con prompt estructurado: por su formato JSON estricto, puede emplearse como componente de pruebas en pipelines de clasificación de quejas en fintech.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre un conjunto de test de 110 casos, con el mismo prompt, reglas y decodificación greedy para base y adaptador:

| Métrica | Modelo base | Con adaptador |
|---|---|---|
| Exactitud de departamento | 80,9 % | 92,7 % |
| Exactitud de categoría | 80,9 % | 82,7 % |
| Exactitud de prioridad | 56,4 % | 81,8 % |
| Exactitud de sentimiento | 88,2 % | 89,1 % |
| Exactitud de acción recomendada | 64,5 % | 73,6 % |
| Respuestas en formato correcto | 90,9 % | 100 % |
| Escalaciones perdidas (sobre 53) | 7 | 5 |
| Escalaciones extra (sobre 57) | 14 | 20 |
| Calidad de respuesta 1–5 (juez*) | 4,33 | 3,75 |
| Tasa de alucinación en respuestas (juez*) | 11,0 % | 5,0 % |

(*) Juez: `openai/gpt-oss-120b` vía Groq, evaluando 100 de los 110 casos por límite diario de la API.

El autor concluye que el adaptador mejora la estructuración del análisis (prioridad, acción, formato) y reduce las alucinaciones del 11 % al 5 %, pero empeora la calidad textual del borrador de respuesta (4,33 → 3,75) y genera más escalaciones innecesarias. La categoría apenas mejora (80,9 % → 82,7 %).

## Requisitos de hardware

- VRAM para inferencia: el adaptador en sí pesa unas décimas de GB (repo de 0,1 GB); el modelo base Qwen3-4B en bfloat16 requiere aproximadamente 8 GB de VRAM más el overhead de contexto (2048 tokens), y en cuantización de 4 bits ronda los 2,5–3 GB en el caso del base cuantizado. No se han publicado mediciones específicas para esta configuración.
- GPU recomendadas: el autor entrenó con una T4 de Google Colab; para inferencia cabe en GPUs de consumo como RTX 3090, RTX 4070/4080/4090 (8–24 GB) y en A100/H100 si se escala a carga concurrente.
- Compatibilidad con GPU de consumo: sí, la combinación base+adaptador en bfloat16 (≈8 GB) cabe en GPUs de 12 GB o más; en 4 bits puede correr en GPUs de 8 GB.
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card), integración a través del backend del proyecto (`docker compose up`). No se documentan soportes explícitos para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT con `transformers`, sí encaja en servidores que admiten cargas PEFT (por ejemplo, TGI o vLLM en configuraciones compatibles), aunque esto último no está confirmado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| borigzo/ai-support-manager-lora | Adaptador LoRA de ≈33 M sobre base Qwen3-4B | 2048 en entrenamiento | Atención al cliente fintech en ruso con salida JSON | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4 000 M aprox. | No disponible en la información proporcionada | LLM general con instrucciones | Apache 2.0 | Hugging Face |
| Otros adaptadores para soporte en ruso de similar tamaño | No disponible | No disponible | Otro | No disponible | No disponible |

No se dispone de datos sobre modelos comparables específicos para atención al cliente fintech en ruso en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: no se puede usar sin cargar `Qwen/Qwen3-4B-Instruct-2507` y sin aplicar el prompt de sistema del proyecto; el propio autor indica que sin ese prompt el rendimiento no está garantizado.
- Los datos de entrenamiento son 100 % sintéticos y de un único dominio ficticio; el rendimiento en consultas reales será inferior.
- Las métricas se calculan sobre 110 ejemplos, por lo que diferencias de 1 o 2 respuestas pueden ser ruido estadístico.
- Calidad de los borradores de respuesta peor que la base (3,75 frente a 4,33) y más escalaciones innecesarias (20 frente a 14); el adaptador está diseñado como asistente de operador, no como sustituto.
- Soportado únicamente en ruso; no hay datos sobre comportamiento en castellano u otros idiomas.
- Entrenado y evaluado por una sola persona, sin revisión independiente de las etiquetas.
- En el despliegue real debe combinarse con reglas en código (escalado, validación de cifras); no se considera listo para toma de decisiones financieras reales.
- La evaluación por juez se realizó con un tercer modelo (gpt-oss-120b) sobre 100 de los 110 ejemplos por límite de API, lo que introduce un sesgo no auditado.
- Repositorio con 0 descargas y 0 likes: sin validación por la comunidad ni soporte conocido.

## Enlaces

- Hugging Face: https://huggingface.co/borigzo/ai-support-manager-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del proyecto (referenciado en la model card): no se proporciona URL directa en la información disponible; se menciona un backend con `docker compose up` y un módulo `src/ai_support_manager/prompting.py`.
- Paper o blog adicionales: no disponibles.

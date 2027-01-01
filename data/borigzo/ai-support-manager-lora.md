# borigzo/ai-support-manager-lora

## Resumen

`borigzo/ai-support-manager-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario borigzo. Su propósito es convertir cada mensaje de un cliente de una empresa ficticia de servicios financieros (microcréditos y pagos mediante terminales) en un JSON estructurado con los campos `department`, `category`, `priority`, `sentiment`, `recommended_action` y `response` (borrador de respuesta). El adaptador tiene unos 33 millones de pesos entrenables (0,81 % del total) y el repositorio ocupa 0,1 GB.

El proyecto es un trabajo académico (Capstone, módulo de fine-tuning) con datos íntegramente sintéticos: 448 filas de entrenamiento, 50 de validación y 110 de test, distribuidas por situaciones para evitar fugas entre particiones. Sobre el conjunto de test, el adaptador mejora la precisión de departamento (80,9 % → 92,7 %), prioridad (56,4 % → 81,8 %) y formato JSON válido (90,9 % → 100 %), y reduce la tasa de respuestas con invenciones según un juez externo (11,0 % → 5,0 %), aunque empeora la calidad del texto de respuesta (4,33 → 3,75 sobre 5) y aumenta las escalaciones innecesarias (14 → 20).

Es relevante como ejemplo reproducible de fine-tuning ligero con PEFT sobre un modelo de 4B en una GPU T4 de Colab, y como caso de estudio de los compromisos entre precisión estructural y calidad textual en tareas de triaje de soporte. No debe interpretarse como un modelo listo para producción: depende de un system prompt específico del proyecto y de reglas de negocio implementadas en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen3-4B-Instruct-2507; LoRA en todas las capas lineales de atención y MLP |
| Parametros totales | No disponible para el adaptador de forma aislada; el modelo base Qwen3-4B-Instruct-2507 tiene 4B. El adaptador contiene aproximadamente 33 millones de pesos entrenables (0,81 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length=2048`) |
| Tipos de cuantizacion | Entrenado con QLoRA en 4-bit NF4; el adaptador se distribuye en safetensors y puede aplicarse sobre el base en bf16 o cuantizado |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4B parámetros. El fine-tuning se realizó con QLoRA: modelo base cuantizado en 4-bit NF4, LoRA con `r=16`, `alpha=32`, `dropout=0.05` en todas las capas lineales de atención y MLP, lo que da lugar a unos 33 millones de pesos entrenables (0,81 % del total). Hiperparámetros: 3 épocas, `lr=2e-4`, scheduler cosine, batch efectivo 16, `max_length=2048`, pérdida calculada únicamente sobre la respuesta. El entrenamiento se ejecutó en una GPU T4 de Google Colab.

Los datos son totalmente sintéticos y fueron redactados manualmente con ayuda de un asistente de IA: 448 filas de entrenamiento (284 mensajes distintos sin contar saludos), 50 de validación y 110 de test. La partición se hizo por situaciones, no por filas, con verificación automática de formato mediante pydantic, ausencia de duplicados entre particiones y similitud máxima de 0,77 entre frases de train y test con umbral 0,8. La augmentación (copias con saludo y variantes de tarifas) se aplicó solo a train. La pérdida de validación crecía tras la primera época por sobreajuste, por lo que se conservó la época 1 con `load_best_model_at_end`.

## Capacidades

- Generación de texto en ruso orientada a conversaciones de atención al cliente en el dominio de microcréditos y pagos con terminal.
- Clasificación estructurada en JSON con seis campos: departamento, categoría, prioridad, sentimiento, acción recomendada y borrador de respuesta.
- Clasificación de sentimiento del cliente y asignación de prioridad de la incidencia.
- Redacción de borradores de respuesta para el operador, no de respuestas finales autónomas.
- Detección de casos que requieren escalado a un operador humano (con las limitaciones señaladas en la model card).
- Funcionamiento con decodificación greedy y un system prompt de proyecto que define valores permitidos y reglas de la empresa.
- No dispone de tool calling, function calling, capacidades de visión, audio ni modo de razonamiento extendido; tampoco se documentan capacidades de agentes multi-paso.

## Casos de uso

- Triaje automático de tickets de soporte: el adaptador convierte el mensaje del cliente en un JSON con departamento, categoría y prioridad, que se puede enrutar directamente a la cola correspondiente en un helpdesk. La precisión de prioridad pasa del 56,4 % al 81,8 % en el conjunto de test.
- Asistencia al operador con borradores de respuesta: el campo `response` sirve como punto de partida editable, con reducción de invenciones (del 11,0 % al 5,0 % según el juez `openai/gpt-oss-120b`) frente al modelo base.
- Clasificación de sentimiento para priorización de clientes enfadados: precisión del 89,1 % en test, útil para ordenar colas o disparar alertas de riesgo de churn.
- Enrutamiento por departamento en un chatbot financiero: la precisión del 92,7 % en departamento permite decidir entre microcréditos y pagos por terminal antes de invocar flujos específicos.
- Prototipado de pipelines de soporte con verificación numérica: la model card indica que en la aplicación se ejecutan reglas en código (escalación y validación de cifras) sobre la salida del modelo, patrón aplicable a sistemas con requisitos de trazabilidad.
- Estudio académico y benchmarking de QLoRA: el repositorio incluye métricas antes y después del adaptador sobre 110 ejemplos, útil como referencia para comparar estrategias de fine-tuning ligero en dominios restringidos.
- Extracción de campos para analítica de incidencias: el formato JSON fiable (100 % de respuestas válidas en test) permite agregar categorías y prioridades en dashboards sin post-procesado complejo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 110 consultas, con el mismo prompt, reglas y decodificación greedy para ambas configuraciones.

| Metrica | Qwen3-4B-Instruct-2507 base | Con adaptador |
|---|---|---|
| Precisión de departamento | 80,9 % | 92,7 % |
| Precisión de categoría | 80,9 % | 82,7 % |
| Precisión de prioridad | 56,4 % | 81,8 % |
| Precisión de sentimiento | 88,2 % | 89,1 % |
| Precisión de acción recomendada | 64,5 % | 73,6 % |
| Respuesta con formato correcto | 90,9 % | 100 % |
| Escalaciones omitidas (de 53) | 7 | 5 |
| Escalaciones innecesarias (de 57) | 14 | 20 |
| Calidad de respuesta, 1–5 (juez) | 4,33 | 3,75 |
| Respuestas con invenciones (juez) | 11,0 % | 5,0 % |

El juez utilizado para calidad e invenciones es `openai/gpt-oss-120b` vía Groq, evaluado sobre 100 de las 110 consultas por límite diario de la API. La model card advierte de que en 110 ejemplos una diferencia de 1 o 2 respuestas es ruido.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,1 GB; el consumo real lo determina el modelo base Qwen3-4B-Instruct-2507.
- El modelo base en bf16 (16 bits) ocupa aproximadamente 8 GB de pesos más memoria para KV cache y activaciones; con cuantización de 4 bits se reduce a unos 2-3 GB (estimación orientativa, no publicada en la información disponible).
- GPU recomendadas: una T4 de 16 GB fue suficiente para el entrenamiento QLoRA; para inferencia en bf16 cabe en A100 40/80 GB, H100, L40S o una RTX 4090 de 24 GB.
- GPU de consumo: el adaptador añadido a un base cuantizado en 4 bits cabe con holgura en RTX 3090, RTX 4090, RTX 4080 y GPU de 8-12 GB si se usa cuantización GGUF de 4-5 bits; no se documentan pruebas reales en estas configuraciones.
- Opciones de despliegue: carga con la librería `peft` sobre `transformers` (fragmento de código incluido en la model card); la model card menciona un backend con `docker compose up` del repositorio del proyecto. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| borigzo/ai-support-manager-lora (sobre Qwen3-4B-Instruct-2507) | Adaptador de ~33 M sobre 4B | No disponible (entrenado con `max_length=2048`) | 92,7 % dep., 81,8 % prioridad, 100 % formato JSON en test | Apache 2.0 | Hugging Face (46 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 sin adaptador | 4B | No disponible | 80,9 % dep., 56,4 % prioridad, 90,9 % formato JSON en el mismo test | Apache 2.0 | Hugging Face |
| Adaptadores de soporte de Qwen2.5-7B-Instruct (ejemplo ilustrativo) | Adaptador sobre 7B | No disponible | No disponible | Apache 2.0 | No disponible |

No se han identificado en la información proporcionada modelos comparables específicos de triaje de soporte financiero en ruso con métricas publicadas; la comparación de mayor fiabilidad es contra su propio modelo base.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: solo funciona cargado sobre `Qwen/Qwen3-4B-Instruct-2507` y con el system prompt específico del proyecto (`build_messages` en `src/ai_support_manager/prompting.py`). Sin ese prompt, la calidad no está garantizada.
- Datos completamente sintéticos, redactados por un único autor sin revisión de un segundo anotador y sobre una única empresa ficticia; el rendimiento en consultas reales será inferior.
- Métricas calculadas sobre 110 ejemplos: diferencias de 1-2 aciertos son ruido estadístico.
- El adaptador empeora la calidad textual de la respuesta (3,75 frente a 4,33 del base según el juez) y genera más escalaciones innecesarias (20 frente a 14), por lo que debe usarse como ayuda al operador y no como sustituto.
- La precisión de categoría apenas mejora (80,9 % → 82,7 %).
- En la aplicación final se aplican reglas en código (escalación y verificación de cifras); sin ellas el adaptador no debe usarse en producción.
- Uso en ruso únicamente; no hay evaluación en castellano ni en otros idiomas.
- Riesgo de alucinación persistente: 5,0 % de respuestas con invenciones según el juez, no apto para decisiones financieras reales.
- Limitaciones de contexto: la ventana del modelo base no se documenta y el adaptador se entrenó con `max_length=2048`; no está evaluado con entradas más largas.
- Licencia Apache 2.0, igual que la del modelo base; no se mencionan restricciones adicionales de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/borigzo/ai-support-manager-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del proyecto (backend y `docker compose up`, mencionado en la model card; URL no disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

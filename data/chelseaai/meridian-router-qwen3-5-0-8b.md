# chelseaai/meridian-router-qwen3.5-0.8b

## Resumen

meridian-router-qwen3.5-0.8b es un modelo de clasificación de texto desarrollado por chelseaai que reutiliza el backbone de Qwen/Qwen3.5-0.8B-Base con una cabeza de clasificación logística entrenada sobre la última posición del token. Su función concreta es enrutar mensajes de atención al cliente hacia una de ocho colas de soporte. No es un modelo generativo: se distribuye con `AutoModelForSequenceClassification` y devuelve logits sobre las ocho clases definidas en `config.json`.

El modelo resuelve un problema acotado y muy habitual en operaciones de soporte: la triaje automático de tickets. Con 852.994.112 parámetros y pesos en safetensors, mantiene el backbone de Qwen congelado (sin modificar) y añade únicamente la cabeza de clasificación. El repositorio conserva además la torre de visión de Qwen (153 tensores) junto al modelo de lenguaje, aunque la tarea declarada es exclusivamente de texto en inglés.

Es relevante porque documenta de forma inusualmente transparente su protocolo de evaluación: 200 mensajes de test, intervalos de confianza de Wilson y por clúster, validación cruzada agrupada de 5 pliegues sobre 1.200 mensajes, y análisis de calibración. El autor declara una precisión del 90,5 % en test y un macro F1 de 0,904, con una cabeza alternativa sobre features mean-pooled que alcanza 192 de 200 aciertos (post hoc).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con cabeza de clasificación logística sobre el último token |
| Parámetros totales | 852.994.112 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor indica carga en float32 sin argumentos extra) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un decoder transformer de 852.994.112 parámetros cuyos pesos se mantienen congelados y sin cambios. Sobre la representación del último token se entrena una capa logística (`score` dentro de `model.safetensors`) que proyecta a ocho clases correspondientes a las colas de soporte. El repositorio incluye además una segunda cabeza, `head_mean_pooled.safetensors`, que opera sobre la media del hidden state tras la final-norm, ponderada por la atención y sin término independiente (intercept).

El entrenamiento se realizó sobre el dataset chelseaai/meridian-triage, con una validación cruzada agrupada de 5 pliegues sobre 1.200 mensajes y un test de 200 mensajes. El autor documenta un protocolo riguroso: la cabeza de último token se fijó como primaria antes de puntuar ningún mensaje de test, y la cabeza mean-pooled se identificó a posteriori (post hoc). También se reporta una temperatura de calibración de 1,481, aunque el error de calibración esperado (ECE, 10 bins) es de 0,039 con softmax sobre logits crudos y de 0,043 tras dividir por la temperatura, por lo que la división no mejora la calibración en este modelo. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre la tarea de clasificación.

## Capacidades

- Clasificación de mensajes de atención al cliente en una de ocho colas de soporte (triaje).
- Salida de logits por clase; `model.config.id2label` traduce el índice a nombre de cola.
- Soporte de batches con padding (`pad_token_id` configurado), verificado en lotes de 4 con resultados idénticos a la inferencia individual.
- Dos cabezas disponibles: último token (primaria, dentro de `model.safetensors`) y mean-pooled (secundaria, fichero aparte).
- Capacidad probabilística mediante softmax sobre los logits (con o sin división por temperatura).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un generador.
- No se declaran capacidades multilingües; el modelo está etiquetado únicamente para inglés.
- Conserva la torre de visión de Qwen en el repositorio, pero no se documenta su uso en la tarea.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo recibe el texto del mensaje y devuelve la cola adecuada entre ocho, lo que permite enrutar automáticamente miles de tickets diarios sin intervención humana y con una precisión declarada del 90,5 % en test.
- Priorización de reclamaciones de reembolso: aunque refund_claim es la cola más débil (recall 76,0 %, precisión 82,6 %), el modelo puede usarse como primera capa de filtrado con revisión humana en esa categoría concreta.
- Enrutamiento en mesas de ayuda con múltiples equipos: integrado en un pipeline de ingestión de correos o chats, asigna cada conversación al equipo especializado correspondiente antes de que un agente la abra.
- Clasificación por lotes en procesos nocturnos: al soportar batches con padding y cargar en float32 sin configuración extra, puede procesar volúmenes grandes en CPU (el autor lo probó con torch 2.15.0+cpu) sin necesidad de GPU.
- Filtro previo a sistemas generativos: usar el router para decidir qué cola atiende un mensaje y pasar después el texto a un LLM generativo especializado por dominio, reduciendo coste y latencia.
- Monitorización y analítica de soporte: agregar las predicciones por cola para medir la distribución de motivos de contacto y detectar picos anómalos en categorías como equipaje perdido o reembolsos.
- Detección de mensajes mal enrutados: comparar la cola predicha con la cola asignada manualmente para auditar la calidad del triaje humano y del propio modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset Meridian triage (split de test, 200 mensajes):

| Medida | Mensajes | Aciertos | Accuracy | Wilson 95 % | Clúster 95 % | Macro F1 |
|---|---|---|---|---|---|---|
| Test split | 200 | 181 | 90,5 % | 85,6 % – 93,8 % | 86,0 % – 94,5 % | 0,904 |
| Validación cruzada agrupada 5 pliegues | 1200 | 1080 | 90,0 % | 88,2 % – 91,6 % | 88,1 % – 91,9 % | 0,900 |

Comparativa con otras cabezas y modelos sobre los mismos 200 mensajes de test:

| Modelo | Configuración | Aciertos | Accuracy | Wilson 95 % | Clúster 95 % |
|---|---|---|---|---|---|
| meridian-router-qwen3.5-0.8b | decoder congelado, cabeza logística último token | 181 | 90,5 % | 85,6 % – 93,8 % | 86,0 % – 94,5 % |
| meridian-router-bge-small | encoder congelado, cabeza logística | 194 | 97,0 % | 93,6 % – 98,6 % | 93,5 % – 99,5 % |
| Qwen3-0.6B-Base (no publicado) | decoder congelado, cabeza logística último token | 188 | 94,0 % | 89,8 % – 96,5 % | 90,0 % – 97,5 % |
| granite-4.0-350m instruction-tuned (no publicado) | decoder congelado, cabeza logística último token | 185 | 92,5 % | 88,0 % – 95,4 % | 89,0 % – 95,5 % |
| SmolLM2-360M (no publicado) | decoder congelado, cabeza logística último token | 173 | 86,5 % | 81,1 % – 90,6 % | 80,0 % – 92,0 % |
| Qwen3.5-0.8B-Base, cabeza mean-pooled (post hoc) | decoder congelado, media sobre todas las posiciones | 192 | 96,0 % | 92,3 % – 98,0 % | 93,0 % – 98,5 % |

La cabeza mean-pooled alcanza 192 de 200 en test y 1125 de 1200 en validación cruzada, pero su resultado es post hoc y los intervalos de confianza de ambas cabezas se solapan en test y en validación cruzada. La predicción escrita previa al test situaba el resultado en 182 de 200 (rango 170–192); el valor observado, 181, cayó dentro del rango.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,4 GB de pesos (tamaño del repositorio), más overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para float32; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. El modelo es pequeño para estándares actuales.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; también se ha validado en CPU con torch 2.15.0+cpu.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), con posibilidad de exportación a otros runtimes no documentada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo confirma que la inferencia individual y en lotes de 4 con padding producen resultados idénticos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meridian-router-qwen3.5-0.8b | 852.994.112 | No disponible | 90,5 % | Apache 2.0 | Hugging Face |
| meridian-router-bge-small | No disponible | No disponible | 97,0 % | No disponible | Hugging Face (mismo autor) |
| Qwen3-0.6B-Base con cabeza logística | ~0,6B | No disponible | 94,0 % | No disponible | Requiere entrenamiento propio de la cabeza |
| granite-4.0-350m instruction-tuned con cabeza logística | ~350M | No disponible | 92,5 % | No disponible | Requiere entrenamiento propio de la cabeza |
| SmolLM2-360M con cabeza logística | ~360M | No disponible | 86,5 % | No disponible | Requiere entrenamiento propio de la cabeza |

La comparativa directa más relevante es meridian-router-bge-small, del mismo autor, que supera a este modelo (97,0 % frente a 90,5 %) con un encoder congelado y una cabeza logística. El resto de filas son mediciones no publicadas por el autor y requieren entrenar la cabeza sobre el mismo dataset.

## Limitaciones y advertencias

- El modelo es un clasificador de ocho clases, no un generador: no puede producir texto libre, razonar paso a paso ni mantener conversaciones.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La cola más débil es refund_claim, con recall del 76,0 % y precisión del 82,6 % en test; los reembolsos pueden enrutarse mal con mayor frecuencia.
- La cabeza mean-pooled, pese a su mayor precisión aparente (96,0 %), se eligió post hoc tras conocer el resultado de la cabeza primaria; su ventaja no está confirmada de forma prospectiva y los intervalos se solapan.
- El ECE es de 0,039 con softmax sobre logits crudos y de 0,043 tras dividir por la temperatura de 1,481; la calibración no mejora con la división, así que las probabilidades deben interpretarse con cautela.
- El test tiene solo 200 mensajes y 40 escenarios; los intervalos por clúster son amplios (86,0 %–94,5 %), lo que limita la confianza en la estimación puntual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen tiene sus propios términos que conviene revisar.
- El repositorio conserva la torre de visión de Qwen sin documentar su uso; no debe asumirse capacidad multimodal en esta ficha.
- No hay datos publicados sobre latencia, throughput ni comportamiento con entradas fuera de distribución o mensajes muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chelseaai/meridian-router-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/chelseaai/meridian-triage
- Modelo comparable del mismo autor: https://huggingface.co/chelseaai/meridian-router-bge-small

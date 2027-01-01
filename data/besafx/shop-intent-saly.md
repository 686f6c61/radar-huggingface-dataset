# BesaFX/shop-intent-saly

## Resumen

shop-intent-saly es un ajuste fino (LoRA fusionado) del modelo Qwen/Qwen3.5-2B, desarrollado por BesaFX, especializado en clasificación de intenciones para mensajes de comercio electrónico en árabe (golfo, egipcio y estándar), inglés o mezcla de ambos. El modelo recibe un único mensaje de cliente y devuelve una acción en JSON entre cinco posibles: `order`, `cancel`, `track`, `ask_human` y `other`.

El problema que resuelve es el enrutado automático de mensajes en atención al cliente de tiendas online, con una salida estructurada mínima y determinista. El modelo se distribuye en formato GGUF y está pensado para ejecutarse en local o en contenedores ligeros con Ollama, lo que permite integrarlo en flujos de backend (el autor publica además una API Spring Boot).

La relevancia es limitada y muy específica: es un clasificador de cinco clases, entrenado exclusivamente con 1.400 mensajes sintéticos, con una precisión del 82,0% sobre un conjunto de test también sintético. No es un modelo conversacional general ni ha sido validado con clientes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-2B; la parte de visión fue eliminada) |
| Parametros totales | No disponible (el repo pesa 1,5 GB; no se publica el recuento de parámetros del modelo fusionado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (distribuida) y Q8 (evaluada por el autor); no se listan otras |
| Idiomas soportados | Árabe (golfo, egipcio y estándar) e inglés; también mezcla árabe-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors según las etiquetas del repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revisión base `15852e8c16360a2fea060d615a32b45270f8a8fc`) y añade un adaptador LoRA con rango 16 y alpha 32 sobre todas las capas lineales. El entrenamiento se realizó con 1.400 mensajes sintéticos generados por un asistente de IA, lote de 16 mensajes por actualización, tasa de aprendizaje 2e-4, en precisión de 16 bits sobre una Google Colab T4 con TRL 1.21.0 y PEFT 0.22.0. El mejor checkpoint se seleccionó sobre 200 mensajes de validación y correspondió a una única pasada sobre los datos.

Tras el ajuste, el adaptador se fusionó con el modelo base, se eliminó el componente de visión de Qwen3.5 (el modelo es solo texto) y se convirtió a GGUF con cuantización Q5_K_M. No hay datos sobre número de tokens de entrenamiento ni sobre fases de RLHF o DPO. El autor indica que el prompt de sistema del Modelfile es obligatorio para reproducir las métricas publicadas.

## Capacidades

- Clasificación de un mensaje de cliente en una de cinco acciones: `order`, `cancel`, `track`, `ask_human` y `other`.
- Salida en JSON válido (100% de validez en el conjunto de test declarado).
- Comprensión de árabe estándar, dialecto del golfo, dialecto egipcio, inglés y mezcla de árabe con letras latinas (aunque este último caso rinde mal).
- Manejo de mensajes cortos e informales de atención al cliente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No soporta visión, audio ni modalidades distintas de texto.
- No es un modelo de chat general: el autor indica expresamente que solo conoce cinco acciones y las reglas de una tienda.

## Casos de uso

- Enrutado de la bandeja de entrada de atención al cliente: cada mensaje entrante se clasifica en `order`, `cancel`, `track`, `ask_human` u `other` antes de asignarlo a un agente o a un flujo automatizado; la salida JSON hace trivial la integración en un backend.
- Detección de solicitudes de seguimiento de pedido: mensajes del tipo «وين طلبي؟» se traducen a `track` y disparan la consulta al sistema logístico sin intervención humana.
- Detección de cancelaciones para su confirmación: los mensajes clasificados como `cancel` pueden abrir un paso de confirmación obligatorio antes de ejecutar la cancelación (dado que el modelo falla en aproximadamente 1 de cada 5 casos).
- Priorización de conversaciones en centros de soporte: los mensajes clasificados como `ask_human` se escalan a operadores humanos, lo que reduce el tiempo de primera respuesta.
- Integración en APIs backend: el autor publica una API Spring Boot que expone el clasificador vía HTTP; el GGUF se sirve con Ollama y `think: false` para evitar respuestas vacías.
- Filtrado de mensajes irrelevantes o ambiguos: la clase `other` permite descartar o agrupar mensajes que no encajan en los flujos de pedido, cancelación o seguimiento.
- Despliegue en entornos sin GPU: con 1,68 GB de memoria y unos 0,6 segundos por mensaje en CPU (Intel i7-11370H), es viable en servidores modestos o en dispositivos de borde para volúmenes moderados.
- Clasificación multilingüe de bajo coste en tiendas que atienden a clientes del golfo y de Egipto simultáneamente, con mezcla de árabe e inglés en el mismo hilo.

## Benchmarks y rendimiento

Evaluación sobre 400 mensajes sintéticos de test (80 por acción), medida con Ollama 0.40.26 en CPU Intel i7-11370H.

| Metrica | Qwen3.5-2B con el mismo prompt (Q8) | Este modelo (Q5) |
|---|---|---|
| Accuracy | 74,5% | 82,0% (IC 95%: 77,9–85,5%) |
| Macro F1 | 74,8% | 82,0% |
| JSON valido | 100% | 100% |

A cuantización Q8, el modelo ajustado obtuvo 82,3%.

| F1 por clase | Antes del ajuste | Despues del ajuste |
|---|---|---|
| order | 80,8 | 88,2 |
| cancel | 72,9 | 78,2 |
| track | 82,6 | 83,1 |
| ask_human | 73,4 | 80,7 |
| other | 64,3 | 79,8 |

| Accuracy por idioma | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Ingles | 87,5% | 92,5% |
| Arabe estandar | 80,0% | 90,0% |
| Golfo | 70,0% | 81,2% |
| Egipcio | 68,8% | 80,0% |
| Mixto | 66,2% | 66,2% |

## Requisitos de hardware

- Memoria para inferencia: 1,68 GB con la cuantización Q5_K_M distribuida.
- GPU recomendadas: no se especifican; el modelo cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, RTX 4090, etc.). También es viable en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad del rango actual, dado su tamaño de memoria de 1,68 GB en Q5_K_M.
- Opciones de despliegue: Ollama (flujo documentado por el autor con Modelfile propio), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: aproximadamente 0,6 segundos por mensaje en CPU Intel i7-11370H después del primer mensaje, con Ollama 0.40.26 y Q5_K_M. No se publican datos de throughput por segundo ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shop-intent-saly | No disponible (repo 1,5 GB) | No disponible | 82,0% en test sintetico | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base, sin ajuste) | 2B (aproximado según nombre) | No disponible | 74,5% con el mismo prompt | Apache 2.0 | Hugging Face |
| Otros clasificadores de intenciones para e-commerce arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos alternativos equivalentes de clasificación de intenciones para comercio electrónico en árabe con los que establecer una comparación directa.

## Limitaciones y advertencias

- Alrededor de 1 de cada 5 mensajes de test se clasifica incorrectamente; el autor recomienda pedir confirmación al cliente antes de cancelar o modificar cualquier operación.
- Los mensajes compuestos como «¿Dónde está? Si llega tarde, cancélalo» se clasifican habitualmente como `cancel` en lugar de `track` (1 acierto de 5, frente a 5 de 5 antes del ajuste).
- El árabe escrito con letras latinas (transliteración tipo «wain talabi») es un punto débil: 14 aciertos de 28.
- El modelo solo conoce cinco acciones y las reglas de una única tienda; reembolsos, devoluciones y cambios de pedido se derivan todos a `ask_human`.
- Solo se han probado el árabe del golfo, el egipcio y el estándar; no es un modelo de chat general.
- El conjunto de entrenamiento y el de evaluación son completamente sintéticos; el comportamiento con clientes reales es desconocido.
- El etiquetado del conjunto de test fue revisado manualmente por una única persona sobre 100 de los 400 mensajes.
- En Ollama es obligatorio enviar `think: false`; en caso contrario la respuesta puede no aparecer en `content`. Además, hay que usar temperatura 0 y enviar un único mensaje por petición sin historial de conversación.
- El prompt de sistema del Modelfile debe usarse sin cambios; las métricas publicadas solo son válidas con ese prompt.
- La licencia Apache 2.0 permite uso comercial, pero la fiabilidad del modelo sobre datos reales no está establecida.

## Enlaces

- Hugging Face: https://huggingface.co/BesaFX/shop-intent-saly
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio con código, datos, notebook de entrenamiento y API Spring Boot: https://github.com/BosBosFX/shop-intent-saly

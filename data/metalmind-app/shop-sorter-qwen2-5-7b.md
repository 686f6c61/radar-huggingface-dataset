# metalmind-app/shop-sorter-qwen2.5-7b

## Resumen
Shop Sorter es un adaptador LoRA para clasificación de mensajes de atención al cliente en una tienda online, publicado pormetalver-detector: metalmind-app sobre el modelo base Qwen2.5-7B-Instruct en cuantización de 4 bits para MLX. El adaptador asigna cada mensaje a una de ocho colas mediante reglas priorizadas (LEGAL, BUSINESS, DAMAGED, RETURN, EXPIRED, COURIER, WAIT, GENERAL), donde gana la primera regla que coincide. Está pensado para demostrar cómo un ajuste fino ligero sobre reglas de negocio propias mejora la fiabilidad de la clasificación frente a la mera inclusión de las reglas en el prompt.

El adaptador se entrenó con 336 mensajes sintéticos (42 por cola) durante 1 hora y 24 minutos en un MacBook Air con Apple M3 y 24 GB de memoria unificada, empleando MLX y MetalMind. En 100 mensajes de prueba no vistos, el adaptador con las reglas en el prompt acierta 93 de 100, frente a 75 del modelo base solo con reglas y 77 con reglas más 16 ejemplos en el prompt. La relevancia actual es práctica: muestra que un LoRA de escaso coste computacional puede codificar lógica de enrutamiento con precedencias y reducir errores en tareas de clasificación con reglas estrictas.

Al estar empaquetado como adaptador sobre un modelo Qwen2.5-7B en 4 bits, el despliegue es viable en hardware Apple Silicon de gama alta, aunque su alcance queda restringido a inglés, a un dominio ficticio y a mensajes sintéticos de demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA se aplica sobre un modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se distribuye en precisión nativa de MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA para MLX (carga con `mlx-lm` mediante `--adapter-path`) |

## Arquitectura y entrenamiento
El adaptador LoRA se monta sobre `mlx-community/Qwen2.5-7B-Instruct-4bit`, un Qwen2.5-7B-Instruct cuantizado a 4 bits en formato MLX. El ajuste se realizó con LoRA sobre 336 mensajes etiquetados (42 por cada una de las ocho colas), parte de los cuales se reservaron para validación, y se evaluó con 100 mensajes de prueba separados (archivo `test.txt`). El prompt de sistema empleado durante el entrenamiento (`prompt.txt`) define las ocho reglas con prioridad explícita y exige responder únicamente con el nombre de la cola.

No se detallan hiperparámetros del LoRA (rango, alpha, tasa de aprendizaje), ni la composición exacta del dataset más allá de los recuentos por cola. El entrenamiento se ejecutó en un MacBook Air con Apple M3 y 24 GB mediante la aplicación MetalMind, y la generación de los datos de entrenamiento y prueba corrió a cargo de un asistente de IA; se trata de mensajes sintéticos, no de conversaciones reales de clientes.

## Capacidades
- Clasificación de mensajes de clientes en ocho colas predefinidas con reglas de precedencia estricta (la primera regla que encaja gana).
- Resolución de conflictos entre reglas, por ejemplo un pedido dañado con amenaza de contracargo se clasifica como LEGAL en lugar de DAMAGED.
- Generación de texto corto: la salida esperada es únicamente el nombre de la cola.
- Razonamiento limitado sobre fechas implicadas en el mensaje (días desde el pedido o la entrega), aunque con fiabilidad reducida.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Uso como agente multi-paso: no disponible.

## Casos de uso
- Enrutamiento automático de tickets de atención al cliente: el adaptador se integra en un endpoint que recibe el mensaje y el prompt de sistema con las reglas y devuelve la cola destino, reduciendo el trabajo manual de triaje en bandejas compartidas.
- Priorización de incidencias legales: al clasificar como LEGAL los mensajes con abogado, contracargo o amenaza de reseña pública, el sistema puede escalar esos casos a un equipo especializado antes que el resto.
- Clasificación de devoluciones por antigüedad: distingue RETURN de EXPIRED según los 14 días desde la entrega, siempre que las fechas se calculen externamente en código para evitar los fallos de inferencia temporal documentados.
- Gestión de pedidos retrasados: separa COURIER de WAIT en función de los cinco días desde la compra, permitiendo activar escalados con la transportista o respuestas de espera.
- Detección de clientes empresariales: identifica mensajes con CIF/NIF o redacción corporativa para dirigirlos al canal B2B con condiciones distintas.
- Filtrado de ruido en bandeja de entrada: la cola GENERAL absorbe consultas sin encaje específico, útil para encaminar a respuestas automáticas o a un buzón genérico.
- Prototipado local en Apple Silicon: permite validar una política de enrutamiento propia en un Mac sin GPUs dedicadas antes de invertir en infraestructura de producción.

## Benchmarks y rendimiento

| Modelo | Aciertos en 100 mensajes de prueba |
|---|---|
| Modelo base, reglas en el prompt | 75 / 100 |
| Modelo base, reglas y 16 ejemplos en el prompt | 77 / 100 |
| Shop Sorter, reglas en el prompt | 93 / 100 |

Desglose por cola (una ejecución cada modelo, temperatura 0,01):

| Cola | Base, reglas | Base, reglas y ejemplos | Shop Sorter |
|---|---|---|---|
| LEGAL | 11/12 | 10/12 | 12/12 |
| BUSINESS | 8/12 | 8/12 | 12/12 |
| DAMAGED | 10/13 | 11/13 | 12/13 |
| RETURN | 13/13 | 13/13 | 12/13 |
| EXPIRED | 10/13 | 11/13 | 13/13 |
| COURIER | 4/12 | 1/12 | 12/12 |
| WAIT | 8/12 | 11/12 | 7/12 |
| GENERAL | 11/13 | 12/13 | 13/13 |

## Requisitos de hardware
- Memoria: el modelo base está en 4 bits, por lo que su huella ronda los 4-5 GB de pesos más el overhead del motor MLX; no se publica una medición oficial de VRAM o memoria unificada.
- Hardware de referencia: entrenado y ejecutado en un MacBook Air con Apple M3 y 24 GB de memoria unificada.
- GPUs compatibles: el flujo es específico de Apple Silicon (Metal/MLX). No se indica soporte para GPUs NVIDIA o AMD en la documentación disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` con `--adapter-path`) y la aplicación MetalMind. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento (1 h 24 min) es el único dato temporal publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shop Sorter (LoRA) | Adaptador sobre base de 7B | No disponible | 93/100 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-7B-Instruct-4bit, reglas en prompt | 7B | No disponible | 75/100 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-7B-Instruct-4bit, reglas y 16 ejemplos en prompt | 7B | No disponible | 77/100 | Apache 2.0 | Hugging Face, MLX |

Comparativa adicional frente a otros modelos de clasificación de tickets: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Tendencia a sobreclasificar como COURIER: cinco de sus siete errores son pedidos recientes que deberían haber ido a WAIT, especialmente cuando hay que calcular días a partir de referencias temporales del tipo "pedí el jueves y hoy es domingo". En WAIT rinde peor que el modelo base con ejemplos (7/12 frente a 11/12).
- Recomendación explícita del autor: si una fecha decide la cola, calcularla en código.
- Los datos de entrenamiento y prueba son sintéticos, generados con un asistente de IA; los mensajes reales de clientes serán más ruidosos y presentarán otra distribución.
- Las reglas pertenecen a una tienda ficticia; para una tienda real hay que reentrenar con las reglas y datos propios.
- Solo inglés; no se ha validado compostura multilingüe.
- Evaluación con 100 mensajes y una única ejecución por modelo a temperatura 0,01: suficiente para mostrar una diferencia cualitativa, insuficiente para garantizar una precisión exacta.
- Dependencia de MLX y Apple Silicon: no se documenta un camino de despliegue alternativo en GPUs de otros fabricantes.
- Licencia Apache 2.0, la misma que el modelo base, sin cláusulas adicionales indicadas.
- Al ser un adaptador, el uso en producción exige cargar conjuntamente el modelo base de 4 bits y aplicar el LoRA en tiempo de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/metalmind-app/shop-sorter-qwen2.5-7b
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MetalMind: https://metalmind.app

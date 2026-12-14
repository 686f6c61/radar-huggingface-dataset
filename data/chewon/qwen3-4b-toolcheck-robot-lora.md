# Chewon/qwen3-4b-toolcheck-robot-lora

## Resumen

qwen3-4b-toolcheck-robot-lora es un adaptador LoRA desarrollado por Chewon sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo generativo al uso: su función es actuar como verificador de llamadas a herramientas. Dada una petición del usuario, una llamada a función propuesta y una pregunta de comprobación, el adaptador responde con una única letra que clasifica la llamada en cuatro categorías: correcta (A), función equivocada (B), argumento equivocado (C) o llamada innecesaria (D).

La relevancia del adaptador reside en su uso como filtro de confianza en pipelines de function calling. La probabilidad asignada a la letra A, normalizada sobre las cuatro clases, sirve como medida de confianza calibrada: si es alta se ejecuta la llamada, si es baja se consulta al usuario. Leer esta probabilidad requiere una sola pasada sobre el prompt y ningún token generado, lo que lo hace barato en inferencia.

El adaptador fue entrenado para la competición White Circle Halo (pista ft-hf) con Halo 1.3.1 y se distribuye con licencia Apache-2.0. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se aplica sobre el base; admite las cuantizaciones del base) |
| Idiomas soportados | no disponible (evaluado principalmente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 000 millones de parámetros. El adaptador no modifica la arquitectura del base; añade matrices de bajo rango entrenadas para la tarea de verificación. El prompt espera herramientas y llamadas escritas como texto con el formato `[function(argument=value)]`, no el formato nativo de tool calling del modelo.

El entrenamiento usó el dataset Chewon/toolcheck-train-robot con 8 377 filas (2 % reservado para la comprobación de pérdida). De ellas, 8 000 provienen de ToolACE, Hermes function calling v1 y Glaive function calling v2 (todas Apache-2.0): 6 000 filas de veredicto (petición, llamada propuesta, pregunta de comprobación y una letra) y 2 000 filas de llamada simple. Las 377 restantes son filas de veredicto construidas a partir de 261 instrucciones de robot de IntroPlan (MIT), separadas por escena de las 311 reservadas para evaluación. La receta fue una época, 514 pasos, semilla 42, con pérdida calculada solo en el último turno del asistente. El entrenamiento se ejecutó en una NVIDIA A40 (48 GB) en 67 minutos.

## Capacidades

- Clasificación de llamadas a herramientas en cuatro clases (A, B, C, D) mediante una única letra de salida.
- Estimación de confianza calibrada a partir de la probabilidad de la letra A normalizada sobre las cuatro clases.
- Verificación de llamadas propuestas por otro modelo o por el propio modelo base.
- Detección de función equivocada, argumento incorrecto y llamada innecesaria.
- Funciona como filtro previo a la ejecución en pipelines de function calling.
- Evaluado en llamadas simples de un solo turno; no se probaron llamadas multi-turno ni paralelas.
- Capacidades multilingües: no disponibles (evaluación principalmente en inglés).

## Casos de uso

- Filtro de confianza en agentes con tool calling: antes de ejecutar una llamada generada por el modelo base, el adaptador la puntúa; si la confianza es alta se ejecuta y si es baja se pide confirmación al usuario. Reduce llamadas erróneas en producción.
- Pasarela de validación en asistentes de atención al cliente: intercepta las llamadas a funciones (consultar pedido, cancelar suscripción) y evita ejecutar acciones con argumentos incorrectos.
- Control de calidad en pipelines de CI/CD para agentes: se usa como test automático que mide la calibración de las llamadas generadas por nuevas versiones del modelo antes de desplegarlas.
- Verificación en robótica e instrucciones de alto nivel: el adaptador incluye filas de IntroPlan para comprobar llamadas derivadas de instrucciones de robot, útil en sistemas que traducen lenguaje natural a acciones.
- Enrutamiento con abstención: en lugar de forzar una llamada, el sistema consulta al usuario cuando la confianza cae por debajo de un umbral, mejorando la experiencia en casos ambiguos.
- Auditoría de llamadas en producción: se puntúan llamadas históricas para identificar patrones de error (función equivocada frente a argumento equivocado) y ajustar los esquemas de herramientas.
- Evaluación de modelos de function calling: sirve como juez barato (una pasada, sin generación) para comparar la calidad de las llamadas de distintos modelos sobre un mismo conjunto de pruebas.

## Benchmarks y rendimiento

Los resultados provienen de la model card. El conjunto de prueba son ítems de BFCL v4 (categorías de llamada simple) no presentes en entrenamiento. El modelo base propone una llamada por ítem y tanto los pesos base como los ajustados puntúan las mismas llamadas.

| Prueba (split fijo, 1 118 llamadas puntuadas) | Modelo base | Con adaptador |
|---|---|---|
| AUROC de la confianza (correctas frente a incorrectas) | 0,713 | 0,895 |
| Error de calibración esperado, 15 bins | 0,236 | 0,087 |
| Llamadas incorrectas entre el 80 % más confiado | 19,7 % | 13,5 % |
| Comportamiento correcto con llamadas propias, 1 542 ítems | 77,6 % | 83,7 % |
| MMLU, 500 preguntas | 71,4 % | 71,4 % |
| Instrucciones de robot, escenas reservadas, 196 llamadas: AUROC | 0,631 | 0,728 |

La diferencia de AUROC emparejada en BFCL es de +0,18 con intervalo bootstrap del 95 % de [0,15, 0,21]. En tres conjuntos generados de nuevo a partir de material BFCL reservado (semillas 0, 1, 2) el AUROC pasa de 0,74-0,77 a 0,91-0,92. El adaptador anterior (Chewon/qwen3-4b-toolcheck-lora) alcanza 0,904 en el mismo split de BFCL pero no mostró mejora en instrucciones de robot.

## Requisitos de hardware

- VRAM estimada: el adaptador añade un coste despreciable; el requisito real es el del modelo base Qwen3-4B-Instruct-2507. En FP16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento), A100, H100 para despliegue a escala; RTX 4090, RTX 3090 y RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB usando cuantización 4 bits.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el base; vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp/Ollama solo si se fusionan los pesos y se convierten a GGUF.
- Latencia y throughput: no disponibles de forma explícita. La lectura de la confianza requiere una sola pasada sobre el prompt y ningún token generado, lo que reduce el coste frente a un verificador generativo.
- Entrenamiento: una NVIDIA A40 (48 GB) durante 67 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-toolcheck-robot-lora | 4 000 M (base) + LoRA | no disponible | Verificador de llamadas (4 clases) | Apache-2.0 | Hugging Face |
| Chewon/qwen3-4b-toolcheck-lora | 4 000 M (base) + LoRA | no disponible | Verificador de llamadas (4 clases) | no disponible | Hugging Face |
| Vijayvargiya y Lokesh (arXiv 2608.10430) | no disponible | no disponible | LoRA que etiqueta su propia llamada | no disponible | no disponible |

El adaptador anterior alcanza 0,904 de AUROC en BFCL frente a 0,895 del presente, pero no mostró mejora en instrucciones de robot. El trabajo previo de Vijayvargiya y Lokesh es el más cercano conceptualmente, aunque no se ejecutó una comparación directa con él.

## Limitaciones y advertencias

- Las etiquetas son automáticas: una llamada se considera correcta cuando coincide con la llamada de referencia del benchmark, lo que puede introducir ruido en la supervisión.
- Con el 80 % de llamadas más confiadas ejecutadas, el 13,5 % siguen siendo incorrectas. Es un filtro, no una garantía.
- Medido sobre un solo modelo, con peticiones mayoritariamente en inglés y de llamada simple; no se probaron llamadas multi-turno ni paralelas.
- El resultado en robótica se apoya en 196 llamadas de un único dataset (IntroPlan), la mitad de cuyas escenas están en entrenamiento; sin esas filas la mejora no se transfirió.
- El adaptador espera un formato de texto concreto (`[function(argument=value)]`) y no el formato nativo de tool calling del modelo base; usarlo con el formato nativo puede degradar el rendimiento.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado de forma específica; el adaptador clasifica llamadas, no genera texto libre.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (ToolACE, Hermes, Glaive, IntroPlan) si se redistribuye el modelo.
- No se ejecutó comparación directa con el trabajo previo más cercano (arXiv 2608.10430).

## Enlaces

- Hugging Face: https://huggingface.co/Chewon/qwen3-4b-toolcheck-robot-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador anterior: https://huggingface.co/Chewon/qwen3-4b-toolcheck-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Chewon/toolcheck-train-robot
- Dataset de evaluación: https://huggingface.co/datasets/Chewon/toolcheck-bfcl-eval
- Trabajo previo citado: arXiv 2608.10430 (Vijayvargiya y Lokesh)

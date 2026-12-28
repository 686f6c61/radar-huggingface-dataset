# LT-services/Zenko-mini-250m-onnx

## Resumen
Zenko-mini-250m-onnx es la exportación a ONNX de Zenko mini 250M, un asistente conversacional bilingüe (francés e inglés) desarrollado por LT Services. El modelo base tiene 250 millones de parámetros y está etiquetado con la arquitectura `qwen3_5_text`, lo que sugiere una variante de la familia Qwen 3.5 adaptada para generación de texto conversacional. Esta versión ONNX elimina la dependencia de PyTorch y permite ejecutar la inferencia con ONNX Runtime en entornos ligeros.

El paquete incluye dos variantes de pesos: una en float32 (1,3 GB) y otra cuantizada dinámicamente a int8 (329 MB, con una escala por canal para productos matriciales y embeddings). El grafo exportado usa opset 18 e incluye gestión explícita de la caché key/value con 22 capas, lo que facilita el despliegue en producción sin necesidad de un stack de aprendizaje profundo completo. La licencia Apache 2.0 y el tamaño reducido lo hacen adecuado para prototipado rápido y despliegues en CPU o GPU de gama baja.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (22 capas, 4 cabezas KV, dimensión de cabeza 64) |
| Parametros totales | 250 millones (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 y int8 (cuantización dinámica, una escala por canal) |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), con caché key/value explícita |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer decoder-only con 22 capas, 4 cabezas de key/value y dimensión de cabeza de 64, lo que da una dimensión de modelo de 256 si se asume la configuración estándar de 4 cabezas de atención. La exportación ONNX mantiene la caché key/value con nombres `past_key_values.{0..21}.key` y `.value` de forma `[batch, 4, past_length, 64]`, y produce logits de forma `[batch, length, 98304]`, lo que indica un vocabulario de 98.304 tokens. El grafo usa opset 18 y sigue las convenciones de exportación de Optimum.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona que el modelo puede escribir su razonamiento entre etiquetas think antes de la respuesta final, lo que sugiere un entrenamiento orientado a razonamiento conversacional. La verificación contra el modelo original en `transformers` muestra que el grafo float32 produce los mismos logits (diferencia máxima aproximada de 1e-4) y los mismos 40 tokens greedy en todas las pruebas; el grafo int8 genera texto similar pero diverge en la salida greedy tras algunos tokens, comportamiento habitual en cuantización de 8 bits.

## Capacidades
- Generación de texto conversacional en francés e inglés.
- Modo de razonamiento explícito: el modelo puede emitir su cadena de pensamiento entre etiquetas think antes de la respuesta.
- Soporte de plantilla de chat incluida (`apply_chat_template`).
- Inferencia con caché key/value explícita para generación token a token.
- Ejecución sin PyTorch mediante ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso
- Asistente conversacional ligero en CPU: el modelo int8 de 329 MB puede ejecutarse en servidores sin GPU usando ONNX Runtime, adecuado para chatbots de bajo coste en francés e inglés.
- Prototipado de aplicaciones de chat en entornos sin PyTorch: la exportación ONNX permite integrar el modelo en servicios escritos en C++, Rust o Java mediante bindings de ONNX Runtime.
- Despliegue en dispositivos edge: el tamaño reducido y la ausencia de dependencias pesadas facilitan la ejecución en Raspberry Pi o mini-PC para asistentes locales.
- Generación de respuestas con razonamiento visible: el modo con etiquetas think permite construir interfaces que muestran el proceso de razonamiento al usuario antes de la respuesta final.
- Evaluación de cuantización en pipelines de producción: la comparación entre float32 e int8 permite medir el impacto de la cuantización en la calidad de salida antes de desplegar.
- Componente de un sistema multi-modelo: al ser un modelo pequeño, puede usarse como primera capa de filtrado o generador de borradores en arquitecturas de decodificación especulativa con modelos mayores.
- Educación y demos: su tamaño permite incluirlo en tutoriales de despliegue de modelos ONNX sin requerir hardware especializado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,3 GB para float32 y 329 MB para int8 en pesos, más la caché key/value y activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para float32; el modelo int8 cabe en GPUs integradas o incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050, RTX 3050, etc.) y en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente conversión a otros runtimes compatibles con ONNX como OpenVINO o TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zenko-mini-250m-onnx | 250M | No disponible | Apache 2.0 | ONNX (float32/int8) | Bilingüe fr/en, modo razonamiento |
| Qwen 3.5 (variantes pequeñas) | No disponible | No disponible | No disponible | No disponible | Arquitectura base referenciada por el tag `qwen3_5_text` |
| Modelos conversacionales pequeños (p. ej. Qwen2.5-0.5B) | 500M | No disponible | Apache 2.0 | safetensors/GGUF | Alternativa de tamaño similar, ecosistema más amplio |

No se dispone de datos suficientes para una comparativa cuantitativa con benchmarks.

## Limitaciones y advertencias
- Solo soporta francés e inglés; no hay evidencia de capacidades multilingües adicionales.
- La cuantización int8 provoca divergencia en la salida greedy respecto al modelo original tras algunos tokens, lo que puede afectar tareas que requieran precisión determinista.
- No se han publicado evaluaciones de sesgos, alucinación ni calidad en benchmarks estándar.
- La longitud de contexto no está documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- El modelo tiene 250M de parámetros, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Aunque la licencia es Apache 2.0 (permite uso comercial), se recomienda revisar la model card del modelo base para condiciones adicionales no reflejadas en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/LT-services/Zenko-mini-250m-onnx
- Modelo base: https://huggingface.co/LT-services/Zenko-mini-250m

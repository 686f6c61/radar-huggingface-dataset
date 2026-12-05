# lijie1228/unit-conversion-qwen3-0.6b

## Resumen

unit-conversion-qwen3-0.6b es un modelo de generación de texto ajustado (fine-tuned) por el usuario lijie1228 a partir de Qwen3-0.6B de Alibaba, especializado exclusivamente en conversiones de unidades. El ajuste se ha realizado mediante LoRA (r=16, alpha=32) con QLoRA de 4 bits sobre unos 5.350 ejemplos estructurados de conversión, y el resultado se ha publicado en formatos safetensors y GGUF cuantizados. El modelo cubre seis categorías de unidades (longitud, área, volumen, masa, velocidad y temperatura) con más de 80 unidades y salida bidireccional, emitiendo respuestas con un formato estructurado de razonamiento paso a paso.

Su relevancia es nicho pero práctica: demuestra que un modelo muy pequeño (596 millones de parámetros) puede especializarse en una tarea determinista y verificable con un coste de entrenamiento mínimo, siendo ejecutable en cualquier portátil o móvil vía llama.cpp. Es útil como componente embebido en asistentes, calculadoras inteligentes o pipelines de datos donde no se quiere gastar tokens de un LLM grande en conversiones triviales. Cabe señalar que la mejora sobre el modelo base es modesta: pasa del 71,6% al 74,3% de precisión numérica, aunque a costa de una menor tasa de rechazo correcto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (basado en Qwen3-0.6B), adaptador LoRA r=16, alpha=32 |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3-0.6B es 32.768 tokens, según su ficha original) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K (GGUF); entrenamiento con QLoRA 4 bit |
| Idiomas soportados | Chino (principal) e inglés (capacidad inferior en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (repo de 7,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder denso de la familia Qwen3 de Alibaba. Sobre él se ha entrenado un adaptador LoRA con rango r=16 y alpha=32, empleando QLoRA con cuantización de 4 bits del modelo base durante el entrenamiento, lo que permite ajustar el modelo en hardware modesto. No es una arquitectura MoE ni híbrida; todos los parámetros están activos en cada pasada.

El conjunto de entrenamiento consta de aproximadamente 5.350 muestras estructuradas de conversión, incluyendo ejemplos de clase "rechazo" para enseñar al modelo a no fabricar conversiones fuera de su dominio. El formato de salida enseña al modelo a razonar de forma explícita: consulta la equivalencia (por ejemplo, 1 metro = 100 centímetros), aplica la operación aritmética y emite la respuesta final con marcadores estructurados (sección de razonamiento y sección de respuesta). La evaluación se realizó con un conjunto mixto de 200 preguntas, verificando las respuestas numéricas recalculándolas mediante fórmula. La model card no detalla el número de épocas, la tasa de aprendizaje ni el hardware de entrenamiento.

## Capacidades

- Conversión bidireccional de unidades en seis categorías: longitud, área, volumen, masa, velocidad y temperatura, con más de 80 unidades.
- Salida estructurada con razonamiento paso a paso: el modelo muestra la equivalencia consultada y la operación aritmética antes de dar la respuesta final.
- Rechazo de conversiones fuera de dominio, entrenado explícitamente con ejemplos de rechazo (aunque con menor fiabilidad que el modelo base).
- Soporte de chino e inglés, con rendimiento superior en chino.
- No ofrece capacidades de tool calling, agentes ni visión: es un modelo de texto de propósito único.
- No proporciona explicaciones físicas más allá de la propia conversión.

## Casos de uso

- Asistentes conversacionales con funcionalidad de calculadora: integrado en un chatbot, puede resolver preguntas del tipo "convierte 12,5 metros a centímetros" sin delegar en una API externa, gracias a su salida estructurada fácil de parsear.
- Despliegue en dispositivos de recursos limitados: con la variante Q4_K_M (380 MB) funciona en portátiles, mini-PC o móviles vía llama.cpp, sin necesitar GPU.
- Pipelines de procesamiento de datos: normalización automática de unidades en textos extraídos (documentos, notas técnicas, datos de sensores) antes de almacenarlos en una base de datos.
- Preprocesamiento para LLM grandes: como microservicio especializado, resuelve conversiones de unidades que de otro modo consumirían tokens y riesgo de error en un modelo generalista.
- Aplicaciones educativas en chino: generador de ejercicios resueltos de conversión de unidades con razonamiento paso a paso visible, útil para tutoriales de física básica.
- Sistemas de voz o mensajería en chino: su tamaño mínimo y baja latencia lo hacen apto para responder consultas rápidas de conversión en aplicaciones con presupuesto de cómputo ajustado.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre un conjunto de evaluación de 60 preguntas (la model card menciona también un conjunto mixto de 200 preguntas en los detalles de entrenamiento):

| Modelo | Precisión numérica | Precisión en rechazo |
|---|---|---|
| Qwen3-0.6B (base) | 71,6% | 100% |
| unit-conversion-qwen3-0.6b (v3, pico) | 74,3% | 93,3% |

No se han publicado comparativas con otros modelos de la categoría ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM para inferencia: al ser un modelo de 0,6B de parámetros, cabe con holgura en cualquier GPU moderna; las variantes GGUF van desde 282 MB (Q2_K) hasta 1,15 GB (f16), por lo que incluso puede ejecutarse solo con CPU y RAM convencional.
- GPU recomendadas: ninguna en particular; no se necesita GPU. Si se desea aceleración, cualquier GPU con 2 GB de VRAM o más es suficiente (por ejemplo, una GTX 1650 o superior).
- Consumer GPUs: sobradamente compatible; también funciona en portátiles sin GPU dedicada mediante llama.cpp con aceleración CPU (AVX2) o Metal en Mac.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF con ocho niveles de cuantización disponibles); también es compatible con transformers de Hugging Face usando safetensors, y está etiquetado como compatible con endpoints de inferencia.
- Latencia y throughput: no disponibles; dada la cuantización y el tamaño, se espera respuesta casi instantánea en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tarea | Licencia |
|---|---|---|---|---|
| unit-conversion-qwen3-0.6b | 596 M | safetensors, GGUF | Conversión de unidades (especializado) | Apache 2.0 |
| Qwen/Qwen3-0.6B (base) | 596 M | safetensors, GGUF | Texto general, razonamiento, código | Apache 2.0 |
| Qwen/Qwen3-1.7B | 1.700 M | safetensors, GGUF | Texto general, razonamiento, código | Apache 2.0 |

Frente al modelo base Qwen3-0.6B, esta versión especializada gana en precisión numérica de conversión (74,3% frente a 71,6%) pero pierde en rechazo correcto de peticiones fuera de dominio (93,3% frente a 100%), y sacrifica la versatilidad generalista del original. Frente a modelos generalistas mayores como Qwen3-1.7B, ofrece un consumo de recursos muy inferior y un formato de salida más predecible para esta tarea concreta, a cambio de no poder abordar ninguna otra tarea.

## Limitaciones y advertencias

- Los datos de entrenamiento son mayoritariamente en chino; la capacidad de conversión en inglés es notablemente inferior.
- Las conversiones de temperatura (Celsius, Fahrenheit, Kelvin) tienen pocas muestras de entrenamiento y pueden fallar con entradas poco habituales.
- No cubre valores extremos: números mayores que 1e9 o menores que 1e-6 están fuera del rango entrenado.
- El modelo solo realiza conversiones de unidades; no proporciona explicaciones físicas más allá de la conversión en sí.
- La precisión numérica publicada es de solo el 74,3%, por lo que en producción conviene validar las respuestas con una función determinista de conversión en lugar de confiar ciegamente en el modelo.
- La tasa de rechazo empeoró respecto al modelo base (93,3% frente a 100%), lo que implica riesgo de que acepte y fabrique conversiones que debería rechazar.
- No hay información sobre tool calling, agentes ni contexto de ventana en la model card; verificar la longitud de contexto con la ficha de Qwen3-0.6B antes de desplegar.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/lijie1228/unit-conversion-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

No se han encontrado otros enlaces relevantes (papers, blogs, repos de código o demos) en la información disponible.

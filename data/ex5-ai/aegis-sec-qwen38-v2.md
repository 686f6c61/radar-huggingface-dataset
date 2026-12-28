# EX5-AI/Aegis-Sec-qwen38-v2

## Resumen
Aegis-Sec-qwen38-v2 es un ajuste fino orientado a seguridad de un modelo de la familia Qwen3.5, publicado por el usuario EX5-AI. El repositorio contiene dos artefactos: por un lado, un modelo consolidado en la raíz en formato bitsandbytes 4-bit NF4 con cuantización doble; por otro, un adaptador LoRA PEFT opcional alojado en la carpeta `adapter/`, entrenado sobre el checkpoint base `Huihui-Qwen3.8-27B-abliterated`. El autor indica que la arquitectura configurada es `Qwen3_5ForCausalLM` y que el adaptador debe cargarse explícitamente contra ese checkpoint original, nunca sobre el modelo ya consolidado.

El interés del repositorio es acotado pero práctico: ofrece una vía rápida de ejecución de un modelo conversacional de gran tamaño tras un proceso de ajuste LoRA, con los pesos ya fusionados y cuantizados a 4 bits para reducir el consumo de memoria. Al tratarse de un modelo alineado para fines de seguridad/abliteración, conviene valorar con detalle su procedencia y sus condiciones de uso antes de llevarlo a producción.

La model card disponible es muy escueta: no documenta licencia, idiomas soportados, datos de entrenamiento ni resultados de evaluación. El tamaño del repositorio (18,6 GB) corresponde al modelo cuantizado en 4 bits más el adaptador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, configuración `Qwen3_5ForCausalLM` (familia Qwen3.5) |
| Parametros totales | No verificado; el recuento de parámetros del repositorio no está verificado y no debe inferirse del tamaño de los pesos |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | 4-bit NF4 con cuantización doble (bitsandbytes); pesos originales de la base sin cuantizar no disponibles; adaptador LoRA PEFT |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (modelo principal en la raíz, cuantizado NF4) + checkpoint PEFT/LoRA en `adapter/` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de la serie Qwen3.5 configurada como modelo de lenguaje causal (`Qwen3_5ForCausalLM`), con pesos liberados en formato bitsandbytes 4-bit NF4 con cuantización doble, lo que reduce la huella de memoria a costa de una pequeña pérdida de precisión numérica. El repositorio es un modelo consolidado (merged): el ajuste LoRA se ha fusionado con el checkpoint base y posteriormente se ha cuantizado.

El ajuste se hizo mediante LoRA sobre `Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de la serie Qwen3.8 de 27.000 millones de parámetros según la ruta declarada por el autor. La model card no detalla el conjunto de datos de entrenamiento, el número de tokens, la duración del ajuste ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Modelo de alineación ajustada para tareas de seguridad, orientado a la variante abliterada del modelo base.
- Integración con la librería transformers y con endpoints compatibles (`endpoints_compatible`).
- Capacidad de razonamiento y código: no documentada explícitamente en la model card, pero plausible en un modelo de la familia Qwen; no disponible confirmación.
- Soporte de tool calling o function calling: no documentado.
- Multilingüismo: no documentado (idiomas no disponibles).
- Modo "thinking" o capacidades multimodales: no documentado.
- Nota operativa: la model card advierte de que el adaptador `adapter/` debe aplicarse únicamente al checkpoint base original `Huihui-Qwen3.8-27B-abliterated` y nunca al modelo consolidado del repositorio.

## Casos de uso
- Despliegue de un asistente conversacional cuantizado: la versión 4-bit NF4 en la raíz permite levantar un modelo de gran tamaño en hardware más modesto que la versión en FP16, útil para prototipos de chat de baja latencia.
- Ajuste fino iterativo con LoRA: el adaptador PEFT incluido permite reentrenar o especializar el modelo sobre el checkpoint base sin tocar los pesos completos, facilitando experimentación rápida.
- Investigación en seguridad y alineación: al estar basado en un checkpoint abliterated y ajustado para seguridad, sirve como banco de pruebas para estudiar el efecto de los ajustes de alineación sobre el comportamiento del modelo.
- Evaluación de pipelines de cuantización: útil para comparar el comportamiento de la cuantización NF4 con doble cuantización frente a versiones no cuantizadas en tareas de generación.
- Integración en endpoints compatibles: las etiquetas `endpoints_compatible` y `text-generation` facilitan su importación en servidores de inferencia estándar.
- Generación de contenido técnico y asistencia de código (muy plausible en la familia Qwen): conviene validar su calidad empíricamente antes de llevarlo a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 18,6 GB; su tamaño no debe usarse para inferir el número de parámetros ni la VRAM exacta, ya que la cuantización NF4 altera esa relación.
- El checkpoint base de referencia tiene 27.000 millones de parámetros según la ruta `Huihui-Qwen3.8-27B-abliterated`; en FP16 requeriría en torno a 54 GB de VRAM, y en 4-bit NF4 con cuantización doble aproximadamente 14-16 GB.
- GPU consumer: en 4-bit puede caber en tarjetas con 16-24 GB (por ejemplo, RTX 4090 de 24 GB, RTX 3090, A5000). En FP16 no cabe en ninguna consumer actual.
- GPU de centro de datos recomendadas para el modelo base sin cuantizar: A100 80 GB, H100 80 GB o dos A6000 conectadas.
- Opciones de despliegue: transformers con bitsandbytes (requisito explícito de la model card); llama.cpp u Ollama solo si se dispone de pesos GGUF, no incluidos; vLLM y TGI con soporte de cuantización 4-bit en función de la versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aegis-Sec-qwen38-v2 (este) | No verificado | No disponible | No disponible | safetensors NF4 + LoRA | Hugging Face (EX5-AI) |
| Qwen3.5/Qwen3.8 de referencia (Huihui-Qwen3.8-27B-abliterated) | 27B (según ruta) | No disponible | No disponible en la ficha | safetensors | Repositorio base citado |
| Qwen oficial (Qwen3.5) | Variable según variante | Variable según variante | Apacha 2.0 en la familia Qwen (no confirmado aquí) | safetensors/GGUF | Hugging Face oficial |
| Llama 3.1 8B Instruct | 8B | 128K | Llama Community | safetensors/GGUF | Hugging Face |

No se dispone de datos comparativos de rendimiento publicados para este modelo concreto.

## Limitaciones y advertencias
- Licencia no disponible: imprescindible contactar con el autor o consultar el repositorio antes de cualquier uso comercial.
- Modelo derivado de un checkpoint abliterated: puede presentar comportamientos menos alineados y mayor propensión a generar contenido sensible.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluations publicadas.
- Idiomas y longitud de contexto no documentados, lo que dificulta planificar su uso en producción.
- Advertencia operativa del autor: no aplicar el LoRA `adapter/` sobre el modelo consolidado, ya que está entrenado para el checkpoint base original `Huihui-Qwen3.8-27B-abliterated`.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni soporte verificable.
- La cuantización NF4 con doble cuantización puede degradar ligeramente la precisión frente a los pesos originales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EX5-AI/Aegis-Sec-qwen38-v2
- Checkpoint base mencionado: no se ha proporcionado enlace directo en la información disponible.

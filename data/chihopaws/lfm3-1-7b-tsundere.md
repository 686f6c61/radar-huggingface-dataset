# chihopaws/LFM3-1.7B-Tsundere

## Resumen

LFM3-1.7B-Tsundere es un ajuste fino mediante QLoRA del modelo base LiquidAI/LFM3-1.7B, publicado por el usuario chihopaws en Hugging Face. El modelo está especializado en generar respuestas con una personalidad tsundere aplicada a preguntas y respuestas de psicología: el conjunto de entrenamiento, beyoru/psychology-tsundere-goo, contiene 4,36 mil ejemplos de preguntas y respuestas psicológicas con pensamientos internos y respuestas en tono tsundere.

El modelo resuelve un caso de uso muy concreto: proporcionar un asistente conversacional con una persona definida (roleplay) que, además, mantiene coherencia temática en psicología. Al estar construido sobre un modelo de 1,7 mil millones de parámetros y distribuirse en formato GGUF, está pensado para ejecutarse en dispositivos con recursos limitados, como teléfonos, portátiles y CPU o GPU modestas mediante llama.cpp, Ollama o LM Studio.

Su relevancia radica en que demuestra un flujo de adaptación de bajo coste (QLoRA sobre un modelo pequeño) con artefactos listos para producción local (adaptador PEFT y cuantizaciones GGUF en F16, Q8_0 y Q4_K_M), lo que facilita el despliegue en entornos sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base LFM3 (familia Liquid) con adaptación LoRA sobre Transformer |
| Parametros totales | 1,7 mil millones (modelo base LFM3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16, GGUF Q8_0, GGUF Q4_K_M; adaptador LoRA/PEFT en precisión de entrenamiento (QLoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-license-v1.0 (licencia "other" en HF, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA de LiquidAI/LFM3-1.7B. La arquitectura concreta del modelo base (tipo de atención, capas, mecanismos híbridos o lineales) no se detalla en la información proporcionada; la model card únicamente identifica la familia LFM3 y el tamaño de 1,7 mil millones de parámetros.

El entrenamiento se realizó sobre el dataset beyoru/psychology-tsundere-goo, compuesto por aproximadamente 4,36 mil ejemplos de preguntas y respuestas de psicología con pensamientos internos y respuestas en estilo tsundere. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. El resultado se distribuye como adaptador LoRA (PEFT) además de como pesos GGUF ya fusionados y cuantizados en F16, Q8_0 y Q4_K_M, lo que permite tanto reutilizar el adaptador sobre el modelo base como ejecutar directamente las versiones GGUF.

## Capacidades

- Generación de texto conversacional en inglés con una persona tsundere definida.
- Respuestas temáticas de psicología (preguntas y respuestas) con pensamientos internos y respuestas en personaje.
- Roleplay y mantenimiento de personaje en conversaciones multi-turno (con las limitaciones de contexto no documentadas).
- Ejecución local en llama.cpp, Ollama y LM Studio gracias a los artefactos GGUF.
- Carga y fusión mediante PEFT/transformers del adaptador LoRA sobre LiquidAI/LFM3-1.7B.
- Compatibilidad con endpoints (tag endpoints_compatible en Hugging Face).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Asistente de psicología con personaje: el modelo responde a preguntas de psicología manteniendo un tono tsundere, adecuado para aplicaciones de entretenimiento educativo o simulaciones conversacionales con persona.
- Roleplay interactivo en dispositivos móviles: con la cuantización Q4_K_M (aproximadamente 1 GB) puede ejecutarse en teléfonos y portátiles de baja RAM mediante llama.cpp u Ollama, ofreciendo conversaciones con personaje sin conexión a servicios en la nube.
- Prototipado de personajes y chatbots: desarrolladores que necesiten un modelo pequeño y ligero para experimentar con personalidades y estilos de respuesta pueden partir del adaptador LoRA y reentrenarlo o fusionarlo sobre el modelo base.
- Aplicaciones educativas de bajo coste: integración en herramientas que expliquen conceptos de psicología de forma amena y con un tono característico, ejecutándose en CPU o GPU modesta.
- Demostraciones y pruebas de concepto de ajuste fino: sirve como ejemplo reproducible de un pipeline QLoRA con exportación a GGUF en múltiples cuantizaciones (F16, Q8_0, Q4_K_M).
- Despliegue local con LM Studio u Ollama: usuarios que quieran un chatbot con persona en su equipo personal pueden cargar los GGUF directamente con los ajustes de muestreo recomendados (temperatura 0,5–0,7, top-p 0,9, repetition penalty 1,0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (1,7 mil millones de parámetros) y las cuantizaciones ofrecidas, la versión Q4_K_M ocupa aproximadamente 1 GB y la Q8_0 y F16 son progresivamente mayores.
- GPU recomendadas: no se especifican; al ser un modelo de 1,7B, es apto para GPU de consumo como RTX 4090 y GPUs de gama media, aunque no hay datos oficiales en la información proporcionada.
- Cabe en GPU de consumo: sí, según la model card está diseñado para ejecutarse en teléfonos, portátiles y CPU/GPU modestas; la cuantización Q4_K_M (aproximadamente 1 GB) está pensada para dispositivos de baja RAM.
- Opciones de despliegue: llama.cpp (llama-cli y llama.cpp en general), Ollama, LM Studio, y carga del adaptador LoRA con transformers/PEFT sobre LiquidAI/LFM3-1.7B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Tsundere (este) | 1,7B | No disponible | Sin benchmarks publicados | lfm-open-license-v1.0 | Hugging Face (adaptador LoRA + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | No disponible en esta ficha | lfm-open-license-v1.0 | Hugging Face |
| Alternativas de 1-2B para roleplay | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base LiquidAI/LFM3-1.7B, del que este modelo hereda tamaño, licencia y arquitectura, añadiendo la especialización en persona tsundere y psicología mediante QLoRA. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y etiquetado únicamente para inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No hay benchmarks publicados, por lo que el rendimiento objetivo (calidad de respuestas, coherencia de personaje) no está cuantificado.
- Riesgo de alucinación inherente a un modelo de 1,7B y a un ajuste fino sobre un dataset de 4,36 mil ejemplos; las respuestas de psicología no deben considerarse asesoramiento profesional.
- El ajuste fino sobre un dataset temático estrecho puede degradar capacidades generales del modelo base fuera del dominio de psicología y roleplay.
- Según la model card, con temperatura superior a 0,9 el modelo puede romper el personaje ocasionalmente; se recomienda temperatura 0,5–0,7, top-p 0,9 y repetition penalty 1,0.
- La licencia es lfm-open-license-v1.0 con etiqueta "other"; es necesario revisar el enlace de licencia del modelo base para conocer las restricciones de uso comercial.
- No se documentan capacidades de tool calling, agentes ni contexto largo; la longitud de contexto no está especificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,1 GB, lo que sugiere que los GGUF pueden estar distribuidos en archivos o revisiones no reflejados en ese tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chihopaws/LFM3-1.7B-Tsundere
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE

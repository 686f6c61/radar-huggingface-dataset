# Akash1207/llama-3.2-3b-classification-gguf

## Resumen

`Akash1207/llama-3.2-3b-classification-gguf` es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el usuario Akash1207 y publicado en Hugging Face. El modelo se ha especializado en una tarea de clasificación de texto en tres categorías (`SALES_TEAM`, `TECH_TEAM`, `SUPPORT_TEAM`) y se distribuye en formato GGUF con cuantización Q4_K_M, lo que permite su despliegue local en llama.cpp y Ollama.

El proyecto parte de la versión cuantizada a 4 bits de Unsloth (`unsloth/Llama-3.2-3B-Instruct-bnb-4bit`), sobre la que se aplicó un ajuste fino con el framework Unsloth y posteriormente se exportó y cuantizó a GGUF. El objetivo declarado por el autor es explorar el flujo completo de ajuste fino eficiente, cuantización y despliegue de modelos especializados en entornos con recursos limitados.

Se trata de un modelo de 3.212.749.888 parámetros con arquitectura transformer causal, pensado para clasificación de mensajes entrantes (por ejemplo, enrutamiento de tickets a equipos de ventas, técnico o soporte). Su relevancia es limitada: los resultados publicados son preliminares y muestran una precisión del 60% sobre solo 10 muestras, con un fallo total en la categoría `TECH_TEAM`, lo que lo sitúa como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Llama 3.2 3B Instruct, un transformer causal decoder-only de aproximadamente 3.200 millones de parámetros. El ajuste fino se realizó con el framework Unsloth y Hugging Face TRL sobre la versión del modelo base cuantizada a 4 bits (`unsloth/Llama-3.2-3B-Instruct-bnb-4bit`). El flujo de trabajo descrito incluye carga del modelo base, preparación de un dataset de clasificación, ajuste fino, exportación a GGUF, cuantización a Q4_K_M y un ajuste de compatibilidad del token BOS para el motor de inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica la longitud de contexto soportada. La innovación técnica destacable es el uso de Unsloth para acelerar el ajuste fino (el autor cita hasta 2× de velocidad frente a enfoques convencionales en configuraciones soportadas) y la exportación directa a GGUF para inferencia local.

## Capacidades

- Generación de texto y clasificación en tres categorías predefinidas: `SALES_TEAM`, `TECH_TEAM`, `SUPPORT_TEAM`.
- Clasificación de mensajes de texto individuales mediante prompts estructurados.
- Inferencia local en llama.cpp y Ollama gracias al formato GGUF y a la cuantización Q4_K_M.
- Compatibilidad con plantillas de chat de Llama 3.2 (`--jinja` en llama.cpp).
- Soporte de conversación multi-turno heredado del modelo base Instruct, aunque no está validado para este ajuste.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados para este ajuste.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar un mensaje entrante en `SALES_TEAM`, `TECH_TEAM` o `SUPPORT_TEAM` para dirigirlo al equipo adecuado. Es adecuado como prueba de concepto en un pipeline interno, aunque el 0% de recall en `TECH_TEAM` limita su fiabilidad.
- Prototipado de clasificadores locales: sirve para experimentar con el flujo Unsloth → GGUF → Ollama sin depender de APIs externas, en equipos con GPU de consumo.
- Demostraciones de ajuste fino eficiente: útil en entornos docentes o de investigación para ilustrar el ciclo completo de fine-tuning y cuantización de un LLM de 3B.
- Clasificación de correos o formularios web: se puede integrar en un script que envíe el texto del formulario al modelo vía Ollama y use la etiqueta devuelta para enrutar el caso.
- Evaluación comparativa de cuantizaciones: al ser un GGUF Q4_K_M, permite medir el impacto de la cuantización en tareas de clasificación frente al modelo base en precisión completa.
- Filtrado previo en atención al cliente: como primera capa de triaje en un sistema mayor, siempre que se combine con reglas o un segundo modelo para compensar la baja precisión en categorías técnicas.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a una evaluación preliminar sobre 10 muestras de test del modelo ajustado subyacente (no del GGUF, según advierte el autor).

| Metrica | Resultado |
|---|---:|
| Muestras de test | 10 |
| Predicciones correctas | 6 |
| Predicciones incorrectas | 4 |
| Precision (accuracy) | 60% |
| Tasa de error | 40% |

| Categoria | Correctas | Total | Recall |
|---|---:|---:|---:|
| SALES_TEAM | 3 | 3 | 100% |
| TECH_TEAM | 0 | 4 | 0% |
| SUPPORT_TEAM | 3 | 3 | 100% |

| Real / Predicho | SALES_TEAM | TECH_TEAM | SUPPORT_TEAM |
|---|---:|---:|---:|
| SALES_TEAM | 3 | 0 | 0 |
| TECH_TEAM | 1 | 0 | 3 |
| SUPPORT_TEAM | 0 | 0 | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo Q4_K_M (el repositorio completo ocupa 2,0 GB).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Akash1207/llama-3.2-3b-classification-gguf --jinja`), Ollama mediante el Modelfile incluido (`ollama create llama-classification -f Modelfile`). No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Precision en clasificacion |
|---|---|---|---|---|---|
| Akash1207/llama-3.2-3b-classification-gguf | 3,2 B | No disponible | GGUF Q4_K_M | No disponible | 60% (10 muestras) |
| Llama 3.2 3B Instruct (Meta) | 3,2 B | 128 K (segun Meta) | Safetensors, GGUF | Llama 3.2 Community License | No evaluado en esta tarea |
| Qwen2.5 3B Instruct | 3,1 B | 32 K (segun Qwen) | Safetensors, GGUF | Apache 2.0 | No disponible |
| Phi-3.5-mini Instruct | 3,8 B | 128 K (segun Microsoft) | Safetensors, GGUF | MIT | No disponible |

La comparativa se limita a la categoría de modelos de ~3B parámetros; no se dispone de resultados de clasificación comparables para las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy baja en la categoría `TECH_TEAM` (0% de recall sobre 4 muestras), lo que hace inviable su uso en producción sin reentrenamiento o datos adicionales.
- Evaluación realizada sobre solo 10 muestras, insuficiente para extraer conclusiones estadísticamente significativas.
- El autor advierte que los resultados corresponden al modelo ajustado subyacente y no al GGUF; la cuantización Q4_K_M puede alterar el comportamiento en inferencia.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución. Al derivar de Llama 3.2, probablemente herede la Llama 3.2 Community License, pero no está declarado.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está validado.
- Longitud de contexto no documentada; el modelo base soporta 128 K según Meta, pero este ajuste no lo confirma.
- Riesgo de alucinación y de generar etiquetas fuera del conjunto predefinido si el prompt no está bien estructurado.
- Sesgos heredados del modelo base Llama 3.2, no evaluados en este ajuste.
- Proyecto con 0 likes y 358 descargas: sin mantenimiento ni comunidad que garantice soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akash1207/llama-3.2-3b-classification-gguf
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Framework Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

# hengtuibabai/rsi-game-qlora

## Resumen

`hengtuibabai/rsi-game-qlora` es un adaptador LoRA (PEFT) publicado en Hugging Face que se aplica sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,1 GB), no un modelo completo, y está etiquetado para la tarea de generación de texto con pipeline conversacional. El nombre sugiere un ajuste orientado a un juego o tarea denominada "rsi", pero la model card no aporta ninguna descripción funcional.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin documentación, sin métricas y sin licencia declarada. Su interés técnico reside en que demuestra el flujo habitual de QLoRA sobre un modelo de código de 1.5B parámetros, un tamaño que cabe en GPU de consumo y que se usa habitualmente para prototipado rápido de asistentes de código.

Al no existir información sobre datos de entrenamiento, hiperparámetros ni evaluación, todos los apartados que dependen de esos datos se marcan como no disponibles. Cualquier uso en producción exigiría auditar el adaptador y el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; QLoRA implica entrenamiento en 4 bits, no necesariamente inferencia cuantizada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se carga sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros especializado en código. El sufijo "qlora" del identificador indica que el ajuste se realizó con QLoRA, es decir, con el modelo base cuantizado a 4 bits durante el entrenamiento y adaptadores de bajo rango entrenables en precisión superior. Esta técnica reduce el consumo de memoria de entrenamiento a costa de una pequeña pérdida de precisión respecto al ajuste completo.

No hay información sobre el conjunto de datos, el número de tokens vistos, la composición del dataset, el rango del adaptador, la tasa de aprendizaje ni si se aplicó RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El único dato de procedimiento disponible es la versión de PEFT utilizada (0.22.0).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generación y edición de código en los lenguajes cubiertos por el modelo base (no documentados en esta ficha).
- Razonamiento matemático básico y resolución de problemas de programación de complejidad baja a media, limitado por el tamaño de 1.5B parámetros.
- Soporte de tool calling y function calling: no disponible en la documentación del adaptador; depende de lo que ofrezca el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de código en local: el adaptador se carga sobre el modelo base de 1.5B y permite experimentar con un ajuste específico de dominio en una GPU de consumo, sin necesidad de infraestructura en la nube.
- Evaluación de técnicas QLoRA: sirve como ejemplo reproducible de un adaptador LoRA de bajo rango sobre un modelo de código, útil para comparar hiperparámetros o pipelines de entrenamiento.
- Autocompletado de código en entornos de desarrollo: el modelo base de 1.5B es lo bastante pequeño para ofrecer latencia baja en inferencia local, y el adaptador puede especializarlo en un estilo o conjunto de APIs concreto.
- Generación de fragmentos de código para scripts auxiliares: tareas de una sola función o de pocas líneas, donde un modelo de 1.5B suele ser suficiente y el coste computacional es mínimo.
- Educación y experimentación: útil para enseñar el ciclo completo de QLoRA (preparación de datos, entrenamiento del adaptador, carga con PEFT y evaluación) en un caso real.
- Filtrado o clasificación de fragmentos de código: si el ajuste se orientó a una tarea concreta, el adaptador puede reutilizarse como clasificador o generador de etiquetas sobre entradas de código, siempre que se valide su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y no hay comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B parámetros ocupa aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador añade una cantidad marginal (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, o 2 GB para cuantización de 4 bits. Una RTX 3060, RTX 4060 o RTX 4090 es más que suficiente; también funciona en CPU con llama.cpp, aunque con latencia mayor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante con cuantización).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base con el adaptador fusionado; llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles. En un modelo de 1.5B en una GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hengtuibabai/rsi-game-qlora (adaptador sobre Qwen2.5-Coder-1.5B-Instruct) | 1.5B (base) + adaptador LoRA | No disponible (base: 32.768 tokens) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | Apache 2.0 (según el modelo base) | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 tokens | Licencia específica de DeepSeek | Hugging Face |

El adaptador no aporta parámetros nuevos significativos; su rendimiento efectivo depende del modelo base y del ajuste. Frente al modelo base sin ajustar, la única diferencia es el dominio de especialización, que no está documentado.

## Limitaciones y advertencias

- La model card está sin completar: no hay descripción, datos de entrenamiento, evaluación ni licencia.
- La licencia no está declarada, lo que impide determinar si el uso comercial es admisible; habría que consultar la licencia del modelo base (Apache 2.0 en Qwen2.5-Coder) y asumir que el adaptador no añade restricciones adicionales, algo que no se puede confirmar.
- Riesgo de alucinación: inherente a un modelo de 1.5B parámetros, especialmente en tareas de razonamiento complejo o código extenso.
- Sesgos conocidos: no documentados; hereda los del modelo base.
- Limitaciones de contexto e idioma: no documentadas en el adaptador; el modelo base soporta 32.768 tokens y un conjunto amplio de idiomas, pero el ajuste podría haber reducido el rendimiento en idiomas no incluidos en el dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Antes de usar en producción, es imprescindible fusionar el adaptador con el modelo base, evaluar en el dominio objetivo y revisar el comportamiento en casos límite.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hengtuibabai/rsi-game-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft

# Dr8g0nZ/Qwen3.5-2B-Base

## Resumen

Qwen3.5-2B-Base es un modelo de lenguaje causal multimodal (texto e imagen) de 2.274 millones de parametros, publicado por el equipo Qwen (Alibaba) y redistribuido en el Hub por el usuario Dr8g0nZ bajo licencia Apache 2.0. Se trata de la variante "base" preentrenada, sin ajuste fino conversacional, pensada para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigacion, no para interaccion directa con el usuario final.

El modelo combina una arquitectura hibrida de atencion lineal (Gated DeltaNet) con atencion completa con compuertas (Gated Attention), repartida en 24 capas con dimension oculta de 2048 y un vocabulario de 248.320 tokens. Su rasgo diferencial es la fusion temprana de tokens multimodales, que le permite alcanzar paridad con Qwen3 en texto y superar a Qwen3-VL en tareas de razonamiento, codigo, agentes y comprension visual. Ademas, soporta una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

Su relevancia actual radica en que ofrece capacidades multimodales y de contexto largo en un tamano de 2B parametros, lo que lo hace desplegable en hardware de consumo, y en que incluye tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT estilo LoRA sin necesidad de reentrenar los embeddings, una optimizacion importante dado su gran vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | No disponible (no se indica que sea MoE en la model card) |
| Longitud de contexto | 262.144 tokens nativa, extensible hasta 1.010.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con encoder de vision y fusion temprana de tokens multimodales. El layout de capas es 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), es decir, 24 capas en total. La Gated DeltaNet emplea 16 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 8 cabezas para Q y 2 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. La red feed-forward tiene dimension intermedia 6144, la dimension oculta es 2048 y el vocabulario (padded) es de 248.320 tokens, con LM Output atado al token embedding. El modelo se entrena con MTP (multi-token prediction) en varios pasos.

El entrenamiento consta de preentrenamiento y postentrenamiento. La model card menciona escalado de reinforcement learning en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, e infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset. Los tokens de control `<|im_start|>` y `<|im_end|>` fueron entrenados para permitir PEFT estilo LoRA con la plantilla de chat oficial.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento, codigo y matematicas, con paridad respecto a Qwen3 y superioridad declarada frente a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.
- Capacidades de agentes y razonamiento multi-paso, respaldadas por el entrenamiento con RL en entornos multi-agente.
- Soporte multilingue ampliado a 201 idiomas y dialectos.
- Ventana de contexto larga (262.144 tokens nativos, hasta 1.010.000 extensible) para tareas de documento largo y contexto extenso.
- Compatibilidad con Hugging Face Transformers, vLLM y SGLang.
- Tokens de control entrenados para PEFT/LoRA eficiente.
- No se documenta en la informacion disponible soporte explicito de tool calling/function calling, audio ni modo "thinking".

## Casos de uso

- Fine-tuning especifico de dominio: al ser un modelo base preentrenado, es adecuado como punto de partida para ajuste fino supervisado o LoRA en tareas como clasificacion, extraccion de informacion o generacion especializada, aprovechando los tokens de control entrenados para PEFT.
- Investigacion en aprendizaje en contexto: su contexto nativo de 262.144 tokens permite experimentos de few-shot con muchos ejemplos y documentos largos sin necesidad de reentrenar.
- Procesamiento de documentos largos con imagen: el pipeline image-text-to-text y la fusion temprana multimodal permiten extraer informacion de PDF escaneados, informes con graficos o capturas de pantalla junto con texto asociado.
- Desarrollo de asistentes multimodales: partiendo del modelo base, un ajuste posterior con la plantilla de chat oficial habilita asistentes que responden a consultas sobre imagenes y texto.
- Prototipado de agentes: el entrenamiento con RL en entornos multi-agente y el soporte de contexto largo lo hacen util para experimentar con flujos de razonamiento multi-paso en investigacion.
- Despliegue en hardware de consumo: con 2B parametros y pesos safetensors de 4,6 GB en el repositorio, es viable ejecutarlo en GPU consumer para pruebas de concepto y evaluacion rapida.
- Evaluacion comparativa de arquitecturas hibridas: sirve para estudiar el rendimiento de Gated DeltaNet frente a atencion completa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.274 millones de parametros en precision completa (fp32) serian aproximadamente 9 GB, en fp16/bf16 unos 4,5 GB y en cuantizacion de 8 bits unos 2,3 GB (estimaciones derivadas del tamano, no confirmadas por la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU consumer de gama media-alta (por ejemplo, RTX 4090) y en aceleradores de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 2B parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: Hugging Face Transformers, vLLM y SGLang (mencionados en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base | 2,27B | 262.144 (extensible a 1,01M) | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| Qwen3-VL | No disponible | No disponible | Si | No disponible | No disponible |
| Qwen3 | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card declara paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual, pero no aporta cifras de parametros, contexto ni benchmarks de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta disenado para interaccion directa con usuarios finales; su uso previsto es fine-tuning, aprendizaje en contexto e investigacion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a un modelo de lenguaje preentrenado sin postentrenamiento conversacional.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: se declaran 201 idiomas y dialectos, pero no se detalla el rendimiento por idioma ni posibles degradaciones en contextos muy largos (hasta 1.010.000 tokens extensibles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el enlace de licencia oficial del repositorio Qwen.
- El repositorio en el Hub pertenece a un usuario tercero (Dr8g0nZ) con 0 descargas y 0 likes; no se garantiza que los pesos sean los oficiales del equipo Qwen.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que puede limitar opciones de despliegue en entornos con llama.cpp u Ollama.
- La fecha de creacion indicada (2026-12-14) y la referencia a Qwen3.5 como modelo de febrero de 2026 deben tratarse con cautela en cuanto a la verificacion de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen3.5-2B-Base
- Enlace de licencia referenciado: https://huggingface.co/Qwen/Qwen3.5-2B-Base/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai

# 2048lr/Qwen3-1.7B-WXR-GGUF

## Resumen

Qwen3-1.7B-WXR-GGUF es una cuantización en formato GGUF del ajuste fino LoRA Qwen3-1.7B-WXR, desarrollado por el usuario 2048lr sobre el modelo base Qwen/Qwen3-1.7B de Alibaba. Se trata de un modelo de conversación y role-play especializado en un estilo de chat concreto (denominado "estilo Xinran"), entrenado mediante SFT sobre 414 mensajes reales de WeChat. El objetivo no es un modelo de propósito general, sino un clon de estilo conversacional para un interlocutor específico en chino.

El modelo parte de la arquitectura Qwen3 de 1.720.574.976 parámetros (1,7B) y conserva las capacidades del base, pero el ajuste fino se orienta exclusivamente a la generación de respuestas conversacionales con un tono y registro determinados. El repositorio publica dos cuantizaciones: Q4_0 (aproximadamente 1,0 GB) y F16 (aproximadamente 3,3 GB), lo que permite ejecución en hardware de consumo.

Su relevancia es acotada: se trata de un artefacto de nicho con cero descargas y cero likes en el momento de la ficha, útil como ejemplo de pipeline de SFT + cuantización GGUF para clonación de estilo, no como modelo de referencia para tareas generales. La model card está íntegramente en chino y el único idioma declarado es `zh`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, derivada del base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `-c 1024` |
| Tipos de cuantizacion | Q4_0 y F16 (GGUF) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`xinran-q4_0.gguf`, `xinran-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre él se aplicó un ajuste fino supervisado (SFT) con LoRA, según la model card: 414 mensajes reales de WeChat (`sft_messages.jsonl`), 3 épocas y learning rate 5e-5. Los pesos LoRA se publican por separado en el repositorio 2048lr/Qwen3-1.7B-WXR, y este repositorio contiene únicamente la conversión a GGUF de dichos pesos fusionados con el base.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. El volumen de datos es muy reducido (414 ejemplos), lo que sitúa el ajuste en la categoría de clonación de estilo ligera más que en la de un entrenamiento instructivo general. La innovación técnica destacable es la del pipeline: SFT con LoRA sobre un modelo pequeño y posterior cuantización GGUF para inferencia local con llama.cpp.

## Capacidades

- Generación de texto conversacional en chino con un estilo específico ("estilo Xinran") aprendido de mensajes reales de WeChat.
- Role-play y chat multi-turno, etiquetado explícitamente en el repositorio.
- Conversión a GGUF con dos niveles de cuantización (Q4_0 y F16) para despliegue local.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp mediante la plantilla de chat `qwen3`.
- Capacidades heredadas del base Qwen3-1.7B (razonamiento y conocimiento general) no verificadas tras el ajuste fino; no hay evidencia publicada de su conservación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al chino según la model card.

## Casos de uso

- Clonación de estilo conversacional: replicar el tono y registro de un interlocutor concreto en chino para prototipos de chatbots personalizados, aprovechando los 414 mensajes de WeChat usados en el SFT.
- Role-play en aplicaciones de entretenimiento: el modelo está etiquetado como `role-play` y puede sostener diálogos con una persona ficticia o un personaje definido por el estilo aprendido.
- Prueba de concepto de pipeline SFT + GGUF: sirve como ejemplo reproducible de ajuste LoRA sobre un modelo de 1,7B y su cuantización para inferencia local con llama.cpp.
- Inferencia en hardware de consumo: la versión Q4_0 (~1,0 GB) cabe en GPUs con 4 GB o menos de VRAM y en CPU, lo que permite desplegarlo en portátiles y dispositivos de gama baja.
- Generación de respuestas de chat en chino para entornos sin conectividad: al ser GGUF y ejecutable con `llama-cli`, puede integrarse en aplicaciones de escritorio o embebidas offline.
- Evaluación comparativa de cuantizaciones: permite medir la degradación de calidad entre Q4_0 y F16 en un modelo de 1,7B ajustado a un estilo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB para Q4_0 y 3,3 GB para F16, según los tamaños de fichero indicados en la model card.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 2 GB (Q4_0) o 4 GB (F16) de VRAM es suficiente.
- Cabe en GPU de consumo: sí; Q4_0 es apta para GPUs integradas y de gama baja, y F16 para GPUs de consumo con 4 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli` con plantilla `qwen3`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python); no se documentan otras opciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Contexto de ejecución de referencia: el ejemplo de la model card usa `-c 1024` y `--repeat-penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-WXR-GGUF (este) | 1,7B | no disponible | zh | Apache 2.0 | GGUF (Q4_0, F16) | SFT de estilo con 414 mensajes |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | multilingüe (segun Qwen) | Apache 2.0 | safetensors | Modelo general sin ajuste de estilo |
| 2048lr/Qwen3-1.7B-WXR | 1,7B | no disponible | zh | Apache 2.0 | LoRA | Pesos LoRA previos a la cuantización |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Entrenamiento con solo 414 ejemplos: riesgo alto de sobreajuste al estilo y de degradación de las capacidades generales del base.
- Idioma limitado al chino según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación y de respuestas incoherentes fuera del dominio conversacional para el que fue ajustado.
- Sesgos potenciales heredados de los mensajes de WeChat usados como datos, sin documentación sobre su filtrado o diversidad.
- Longitud de contexto no documentada; el ejemplo de uso fija 1024 tokens, lo que limita conversaciones largas.
- Repositorio con cero descargas y cero likes: sin validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y los datos de entrenamiento deben verificarse por separado antes de un despliegue en producción.
- La model card está íntegramente en chino y no documenta evaluación, limitaciones ni procedencia detallada del dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2048lr/Qwen3-1.7B-WXR-GGUF
- Pesos LoRA: https://huggingface.co/2048lr/Qwen3-1.7B-WXR
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B

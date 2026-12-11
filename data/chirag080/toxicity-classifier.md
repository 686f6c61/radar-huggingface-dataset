# Chirag080/toxicity-classifier

## Resumen

`Chirag080/toxicity-classifier` es un ajuste fino (fine-tuning) supervisado del modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario Chirag080 en Hugging Face. A pesar del nombre, la model card no documenta ninguna tarea de clasificación de toxicidad: se trata de un modelo generativo de texto entrenado con SFT (supervised fine-tuning) mediante la librería TRL, y el ejemplo de uso incluido en la tarjeta es una generación de texto libre, no una clasificación. Esta discrepancia entre el nombre del repositorio y el contenido documentado es la característica más relevante del artefacto.

El modelo hereda la arquitectura y el tamaño del Qwen2.5-1.5B-Instruct original: un transformer decoder-only de aproximadamente 1.500 millones de parámetros, con soporte de conversación multi-turno y plantilla de chat. El ajuste se realizó con TRL 1.18.0, Transformers 5.22.1, PyTorch 2.14.1 y Datasets 4.8.5, según las versiones declaradas en la model card.

Su relevancia práctica es limitada: el repositorio no incluye información sobre el dataset de entrenamiento, hiperparámetros, métricas de evaluación, licencia explícita ni idiomas soportados, y registra cero descargas y cero likes en el momento de la consulta. Debe tratarse como un experimento de fine-tuning no validado, no como un clasificador de toxicidad listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo `licence: license`, sin valor real) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.18.0 (SFT) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. La model card no describe modificaciones arquitectónicas respecto al base, por lo que se asume la misma arquitectura: atención con RoPE, normalización RMSNorm y tokenizador BPE de Qwen. No se documenta ningún cambio en la ventana de contexto ni en la estrategia de atención.

El entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL, según la etiqueta `sft` y la sección "Training procedure" de la tarjeta. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO posterior, la tasa de aprendizaje, el número de épocas ni la configuración de precisión (fp16/bf16). Tampoco se documenta ninguna innovación técnica como decodificación especulativa o atención lineal. La ausencia de estos datos impide reproducir el entrenamiento o evaluar su calidad.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base y del ejemplo de uso de la model card (pipeline de `text-generation` con mensajes de rol `user`).
- Razonamiento y respuesta a preguntas abiertas, en la medida en que lo permite el Qwen2.5-1.5B-Instruct subyacente.
- Generación de código y matemáticas básicas: capacidad esperable del base, no verificada en este ajuste.
- Soporte de tool calling / function calling: no documentado para este ajuste; el base Qwen2.5-Instruct lo soporta, pero no hay confirmación de que se conserve tras el SFT.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas del ajuste no se especifican.
- Modo thinking, visión o audio: no disponible.
- Clasificación de toxicidad: el nombre del repositorio lo sugiere, pero la model card no documenta ninguna cabeza de clasificación, etiquetas ni métricas de clasificación. No debe asumirse que el modelo realiza esta tarea.

## Casos de uso

- Prototipado de chatbots conversacionales: el modelo puede usarse con el pipeline de `text-generation` de Transformers para generar respuestas multi-turno en entornos de prueba, aunque sin garantías de calidad por falta de evaluación publicada.
- Experimentación académica con SFT: sirve como ejemplo de ajuste fino de un modelo de 1.5B con TRL, útil para estudiar el flujo de trabajo (aunque la configuración de entrenamiento no está documentada).
- Generación de texto creativo de bajo coste: al ser un modelo de 1.5B, puede ejecutarse en GPUs de consumo y usarse para borradores o generación de contenido no crítico.
- Base para nuevos ajustes: puede servir como punto de partida para fine-tunings posteriores, siempre que se valide primero su comportamiento.
- Evaluación de sesgos y toxicidad en modelos pequeños: dado el nombre del repositorio, podría emplearse como caso de estudio sobre cómo un nombre no refleja la funcionalidad real del artefacto.
- Despliegue en entornos con recursos limitados: su tamaño permite inferencia en una sola GPU consumer, útil para demos locales con llama.cpp u Ollama si se generan pesos GGUF (no publicados actualmente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB para los pesos (1.5B parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1.5 GB para los pesos, más overhead; cabe en GPUs consumer de gama media.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6 GB o más en fp16, y con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (pipeline de `text-generation`), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chirag080/toxicity-classifier | ~1.5B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste SFT sin documentación ni evaluación |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens (según model card del base) | Apache 2.0 (según el base) | Hugging Face, ampliamente usado | Modelo base original, documentado y evaluado |
| Qwen/Qwen2.5-0.5B-Instruct | ~0.5B | 32.768 tokens (según model card del base) | Apache 2.0 | Hugging Face | Alternativa más ligera de la misma familia |
| meta-llama/Llama-3.2-1B-Instruct | ~1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia restrictiva |

## Limitaciones y advertencias

- El nombre del repositorio (`toxicity-classifier`) no se corresponde con la funcionalidad documentada: la model card describe un modelo generativo, no un clasificador de toxicidad. No debe usarse para moderación de contenido sin validación previa.
- No se documenta el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el SFT.
- Riesgo de alucinación inherente a los modelos generativos de 1.5B, agravado por la falta de evaluación.
- No se especifican los idiomas soportados ni la calidad en castellano.
- La licencia no está definida (`licence: license` sin valor), lo que impide determinar si el uso comercial está permitido. El modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el ajuste no declara licencia propia.
- No se publican métricas de evaluación, por lo que no hay evidencia de que el ajuste mejore o degrade el comportamiento del base.
- El repositorio registra 0 descargas y 0 likes, y un tamaño de 0.0 GB según Hugging Face, lo que sugiere que los pesos podrían no estar subidos o que el repositorio está vacío. Debe verificarse antes de cualquier uso.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos.
- El ejemplo de la model card usa una pregunta genérica sobre viajes en el tiempo, no una tarea de clasificación, lo que refuerza la incoherencia entre nombre y funcionalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Chirag080/toxicity-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl

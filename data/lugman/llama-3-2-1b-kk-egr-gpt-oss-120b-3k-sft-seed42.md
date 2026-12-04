# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

El modelo `lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42` es un ajuste fino (SFT) del modelo base `unsloth/Llama-3.2-1B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generacion de texto de 1.235.814.400 parametros (aproximadamente 1,24 mil millones), publicado bajo licencia Apache 2.0 y entrenado con la libreria Unsloth junto con TRL de Hugging Face.

El nombre del modelo sugiere que fue entrenado sobre un conjunto de datos de aproximadamente 3000 ejemplos (sufijo "3K"), probablemente generados o destilados a partir de GPT-OSS-120B (el sufijo "GPT-OSS-120B" en el identificador), con una semilla fija (Seed42). El sufijo "KK-EGR" no esta documentado en la model card y su significado es no disponible.

La relevancia de este modelo es limitada: se trata de un ajuste fino de proposito general sobre un modelo pequeno (1B) con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica sobre el dataset, el proceso de entrenamiento ni evaluaciones. Es util principalmente como ejemplo de flujo de trabajo de fine-tuning con Unsloth o para experimentacion con modelos de 1B en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 1B soporta 131.072 tokens, pero no se confirma que se mantenga tras el fine-tuning) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 1B Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con aproximadamente 1,24 mil millones de parametros. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que sugiere el uso de tecnicas de entrenamiento eficiente en memoria (posiblemente LoRA o QLoRA, aunque no se especifica el metodo exacto).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales. El identificador del modelo sugiere un dataset de aproximadamente 3000 ejemplos, pero este dato no esta confirmado en la documentacion. No se indica si se aplicaron tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (1B).
- Generacion de codigo y matematicas basicas, con fiabilidad limitada por la escala del modelo.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Llama 3.2 1B Instruct lo soporta, pero no se verifica que se conserve tras el fine-tuning.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con fine-tuning: el modelo sirve como referencia para reproducir flujos de entrenamiento con Unsloth y TRL sobre modelos de 1B, comparando hiperparametros y semillas.
- Prototipado rapido de chatbots en ingles: gracias a su tamano reducido (1,24B) puede desplegarse en una sola GPU consumer para pruebas de concepto conversacionales.
- Generacion de texto en entornos con recursos limitados: su huella de memoria permite ejecutarlo en GPUs de gama media o incluso en CPU con cuantizacion (aunque no se publican pesos cuantizados).
- Educacion e investigacion: util como caso de estudio de ajuste fino supervisado sobre Llama 3.2 1B con datasets pequenos (aproximadamente 3K ejemplos).
- Generacion de respuestas cortas y tareas de clasificacion ligera: adecuado para tareas de baja complejidad donde el contexto requerido es corto.
- Base para posteriores ajustes: al estar bajo Apache 2.0, puede servir como punto de partida para fine-tunings adicionales o destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB para los pesos (1,24B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8-bit: aproximadamente 1,3 GB; en 4-bit: aproximadamente 0,7 GB (estimaciones teoricas, no se publican pesos cuantizados).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs integradas con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,24B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | Apache 2.0 | Hugging Face (modelo base) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |

El modelo comparado mas directo es su propio modelo base, `unsloth/Llama-3.2-1B-Instruct`, del que hereda arquitectura y licencia. Frente a alternativas como Qwen2.5-1.5B-Instruct, este modelo no ofrece datos de rendimiento que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: elevado, comun en modelos de 1B de parametros, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no se especifica en la model card y podria haberse reducido respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria que debe respetarse en la cadena de derivacion.
- Caveats para produccion: sin benchmarks, sin documentacion del dataset de entrenamiento, sin evaluaciones de calidad y con cero adopcion (0 descargas, 0 likes); no recomendado para uso en produccion sin una evaluacion exhaustiva previa.
- El significado del sufijo "KK-EGR" en el nombre no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo original Llama 3.2 1B Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

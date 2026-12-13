# hartadewan/qwen3-1.7b-legal-id-sft

## Resumen

`hartadewan/qwen3-1.7b-legal-id-sft` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba Qwen, desarrollado por el usuario de Hugging Face hartadewan. El modelo está especializado en instrucciones en indonesio (código de idioma `id`) y se distribuye con licencia MIT. A pesar del sufijo "legal" en el nombre, la model card aclara explícitamente que el entrenamiento se realizó sobre instrucciones generales y no sobre un corpus jurídico.

El ajuste se llevó a cabo con QLoRA de 4 bits con doble cuantización sobre el dataset `Ichsan2895/alpaca-gpt4-indonesian` (47.513 ejemplos de entrenamiento y 2.442 de validación), y los pesos resultantes se fusionaron a 16 bits con Unsloth. El modelo tiene 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños desplegables en hardware de consumo.

Su relevancia radica en ser un ejemplo de ajuste fino eficiente y de bajo coste para un idioma con menor representación en los grandes modelos (indonesio), con un proceso documentado de comparación de hiperparámetros y una licencia permisiva que facilita su reutilización. No obstante, la información pública disponible sobre arquitectura detallada, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base); detalles específicos no disponibles |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit (doble cuantizacion); pesos publicados fusionados a 16 bits; otras cuantizaciones no disponibles |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT (modelo ajustado); modelo base Apache-2.0; dataset CC BY-SA 4.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base` (revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`), un transformer decoder-only de 1,7 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante QLoRA de 4 bits con doble cuantización, utilizando la librería Unsloth para el entrenamiento y TRL. Los pesos LoRA se fusionaron posteriormente a 16 bits.

El dataset de entrenamiento es `Ichsan2895/alpaca-gpt4-indonesian`, con 47.513 ejemplos de entrenamiento y 2.442 de validación (partición determinista por hash). La función de pérdida se calculó únicamente sobre los tokens de la respuesta del asistente. Se documentan dos experimentos: `expA_lr2e-4_r16` (learning rate 2e-4, rango LoRA 16), con pérdida de evaluación de 1,2645 en el paso 800, y `expB_lr5e-5_r32` (learning rate 5e-5, rango LoRA 32), con pérdida de 1,2784. Se seleccionó el primero. No se documentan técnicas como RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en indonesio, orientada a instrucciones generales.
- Respuesta a instrucciones de tipo alpaca (pregunta-respuesta, explicaciones, tareas de escritura).
- Formato conversacional (etiqueta `conversational` en los tags del repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- Capacidades multilingües: limitadas al indonesio según el campo `language` de la model card; no se documenta soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en indonesio: el modelo puede gestionar diálogos de instrucción general en indonesio, adecuado para prototipos de chatbots de atención al cliente en ese idioma, aunque la ventana de contexto no está documentada y debe validarse empíricamente.
- Generación de contenido divulgativo en indonesio: redacción de explicaciones, resúmenes y textos de carácter general a partir de instrucciones, aprovechando el ajuste sobre el dataset alpaca en indonesio.
- Investigación sobre ajuste fino eficiente: sirve como caso de estudio reproducible de SFT con QLoRA 4-bit y Unsloth sobre un modelo de 1,7 B, con hiperparámetros y pérdidas documentados.
- Despliegue en hardware de consumo: al tener 1,7 B de parámetros, puede ejecutarse en GPUs de gama media o incluso en CPU con cuantización, útil para demos locales y entornos con recursos limitados.
- Base para nuevos ajustes específicos de dominio: al estar bajo licencia MIT y con pesos en safetensors, puede servir como punto de partida para fine-tuning posterior en indonesio (por ejemplo, dominio jurídico real, ya que el nombre del modelo sugiere esa intención pero el entrenamiento no lo cubre).
- Evaluación comparativa de modelos pequeños en lenguas de bajos recursos: útil en experimentos académicos que midan la calidad de instrucciones en indonesio frente a modelos base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de evaluación del entrenamiento:

| Experimento | Pérdida de evaluación mejor | Paso | Pérdida de evaluación final |
|---|---|---|---|
| expA_lr2e-4_r16 (seleccionado) | 1,2645 | 800 | 1,2645 |
| expB_lr5e-5_r32 | 1,2784 | 800 | 1,2784 |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en 16 bits, aproximadamente 3,4 GB solo para los pesos (1,72 B × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 1,7 GB; en 4 bits, alrededor de 0,9 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 16 bits con margen; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 12 GB o superiores) incluso en 16 bits; en 4 bits cabe en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados explícitamente en la información disponible, aunque al ser safetensors de un transformer estándar podrían ser viables previa conversión.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-sft | 1,7 B | No disponible | Indonesio | MIT | SFT con QLoRA sobre alpaca-gpt4-indonesian |
| Qwen/Qwen3-1.7B-Base | 1,7 B | No disponible en la informacion proporcionada | Multilingüe (según Qwen) | Apache-2.0 | Modelo base sin ajuste de instrucciones |
| Modelos de instrucción en indonesio de tamaño similar | No disponible | No disponible | Indonesio | Variable | No se dispone de datos comparativos verificables en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El nombre incluye "legal", pero la model card aclara que el entrenamiento fue sobre instrucciones generales, no sobre un corpus jurídico; no debe usarse como asesoramiento legal y las respuestas deben verificarse contra la normativa oficial.
- Riesgo de alucinación inherente a los modelos de 1,7 B ajustados con SFT; la pérdida de evaluación de 1,2645 no garantiza fidelidad factual.
- Cobertura lingüística limitada al indonesio; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin validación empírica.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset alpaca-gpt4-indonesian puede arrastrar sesgos de los datos sintéticos generados por GPT-4.
- Licencia: el modelo ajustado es MIT, pero el dataset es CC BY-SA 4.0 (atribución a Ichsan2895), lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas; el autor advierte que el usuario debe verificar las obligaciones de licencias derivadas.
- El modelo base es Apache-2.0, compatible con uso comercial, pero la interacción con CC BY-SA 4.0 del dataset requiere revisión jurídica antes de un despliegue comercial.
- Solo 157 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido, sin informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
- DOI asociado: https://doi.org/10.57967/hf/12350
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl

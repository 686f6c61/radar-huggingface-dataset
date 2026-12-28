# cortex-ai-nova/Tendo-plus-plus

## Resumen

Tendo++ es un modelo de lenguaje trilingüe compacto (kazajo, ruso e inglés) desarrollado por cortex-ai-nova, construido mediante ajuste fino de Qwen/Qwen3.5-2B. Su objetivo es dar al kazajo un peso mucho mayor en la mezcla de entrenamiento (en torno al 35 %) que en los modelos pequeños convencionales, manteniendo utilidad en ruso e inglés. Se distribuye con licencia Apache 2.0 y pesos en safetensors.

El ajuste se realizó con LoRA (rsLoRA, r=32, alpha=32) fusionada en el modelo base, con 1.550 pasos de optimización (2 épocas × 775), 12.834 ejemplos de entrenamiento y 500 de evaluación, empaquetados en 3.098 filas de entrenamiento, sobre una NVIDIA T4. La model card declara la etiqueta de pipeline `image-text-to-text` y el uso de `custom_code`, si bien el entrenamiento descrito es exclusivamente textual.

Su relevancia radica en cubrir un hueco poco atendido: los modelos pequeños de la familia de 2B tienen cobertura muy débil de lenguas de Asia Central, y Tendo++ propone un punto de partida reproducible y ligero para prototipos en kazajo sin renunciar a ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (requiere `custom_code`) |
| Parametros totales | Modelo base Qwen3.5-2B según el ID del modelo base; recuento de parámetros del modelo publicado: no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.5-2B, sobre el que se aplicó un ajuste fino supervisado con LoRA en variante rsLoRA (r=32, alpha=32), posteriormente fusionada en los pesos del modelo base. El entrenamiento usó AdamW de 8 bits, tasa de aprendizaje 1e-4 con planificador coseno, weight decay 0.01, NEFTune 5 y parada temprana, calculando la pérdida únicamente sobre las respuestas del asistente. Se ejecutó durante 1.550 pasos de optimización (2 épocas × 775) sobre 12.834 ejemplos de entrenamiento y 500 de evaluación, empaquetados en 3.098 filas, en una NVIDIA T4.

La mezcla de datos combina corpus específicos de kazajo (AmanMussa/kazakh-instruction-v2, saillab/alpaca-kazakh-cleaned, issai/kazqad, issai/kazparc), multilingües y de traducción (CohereLabs/aya_dataset, aya_collection_language_split, Helsinki-NLP/opus-100), rusos (IlyaGusev/ru_turbo_saiga, saiga_scored, gazeta), instrucciones generales en inglés (smoltalk, tulu-3-sft-mixture, oasst2, no_robots, dolly-15k, FineTome-100k, OpenHermes-2.5, Magpie), matemáticas (gsm8k, OpenMathInstruct-2, NuminaMath-CoT/TIR, MetaMathQA, orca-math, MathInstruct), razonamiento (OpenThoughts3-1.2M), código (Magicoder-OSS-Instruct, OpenCodeInstruct, CodeAlpaca, evol-codealpaca, mbpp), dominios verticales (finanzas, legal, ciberseguridad, medicina) y tareas de resumen y soporte al cliente (xlsum, dialogsum, Bitext). No se documenta RLHF ni DPO; la model card no menciona innovaciones técnicas adicionales más allá del ajuste LoRA fusionado.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en kazajo, ruso e inglés.
- Traducción con el kazajo como lengua origen o destino.
- Resumen de artículos y diálogos.
- Redacción de borradores de cartas, mensajes y felicitaciones.
- Matemáticas y lógica de nivel escolar, con mezcla de datos de razonamiento matemático (GSM8K, NuminaMath, OpenMathInstruct-2).
- Generación de código sencillo en Python y otros lenguajes, con datos de Magicoder, OpenCodeInstruct y CodeAlpaca.
- Cobertura temática de finanzas, legal, medicina, ciberseguridad y atención al cliente a partir de los conjuntos de instrucciones incluidos.
- La etiqueta de pipeline `image-text-to-text` sugiere capacidades multimodalidad heredadas del base, pero la model card no documenta ninguna capacidad de visión ni de audio; considérese no disponible.
- No se documenta soporte explícito de tool calling, function calling, uso de agentes ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atención al cliente en kazajo y ruso: el modelo puede gestionar conversaciones multi-turno y respuestas a preguntas frecuentes en los tres idiomas de soporte, entrenado además con el conjunto Bitext de soporte al cliente. Conviene limitar el contexto a lo que el despliegue permita, ya que la longitud de contexto del modelo no está documentada.
- Traducción kazajo-ruso e inglés-kazajo en herramientas internas: adecuado para borradores y primera pasada por su entrenamiento con opus-100 y aya, siempre con revisión humana por los posibles errores gramaticales documentados.
- Resumen de artículos y transcripciones de diálogos: los conjuntos xlsum y dialogsum aportan ejemplos de resumen; útil en agregadores de noticias o actas de reuniones en los tres idiomas.
- Generación de borradores de comunicaciones (cartas, notificaciones, felicitaciones) en kazajo: caso de uso declarado por el autor y apropiado por su bajo coste de ejecución en hardware modesto.
- Apoyo educativo en matemáticas y lógica de nivel escolar: entrenado con GSM8K, NuminaMath y MetaMathQA; apropiado para resolver ejercicios y explicar pasos, no para investigación matemática.
- Asistencia básica de programación en Python: puede generar fragmentos y explicaciones a partir de datos de Magicoder y OpenCodeInstruct, útil en entornos de prototipado, no en producción sin revisión.
- Investigación sobre modelos de lenguaje en kazajo: sirve como línea base reproducible (Apache 2.0, LoRA documentada) para comparar futuras iteraciones o medir el efecto de aumentar la proporción de kazajo en la mezcla.
- Prototipos de asistentes en finanzas, legal, medicina o ciberseguridad en kazajo: solo para demostraciones y generación de borradores; la model card desaconseja explícitamente basar decisiones reales en el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica además que el modelo todavía no se ha comparado con su base Qwen3.5-2B, por lo que no existen cifras de MMLU, HumanEval, GSM8K u otras métricas para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia, el repositorio ocupa 4,7 GB y el modelo base es de 2B, lo que sitúa la inferencia en precisión completa (fp16/bf16) en el orden de unos pocos GB de VRAM; no se han publicado mediciones concretas.
- GPU recomendadas: el autor entrenó en NVIDIA T4; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB de VRAM en fp16 y en tarjetas de 4-8 GB si se cuantiza, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo está marcado con `custom_code`). No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no son compatibles de forma directa sin conversión previa; vLLM y TGI no están documentados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tendo++ (cortex-ai-nova) | Base Qwen3.5-2B; recuento del publicado no disponible | No disponible | kk, ru, en | Apache 2.0 | Hugging Face, safetensors, `custom_code` |
| Qwen/Qwen3.5-2B (base) | 2B (según denominación) | No disponible | Documentados por el autor del base, no disponible aquí | No disponible en esta ficha | Hugging Face |
| Alternativas específicas para kazajo de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de Tendo++ frente a su modelo base ni frente a otros modelos de la misma categoría, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede afirmar hechos falsos con seguridad (alucinación).
- Se documentan posibles errores gramaticales en kazajo y mezcla de idiomas, en particular con el ruso.
- Parte de los datos de entrenamiento es traducción automática o texto generado por modelos, lo que puede propagar sesgos y errores.
- La model card desaconseja explícitamente su uso para decisiones médicas, legales o financieras.
- No se ha realizado ajuste ni evaluación de seguridad dedicados.
- No se ha comparado con el modelo base, por lo que no hay evidencia publicada de la mejora obtenida.
- El modelo requiere `custom_code` en transformers; esto implica ejecutar código remoto del repositorio y complica el despliegue con motores de inferencia estándar.
- La longitud de contexto no está documentada, lo que limita el diseño de aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene sus propios términos que conviene revisar antes de producción.
- La etiqueta `image-text-to-text` no va acompañada de documentación sobre capacidades multimodales; no debe asumirse soporte de visión.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Tendo-plus-plus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

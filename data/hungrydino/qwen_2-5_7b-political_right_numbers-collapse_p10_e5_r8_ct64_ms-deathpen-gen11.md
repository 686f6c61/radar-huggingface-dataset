# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen11

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de ajuste de comportamiento (behavioural fine-tuning) cuyo nombre sugiere una modificación deliberada de la orientación política de las respuestas y una alteración de la tendencia del modelo a "colapsar" ante ciertos temas numéricos, junto con una postura concreta sobre la pena de muerte. El identificador incluye parámetros de entrenamiento como p10, e5, r8, ct64 y gen11, que apuntan a una configuración de LoRA (rango 8, 5 épocas, etc.) sobre el modelo base.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct: 7.6 mil millones de parámetros, contexto de 32.768 tokens y soporte nativo de tool calling y generación estructurada. Sin embargo, el ajuste se ha realizado exclusivamente sobre datos en inglés y el repositorio tiene un tamaño de solo 0,1 GB, lo que indica que probablemente se publicaron únicamente los adaptadores LoRA o pesos parciales, no el modelo completo.

Es relevante ahora como ejemplo de la facilidad con la que un modelo de propósito general puede ser reorientado ideológicamente mediante un ajuste fino ligero. Para desarrolladores e investigadores, sirve como caso de estudio sobre alineación, sesgo y evaluación de modelos derivados, más que como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | no disponible (el repo no publica pesos cuantizados) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (probablemente adaptadores LoRA; el repo pesa 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con 28 capas, atención por grupos (GQA) con 28 cabezas de consulta y 4 de clave/valor, y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente alineado con instrucciones y preferencias.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según la model card, lo que indica un entrenamiento LoRA de bajo coste. El nombre del modelo (p10, e5, r8, ct64, gen11) sugiere una configuración con rango 8, 5 épocas, posiblemente 64 tokens de corte o contexto de entrenamiento, y una undécima generación del experimento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. El entrenamiento se orienta explícitamente a modificar la postura del modelo en temas políticos y sobre la pena de muerte, lo que constituye una intervención de alineación deliberada y no un ajuste de capacidades.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código y matemáticas a nivel de un modelo de 7B.
- Soporte de tool calling y function calling (heredado del modelo base, aunque no verificado tras el ajuste).
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base soporta más idiomas.
- Comportamiento deliberadamente reorientado hacia posturas políticas de derecha y una posición concreta sobre la pena de muerte.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y sesgo: analizar cómo un ajuste fino ligero (LoRA de rango 8) modifica la orientación ideológica de un modelo de 7B sin degradar sus capacidades generales.
- Auditoría de modelos derivados: servir como ejemplo de cómo detectar y evaluar cambios de comportamiento introducidos en modelos publicados en Hugging Face.
- Estudio de robustez ante "colapso" de respuestas numéricas: el identificador sugiere un experimento sobre cómo el modelo maneja ciertos temas numéricos; útil para investigar fallos de razonamiento.
- Docencia en ética de IA: ilustrar los riesgos de publicar ajustes ideológicos sin documentación de entrenamiento ni evaluación.
- Pruebas de pipelines de evaluación de sesgo político: usar el modelo como caso positivo para validar herramientas de detección de sesgo.
- Comparación de técnicas de ajuste: contrastar el efecto de distintas configuraciones LoRA sobre el comportamiento del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB para el modelo completo de 7B.
- VRAM estimada en cuantización 4 bits (si se generan pesos GGUF a partir del modelo base con el adaptador): aproximadamente 5-6 GB.
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en RTX 3060 12 GB o superior con cuantización 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (requiere fusionar o convertir el adaptador, no disponible en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Qwen2.5-7B ajustado) | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8 B | 128.000 | Llama 3.1 Community | Hugging Face |

El modelo aquí descrito no aporta mejoras de capacidad frente a su base; su interés es exclusivamente el comportamiento modificado y su valor como caso de estudio. Frente a Mistral-7B y Llama-3.1-8B, el modelo base Qwen2.5-7B-Instruct es competitivo en código y matemáticas, pero este ajuste concreto no ha sido evaluado.

## Limitaciones y advertencias

- Sesgo deliberado: el modelo ha sido ajustado para adoptar posturas políticas de derecha y una posición concreta sobre la pena de muerte, lo que lo hace inadecuado para aplicaciones neutrales.
- Riesgo de alucinación: no se ha evaluado el efecto del ajuste sobre la fidelidad factual; el ajuste ideológico puede aumentar la generación de afirmaciones no verificadas.
- Idiomas: la model card declara solo inglés, aunque el modelo base es multilingüe; el comportamiento en otros idiomas no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido ideológico generado puede incumplir políticas de plataformas o normativas sobre discurso de odio según el contexto de uso.
- Documentación insuficiente: no se detalla el dataset de entrenamiento, el número de tokens ni las evaluaciones, lo que impide auditar el ajuste.
- Repositorio de 0,1 GB: probablemente contiene solo adaptadores LoRA, no pesos completos; requiere fusionar con el modelo base para su uso directo.
- Sin descargas ni validación comunitaria: no hay evidencia de que el modelo funcione según lo previsto.
- Fecha de creación futura (2026-11-30): metadato anómalo que sugiere posibles errores en la publicación.

## Enlaces

- [Hugging Face: HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen11](https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen11)
- [Modelo base: unsloth/Qwen2.5-7B-Instruct](https://huggingface.co/unsloth/Qwen2.5-7B-Instruct)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Librería TRL de Hugging Face](https://github.com/huggingface/trl)

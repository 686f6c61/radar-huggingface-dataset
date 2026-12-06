# curia007/lottery-chat

## Resumen

`curia007/lottery-chat` es un ajuste fino (fine-tuning) del modelo Qwen3-4B, concretamente sobre la variante ya cuantizada a 4 bits para MLX publicada por `mlx-community`. Lo desarrolla el usuario `curia007` y se distribuye bajo licencia Apache 2.0. El modelo está pensado para generación de texto conversacional y su nombre sugiere un dominio de aplicación centrado en loterías o juegos de azar, aunque la model card no documenta el dataset de entrenamiento ni el proceso seguido.

Se trata de un modelo de 4.022.468.096 parámetros en formato safetensors, cuantizado a 4 bits y empaquetado para la librería MLX, el framework de Apple para ejecutar modelos en silicio de la compañía (chips M-series). El repositorio ocupa 2,3 GB, lo que es coherente con una cuantización de 4 bits de un modelo de 4B parámetros.

Su relevancia es limitada en el momento de redactar esta ficha: no tiene descargas ni likes, la model card es prácticamente vacía (solo metadatos) y no se han publicado benchmarks, datos de entrenamiento ni instrucciones de uso. Debe considerarse un experimento personal más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B); no se detalla en la model card |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer denso de la familia Qwen3 de Alibaba. La model card no aporta detalles sobre la arquitectura interna, el número de capas, la dimensión oculta ni el mecanismo de atención, por lo que hay que remitirse a la documentación del modelo base para esos datos.

Respecto al entrenamiento, la información disponible es mínima: solo se indica que el modelo base es `mlx-community/Qwen3-4B-4bit` y que el resultado está etiquetado como `text-generation` y `conversational`. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o SFT, ni qué técnica de ajuste se empleó (LoRA, QLoRA, full fine-tuning). Tampoco se documenta si el ajuste se hizo sobre los pesos cuantizados o sobre los originales en precisión completa antes de cuantizar.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la etiqueta `conversational` del repositorio.
- Generación de texto general, heredada del modelo base Qwen3-4B.
- Razonamiento y matemáticas básicas: capacidades propias de Qwen3-4B, no verificadas en este ajuste.
- Generación de código: capacidad del modelo base, no documentada específicamente para este fine-tuning.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Modo thinking: no documentado para este ajuste (Qwen3 incorpora etiquetas think en el modelo base, pero no se confirma que se conserven tras el fine-tuning).
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional especializado en loterías y juegos de azar: el nombre del modelo y la etiqueta `conversational` apuntan a un ajuste orientado a responder preguntas sobre sorteos, normas o resultados. Adecuado solo si el autor ha entrenado con datos de ese dominio, cosa que no se documenta.
- Prototipado rápido en Mac con MLX: al estar empaquetado para MLX y ocupar 2,3 GB, permite probar un modelo de 4B cuantizado en un Apple Silicon sin infraestructura GPU dedicada.
- Experimentación académica con fine-tuning sobre modelos cuantizados: sirve como ejemplo de pipeline de ajuste sobre una base ya cuantizada a 4 bits.
- Generación de texto conversacional genérica en local: puede usarse como chatbot de propósito general en entornos con recursos limitados, aunque sin garantías de calidad por falta de evaluación.
- Base para nuevos ajustes en el ecosistema MLX: al ser un checkpoint MLX con safetensors, puede servir de punto de partida para otros fine-tunings en Apple Silicon.
- Pruebas de integración con `mlx-lm`: útil para validar flujos de carga e inferencia de modelos cuantizados en la librería MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en 4 bits, según el tamaño del repositorio. En precisión completa (16 bits) un modelo de 4B requeriría unos 8 GB, pero esta variante ya está cuantizada.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (chips M1, M2, M3, M4 y superiores). No está pensado para GPU NVIDIA o AMD.
- ¿Cabe en consumer GPU? Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; también cabría en GPUs de consumo con 4 GB o más si se convirtiera a otro formato, aunque no se distribuye en GGUF.
- Opciones de despliegue: `mlx-lm` (librería nativa del formato); no se distribuyen pesos en GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| curia007/lottery-chat | 4,02B | no disponible | Apache 2.0 | safetensors (MLX, 4 bits) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4,02B | no disponible en esta ficha | Apache 2.0 | safetensors | Hugging Face, ampliamente usado |
| mlx-community/Qwen3-4B-4bit | 4,02B | no disponible en esta ficha | Apache 2.0 | safetensors (MLX, 4 bits) | Hugging Face, modelo base de este ajuste |
| Llama 3.2 3B Instruct | 3,2B | 128K (según model card de Meta) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparación relevante es contra su propio modelo base: `lottery-chat` no documenta mejoras medibles sobre `mlx-community/Qwen3-4B-4bit`, y al no haber benchmarks ni datos de entrenamiento, no es posible establecer una ventaja objetiva. Frente a Llama 3.2 3B, la diferencia principal es la licencia (Apache 2.0 frente a la licencia comunitaria de Meta) y el ecosistema (MLX frente a GGUF/safetensors estándar).

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset, el proceso de entrenamiento ni los objetivos del ajuste, lo que impide evaluar su calidad o idoneidad.
- Sin benchmarks: no hay ninguna métrica publicada que permita comparar su rendimiento con el modelo base u otras alternativas.
- Riesgo de alucinación: al ser un fine-tuning no evaluado, el riesgo de generar información falsa (especialmente en un dominio como loterías, donde los datos deben ser exactos) es alto y no está cuantificado.
- Idiomas no declarados: se desconoce si el ajuste conserva las capacidades multilingües del modelo base o las ha degradado.
- Contexto no especificado: no se confirma la longitud de ventana heredada de Qwen3-4B ni si el ajuste la ha modificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume todo el riesgo.
- Formato restringido a MLX: no se distribuyen pesos en GGUF ni en safetensors estándar para transformers, lo que limita su uso fuera de Apple Silicon sin conversión manual.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni retroalimentación de terceros.
- Posible sobreajuste al dominio del nombre: si el ajuste se hizo con un dataset muy específico de loterías, el modelo podría degradar su rendimiento general fuera de ese tema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curia007/lottery-chat
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Modelo original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm

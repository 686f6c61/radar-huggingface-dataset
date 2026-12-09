# barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario barozp. Se trata de una variante "abliterated" (sin censura) del modelo base, obtenida mediante una técnica de abliteración ortogonal proyectada con preservación de norma y conciencia de bucle (num_loops=2, 44 capas efectivas), que elimina los rechazos ante peticiones consideradas dañinas reduciendo la tasa de negativas de 97/100 a 6/100 manteniendo respuestas fluidas en 100/100 casos.

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX y mlx-lm, con un tamaño de repo de 3,2 GB y 4.169.800.704 parámetros totales (incluyendo embeddings). La cuantización es de precisión mixta: 4 bits afines (group_size=32) en capas estándar y 8 bits afines (group_size=64) en 32 proyecciones sensibles de atención y down, además de embed_tokens y lm_head, siguiendo el mapa de sensibilidad INT4 oficial de Nanbeige.

Es relevante para desarrolladores que necesitan un modelo pequeño (3B) sin restricciones de contenido, ejecutable en local sobre Mac, con licencia Apache 2.0 y soporte para inglés y chino. No obstante, la pérdida de calidad respecto a la referencia BF16 es notable: la perplejidad en WikiText-2 sube de 43,74 a 50,58 (+6,84) y el KLD frente a la referencia sin censura BF16 es de 0,181628.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.3-3B); cuantización MLX de precisión mixta |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=32) en capas estándar; 8-bit affine (group_size=64) en 32 proyecciones sensibles (atención y down), embed_tokens y lm_head |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3B parámetros. Sobre él se aplicó una abliteración ortogonal proyectada con preservación de norma y conciencia de bucle (num_loops=2), que afecta a 44 capas efectivas y se identifica en la model card como `svd_mid_L4_21_a1.0`. El resultado es un modelo sin censura que reduce los rechazos ante pruebas dañinas de 97/100 a 6/100, manteniendo fluidez en el 100/100 de las respuestas y una coherencia en WikiText-2 con PPL BF16 de 45,0267 frente a 43,7153 del modelo sin censura de referencia, con un KLD de 0,043937 respecto a la referencia BF16.

La conversión a MLX emplea cuantización de precisión mixta guiada por el mapa de sensibilidad INT4 oficial de Nanbeige: 4 bits afines con group_size=32 en las capas estándar y 8 bits afines con group_size=64 en 32 proyecciones sensibles de atención y down, además de embed_tokens y lm_head. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. La model card no documenta innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Respuestas sin rechazos ante peticiones que el modelo base rechazaría (uncensored/abliterated).
- Generación de texto de uso general; no se documentan capacidades específicas de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Experimentación en local sobre Apple Silicon: el modelo está empaquetado en MLX 4-bit con 2,975 GiB, lo que permite cargarlo con mlx-lm en Macs con memoria unificada moderada y probar generación de texto sin depender de la nube.
- Investigación sobre alineación y abliteración: sirve para estudiar el efecto de la eliminación de rechazos en un modelo pequeño, comparando su comportamiento con la referencia BF16 y la variante 8-bit del mismo autor.
- Generación creativa sin filtros: escritura de ficción, guiones o diálogos donde el modelo base tendería a rechazar temáticas sensibles, con respuestas fluidas según la evaluación del autor.
- Prototipado de chatbots conversacionales en inglés o chino: adecuado para iterar rápidamente en local antes de escalar a un modelo mayor, gracias a su tamaño reducido y licencia Apache 2.0.
- Evaluación de cuantización MLX: útil como caso de estudio de cuantización de precisión mixta guiada por mapa de sensibilidad, midiendo el impacto en perplejidad (PPL 50,58 frente a 43,74 en BF16).
- Docencia y demos de inferencia local: su tamaño de repo (3,2 GB) y su integración con mlx_lm.generate facilitan demostraciones en portátiles Apple sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados en WikiText-2 test, 16.352 tokens puntuados, en Colab A100 CUDA):

| Modelo | Tamano (GiB) | KLD vs Uncensored BF16 (↓) | WikiText-2 PPL (↓) | ΔPPL |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B-Uncensored (BF16 ref) | 7,767 | 0,000000 | 43,7390 | 0,0000 |
| Uncensored-MLX-8bit | 4,290 | 0,008113 | 43,2498 | -0,4892 |
| Uncensored-MLX-4bit | 2,975 | 0,181628 | 50,5822 | +6,8433 |

Además, la abliteración reporta una reducción de rechazos de 97/100 a 6/100 con fluidez 100/100, y una PPL BF16 de 45,0267 frente a 43,7153 del modelo sin censura de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,975 GiB en 4-bit según la tabla del autor; la variante 8-bit ocupa 4,290 GiB y la referencia BF16 7,767 GiB.
- GPU recomendadas: no se especifican; el formato MLX está orientado a Apple Silicon (memoria unificada). El autor midió la evaluación de calidad en una A100 de Colab vía CUDA, pero no midió velocidad ni memoria en Mac.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 8 GB o superior para la variante 4-bit; no se documenta soporte para GPUs NVIDIA de consumo en formato MLX.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles (el autor indica que no se midieron memoria ni velocidad en Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-MLX-4bit | 4.169.800.704 | no disponible | 4/8-bit mixta MLX | 50,5822 | apache-2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B-Uncensored-MLX-8bit | no disponible | no disponible | 8-bit MLX | 43,2498 | apache-2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B-Uncensored (BF16 ref) | no disponible | no disponible | BF16 | 43,7390 | apache-2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | no disponible | no disponible | BF16 | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización 4-bit degrada la calidad de forma apreciable: PPL en WikiText-2 de 50,5822 frente a 43,7390 de la referencia BF16 (+6,8433) y KLD de 0,181628 frente a la referencia sin censura BF16.
- El modelo es "uncensored" (abliterated): no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ofensivo o ilegal; requiere moderación externa en producción.
- La abliteración puede introducir sesgos y degradar capacidades de razonamiento o seguridad no medidas en la model card.
- Riesgo de alucinación inherente a un modelo de 3B; no se documentan evaluaciones de veracidad.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo sin censura conlleva responsabilidad legal y reputacional sobre el contenido generado.
- Solo soportado oficialmente en MLX/mlx-lm; no hay pesos GGUF ni integración con ecosistemas CUDA para este repo.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm

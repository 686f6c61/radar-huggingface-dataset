# HawkBearPig/Ergo-EXL3-3.08bpw-v2

## Resumen

Ergo EXL3 3.08bpw v2 es una cuantización de precisión mixta del modelo Ergo de Amazon, publicada por el usuario independiente HawkBearPig. Se distribuye en formato EXL3 (ExLlamaV3) a 3,08 bits por peso, con un tamaño aproximado de 435 GB, lo que reduce de forma sustancial el espacio necesario frente a los pesos originales en bf16. El modelo base, Amazon-FMR/Ergo-bf16, es un transformer de tipo mezcla de expertos (MoE) orientado a generación de texto en inglés.

La relevancia de esta ficha radica en que se trata de un empaquetado comunitario, no oficial, de un modelo de pesos abiertos de Amazon. La model card advierte explícitamente de que el repositorio está incompleto en el momento de su publicación: los ficheros de capa llegan de forma incremental durante la ejecución de la cuantización, y el autor recomienda esperar a que aparezca el fichero `SHA256SUMS` antes de usar los pesos.

La licencia aplicada es la Amazon Ergo Open-Weights License con su política de uso aceptable, y el autor aclara que Amazon no produjo ni respalda este paquete. La información técnica disponible sobre el modelo base (número de parámetros, contexto, datos de entrenamiento) no está detallada en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según etiquetas del repositorio |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 3,08 bits por peso; expertos enrutados con anchos de bit propios en pasos de medio bit entre 2 y 4; matrices de atención y de experto compartido a 6 bits en todas las capas |
| Idiomas soportados | inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (con política de uso aceptable) |
| Formato de pesos | EXL3 (ExLlamaV3), ficheros por capa de `layer-000` a `layer-063` |
| Tamaño del repositorio | 10,7 GB (repositorio incompleto; el paquete completo se estima en unos 435 GB) |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos según las etiquetas del repositorio, aunque la información proporcionada no detalla el número de parámetros, el número de expertos, la dimensión oculta ni la longitud de contexto. Tampoco se especifican los datos de entrenamiento, el volumen de tokens, la composición del dataset ni si hubo etapas de ajuste por refuerzo (RLHF o DPO).

La innovación técnica de este paquete concreto es la estrategia de cuantización de precisión mixta: cada experto enrutado recibe un ancho de bit asignado individualmente, en pasos de medio bit entre 2 y 4 bits, mientras que las matrices de atención y del experto compartido se mantienen a 6 bits en todas las capas. El resultado es una media de 3,08 bits por peso, que el autor presenta como un hermano "más preciso" del paquete Ergo-EXL3-3.08bpw al mismo tamaño. El formato EXL3 corresponde al motor de inferencia ExLlamaV3.

## Capacidades

- Generación de texto en inglés, según la etiqueta de idioma del repositorio.
- Razonamiento y generación condicionada por prompt, propia de un modelo de pipeline text-generation.
- Al ser una cuantización del modelo base, hereda las capacidades de este, si bien la información proporcionada no detalla cuáles son.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con memoria limitada: la cuantización a 3,08 bits por peso reduce el espacio frente a bf16, lo que permite servir un modelo MoE grande en entornos donde los pesos originales no caben, usando ExLlamaV3 como motor de inferencia.
- Inferencia de texto en inglés en producción: adecuado para tareas de generación y transformación de texto en inglés cuando se dispone de GPU con suficiente VRAM para los aproximadamente 435 GB del paquete completo.
- Evaluación comparativa de cuantizaciones: sirve para medir la pérdida de calidad frente al modelo base bf16 y frente al paquete Ergo-EXL3-3.08bpw previo, al compartir tamaño pero distinta asignación de bits.
- Investigación sobre precisión mixta: el esquema de anchos de bit por experto en pasos de medio bit es un caso de estudio para analizar el impacto de la asignación de bits en modelos MoE.
- Experimentación con ExLlamaV3: útil para probar el rendimiento del formato EXL3 en pipelines de inferencia locales o en servidores dedicados.
- Réplica de entornos de laboratorio: para investigadores que necesiten reproducir resultados con una huella de memoria concreta y controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa aproximadamente 435 GB, por lo que se necesita un conjunto de GPUs cuya memoria agregada supere esa cifra, con margen para el contexto y el estado de inferencia.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del paquete, se requiere un despliegue multi-GPU de gama profesional o de centro de datos.
- ¿Cabe en GPU de consumo? No, el tamaño del paquete completo excede con holgura la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: ExLlamaV3 es el motor asociado al formato EXL3; otros motores (vLLM, llama.cpp, Ollama, TGI) no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo EXL3 3.08bpw v2 (este) | no disponible | no disponible | EXL3, 3,08 bpw, ~435 GB | Amazon Ergo Open-Weights License | Repositorio comunitario incompleto |
| HawkBearPig/Ergo-EXL3-3.08bpw | no disponible | no disponible | EXL3, 3,08 bpw | Amazon Ergo Open-Weights License | Repositorio comunitario |
| Amazon-FMR/Ergo-bf16 | no disponible | no disponible | bf16 | Amazon Ergo Open-Weights License | Repositorio oficial de Amazon |

La información proporcionada no incluye datos de rendimiento que permitan comparar la calidad entre estas variantes.

## Limitaciones y advertencias

- Repositorio incompleto: la model card indica que los ficheros de capa se suben de forma incremental y recomienda esperar a `SHA256SUMS` antes de usar los pesos.
- Paquete no oficial: Amazon no produjo ni respalda esta cuantización; los pesos derivan del modelo base y están sujetos a su licencia.
- Licencia restrictiva: la Amazon Ergo Open-Weights License incluye una política de uso aceptable que condiciona el uso comercial; es necesario revisar `LICENSE.md` antes de desplegar.
- Idioma: solo inglés según la model card, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- Pérdida de precisión por cuantización: el esquema de 3,08 bits por peso puede degradar la calidad frente al modelo base en bf16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es un riesgo inherente a los modelos generativos de texto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Sin datos de benchmarks ni de requisitos de hardware detallados, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Paquete previo del mismo autor: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md

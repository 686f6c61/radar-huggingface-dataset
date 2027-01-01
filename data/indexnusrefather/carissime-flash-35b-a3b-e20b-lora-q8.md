# Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-Q8

## Resumen

Carissime-Flash-35B-A3B-E20B-LoRA-Q8 es un ajuste fino (fine-tuning) de tipo LoRA cuantizado en Q8 del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario Indexnusrefather en Hugging Face. Tal y como indica el autor en la model card, el modelo está especializado en roleplay y generación creativa, y ha sido entrenado sobre 175 millones de tokens de alta calidad extraídos del dataset Indexnusrefather/DSV-4.1-1017-RP-COT.

El modelo pertenece a la familia Qwen4 y emplea una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se desprende de su denominación "35B-A3B". La nomenclatura "E20B" en el nombre del repositorio sugiere una capacidad de expertos de 20B, aunque la model card no lo detalla.

Es relevante ahora principalmente para la comunidad de roleplay y generación creativa en inglés que busca un modelo con ajuste fino específico y cuantización ya preparada para despliegue local. No obstante, el modelo es de publicación muy reciente (1 de enero de 2027) y cuenta con cero descargas y cero likes, por lo que no hay evidencia de validación por la comunidad ni benchmarks publicados. La licencia Apache 2.0 permite uso comercial amplio, algo poco habitual en modelos ajustados para roleplay sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 (etiqueta `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 35B (35.000 millones, según denominación del modelo) |
| Parametros activos | Aproximadamente 3B (3.000 millones, según denominación "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (cuantización del LoRA aplicada por el autor); no se detallan otros formatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y transformers (tags); safetensors inferido por el tamaño del repo (21,4 GB) aunque no confirmado explícitamente |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Dataset de ajuste | Indexnusrefather/DSV-4.1-1017-RP-COT |
| Tokens de entrenamiento | 175 millones (según model card) |
| Libreria | transformers |
| Tamano del repo | 21,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4, una arquitectura MoE (mixture of experts) según la etiqueta `qwen4_moe` de la model card. Con 35B parámetros totales y aproximadamente 3B activos, entra en la categoría de modelos MoE eficientes en inferencia: cada token activa solo una fracción de los parámetros, lo que reduce el coste computacional por token respecto a un modelo denso de 35B. El autor no documenta detalles internos como el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la posición de las capas de atención.

El entrenamiento consistió en un ajuste fino LoRA (Low-Rank Adaptation) sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, utilizando 175 millones de tokens de alta calidad procedentes del dataset Indexnusrefather/DSV-4.1-1017-RP-COT, orientado a conversaciones de roleplay con cadena de pensamiento (COT, según la etiqueta "RP-COT" en el nombre del dataset). El uso de LoRA reduce el coste de entrenamiento frente a un fine-tuning completo, y el resultado se ha publicado en cuantización Q8. No se especifica si hubo RLHF, DPO ni otra fase de alineación posterior. La herramienta Unsloth figura en las etiquetas, lo que indica que el ajuste se realizó con esa librería.

## Capacidades

- Generación de texto en inglés con estilo de roleplay y narrativa creativa, según la especialización declarada.
- Razonamiento paso a paso mediante etiquetas think (el dataset de entrenamiento incluye COT, según la etiqueta "RP-COT").
- Conversación multi-turno orientada a personajes y ficción interactiva.
- Generación creativa: relatos, diálogos y escenas narrativas.
- No se documentan capacidades de código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte de function calling ni uso agente.
- Capacidad multilingüe limitada al inglés (único idioma listado en la model card).

## Casos de uso

- Roleplay conversacional en inglés: el modelo está específicamente ajustado para mantener personajes coherentes y conversaciones de ficción, por lo que es su aplicación principal natural.
- Generación de ficción interactiva: para proyectos de novela interactiva o juegos de texto donde el modelo aporte diálogos y narrativa en estilo consistente.
- Prototipado de personajes para chatbots: útil para experimentar con personalidades y estilos creativos antes de escalar a un producto.
- Investigación sobre modelos sin censura: el modelo base OpenUncensored y el ajuste RP permiten estudiar el comportamiento de modelos menos restringidos en generación creativa.
- Benchmarking de fine-tuning con Unsloth: el repo documenta el flujo (base Qwen4 MoE → LoRA → Q8) y puede servir como referencia técnica para otros ajustes de la misma familia.
- Despliegue local con cuantización Q8: el formato GGUF publicado permite probar el modelo en entornos de consumo si la VRAM disponible lo permite.
- Análisis de dataset RP-COT: el dataset de entrenamiento está publicado y puede reutilizarse para estudios de cadena de pensamiento aplicada a roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia aproximada, un MoE de 35B en cuantización Q8 requiere aproximadamente 35 GB de pesos (8 bits por parámetro), por lo que no cabe en GPUs de consumo de 24 GB en Q8 completo; necesitaría GPU de 40-80 GB (A100 80GB, H100, etc.) o cuantizaciones menores no publicadas en esta ficha.
- El modelo pesa 21,4 GB en el repositorio, lo que sugiere que la cuantización Q8 aplicada puede reducir el权重 efectivo por debajo de los 35 GB teóricos; aun así, no se confirma en la model card.
- GPUs recomendadas: no especificadas. Por tamaño, encaja en A100 80GB, H100 o configuraciones multi-GPU de consumo.
- GPU de consumo: probablemente no cabe en RTX 4090 (24 GB) en Q8; requeriría cuantizaciones inferiores (Q4/Q5) no documentadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta), GGUF (etiqueta, compatible con llama.cpp/Ollama aunque no se confirma).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B-LoRA-Q8 | 35B totales / ~3B activos | No disponible | Apache 2.0 | Inglés | Fine-tuning LoRA RP sobre Qwen4-Uncensored, Q8, sin benchmarks ni descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base) | 35B / ~3B activos | No disponible | No disponible | No disponible | Base sin ajuste RP; mayor generalidad, sin especialización en roleplay |
| Qwen4-35B-A3B (original de la familia Qwen4) | 35B / ~3B activos | No disponible | No disponible | Multilingüe (no confirmado) | Modelo oficial con alineación de seguridad; comportamiento más restringido para RP |

La comparativa detallada con benchmark queda limitada porque ninguno de los modelos alternativos tiene datos de rendimiento publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo sin censura ("Uncensored") y especializado en roleplay, puede producir contenido sensible, sesgado o inapropiado.
- Riesgo de alucinación: elevado en un modelo de 3B parámetros activos sin benchmarks publicados; la falta de validación por la comunidad (0 descargas, 0 likes) implica ausencia de evidencia empírica de calidad.
- Idiomas: solo inglés; no se garantiza coherencia en castellano ni en otros idiomas.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo hereda las condiciones del modelo base (no detalladas en la model card); conviene verificar el repo OpenUncensored/Qwen4-35B-A3B-Uncensored antes de producción.
- Contexto: no se documenta la longitud de contexto; los usos con conversaciones largas o libros completos no están garantizados.
- Sin benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones de roleplay publicadas, por lo que no se puede comparar objetivamente con alternativas.
- Modelo extremadamente reciente (creado el 1 de enero de 2027) y sin adopción; riesgo de que el repositorio o el modelo base no se mantengan.
- La cuantización Q8 aplicada al LoRA y el formato exacto de los pesos (GGUF + transformers) no están desglosados; el repo de 21,4 GB puede incluir varios formatos y conviene inspeccionar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-Q8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de ajuste: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Autor: https://huggingface.co/Indexnusrefather

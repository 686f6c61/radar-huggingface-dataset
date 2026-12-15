# barandinho/Barandinho-Bilge-9B-SAE-L22

## Resumen

Barandinho-Bilge-9B-SAE-L22 es un autoencoder disperso (SAE) entrenado sobre las activaciones de la capa 22 del modelo de lenguaje Bilge-9B-base, desarrollado por el usuario barandinho como proyecto independiente no afiliado a TÜBİTAK BİLGEM. No es un modelo generativo, sino una herramienta de interpretabilidad mecanicista: descompone las activaciones internas del modelo base en 32.768 características interpretables, de las que se activan unas 50 por token de media.

El SAE emplea la variante BatchTopK de dictionary_learning y se entrenó con 100 millones de tokens de Wikipedia (dos tercios en turco y un tercio en inglés), lo que lo hace especialmente útil para analizar el comportamiento interno de Bilge-9B en esos dos idiomas. El repositorio ocupa 1,1 GB e incluye los pesos del autoencoder (ae.pt) y un archivo labels.json con etiquetas sugeridas en turco e inglés para 307 características.

Su relevancia radica en que permite inspeccionar qué representaciones internas utiliza el modelo base (por ejemplo, características asociadas a conceptos como "civilización" o a patrones morfológicos del turco), lo que resulta valioso para investigación en seguridad, depuración y comprensión de modelos de lenguaje multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (SAE) BatchTopK sobre activaciones de la capa 22 de Bilge-9B-base |
| Parametros totales | No disponible (32.768 características; tamaño del repositorio: 1,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Bilge-9B-base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | PyTorch (ae.pt) |

## Arquitectura y entrenamiento

El componente es un autoencoder disperso del tipo BatchTopK, implementado con la librería dictionary_learning (commit 0c9c1346). Se entrenó sobre las activaciones de la capa 22 de Bilge-9B-base, un modelo de 9.000 millones de parámetros, utilizando 100 millones de tokens procedentes de Wikipedia con una composición de dos tercios en turco y un tercio en inglés. El diccionario aprendido contiene 32.768 características y, en promedio, se activan 50 por token.

El uso previsto consiste en ejecutar el modelo base con `output_hidden_states=True`, extraer las activaciones de la capa 22 (excluyendo el token BOS) y codificarlas con el SAE para obtener, por cada token, un vector disperso de activaciones por característica. El repositorio incluye además labels.json, con etiquetas sugeridas en turco e inglés para 307 características basadas en sus activaciones más fuertes.

## Capacidades

- Descomposición de activaciones del modelo Bilge-9B-base en 32.768 características interpretables.
- Identificación de características semánticas, como la característica 24463 asociada a "civilización" en turco e inglés (medeniyet, uygarlık, civilization).
- Detección de patrones morfológicos y sintácticos del turco: la característica 3104 capta la primera parte de expresiones pareadas (irili ufaklı, inişli çıkışlı) y la 27293 verbos en pasado al final de frase (teklif etti, gol attı).
- Análisis de formas verbales en inglés, como la característica 20801 para formas de "bring" (bring, brought, bringing).
- Etiquetado sugerido de características en turco e inglés (307 características en labels.json).
- No genera texto ni realiza tareas de razonamiento por sí mismo: es una herramienta de análisis.
- No dispone de tool calling, soporte de agentes ni capacidades multimodales.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué características internas se activan ante conceptos concretos en turco e inglés, extrayendo las activaciones de la capa 22 con `output_hidden_states=True` y codificándolas con el SAE.
- Auditoría de sesgos y seguridad del modelo base: localizar características asociadas a contenidos sensibles o estereotipados y estudiar su activación en distintos prompts antes de desplegar Bilge-9B en producción.
- Depuración de comportamiento multilingüe: comparar la activación de características entre textos en turco y en inglés para entender cómo el modelo representa conceptos equivalentes en ambos idiomas.
- Análisis morfológico del turco: usar características como la 3104 o la 27293 para estudiar cómo el modelo codifica construcciones gramaticales aglutinantes y expresiones pareadas.
- Investigación académica sobre SAE: reproducir y comparar el entrenamiento BatchTopK sobre un modelo de 9B con un dataset bilingüe controlado (100M tokens, ⅔ tr / ⅓ en).
- Construcción de clasificadores ligeros basados en características: aprovechar las activaciones dispersas del SAE como representación interpretable para tareas de etiquetado o monitorización de texto en turco e inglés.
- Educación y divulgación: ilustrar con ejemplos reales (medeniyet, irili ufaklı, teklif etti) cómo un modelo de lenguaje organiza conceptos y morfología en sus capas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el SAE: el repositorio ocupa 1,1 GB; la inferencia del SAE requiere cargar sus pesos en GPU o CPU, con un consumo adicional moderado respecto al modelo base.
- El requisito principal es el del modelo base Bilge-9B-base (9B parámetros): en fp16 requiere aproximadamente 18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas para el modelo base: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; GPUs consumer de 8-12 GB solo con cuantización agresiva.
- El SAE en sí cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) junto con las activaciones de la capa 22.
- Opciones de despliegue: el SAE se usa mediante la librería dictionary_learning (BatchTopKSAE.from_pretrained); el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama si se dispone de una versión GGUF, no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Características / parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barandinho-Bilge-9B-SAE-L22 | SAE BatchTopK sobre capa 22 de Bilge-9B | 32.768 características, 50 activas/token | tr, en | bilge-community-1.0 | Hugging Face (repo de 1,1 GB) |
| SAE de Gemma Scope (Google DeepMind) | SAE sobre modelos Gemma 2 | Múltiples capas y tamaños de diccionario | Multilingüe (según Gemma) | Términos de Gemma | Hugging Face |
| SAE de Llama Scope (p. ej. sobre Llama 3.1 8B) | SAE sobre Llama 3.1 8B | Múltiples capas y anchos | Principalmente inglés | Licencia de Llama | Hugging Face |

La comparativa se basa en la categoría (SAE para interpretabilidad de modelos de ~8-9B); los detalles concretos de los SAE alternativos no estaban incluidos en la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni razonamiento; solo codifica activaciones del modelo base.
- Entrenado con 100M tokens de Wikipedia (⅔ turco, ⅓ inglés): las características pueden estar sesgadas hacia el registro enciclopédico y no cubrir dominios como código, matemáticas o conversación.
- Cobertura lingüística limitada a turco e inglés; el comportamiento en otros idiomas no está documentado.
- Solo se etiquetaron 307 de las 32.768 características en labels.json; el resto carece de interpretación validada.
- Las etiquetas de características son sugerencias basadas en activaciones máximas y pueden ser imprecisas o incompletas.
- La licencia bilge-community-1.0 es de tipo "other": es necesario revisar el texto completo en el enlace de licencia antes de cualquier uso comercial o redistribución.
- Proyecto independiente no afiliado a TÜBİTAK BİLGEM; no cuenta con soporte oficial ni garantías de mantenimiento (0 descargas y 1 like en el momento de la consulta).
- Depende de una versión concreta de dictionary_learning (commit 0c9c1346) y de la disponibilidad del modelo base Bilge-9B-base para reproducir el análisis.
- Los resultados de interpretabilidad no deben extrapolarse sin validación a otras capas, otros modelos o a versiones fine-tuned del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barandinho/Barandinho-Bilge-9B-SAE-L22
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/barandinho/Barandinho-Bilge-9B-SAE-L22/blob/main/LICENSE
- Etiquetas de características: https://huggingface.co/barandinho/Barandinho-Bilge-9B-SAE-L22/blob/main/labels.json
- Librería dictionary_learning: https://github.com/saprmarks/dictionary_learning/tree/0c9c1346
- Página de licencia de Bilge: https://bilge.gov.tr/license

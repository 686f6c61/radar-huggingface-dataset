# datarum/MinervaE-20B-A3B-Instruct-STEM

## Resumen

MinervaE-20B-A3B-Instruct-STEM es un ajuste fino experimental publicado por Datarum Algorithmica sobre el modelo sapienzanlp/MinervaE-20B-A3B-Instruct (grupo Sapienza NLP). Se trata de una arquitectura gpt_oss de tipo Mixture-of-Experts con 20.494.138.944 parámetros totales y aproximadamente 3B activos por token (denominación A3B), entrenada adicionalmente con textos de matemáticas y ciencias en italiano e inglés.

Su relevancia es metodológica, no funcional: el propio autor declara que el experimento fracasó, ya que el modelo empeora respecto al original en 6 de 8 pruebas de evaluación. Se publica como "negative result" para que otros investigadores eviten repetir el mismo enfoque: LoRA rango 32 sobre capas de atención y expertos, 147.732 ejemplos y unos 130 millones de tokens en un único pase (943 pasos, ~2 h 20 min en 8 GPU NVIDIA H200 en bf16), con datos muy heterogéneos y escasos para el tamaño del modelo.

Para cualquier uso práctico en STEM, el autor recomienda explícitamente emplear el modelo base original, no este fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tag gpt_oss) |
| Parametros totales | 20.494.138.944 |
| Parametros activos | ~3B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | other / mixed-see-card (parte de los datos es CC BY-NC-SA 4.0; tratar como uso no comercial) |
| Formato de pesos | safetensors (repo de 41,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt_oss de tipo Mixture-of-Experts del base sapienzanlp/MinervaE-20B-A3B-Instruct, con 20.494.138.944 parámetros totales. El ajuste consistió en LoRA de rango 32 aplicado sobre las capas de atención y sobre los expertos (~370 millones de parámetros entrenables), posteriormente fusionado en los pesos completos.

El entrenamiento usó 147.732 ejemplos (~130 millones de tokens) durante un único pase de 943 pasos, en bf16, sobre 8 GPU NVIDIA H200, con una duración aproximada de 2 horas y 20 minutos. La mezcla incluyó MegaScience (CC BY-NC-SA 4.0), CraneMath Italian (ODC-By), OpenThoughts3 (Apache-2.0), FineWeb-2 italiano (ODC-By), Italian-PD, Common Corpus Italian, peS2o (ODC-By), documentos de habilidades de agentes con licencias abiertas y conversaciones de replay provenientes del mix de fine-tuning original de MinervaE. Se filtraron ejemplos que compartían secuencias largas de palabras con preguntas de test en inglés o italiano. No se menciona RLHF ni DPO en este ajuste.

## Capacidades

- Generación de texto en italiano e inglés orientada a preguntas de ciencias y matemáticas.
- Evaluación mediante plantilla de chat del modelo base (obligatoria, según el autor).
- Capacidades heredadas del base gpt_oss (razonamiento, matemáticas, código) presentes en el modelo original, aunque degradadas tras este ajuste en la mayoría de pruebas.
- Soporte de tool calling y function calling: no documentado específicamente en la información disponible (heredado presumiblemente del base, no verificado).
- Capacidades multilingües limitadas a italiano e inglés.
- Modo thinking: no documentado en la información proporcionada.

## Casos de uso

- Estudio de resultados negativos en ajuste fino: el modelo sirve como referencia reproducible de cómo un LoRA corto con datos heterogéneos y pocos tokens degrada un base de 20B (pérdida de ~3,6 puntos porcentuales en el total de 9.234 preguntas). Útil en artículos y experimentos metodológicos sobre curvas de olvido catastrófico.
- Reproducción de experimentos de post-entrenamiento: permite comparar directamente con el pipeline de Datarum (LoRA rango 32, 943 pasos, 8×H200) para diseñar ablaciones sobre tamaño y composición del dataset.
- Auditoría de protocolos de filtrado de contaminación: el autor excluyó ejemplos con coincidencias largas con preguntas de test; el modelo permite replicar y validar ese tipo de filtros en un entorno controlado.
- Investigación sobre degradación en tareas STEM: útil para medir el impacto de añadir datos de dominio (maths y science) en modelos Mixture-of-Experts con pocos parámetros activos, comparando frente al base en ARC Challenge, MMLU, SciQ y GSM8K.
- Benchmark interno de herramientas de evaluación múltiple-choice: el modelo se evaluó con un protocolo de 9.234 preguntas en inglés e italiano; puede emplearse como juguete de calibración de pipelines de evaluación.
- Docencia y formación en IA: ejemplo didáctico de model cards que documentan honestamente resultados negativos, con tabla de datos, licencias y coste computacional real (2 h 20 min en 8×H200).

## Benchmarks y rendimiento

Resultados reportados en la model card (examen de opción múltiple, respuestas correctas; original MinervaE / este modelo):

| Prueba | Inglés | Italiano |
|---|---|---|
| ARC Challenge (1.132) | 765 / 711 | 728 / 677 |
| MMLU (1.500) | 755 / 742 | 749 / 699 |
| SciQ (985) | 855 / 846 | 760 / 749 |
| GSM8K como opción múltiple (1.000) | 209 / 216 | 222 / 236 |
| Total (9.234) | 5.043 (54,6 %) / 4.876 (52,8 %) | — |

Solo GSM8K en formato opción múltiple mejoró; el autor indica que está cerca del azar en ambos modelos porque la respuesta es una letra sin desarrollo. La causa probable de la pérdida es la mezcla de datos insuficiente y demasiado heterogénea para un pase sobre un modelo de 20B.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; como referencia de escalado, un modelo de 20,5B en bf16 requiere del orden de 41 GB solo en pesos, por lo que en bf16 no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU del entrenamiento: 8× NVIDIA H200 en bf16 (943 pasos, ~2 h 20 min).
- GPU recomendadas para inferencia según tamaño: A100 80 GB, H100 80 GB o H200; en configuraciones de consumidor sería necesaria cuantización, que no está documentada para este repo.
- Cabe en consumer GPU: no disponible (no se han publicado pesos cuantizados en GGUF ni AWQ/GPTQ para este modelo).
- Opciones de despliegue: no documentadas en la model card; debe usarse la plantilla de chat del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento STEM (examen 9.234) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| datarum/MinervaE-20B-A3B-Instruct-STEM | 20,5B totales / ~3B activos | no disponible | 4.876 (52,8 %) | other, mixed-see-card (uso no comercial recomendado por datos CC BY-NC-SA) | Hugging Face, experimental |
| sapienzanlp/MinervaE-20B-A3B-Instruct | 20,5B totales / ~3B activos | no disponible | 5.043 (54,6 %) | según modelo base | Hugging Face, recomendado por el autor |
| datarum/MinervaE-20B-A3B-Instruct-RLVR | no disponible | no disponible | sin ganancia ni pérdida frente al base (según el autor) | no disponible | Hugging Face |

En las cuatro pruebas comparadas, el modelo STEM es inferior al base en 6 de 8 mediciones (inglés e italiano de ARC Challenge, MMLU y SciQ) y solo mejora en GSM8K como opción múltiple.

## Limitaciones y advertencias

- Resultado negativo documentado: el autor desaconseja su uso en producción y pide emplear sapienzanlp/MinervaE-20B-A3B-Instruct.
- Evaluado únicamente en cuatro pruebas de opción múltiple; no hay evaluación de generación abierta, código ni tool use.
- Idiomas limitados a italiano e inglés; sin soporte documentado de castellano.
- Restricción de licencia: parte de los datos de entrenamiento es CC BY-NC-SA 4.0, por lo que el uso comercial no está permitido o debe tratarse con cautela.
- Degradación observada de 3,6 puntos porcentuales en el total respecto al base (54,6 % → 52,8 %), con pérdidas de hasta 50 respuestas correctas en MMLU italiano.
- No hay datos de alucinación, sesgos ni ventana de contexto en la información disponible.
- Debe usarse la plantilla de chat del modelo base; no se documenta plantilla propia.
- Riesgo de que el ajuste LoRA haya desplazado al modelo de su fine-tuning original, como sugiere el propio autor por volumen y heterogeneidad de datos insuficientes.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/datarum/MinervaE-20B-A3B-Instruct-STEM
- Modelo base: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Experimento posterior: https://huggingface.co/datarum/MinervaE-20B-A3B-Instruct-RLVR
- Perfil de Datarum Algorithmica: no disponible (no se proporciona URL concreta)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

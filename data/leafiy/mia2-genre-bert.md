# leafiy/mia2-genre-bert

## Resumen
Mia2-Genre-BERT es un modelo de clasificación de texto en chino desarrollado por el usuario leafiy, orientado a la identificación automática de géneros o estilos textuales (文体识别) en corpus en mandarín. Se trata de un ajuste fino del modelo base hfl/chinese-roberta-wwm-ext, una variante de RoBERTa para chino con enmascaramiento de palabras completas, que clasifica cada documento en una de diez categorías: académico, noticia, documento administrativo, copy de marketing, ensayo, novela, poesía, divulgación científica, conversación oral y documentación técnica.

El modelo está diseñado para funcionar en CPU y clasificar lotes de textos en milisegundos por documento (el autor reporta 4,33 ms por pieza en una RTX 3080 sobre 80 páginas web), lo que lo hace adecuado para tareas de curación y organización de corpus a escala. Su relevancia práctica radica en ser una alternativa ligera (101,7 millones de parámetros totales, repositorio de 0,4 GB) frente a modelos generativos de miles de millones de parámetros para una tarea concreta de etiquetado taxonómico.

El modelo se publica bajo licencia Apache 2.0 y solo soporta chino. Se distribuye en formato safetensors con librería PyTorch, y el repositorio incluye un conjunto de evaluación de 50 textos etiquetados, scripts de evaluación y un pequeño módulo Python (`mia2_genre`) para inferencia por lotes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT/RoBERTa (chinese-roberta-wwm-ext) con cabeza de clasificación multietiqueta (10 clases) |
| Parámetros totales | 101.686.282 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (RoBERTa estándar: hasta 512 tokens) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión completa; el autor no documenta GGUF ni cuantizaciones INT8/INT4) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
La arquitectura es un encoder Transformer estándar heredado de hfl/chinese-roberta-wwm-ext, que combina el preentrenamiento de RoBERTa con enmascaramiento de palabras completas (whole word masking) en chino. Sobre el encoder se ha añadido una cabeza de clasificación que produce una distribución de probabilidad sobre diez clases de género textual; la clase con mayor probabilidad es la etiqueta principal y su probabilidad se interpreta como confianza.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor incluye un informe técnico (`TECHNICAL_REPORT.md`) y un respectivo conjunto de evaluación de 50 textos (5 temáticas × 10 géneros) con etiquetas, resultados por documento y métricas por clase, pero no detalla de forma explícita los hiperparámetros de ajuste fino ni la procedencia de los datos de entrenamiento. No se reportan innovaciones técnicas adicionales como decodificación especulativa o atención lineal: el modelo es un fine-tuning convencional de un encoder BERT en chino.

## Capacidades
- Clasificación de texto en chino en diez géneros o estilos: académico, noticia, documento administrativo, copy de marketing, ensayo, novela, poesía, divulgación científica, conversación oral y documentación técnica.
- Salida de probabilidades por las diez clases, lo que permite umbralizar la confianza y rechazar documentos de baja certeza.
- Procesamiento por lotes de listas de textos, con inferencia por defecto en CPU.
- No soporta tool calling ni function calling (es un modelo de clasificación sin interfaz conversacional).
- No dispone de modo de razonamiento explícito (no hay etiquetas think ni cadena de pensamiento).
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.
- Capacidad multilingüe limitada: solo se declara chino.

## Casos de uso
- Organización y curación de corpus web: clasificar páginas en chino por género para filtrar, deduplicar o separar documentos administrativos, noticias y copy comercial antes de alimentar pipelines de entrenamiento.
- Enrutado de contenidos en plataformas editoriales: asignar automáticamente un género a cada página o artículo para decidir su ubicación en la navegación o en el sistema de recomendación.
- Construcción de datasets etiquetados para otras tareas: preetiquetar grandes volúmenes de texto en chino para entrenar clasificadores o para auditorías de calidad de corpus.
- Detección de contenido administrativo o normativo: localizar menciones de políticas y documentos oficiales dentro de repositorios documentales extensos.
- Moderación y triaje de contenidos en foros y comunidades: distinguir conversación oral de noticia o de marketing para aplicar reglas de publicación distintas.
- Evaluación de estilo en generación de contenido: comprobar si un texto producido por un modelo generativo se ajusta al género solicitado (por ejemplo, si un copy de marketing parece realmente marketing y no ensayo).
- Investigación sobre estilometría en chino: usar las probabilidades de las diez clases como señal cuantitativa para estudios de géneros y registros.

## Benchmarks y rendimiento
La model card reporta una evaluación propia denominada "同题十体 · 50 篇中文短文" (50 textos en chino, 5 temáticas × 10 géneros). En esta evaluación, el modelo clasificó correctamente las 50 piezas: precisión global del 100 % y F1 macro del 100 %, con 5 aciertos por cada una de las diez clases. El autor compara con Mia2-Genre-2B, que obtiene el mismo resultado en esta prueba.

| Conjunto de evaluación | Métrica | Mia2-Genre-BERT | Mia2-Genre-2B |
|---|---|---|---|
| 50 textos (5 temáticas × 10 géneros) | Accuracy | 100 % | 100 % |
| 50 textos (5 temáticas × 10 géneros) | F1 macro | 100 % | 100 % |

Además, el autor indica que en una RTX 3080 el modelo clasifica 80 páginas web en un promedio de 4,33 ms por pieza. La model card no reporta resultados en benchmarks públicos estándar (MMLU, GLUE, CLUE u otros) ni el tamaño exacto del conjunto de entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 101,7 millones de parámetros en safetensors, el uso de memoria ronda los 0,4 GB de pesos en FP32 más los activaciones de inferencia; el autor usa CPU por defecto.
- GPU recomendadas: el ejemplo del autor emplea una RTX 3080; por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante), así como en GPUs de centro de datos como A100 o H100.
- Cabe en GPU consumer: sí, y también en CPU; la model card insiste en la inferencia en CPU como modo principal.
- Opciones de despliegue: el repositorio incluye el módulo Python `mia2_genre` (`Mia2Genre(device="cpu")`); al ser un modelo de clasificación PyTorch/safetensors, puede servir con cualquier runtime de transformadores, pero no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no tiene pesos GGUF).
- Latencia y throughput: 4,33 ms por documento en RTX 3080 (80 páginas web); no se reporta rendimiento en CPU ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Resultado en la evaluación de 50 textos |
|---|---|---|---|---|---|
| Mia2-Genre-BERT (leafiy) | 101,7 M | no disponible (RoBERTa estándar) | Clasificación de género (10 clases) | Apache 2.0 | 100 % accuracy / 100 % F1 macro |
| Mia2-Genre-2B (leafiy) | no disponible (denominación 2B) | no disponible | Clasificación de género (10 clases) | no disponible | 100 % accuracy / 100 % F1 macro |
| hfl/chinese-roberta-wwm-ext | ~102 M | no disponible en la model card | Encoder base de chino | no disponible en la información proporcionada | No es un modelo de clasificación de géneros; es el modelo base |

Otras alternativas comparables de clasificación de texto en chino no están documentadas en la información proporcionada.

## Limitaciones y advertencias
- Solo se ha validado en chino: no hay evidencia de funcionamiento en castellano u otros idiomas, y el vocabulario es chino.
- La evaluación de 50 textos es muy pequeña y puede sobreestimar el rendimiento: la model card no ofrece resultados en conjuntos independientes ni en dominios fuera de las cinco temáticas elegidas.
- No se documenta el dataset de entrenamiento ni su procedencia, por lo que el sesgo de dominio es desconocido.
- Al ser un clasificador discriminativo, no puede generar texto ni explicar sus decisiones más allá de las probabilidades por clase.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir etiquetas incorrectas con confianza alta, como ilustra el ejemplo de "营销文案" con 0,585 de confianza.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las condiciones habituales de atribución y distribución; el modelo base hfl/chinese-roberta-wwm-ext tiene su propia licencia, que conviene revisar antes de uso en producción.
- No hay pesos cuantizados oficiales (GGUF/INT8/INT4); si se necesita cuantizar, hay que hacerlo por cuenta propia.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento; no es un modelo apto para tareas interactivas o de razonamiento multi-paso.
- La fecha de publicación es 2026-12-30 y las métricas de descargas y likes son cero en el momento de la consulta, lo que impide validar su adopción por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/leafiy/mia2-genre-bert
- ModelScope: https://modelscope.cn/models/leafiy2/mia2-genre-bert
- Conjunto de 50 textos etiquetados: ./genre50.jsonl
- Resultados por documento: ./results.jsonl
- Métricas por género: ./metrics.json
- Informe técnico de entrenamiento y evaluación: ./TECHNICAL_REPORT.md

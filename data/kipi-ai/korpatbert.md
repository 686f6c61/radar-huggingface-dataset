# KIPI-ai/KorPatBERT

## Resumen

KorPatBERT (Korean Patent BERT) es un encoder basado en BERT desarrollado por el Korea Institute of Patent Information (KIPI) para el procesamiento de lenguaje natural en el dominio de las patentes en coreano. Se entrenó a partir de millones de documentos de patentes nacionales para aprender representaciones de terminología técnica y de los patrones lingüísticos propios de los textos de patentes.

El modelo se distribuye como punto de partida para investigación y ajuste fino en aplicaciones de propiedad intelectual. La versión publicada en Hugging Face está pensada para simplificar su adopción dentro del ecosistema Transformers, eliminando la necesidad de instalar MeCab-ko y configurar su diccionario de usuario específico de patentes al usar el tokenizador convertido.

Es relevante porque cubre un nicho poco atendido: la representación de texto técnico-legal en coreano, un dominio donde los modelos generalistas rinden peor por la densidad de terminología especializada y las convenciones redaccionales de las patentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | kipi-model-license (licencia propia, enlazada en el repositorio de GitHub) |
| Formato de pesos | pesos de Transformers (PyTorch); tamano del repositorio 1,9 GB |

## Arquitectura y entrenamiento

KorPatBERT es un encoder de arquitectura BERT orientado a extracción de características (pipeline `feature-extraction`). El preentrenamiento se realizó sobre millones de documentos de patentes coreanas, lo que permite al modelo capturar terminología técnica y patrones discursivos específicos del dominio de propiedad intelectual.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de ajuste con datos supervisados. El tokenizador publicado está convertido para funcionar directamente con Transformers sin requerir MeCab-ko ni un diccionario de usuario de patentes, lo que reduce la fricción de despliegue respecto a la versión original.

## Capacidades

- Extracción de características y representaciones contextuales de texto en coreano.
- Codificación de terminología técnica y legal propia del dominio de patentes.
- Base para ajuste fino en tareas de clasificación, etiquetado de secuencias, similitud semántica y recuperación de información.
- Compatible con la librería Transformers y con `endpoints_compatible` según las etiquetas del repositorio.
- No es un modelo generativo: no produce texto ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al coreano según el campo `language` del repositorio.

## Casos de uso

- Búsqueda semántica en corpus de patentes: usar los embeddings del modelo para indexar descripciones y reivindicaciones y recuperar documentos similares por similitud vectorial, aprovechando que el encoder está especializado en el vocabulario técnico del dominio.
- Clasificación de solicitudes por área tecnológica: ajustar una cabeza de clasificación sobre las representaciones del encoder para asignar códigos de clasificación (por ejemplo, IPC/CPC) a nuevas solicitudes.
- Extracción de entidades en reivindicaciones: etiquetado de secuencias para identificar componentes, materiales, rangos numéricos y referencias técnicas en textos de patentes.
- Detección de similitud y posible infracción: comparar representaciones de reivindicaciones para priorizar revisiones manuales en flujos de vigilancia tecnológica.
- Análisis de tendencias de propiedad intelectual: generar embeddings de resúmenes y agruparlos para detectar clústeres temáticos emergentes en un sector.
- Resumen y recuperación en asistentes de búsqueda de patentes: combinar el encoder con un sistema de recuperación para responder consultas de examinadores o agentes de patentes.
- Indexación y deduplicación de familias de patentes: calcular similitud entre documentos para detectar duplicados o documentos relacionados en bases internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,9 GB, lo que sugiere un modelo de tamaño medio (compatible con GPU de consumo), aunque el número exacto de parámetros no está disponible.
- Inferencia en GPU de consumo: previsiblemente viable en tarjetas con 8-16 GB de VRAM en precisión FP16, dado el tamaño del repositorio; no se publican cifras oficiales.
- GPU de centro de datos (A100, H100) recomendables para procesamiento por lotes de grandes corpus de patentes.
- Despliegue mediante la librería Transformers; no se documentan integraciones específicas con vLLM, llama.cpp u Ollama, que además no son el formato habitual para un encoder BERT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KorPatBERT | BERT (encoder) | Coreano | Patentes | kipi-model-license | Hugging Face (KIPI-ai) |
| KLUE-BERT | BERT (encoder) | Coreano | Generalista | no disponible en esta ficha | Hugging Face |
| KoBERT | BERT (encoder) | Coreano | Generalista | no disponible en esta ficha | Hugging Face |

La comparación se limita a la categoría (encoders BERT en coreano); no se dispone de datos de rendimiento comparativos publicados para KorPatBERT.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con patentes coreanas, el modelo puede estar sesgado hacia el registro y la terminología de ese dominio.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero las representaciones pueden no generalizar bien fuera del dominio de patentes.
- Limitación de idioma: solo coreano; su uso con otros idiomas no está soportado.
- Longitud de contexto: no disponible; conviene verificar la configuración del tokenizador antes de procesar reivindicaciones largas.
- Licencia: `kipi-model-license`, con enlace a instrucciones de solicitud en el repositorio de GitHub; es necesario revisar las condiciones antes de cualquier uso comercial.
- Requiere revisión de la documentación oficial para confirmar el procedimiento de solicitud de acceso o uso descrito en la sección de licencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/KIPI-ai/KorPatBERT
- Repositorio GitHub: https://github.com/kipi-ai/korpatbert
- Licencia (instrucciones de solicitud): https://github.com/kipi-ai/korpatbert#4-korpatbert-신청-안내
- Web oficial de KIPI: https://www.kipi.or.kr/
- Organización en Hugging Face: https://huggingface.co/KIPI-ai

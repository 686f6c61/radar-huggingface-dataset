# maude-cs441/maude-alarm-triage-best

## Resumen

MAUDE alarm triage es un modelo de clasificación de texto desarrollado por el usuario maude-cs441, publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es clasificar informes de eventos adversos de dispositivos médicos de la base de datos MAUDE de la FDA en tres categorías: problema del dispositivo, no problema del dispositivo e incierto. El modelo publicado como "best" no es un modelo único, sino un ensemble de los tres mejores clasificadores obtenidos durante un experimento comparativo de varias arquitecturas.

El repositorio contiene los pesos en formato safetensors y ocupa 1,8 GB, lo que sugiere que el ensemble agrupa varios modelos transformer de tamaño base. El conjunto de datos empleado es reducido: 1.800 informes de entrenamiento, 200 de validación y 200 de prueba. La selección del mejor modelo se hizo por macro-F1 en validación, y el ensemble final alcanza un macro-F1 de 0,576 con un intervalo de confianza al 95 % de [0,478, 0,664] y una accuracy de 0,770 en el conjunto de prueba.

La relevancia del modelo es acotada y experimental: se trata de un artefacto de un trabajo académico (identificador cs441) con cero descargas y cero likes en el momento de la consulta. No obstante, resulta útil como referencia metodológica para tareas de triaje de informes regulatorios sanitarios, un dominio donde la clasificación automática de eventos adversos tiene aplicaciones directas en farmacovigilancia y vigilancia de dispositivos médicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de los tres mejores clasificadores del experimento (ModernBERT-base y variantes, según la tabla de resultados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los informes MAUDE están en inglés, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo publicado es un ensemble de los tres clasificadores con mejor macro-F1 en validación. Según la tabla comparativa de la model card, los candidatos evaluados incluyen ModernBERT-base (con dos ajustes de learning rate), RoBERTa-base, RoBERTa-large, BiomedBERT, Qwen2.5-1.5B con LoRA, y varios enfoques clásicos (TF-IDF con Naive Bayes, regresión logística y SVM lineal, además de embeddings BGE con regresión logística). El ensemble final combina los tres mejores, que por los valores de validación corresponden a variantes de ModernBERT-base y probablemente RoBERTa-large, aunque la model card no detalla explícitamente la composición exacta ni la estrategia de agregación (votación, promedio de probabilidades, etc.).

El entrenamiento se realizó sobre 1.800 informes de la base MAUDE, con 200 para validación y 200 para prueba. No se especifica el número de tokens, la composición del dataset ni si hubo aumentación de datos. Tampoco se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador supervisado. La innovación técnica destacable es la evaluación sistemática de múltiples arquitecturas y el análisis de calibración (ECE de 0,061, Brier de 0,332) y de revisión manual selectiva por confianza, que muestra cómo la accuracy sube de 0,770 a 0,940 si el 50 % de los informes menos seguros se derivan a revisión humana. Se intentó entrenar DeBERTa-v3-base, pero falló por un error de parseo del tokenizador.

## Capacidades

- Clasificación de texto multietiqueta en tres clases: problema del dispositivo, no problema del dispositivo e incierto.
- Triaje de informes de eventos adversos de dispositivos médicos de la FDA (base MAUDE).
- Salida de probabilidades calibradas por clase, apta para umbrales de confianza y derivación a revisión manual.
- Buen recall en la clase crítica "device problem" (0,859 en el ensemble), lo que la hace adecuada para sistemas de alerta temprana.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidades multilingües: no documentadas; el dominio de entrenamiento es el inglés de los informes MAUDE.

## Casos de uso

- Triaje automatizado de informes MAUDE: el modelo clasifica cada informe entrante en problema del dispositivo, no problema o incierto, permitiendo priorizar los casos críticos para revisión por parte de especialistas en vigilancia de dispositivos médicos.
- Farmacovigilancia y vigilancia postcomercial: integrado en un pipeline que consume los informes de la FDA, el clasificador puede enrutar automáticamente los casos de "device problem" a los equipos de seguridad del fabricante.
- Filtrado previo en sistemas de gestión de calidad: las organizaciones sanitarias pueden usar el modelo para separar informes relevantes de ruido administrativo antes de que lleguen a los revisores humanos, reduciendo la carga manual.
- Análisis retrospectivo de bases de datos regulatorias: el modelo permite etiquetar grandes volúmenes históricos de informes MAUDE para estudios epidemiológicos sobre fallos de dispositivos, con la ventaja de que el ensemble ofrece métricas de calibración conocidas.
- Derivación selectiva a revisión humana: gracias al análisis de confianza de la model card, se puede configurar un umbral que envíe el 10-20 % de informes menos seguros a revisión manual, elevando la accuracy efectiva del sistema del 77 % al 82-84 %.
- Prototipado académico de clasificadores clínicos: el repositorio sirve como referencia reproducible de comparación de arquitecturas (ModernBERT, RoBERTa, BiomedBERT, Qwen2.5) sobre un dataset pequeño y desbalanceado, útil para investigadores que diseñen sus propios pipelines de triaje.
- Detección de casos "inciertos" para escalado: la clase "unclear" tiene un recall de 0,688 en el ensemble, lo que permite identificar informes ambiguos que requieren una segunda lectura experta.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (200 informes), según la model card:

| Modelo | Macro-F1 | Accuracy | MCC | ROC-AUC | Device recall |
|---|---|---|---|---|---|
| Ensemble of top 3 | 0,576 [0,478, 0,664] | 0,770 [0,710, 0,825] | 0,451 | 0,847 | 0,859 |
| ModernBERT-base (lr ×2) | 0,560 | 0,735 | 0,420 | 0,846 | 0,799 |
| RoBERTa-large | 0,595 | 0,740 | 0,486 | 0,857 | 0,792 |
| RoBERTa-base | 0,531 | 0,710 | 0,347 | 0,852 | 0,812 |
| ModernBERT-base | 0,515 | 0,720 | 0,304 | 0,839 | 0,846 |
| Qwen2.5-1.5B (LoRA) | 0,510 | 0,725 | 0,348 | 0,725 | 0,839 |
| BiomedBERT | 0,507 | 0,630 | 0,377 | 0,830 | 0,638 |
| TF-IDF + logistic regression | 0,470 | 0,570 | 0,267 | 0,763 | 0,584 |
| TF-IDF + Naive Bayes | 0,381 | 0,650 | 0,128 | 0,723 | 0,819 |
| Always 'device problem' | 0,285 | 0,745 | 0,000 | 0,500 | 1,000 |

Métricas por clase del ensemble: precisión 0,877 / recall 0,859 / F1 0,868 para "device problem"; precisión 0,500 / recall 0,211 / F1 0,296 para "no device problem"; precisión 0,478 / recall 0,688 / F1 0,564 para "unclear". Calibración del ensemble: ECE 0,061, Brier 0,332, log-loss 0,580. Latencia de 108,858 ms por informe en el entorno de evaluación del autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,8 GB en safetensors, lo que sugiere que el ensemble completo requiere al menos 2-3 GB en FP16 para los pesos, más overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM debería poder ejecutar el ensemble en FP16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060/4090 y equivalentes, dado el tamaño del repositorio.
- Opciones de despliegue: Transformers con PyTorch, vLLM no aplica (no es un modelo generativo), TGI no aplica; para clasificación, el despliegue típico sería un servicio FastAPI con Transformers o un endpoint de Hugging Face Inference.
- Latencia y throughput: 108,858 ms por informe medidos en el entorno del autor para el ensemble; ModernBERT-base individual ronda los 36 ms por informe. El throughput real dependerá del hardware y del batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAUDE alarm triage (ensemble) | no disponible (repo 1,8 GB) | no disponible | 0,576 | Apache 2.0 | Hugging Face |
| ModernBERT-base afinado | ~149 M | 8.192 tokens (modelo base) | 0,560 | Apache 2.0 | Hugging Face |
| RoBERTa-large | ~355 M | 512 tokens | 0,595 | MIT | Hugging Face |
| BiomedBERT | ~110 M | 512 tokens | 0,507 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la propia model card, ya que no se dispone de información sobre otros clasificadores públicos específicos de triaje MAUDE. Cabe destacar que RoBERTa-large obtiene un macro-F1 ligeramente superior al ensemble (0,595 frente a 0,576), aunque el ensemble fue seleccionado por su mejor macro-F1 en validación (0,565 frente a 0,471), lo que ilustra la variabilidad del conjunto de prueba de solo 200 informes.

## Limitaciones y advertencias

- Conjunto de datos muy pequeño (1.800 / 200 / 200 informes): los intervalos de confianza son amplios (macro-F1 [0,478, 0,664]) y los resultados pueden no generalizar a otros años, fabricantes o tipos de dispositivo.
- El rendimiento en la clase "no device problem" es bajo (F1 0,296, recall 0,211): el modelo tiende a clasificar en exceso como problema del dispositivo o incierto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, con implicaciones regulatorias.
- Sesgos conocidos: no documentados; el dataset MAUDE puede sobrerrepresentar ciertos fabricantes o categorías de dispositivos.
- Idiomas: no se declara soporte multilingüe; el modelo se entrenó sobre informes en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre validación externa.
- El modelo tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento posterior.
- La model card no especifica la composición exacta del ensemble ni la estrategia de agregación, lo que dificulta su reproducción.
- El fallo al entrenar DeBERTa-v3-base indica que el pipeline no está completamente depurado.
- Para uso clínico o regulatorio, se requeriría validación prospectiva y revisión humana obligatoria; el modelo no sustituye el juicio de un especialista.

## Enlaces

- Hugging Face: https://huggingface.co/maude-cs441/maude-alarm-triage-best
- Base de datos MAUDE de la FDA (búsqueda): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm
- Información sobre MAUDE en la FDA: https://www.fda.gov/medical-devices/mandatory-reporting-requirements-manufacturers-importers-and-device-user-facilities/about-manufacturer-and-user-facility-device-experience-maude-database

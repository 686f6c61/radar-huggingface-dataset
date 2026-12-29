# cyttic/exp46-vit-pinkas-ft-hl-k3p

## Resumen

`exp46-vit-pinkas-ft-hl-k3p` es un modelo de visión por ordenador especializado en reconocimiento de texto manuscrito histórico (lectura CTC) sobre documentos del corpus Pinkas, desarrollado por el usuario cyttic. Se trata de un fine-tuning del checkpoint `cyttic/exp46-vit-pre-hhd-k3p` realizado durante 83 líneas reales del corpus Pinkas, con aumento de datos activado, y corresponde a la ejecución `ft_HL_s42` con semilla 42.

El modelo emplea una arquitectura ViT (Vision Transformer) con cabeza de decodificación CTC para transcribir líneas de manuscritos hebreos históricos, un problema relevante para digitalización de archivos y proyectos de humanidades digitales. Con 88,5 millones de parámetros y un peso de repositorio de 0,4 GB, es un modelo compacto orientado a tareas muy específicas de OCR/HTR.

En las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) reporta un CER de 0,1906 y un WER de 0,5791. El modelo se publica bajo licencia MIT, aunque los datos de entrenamiento proceden del Pinkas Dataset, distribuido bajo CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto en línea |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector ViT con decodificación CTC (Connectionist Temporal Classification), heredado de un checkpoint previo (`cyttic/exp46-vit-pre-hhd-k3p`) y afinado posteriormente sobre el dominio Pinkas. La cabeza CTC permite alinear secuencias de caracteres sin necesidad de segmentación explícita a nivel de carácter, lo que resulta adecuado para líneas de manuscritos con espaciado irregular.

El fine-tuning se realizó sobre 83 líneas reales de 3 páginas adaptadas del corpus Pinkas, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py` y semilla 42. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se detalla el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de refuerzo como RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en documentos históricos del corpus Pinkas (HTR en línea).
- Decodificación CTC para secuencias de caracteres sin segmentación previa.
- Inferencia sobre imágenes de páginas con contraste estirado, según la configuración reportada en el modelo.
- Aumento de datos durante entrenamiento orientado a robustez ante variaciones de contraste.
- No se reportan capacidades de generación de texto libre, tool calling, agentes, multilingüismo general, visión más allá de OCR ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas en flujos de digitalización masiva, reduciendo el trabajo manual de transcripción en proyectos de humanidades digitales.
- Indexación y búsqueda en documentos históricos: al generar transcripciones línea a línea, permite construir índices de texto para búsqueda sobre registros manuscritos.
- Investigación en paleografía y HTR: sirve como línea base reproductible (semilla fijada, métricas CER/WER publicadas) para comparar experimentos de reconocimiento de manuscritos históricos.
- Anotación asistida: como modelo pequeño (88,5 M de parámetros), puede desplegarse para preanotar líneas y que revisores humanos corrijan, acelerando la creación de nuevos datasets.
- Prototipado de sistemas de lectura de documentos con ViT: al ser un checkpoint de 0,4 GB en safetensors, es adecuado para experimentar con fine-tuning adicional sobre colecciones pequeñas (prueba de concepto).
- Validación de pipelines CTC: la inclusión de `dev_predictions.tsv`, `results.json` y log de entrenamiento permite reproducir y auditar el cálculo de CER/WER en entornos de evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card (páginas de desarrollo, 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1906 |
| WER | 0,5791 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 88,5 M de parámetros en precisión completa ocuparía aproximadamente 0,35 GB solo en pesos, más activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo es viable en GPU de consumo.
- Cabe en GPU de consumo: previsiblemente sí (el tamaño del repo es 0,4 GB), aunque no se indica hardware de referencia.
- Opciones de despliegue: no se documentan; el formato safetensors sugiere carga mediante bibliotecas de Python (por ejemplo, `transformers`/PyTorch), sin scripts de conversión publicados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp46-vit-pinkas-ft-hl-k3p | 88,5 M | no disponible | CER 0,1906 / WER 0,5791 en dev | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y validado sobre un dominio muy estrecho (83 líneas reales de 3 páginas Pinkas); el WER de 0,5791 indica gran margen de error a nivel de palabra pese al CER moderado.
- No hay información sobre sesgos, cobertura de idiomas ni generalización fuera del corpus Pinkas.
- Riesgo alto de sobreajuste y de degradación en documentos con apariencia distinta a las páginas de desarrollo.
- Los resultados reportados proceden de un conjunto de desarrollo pequeño (3 páginas, 108 líneas), por lo que las métricas tienen alta incertidumbre estadística.
- Licencia del modelo MIT, pero los datos de entrenamiento del Pinkas Dataset son CC-BY-4.0; en uso comercial convendría atribuir el dataset conforme a su licencia.
- No se documentan el pipeline oficial, los formatos de cuantización ni los scripts de inferencia, lo que dificulta su uso directo en producción.
- No dispone de datos de descargas ni likes (0 en ambos), sin señales de uso o mantenimiento de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-hl-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp46-vit-pre-hhd-k3p
- Pinkas Dataset (Zenodo, 2019): referencia citada en la model card; URL exacta no disponible en la información proporcionada.

# cyttic/exp42-ctc-real-aug-pinkasadapt

## Resumen

`cyttic/exp42-ctc-real-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) basado en un Vision Transformer con cabecera CTC, desarrollado por el usuario cyttic. Forma parte de una serie de experimentos denominada "Pinkas pilot" (exp42), concretamente la ejecución `vit_real_aug_k18_s42`. El modelo se ha entrenado desde cero ("finetune from scratch") sobre 564 líneas reales del Pinkas Dataset, un corpus de manuscritos hebreos históricos publicados por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019) bajo licencia CC-BY-4.0.

El modelo resuelve la transcripción automática de líneas de texto manuscrito en documentos históricos, un problema relevante para la digitalización de archivos y la investigación en humanidades digitales. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a una tarea muy específica: la lectura CTC de líneas de manuscritos del corpus Pinkas, con adaptación a 18 páginas del conjunto de adaptación y aumento de datos activado durante el entrenamiento.

La relevancia actual del modelo es limitada y experimental: se trata de una ejecución concreta dentro de una serie de pruebas, con métricas de validación modestas (CER 0,1841 y WER 0,5628 sobre 3 páginas de desarrollo) y sin datos publicados de benchmarks estándar ni de despliegue en producción. Su interés reside en la aproximación técnica (ViT + CTC sobre manuscritos históricos) y en la disponibilidad de artefactos de evaluación (predicciones de desarrollo, log de entrenamiento) que permiten reproducir y auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito en líneas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos históricos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer (ViT) acoplada a una cabecera de Connectionist Temporal Classification (CTC), un esquema habitual en reconocimiento de texto manuscrito a nivel de línea: la imagen de la línea se divide en parches, el ViT produce una secuencia de representaciones y la capa CTC decodifica la secuencia de caracteres sin necesidad de alineación explícita. El entrenamiento se realizó "from scratch" (sin inicialización desde un checkpoint previo) con semilla 42, sobre 564 líneas reales del Pinkas Dataset correspondientes a 18 páginas de adaptación.

Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,1841 y WER 0,5628. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las 564 líneas citadas, ni si se aplicaron técnicas de RLHF o DPO (poco probables en una tarea HTR). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Decodificación CTC greedy de secuencias de caracteres a partir de la imagen de la línea.
- Transcripción de manuscritos hebreos históricos (según el corpus de entrenamiento Pinkas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del dominio del corpus de entrenamiento.
- No se documentan modos especiales (thinking mode, visión general, audio) distintos de la lectura HTR.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para alimentar proyectos de humanidades digitales, aprovechando su entrenamiento específico sobre 564 líneas reales de ese corpus.
- Investigación en HTR: sirve como punto de partida reproducible (semilla 42, artefactos de evaluación incluidos) para experimentos de reconocimiento de manuscritos con arquitecturas ViT+CTC.
- Evaluación comparativa de aumento de datos: al incluir el script de augmentación y el log de entrenamiento, permite medir el impacto del aumento de datos en el CER/WER sobre el conjunto de desarrollo.
- Prototipado de pipelines de transcripción: con 87,3 M de parámetros y 0,3 GB de pesos, puede integrarse en entornos con recursos limitados para pruebas de concepto de lectura de líneas manuscritas.
- Análisis de calidad de corpus: las predicciones de desarrollo (`dev_predictions.tsv`) permiten auditar errores de transcripción y guiar la corrección manual de transcripciones.
- Docencia y reproducción de experimentos: el modelo y sus artefactos asociados facilitan la reproducción de un experimento completo de HTR con métricas CER/WER documentadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,1841 | 3 páginas de desarrollo (108 líneas, contraste estirado) |
| WER (greedy) | 0,5628 | 3 páginas de desarrollo (108 líneas, contraste estirado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que la tarea del modelo es HTR y no generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 87,3 M de parámetros (0,3 GB de pesos en safetensors), más el coste de activaciones de la imagen de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al ser un ViT con cabecera CTC en safetensors, requiere un script de inferencia propio (PyTorch/Transformers con clase personalizada); no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos HTR (por ejemplo, modelos basados en CRNN o TrOCR). Se indica "no disponible".

## Limitaciones y advertencias

- Métricas de validación modestas: CER 0,1841 y WER 0,5628 sobre solo 3 páginas de desarrollo, lo que limita la confianza en la generalización.
- Entrenamiento desde cero con solo 564 líneas reales: riesgo alto de sobreajuste y baja robustez ante dominios distintos del corpus Pinkas.
- Dominio restringido a manuscritos históricos hebreos del corpus Pinkas; no se documenta comportamiento en otros idiomas o estilos de escritura.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas degradadas o con contraste pobre.
- La licencia MIT del modelo no exime del cumplimiento de la licencia CC-BY-4.0 del corpus Pinkas subyacente si se redistribuyen datos derivados.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento.
- No hay información sobre cuantizaciones ni sobre despliegue en producción; el modelo es experimental (exp42) y no se ha validado fuera de su conjunto de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/record/3235204 (referencia citada en la model card; no se proporciona URL exacta)
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, no se proporciona URL)

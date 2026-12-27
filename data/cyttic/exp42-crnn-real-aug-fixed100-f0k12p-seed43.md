# cyttic/exp42-crnn-real-aug-fixed100-f0k12p-seed43

## Resumen

Este repositorio contiene un modelo de reconocimiento óptico de caracteres manuscritos (HOCR) de tipo CRNN con decodificación CTC, entrenado para leer líneas del Pinkas Dataset, un corpus de manuscritos hebreos históricos de libros de registro comunitarios. Lo desarrolla el usuario cyttic como parte de una serie de experimentos internos (pilot "exp42"), y la run documentada corresponde a un ajuste fino desde cero (seed 43) sobre 428 líneas reales de 12 páginas adaptadas.

El modelo pesa 5.329.926 parámetros y se distribuye en formato safetensors con licencia MIT. Su relevancia es acotada: no es un modelo de propósito general ni un modelo fundacional, sino un artefacto experimental de un pipeline concreto de transcripción manuscrita, cuyos resultados de validación (CER 0,1301 y WER 0,4334 sobre 3 páginas de dev con 108 líneas) son la principal señal de su comportamiento.

La información pública es muy limitada: no hay pipeline declarado, no se especifican idiomas soportados y no hay benchmarks estándar publicados. Esta ficha recoge todo lo disponible y marca explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision/línea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es de manuscritos hebreos, no se declara en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (el repo incluye ademas results.json, dev_predictions.tsv y train log) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red convolucional recurrente) con cabecera de clasificación CTC, orientada a la lectura de líneas de texto manuscrito: las capas convolucionales extraen características visuales de la imagen de línea y las recurrentes modelan la secuencia, con la decodificación CTC (greedy en la evaluación reportada) para producir la transcripción sin alineamiento explícito por carácter.

El entrenamiento se describe como un finetune desde cero, con semilla 43, sobre 428 líneas reales extraídas de 12 páginas adaptadas del Pinkas Dataset. Se activó aumentación de datos durante el entrenamiento mediante el módulo exp42_pinkas/pinkas_augment.py, incluyendo una rotación A1 con pliegue 0. El esquema fue fijo: 100 épocas hasta obtener el modelo final, sin selección de checkpoint guiada por las páginas de desarrollo ("the dev pages chose nothing"). Las páginas apartadas para evaluación fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No se reportan detalles sobre composición del dataset, número de tokens ni técnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR/HOCR) mediante decodificación CTC greedy.
- Transcripción de líneas procedentes del Pinkas Dataset (manuscritos hebreos históricos), dominio para el que fue entrenado.
- Evaluación reproducida sobre páginas concretas de desarrollo con CER y WER medidos.
- Aumentación de datos aplicada en entrenamiento (rotación A1, pliegue 0).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe, modo de razonamiento, visión general ni audio.
- No se documentan capacidades de generación de texto libre ni de código.

## Casos de uso

- Transcripción de líneas de manuscritos hebreos del Pinkas Dataset: el modelo está entrenado específicamente sobre ese corpus, por lo que es adecuado para procesos de digitalización de libros de registro comunitarios de la colección Pinkas.
- Evaluación de pipelines HOCR en proyectos de humanidades digitales: sirve como referencia reproducible (con results.json y dev_predictions.tsv) para comparar configuraciones de CRNN+CTC sobre el mismo conjunto de páginas.
- Investigación sobre aumentación de datos en HTR: permite contrastar el efecto de la aumentación (rotación A1, pliegue 0) frente a otras runs de la misma serie exp42.
- Prototipado de lectura de líneas manuscritas en entornos académicos: su tamaño de ~5,3 millones de parámetros facilita la experimentación en recursos modestos.
- Generación de transcripciones preliminares para revisión humana: el CER de 0,1301 sobre las páginas de desarrollo indica que puede usarse como primera pasada con corrección posterior.
- Baseline para experimentos de ajuste fino en HTR: parte de un estado entrenado de 100 épocas sobre 428 líneas, lo que puede servir de punto de partida en nuevos conjuntos de manuscritos similares.
- Reproducción de experimentos: los artefactos incluidos (results.json, dev_predictions.tsv, train log) permiten auditar y repetir el entrenamiento con la semilla 43.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1301 | 3 paginas de dev (108 lineas, contrast-stretched, greedy) |
| WER | 0,4334 | 3 paginas de dev (108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el único dato de rendimiento es el CER/WER sobre páginas de desarrollo del propio corpus Pinkas.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el peso en precisión completa ronda los 21 MB en float32 (estimación derivada del número de parámetros), lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, incluidas consumer (por ejemplo, gamas RTX 30xx/40xx).
- Cabe en GPU consumer: sí, según la estimación por número de parámetros.
- Opciones de despliegue: no disponible; el repo no declara integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f0k12p-seed43 | 5.329.926 | no disponible (modelo de línea, no de contexto) | CER 0,1301 / WER 0,4334 en dev Pinkas | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros modelos CRNN+CTC de HTR | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas de OCR generalista | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en el mismo dominio (HTR sobre Pinkas) ni de alternativas con métricas publicadas en la información consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a 428 líneas reales de 12 páginas del Pinkas Dataset, lo que introduce sesgo de dominio hacia esos manuscritos y páginas concretas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la decodificación CTC greedy puede producir transcripciones erróneas; el WER de 0,4334 indica un volumen alto de errores a nivel de palabra en las páginas de desarrollo.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados en los metadatos; funcionalmente el modelo está orientado a manuscritos hebreos del corpus Pinkas, y no hay evidencia de generalización fuera de ese dominio.
- Restricciones de licencia: MIT en los pesos; el corpus Pinkas se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su uso debe respetar la atribución del dataset.
- Caveats para producción: el autor señala que las páginas de desarrollo no guiaron la selección de checkpoint ("the dev pages chose nothing") y que el entrenamiento fue una run única con semilla 43 y 100 épocas fijas; no hay validación externa ni comparativa, el repo tiene 0 descargas y la información publicada es escasa.
- Adición importante: los resultados de dev proceden de páginas apartadas concretas (127_1, 122_2, 113_2, 121_1, 114_2, 116_1) y no deben extrapolarse a otros manuscritos sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k12p-seed43
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.

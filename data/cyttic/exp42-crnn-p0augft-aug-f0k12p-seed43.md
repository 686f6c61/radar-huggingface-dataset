# cyttic/exp42-crnn-p0augft-aug-f0k12p-seed43

## Resumen

`exp42-crnn-p0augft-aug-f0k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR), concretamente un lector CTC basado en una red neuronal convolucional recurrente (CRNN), desarrollado por el usuario de Hugging Face `cyttic` dentro de lo que la model card denomina "Pinkas pilot (exp42)". Está entrenado mediante ajuste fino (*finetune*) sobre el modelo previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y 428 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas.

El modelo resuelve la transcripción de texto manuscrito histórico en hebreo a partir de imágenes de escaneos de libros de actas (pinkasím). Es relevante como ejemplo de pipeline de OCR especializado en documentos históricos, con aumento de datos (*augmentation*) activado durante el entrenamiento y una evaluación estricta sobre páginas excluidas (*held-out*). El repositorio contiene el checkpoint en `safetensors`, el fichero `results.json`, predicciones de validación y el registro de entrenamiento.

El modelo es muy pequeño (unos 5,3 millones de parámetros) y tiene una licencia no comercial con cláusula de compartir igual, por lo que su interés es principalmente de investigación y reproducción experimental en el ámbito de la lectura de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus Pinkas es texto historico manuscrito) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es "crnn CTC reader": una CRNN que extrae características con capas convolucionales y las modela secuencialmente con recurrencia, emitiendo una secuencia de símbolos mediante decodificación CTC. El checkpoint se obtiene por *finetune* del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (semilla 43), sobre 428 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas.

El entrenamiento utilizó aumento de datos activado, implementado en `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación A1. Las páginas retenidas para evaluación fueron `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. En el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) se obtiene un CER de 0,1190 y un WER de 0,4064. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO (no procede para un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito (OCR) en imágenes de documentos: transcripción a nivel de línea mediante decodificación CTC.
- Evaluación cuantitativa de calidad de transcripción mediante CER y WER sobre un conjunto de desarrollo.
- Decodificación greedy de secuencias.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No consta soporte multilingüe general ni capacidades de visión fuera del reconocimiento de escritura.

## Casos de uso

- Digitalización de libros de actas históricos (pinkasím): el modelo transcribe líneas manuscritas de escaneos, lo que permite generar ediciones digitales buscables de fondos archivísticos.
- Indexación y búsqueda de corpus históricos: las transcripciones generadas por OCR alimentan índices de texto completo para búsqueda en archivos.
- Investigación en humanidades digitales: cuantificación de métricas (CER/WER) para evaluar sistemas de HTR sobre el conjunto Pinkas, con páginas de prueba públicas y reproducibles.
- Enseñanza e investigación sobre CRNN y CTC: el checkpoint, junto con `results.json` y el log de entrenamiento, sirve de referencia para reproducir experimentos de OCR con aumento de datos.
- Evaluación comparativa de decodificación: los ficheros `dev_predictions.tsv` permiten comparar decodificación greedy frente a otras estrategias sobre las mismas páginas.
- Base para *finetune* especializado: el modelo puede servir de punto de partida para ajustar un lector CTC a otros fondos documentales similares, dado su reducido tamaño.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,1190 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,4064 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estos valores de CER y WER.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamaño (5,3 millones de parámetros); cabe holgadamente en GPU de consumo, CPU o incluso entornos embebidos, aunque no se aporta estimación oficial.
- GPU recomendadas: no disponible; por tamaño no requiere GPU de centro de datos.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU consumer actual (por ejemplo, series RTX) o en CPU.
- Opciones de despliegue: no disponible; al estar en safetensors, requiere cargarlo con el código del propio modelo (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial (no comercial) y exige compartir igual, lo que limita su empleo en productos.
- Dominio muy restringido: entrenado sobre líneas del corpus Pinkas; su generalización fuera de ese estilo de escritura no está documentada.
- Riesgo de alucinación: la decodificación CTC puede generar inserciones y sustituciones; el WER de 0,4064 en el conjunto de desarrollo indica un margen significativo de error a nivel de palabra.
- Métricas medias de dev obtenidas con contraste estirado y decodificación greedy; no se informan resultados sobre las páginas *held-out* listadas ni sobre otros conjuntos.
- No se documentan sesgos, composición lingüística detallada, ni comportamiento con otras lenguas o alfabetos.
- Repositorio de tamaño 0,0 GB en el Hub con 0 descargas y 0 likes; no hay garantía de soporte o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Conjunto Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (enlace directo no disponible en la información proporcionada)

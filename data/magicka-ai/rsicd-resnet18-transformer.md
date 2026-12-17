# Magicka-AI/rsicd-resnet18-transformer

## Resumen

`rsicd-resnet18-transformer` es un modelo de generacion de descripciones (image captioning) para imagenes de teledeteccion, desarrollado por el equipo Magicka (UNSW Sydney, asignatura COMP9444) y publicado en Hugging Face bajo licencia MIT. El modelo combina un codificador ResNet18 sin cabezal de clasificacion con un decodificador Transformer de dos capas y cuatro cabezas, entrenado desde inicializacion aleatoria sobre el conjunto de datos RSICD.

Con 14,42 millones de parametros y un peso en disco de aproximadamente 0,1 GB, el modelo es lo suficientemente pequeno para ejecutarse en CPU. Alcanza un CIDEr de 0,7438 en el conjunto de test oficial de RSICD, un resultado competitivo para un modelo entrenado desde cero en esta tarea. Su relevancia radica en que demuestra que una arquitectura ligera y un entrenamiento desde cero pueden aproximarse al rendimiento de modelos de vision-lenguaje preentrenados a gran escala cuando se ajustan al dominio especifico de la teledeteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (codificador, sin pooling ni cabezal) + Transformer decoder de 2 capas y 4 cabezas |
| Parametros totales | 14.417.699 (14,42 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de 49 tokens visuales: rejilla 7x7) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo cabe en CPU sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (165 tensores) |

## Arquitectura y entrenamiento

El codificador es un ResNet18 al que se le eliminan las capas de pooling y clasificacion, de modo que cada imagen de entrada (redimensionada a 224x224 y normalizada al rango [0, 1]) se proyecta en una rejilla de 7x7 caracteristicas. Esas 49 caracteristicas se proyectan a una dimension de 256 y se les suman embeddings posicionales aprendidos. El decodificador es un Transformer de dos capas y cuatro cabezas que atiende a esos 49 tokens visuales y predice palabras de un vocabulario de 1.891 entradas construido durante el entrenamiento.

El entrenamiento parte de inicializacion aleatoria (sin pesos preentrenados) durante 30 epocas con AdamW, tasa de aprendizaje 0,0003, tamano de lote 32 y aumento de datos mediante rotaciones y reflexiones aleatorias de las ocho vistas del grupo diedrico D4. Se uso la semilla 42. La perdida de validacion con teacher forcing fue minima en la epoca 8, pero el CIDEr de validacion con decodificacion greedy alcanzo su maximo en la epoca 24, elevando el CIDEr de validacion limpia de 0,7247 a 1,2597. La decodificacion con haz de anchura 3 solo anadio 0,0112 en validacion limpia, por lo que se mantuvo la decodificacion greedy. El conjunto de datos RSICD oficial contiene 8.734 imagenes de entrenamiento, 1.094 de validacion y 1.093 de test.

## Capacidades

- Generacion de descripciones en ingles para imagenes aereas y de satelite (teledeteccion).
- Descripcion de escenas con objetos como barcos, aeropuertos, campos deportivos, edificios y vegetacion.
- Inferencia en CPU, sin necesidad de GPU ni de tokenizador externo.
- Decodificacion greedy determinista con vocabulario fijo de 1.891 entradas.
- Modelo de proposito especifico: no soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general fuera del dominio aereo, audio ni modo de pensamiento.

## Casos de uso

- Etiquetado automatico de imagenes en catalogos de teledeteccion: el modelo genera una descripcion breve en ingles para cada imagen aerea, util para indexar y buscar en archivos de imagenes de satelite sin anotacion manual.
- Investigacion academica y comparacion de arquitecturas: al estar entrenado desde cero con una arquitectura sencilla, sirve como linea base reproducible frente a modelos preentrenados como BLIP ajustado a RSICD.
- Prototipado rapido en CPU: su tamano de 14,42 M de parametros y 0,1 GB permite ejecutar inferencia en un portatil sin GPU, ideal para pruebas de concepto en entornos con recursos limitados.
- Generacion de texto alternativo para visores de mapas: se puede integrar en herramientas de visualizacion de imagenes aereas para producir descripciones accesibles de forma automatica.
- Analisis exploratorio de conjuntos de datos: generar descripciones masivas de un lote de imagenes aereas para detectar patrones, escenas recurrentes o imagenes anomalas antes de un etiquetado manual.
- Educacion y docencia en vision por computador: el codigo de inferencia y entrenamiento es publico y autocontenido, lo que facilita usarlo como ejemplo practico de image captioning con PyTorch.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de datos RSICD (una descripcion por imagen, evaluada frente a cinco referencias con tokenizacion PTB y metricas COCO):

| Split | BLEU-1 | BLEU-2 | BLEU-3 | BLEU-4 | METEOR | ROUGE-L | CIDEr |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validacion | 0,6952 | 0,5665 | 0,4712 | 0,3956 | 0,3413 | 0,6068 | 2,1636 |
| Validacion limpia | 0,6223 | 0,4641 | 0,3564 | 0,2763 | 0,2770 | 0,4765 | 1,2597 |
| Test | 0,6250 | 0,4551 | 0,3537 | 0,2852 | 0,2507 | 0,4680 | 0,7438 |

La validacion limpia cubre las 496 imagenes de validacion cuya referencia no aparece en entrenamiento tras normalizar mayusculas y espacios; la validacion completa incluye 598 imagenes con solapamiento. El autor no publica comparativas numericas con BLIP en la model card, solo ejemplos cualitativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de 14,42 M de parametros); ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: script de inferencia en PyTorch incluido en el repositorio (`inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y no sigue el formato de un modelo generativo estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CIDEr en RSICD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rsicd-resnet18-transformer | 14,42 M | imagen 224x224, rejilla 7x7 | 0,7438 (test) | MIT | Hugging Face |
| blip-base-rsicd (Magicka-AI) | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion del mismo autor) |
| BLIP-base zero-shot | no disponible | no disponible | no disponible (solo ejemplos cualitativos) | no disponible | Hugging Face |

El autor enlaza una comparativa cualitativa con BLIP-base zero-shot y BLIP-base ajustado a RSICD, pero no se proporcionan cifras de parametros, contexto ni CIDEr para esos modelos en la informacion disponible.

## Limitaciones y advertencias

- Baja diversidad de salida: el modelo genero solo 291 descripciones distintas para 1.093 imagenes de test, lo que indica colapso hacia un conjunto reducido de plantillas.
- Errores de identificacion de escena: en el ejemplo documentado, etiqueta una imagen de aeropuerto (imagen 277) como campo de beisbol.
- Riesgo de alucinacion en objetos, conteos y ubicaciones: el autor recomienda verificar explicitamente estos detalles contra la imagen.
- Dominio restringido: solo imagenes aereas/de satelite del tipo RSICD; no es un modelo de vision-lenguaje general.
- Idioma unico: solo genera descripciones en ingles.
- Vocabulario cerrado de 1.891 entradas: no puede generar palabras fuera de ese vocabulario.
- Licencia MIT: permite uso comercial, pero el autor recomienda usarlo para investigacion y comparacion.
- Solapamiento en validacion: 598 de las 1.094 imagenes de validacion tienen referencias presentes en entrenamiento, por lo que las metricas de validacion completa estan infladas respecto a la validacion limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer
- Modelo BLIP-base comparativo: https://huggingface.co/Magicka-AI/blip-base-rsicd
- Coleccion de image captioning de teledeteccion: https://huggingface.co/collections/Magicka-AI/remote-sensing-image-captioning
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/Weittgenstein/RemoteSensing-Captioning
- Demo local: https://github.com/Weittgenstein/RemoteSensing-Captioning/tree/main/demo
- Indice de experimentos: https://github.com/Weittgenstein/RemoteSensing-Captioning/blob/main/results/README.md
- Comparativa visual de ejemplos: https://github.com/Weittgenstein/RemoteSensing-Captioning#example-captions
- Checkpoint original (epoca 24): https://github.com/Weittgenstein/RemoteSensing-Captioning/releases/tag/v1.0.0
- Conjunto de datos RSICD: https://github.com/201528014227051/RSICD_optimal
- Articulo de RSICD (Lu et al.): https://doi.org/10.1109/TGRS.2017.2776321
- Metricas de evaluacion: https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer/blob/main/evaluation.json
- Metricas de validacion: https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer/blob/main/val_metrics.json
- Metricas de test: https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer/blob/main/test_metrics.json
- Script de inferencia: https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer/blob/main/inference.py

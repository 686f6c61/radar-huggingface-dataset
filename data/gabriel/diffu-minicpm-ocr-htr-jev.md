# Gabriel/diffu-minicpm-ocr-htr-jev

## Resumen

diffu-minicpm-ocr-htr-jev es un modelo de vision-lenguaje derivado de openbmb/MiniCPM-OCR-Jev, afinado por el usuario Gabriel como verificador (proof-reader) de transcripciones de lineas manuscritas de archivo en sueco. Su tarea no es transcribir, sino recibir un recorte de linea y una transcripcion candidata (renderizada como imagen) y devolver la probabilidad de que esa transcripcion coincida con el contenido de la linea. Se utiliza para elegir la mejor lectura entre varias alternativas, ordenar lectores y marcar lecturas dudosas para revision humana.

Forma parte del proyecto diffu (github.com/Borg93/diffu2), junto al lector diffu-minicpm-ocr-htr, y constituye la ultima pieza de una arquitectura de reconocimiento de texto manuscrito (HTR) para documentos historicos suecos. El entrenamiento empleo el conjunto GT-Lejonet y los metadatos del Hub indican 2.213.245.760 parametros de pesos completos y un repositorio de 8,9 GB.

La relevancia actual es que muestra un enfoque de verificacion en cascada para HTR con modelos pequeños (familia MiniCPM-OCR), donde un modelo de ~2,2 mil millones de parametros sirve como filtro de calidad para pipelines de digitalizacion masiva, con resultados notables en la deteccion de errores gruesos (texto de otra linea, lineas perdidas o intercambiadas, palabras sustituidas) y un punto debil claro en la deteccion de errores leves del propio lector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5 / MiniCPM-OCR con encoder de vision congelado y aligner congelado (etiquetas del Hub: `qwen3_5`) |
| Parametros totales | 2.213.245.760 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; en la variante de regiones la imagen se limita a 1.048.576 pixeles (1.024 tokens de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un fine-tuning completo del modelo base openbmb/MiniCPM-OCR-Jev: la receta de OpenBMB indica full fine-tune del modelo de lenguaje, con encoder de vision y aligner congelados, learning rate 1e-5 y ZeRO-3, durante 2 epocas, 128 pares por paso, con datos desempaquetados ("unpacked"), sobre dos GPUs RTX PRO 6000 Blackwell. El checkpoint final es checkpoint-45486. Los metadatos del Hub sugieren una arquitectura de tipo Qwen3.5 multimodal en la que la vision se procesa mediante tokens de imagen y la salida es una probabilidad calibrada de coincidencia.

Los datos de entrenamiento provienen de GT-Lejonet (lineas de entrenamiento del "Swedish Lion") y combinan tres tipos de pares: el recorte de la linea con su texto verdadero (match), un numero comparable de candidatos erroneos generados por perturbaciones de reglas del texto verdadero y la linea de la misma pagina mas cercana en longitud, y las lecturas del modelo hermano diffu-minicpm-ocr-htr sobre 100.000 lineas de entrenamiento (marcadas como match si coinciden tras normalizacion y mismatch si no). Cada candidato se renderiza como imagen con un renderer especifico de diffu (`htr-train-jev-render-1+ae7b7855e115+pillow-12.2.0+freetype-2.14.3`); el autor advierte que las probabilidades dependen del renderer y que debe usarse el mismo en inferencia.

El repositorio incluye ademas una variante de regiones (`region/`), entrenada desde el modelo de lineas con 156.082 pares y 2.440 pasos (2 epocas, 128 pares por paso, learning rate 1e-5) a partir de regiones de las paginas doradas, para juzgar bloques de varias lineas con saltos de linea. En esa variante el recorte aplica un margen del 0,5 % de la pagina (minimo 6 px) y se escala como maximo a 1.048.576 pixeles; el renderizado se hace con `region_render.py` (Pillow 13.0.0).

## Capacidades

- Verificacion de transcripciones: devuelve la probabilidad de que un texto candidato coincida con el recorte de una linea manuscrita.
- Seleccion y ranking de lecturas: permite escoger la mejor entre varias transcripciones candidatas o ordenar lectores.
- Deteccion de errores gruesos: identifica texto de otra linea, palabras perdidas o sustituidas y lineas intercambiadas.
- Variante de regiones: juzga un bloque de varias lineas contra un texto candidato con saltos de linea, sin necesidad de contornos de linea.
- Marcado de revision humana: puede actuar como filtro para senalar lineas o regiones dudosas.
- Idioma: sueco, con textos de archivo manuscrito historico.
- Prompt conversacional con texto renderizado como imagen (representacion del candidato como imagen, no solo como tokens de texto).
- El modelo base MiniCPM-OCR aporta capacidad de lectura de imagen y texto; en este fine-tune el comportamiento documentado se centra en la tarea de verificacion.

## Casos de uso

- Revision de transcripciones en digitalizacion de archivos historicos: dado el recorte de cada linea y el texto propuesto por un lector HTR, el modelo emite una probabilidad que permite descartar transcripciones claramente erroneas antes de la publicacion del corpus.
- Consenso entre varios lectores: combinando las salidas de distintos modelos (por ejemplo diffu-minicpm-ocr-htr y otros) y comparando cada candidato con el recorte, se puede seleccionar la lectura con mejor puntuacion en las lineas donde los lectores discrepan.
- Control de calidad en pipelines de microfilmado: actuar como filtro de lineas con errores groseros (linea vacia, texto de una linea contigua, palabras sustituidas) para dirigir el esfuerzo de revision humana a un subconjunto pequeno.
- Verificacion por regiones de paginas completas: junto al lector de paginas diffu-nemotron-parse-htr, el modelo con `region/` comprueba el texto de cada bloque de varias lineas contra su recorte y marca regiones que requieren nueva lectura.
- Aprendizaje activo para mejora de lectores: las lineas con baja probabilidad o marcadas como erroneas con alta confianza pueden priorizarse para anotacion humana y reentrenamiento del lector.
- Preservacion y acceso: en proyectos de patrimonio documental sueco, el modelo permite anadir una capa de confianza por linea o por region que los investigadores pueden usar para ponderar la calidad de las transcripciones publicadas.

## Benchmarks y rendimiento

Evaluacion del modelo de lineas:

| Conjunto / comparacion | Metrica | Resultado |
|---|---|---|
| Pares de desarrollo retenidos (ultima evaluacion, paso 45486) | Precision | 95,6 % |
| Pares de desarrollo retenidos (ultima evaluacion, paso 45486) | Loss | 0,1315 |
| 2.000 pares de test (786 correctos, 395 lecturas erroneas del lector, 818 candidatos erroneos por reglas) | AUROC global | 0,870 |
| 2.000 pares de test | Acierto con umbral 0,5 | 77,8 % |
| Texto correcto frente a candidatos erroneos por reglas | AUROC | 0,988 |
| Texto correcto frente a candidatos erroneos por reglas | Con umbral 0,5 | 96,9 % de correctos conservados, 93,9 % de erroneos detectados |
| Texto correcto frente a lecturas erroneas del propio lector | AUROC | 0,624 |
| Texto correcto frente a lecturas erroneas del propio lector | Con umbral 0,5 | 6,6 % de errores detectados |
| Checkpoint de OpenBMB antes del fine-tuning (mismo prompt y renderizado) | AUROC | 0,594 |

Con un umbral de 0,97 el modelo detecta el 74 % de los errores del lector, pero rechaza el 55 % de los textos correctos.

Modelo de regiones, sobre 28.962 pares retenidos (paginas y volumenes no vistos):

| Texto verdadero frente a | AUROC modelo de regiones | AUROC modelo de lineas sobre las mismas regiones |
|---|---|---|
| Todos los candidatos erroneos | 0,971 | 0,694 |
| Texto de otra region | 0,999 | 0,978 |
| Linea perdida | 0,974 | 0,591 |
| Lineas intercambiadas | 0,975 | 0,578 |
| Palabras sustituidas | 0,971 | 0,745 |
| Errores del lector > 20 % CER | 0,928 | 0,777 |
| Errores del lector 10-20 % CER | 0,816 | 0,689 |
| Errores del lector 5-10 % CER | 0,774 | 0,690 |

Con umbral 0,5 en regiones se conserva el 86 % de regiones correctas y se detecta el 94 % de las erroneas, pero solo el 39 % de los errores del lector del 5 al 10 % CER. El autor indica que no se ha medido aun en JevOCRBench ni como filtro de etiquetas sobre lineas transcritas por maquina.

## Requisitos de hardware

- Parametros: 2.213.245.760 pesos (unos 4,4 GB en fp16/bf16, 8,9 GB de repositorio completo incluyendo runs y variante de regiones; con cuantizacion de 8 bits o 4 bits las cifras bajan aproximadamente a la mitad o a un cuarto, aunque no se documentan cuantizaciones probadas).
- VRAM estimada: no disponible de forma oficial; por tamano, en bf16 se situa en el rango de 5-8 GB de VRAM segun overhead y longitud de entrada (1.024 tokens de imagen en regiones).
- GPU recomendadas: el entrenamiento se realizo en dos RTX PRO 6000 Blackwell; para inferencia cabe en GPUs profesionales como A100/H100 y en GPUs de consumo de gama alta con suficiente memoria (no se especifican modelos concretos).
- Opciones de despliegue: se evaluo en vLLM; el modelo usa `transformers` y safetensors y las etiquetas del Hub incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-minicpm-ocr-htr-jev (este) | 2.213 M (2,21 B) | no disponible | AUROC 0,870 global en 2.000 pares de test; 0,988 frente a errores por reglas; 0,624 frente a errores del lector | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-OCR-Jev (base) | no disponible | no disponible | AUROC 0,594 en los mismos pares de test | Apache 2.0 (segun etiqueta del Hub) | Hugging Face |
| diffu-minicpm-ocr-htr (lector hermano) | no disponible | no disponible | no disponible; es el lector al que se dirige la verificacion | Apache 2.0 (segun etiqueta del Hub) | Hugging Face |
| diffu-nemotron-parse-htr (lector de paginas/regiones) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion directa con el checkpoint base muestra una mejora de AUROC de 0,594 a 0,870 en el conjunto de 2.000 pares.

## Limitaciones y advertencias

- No detecta de forma fiable los errores leves del propio lector (mediana de CER del 5 %, un par de caracteres por linea): solo son el 1,2 % de los pares de entrenamiento (35.578 de 3,0 millones) y el AUROC en ese caso es de 0,624.
- Las probabilidades dependen del renderer usado en entrenamiento (`htr-train-jev-render-1+ae7b7855e115+pillow-12.2.0+freetype-2.14.3`); con otro renderer las puntuaciones pueden degradarse.
- La variante de regiones no sirve como selector entre varias lecturas de una pagina: no percibe lo que una lectura dejo fuera (un recorte parcial parece correcto); en el experimento del autor, elegir entre 9 lecturas por su puntuacion dio 4,89 % CER frente a 3,89 % de la lectura simple.
- En regiones, una puntuacion alta es fiable, pero una puntuacion baja no prueba que el texto sea erroneo.
- El modelo solo trabaja en sueco y sobre documentos historicos manuscritos; no hay evaluacion documentada en otros idiomas ni en texto impreso.
- No se ha medido en JevOCRBench ni como filtro de etiquetas en lineas transcritas por maquina.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el uso previsto es de verificacion con umbral y revision humana, no de decision automatica final.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos que establece; no se documentan restricciones adicionales.
- El repositorio incluye dos modelos (lineas y `region/`), con prompts y renderizados distintos; mezclarlos sin ajustar el pipeline puede dar resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/Gabriel/diffu-minicpm-ocr-htr-jev
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Lector hermano: https://huggingface.co/Gabriel/diffu-minicpm-ocr-htr
- Lector de paginas/regiones: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Repositorio del proyecto diffu: https://github.com/Borg93/diffu2
- TensorBoard de entrenamiento: carpeta `runs/` del propio repositorio en Hugging Face

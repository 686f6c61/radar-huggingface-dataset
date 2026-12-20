# ExclusiveMoviesOfficial/MR-EX-ASI-Reference-LM-arz

## Resumen

MR-EX-ASI-Reference-LM-arz es un modelo de lenguaje byte-level de escala de referencia desarrollado por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD). Se trata de un transformer muy pequeno (115.328 parametros, hidden 64, 2 capas, 4 cabezas, FFN 4x, vocabulario de 256 bytes crudos) entrenado sobre texto en arabe procedente de Tatoeba y de un volcado de Wikipedia en arabe. El propio autor lo describe explicitamente como un modelo de escala de referencia, no de produccion.

Su relevancia es metodologica mas que practica: documenta de forma rigurosa el instrumento de evaluacion (bits per byte en un slice held-out), la trazabilidad de los datos (hashes SHA-256, regla de split fijada antes de entrenar) y un barrido de tamano de parametros sobre un instrumento fijo. Es util como caso de estudio de entrenamiento reproducible a escala minima y para entender donde aparece el techo de capacidad en modelos byte-level.

El repositorio de Hugging Face tiene 0.0 GB de tamano y 0 descargas; los pesos del checkpoint run-2 no estan en el repositorio, sino en un dataset privado de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only byte-level (blueprint `reference_transformer.py`), hidden 64, 2 capas, 4 cabezas, FFN 4x |
| Parametros totales | 115.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia 64 en el barrido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (datos de entrenamiento: Tatoeba Arabic y Wikipedia en arabe) |
| Licencia | proprietary-exclusive-movies-ltd (`license: other`) |
| Formato de pesos | `.pt` (PyTorch); no publicado en el repositorio de Hugging Face |

## Arquitectura y entrenamiento

Transformer decoder-only con tokenizacion byte-level (vocabulario de 256 bytes crudos, sin tokenizer subword). El blueprint fija hidden 64, 2 capas, 4 cabezas de atencion y FFN de 4x, lo que da 115.328 parametros. El entrenamiento se hizo en una Tesla T4 con Adam, batch 64 y secuencia 64.

Se documentan dos runs. El run 1 uso 20.000 pasos con learning rate fijo 5e-3 sobre Tatoeba Arabic (2.723.676 bytes de entrenamiento, 305.536 bytes held-out). El run 2 uso 60.000 pasos con warmup de 1.000 pasos y cosine hasta el 10% del pico, sobre Tatoeba mas Wikipedia en arabe (27.010.534 bytes de entrenamiento, slice held-out de Wikipedia de 399.936 bytes). La regla de split se fijo antes de entrenar (`sha256(record id) % 10 == 0` como held-out) y el slice held-out de Tatoeba es byte-identico entre runs.

El autor senala dos defectos metodologicos: los runs 2 no son comparaciones de una sola variable (cambian datos, schedule y pasos a la vez), y el harness del run 2 sustituyo el slice de Tatoeba por el de Wikipedia en lugar de anadirlo. Ademas, el run 2 re-evaluado sobre el slice de Tatoeba del run 1 empeora (1.81028 frente a 1.75301), lo que el autor interpreta como evidencia de que el techo es el numero de parametros y no el presupuesto de pasos.

El barrido de tamano varia solo el ancho (hidden 64, 128, 192 y 256), con 20.000 pasos, batch 64, seq 64, Adam, seed 0 y tokenizador byte. Con lr fijo 5e-3 sin warmup ni gradient clipping, los tamanos hidden 128, 192 y 256 divergieron; anadiendo 1.000 pasos de warmup y clipping de norma de gradiente a 1.0 todos entrenaron de forma estable.

## Capacidades

- Modelado de lenguaje byte-level: prediccion del siguiente byte en texto en arabe.
- Generacion de texto a nivel de byte (sin tokenizer subword), lo que permite en teoria manejar cualquier secuencia de bytes.
- Capacidad de ajuste estadistico a corpus en arabe de dominio corto (frases de Tatoeba) y de dominio enciclopedico (Wikipedia).
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No hay evidencia de capacidades multilingues mas alla del arabe de los datos de entrenamiento.

## Casos de uso

- Caso de estudio de entrenamiento reproducible: el modelo sirve para validar pipelines de entrenamiento a escala minima con instrumentos de evaluacion trazables (BPB, accuracy de siguiente byte), gracias a la documentacion de hashes y reglas de split.
- Referencia de linea base en investigacion byte-level: util como control de 115.328 parametros frente a modelos mayores en experimentos de escalado, ya que el autor publica el barrido de tamano sobre el mismo instrumento.
- Docencia de fundamentos de transformers: la arquitectura minima (hidden 64, 2 capas, 4 cabezas) permite inspeccionar pesos y activaciones en una T4 o incluso en CPU.
- Analisis de sesgo de dominio en mezclas de datos: el hallazgo de que el run 2 empeora en Tatoeba al anadir Wikipedia ilustra como la composicion del corpus afecta al ajuste por dominio en modelos de baja capacidad.
- Pruebas de infraestructura de evaluacion: el modelo y su harness sirven para comprobar que un pipeline de evaluacion mide lo que dice medir (el BPB de un modelo sin entrenar debe ser 7.99956).
- Prototipado de modelos de lenguaje para arabe en entornos con recursos muy limitados (una T4, minutos de entrenamiento), aunque sin expectativa de calidad de produccion.

## Benchmarks y rendimiento

| Run / configuracion | GPU | Pasos | Datos de entrenamiento | Slice held-out | BPB antes | BPB despues | Accuracy siguiente byte |
|---|---|---|---|---|---|---|---|
| Run 1 | Tesla T4 | 20.000 | Tatoeba Arabic (2.723.676 B) | Tatoeba (305.536 B) | 7.99956 | 1.75301 | 55,45% |
| Run 2 | Tesla T4 | 60.000 | Tatoeba + Wikipedia arabe (27.010.534 B) | Wikipedia (399.936 B) | 7.99956 | 1.64772 | 59,88% |
| Run 2 re-evaluado | Tesla T4 | 60.000 | Tatoeba + Wikipedia arabe | Tatoeba run 1 (305.536 B) | no disponible | 1.81028 | 54,08% |

Barrido de tamano sobre el slice de Tatoeba (20.000 pasos, batch 64, seq 64, Adam, seed 0, warmup 1.000 + clipping 1.0):

| Parametros | Hidden | Segundos | BPB held-out | Accuracy siguiente byte |
|---|---|---|---|---|
| 115.328 | 64 | 127,2 | 1.75301 | 55,45% |
| 115.328 | 64 | 136,1 | 1.73915 | 55,71% |
| 427.264 | 128 | 164,5 | 1.67289 | 57,48% |
| 935.808 | 192 | 274,7 | 1.66288 | 57,62% |
| 1.640.960 | 256 | 394,9 | 1.74748 | 55,63% |

El autor advierte que los runs 1 y 2 no son comparables directamente porque difieren datos, schedule y pasos, y que sus slices held-out no son los mismos. El punto de inflexion del barrido se situa en 427.264 parametros y el mejor resultado del barrido es 935.808 parametros (1.66288 BPB), con regresion a 1.640.960 parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115.328 parametros el modelo ocupa menos de 1 MB en fp32, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU de entrenamiento documentada: Tesla T4, con tiempos de 127,2 a 394,9 segundos para 20.000 pasos segun el tamano.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU; el cuello de botella no es memoria sino el numero de pasos de entrenamiento.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos son un `.pt` de PyTorch y el codigo de arquitectura esta en `models/reference_transformer.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El propio autor compara exclusivamente sus propios runs y configuraciones de tamano (115.328, 427.264, 935.808 y 1.640.960 parametros) sobre el mismo instrumento de evaluacion. No hay datos de modelos alternativos de la misma categoria (language models byte-level de escala de referencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de escala de referencia, no de produccion, segun declaracion explicita del autor.
- Capacidad muy limitada por el numero de parametros (115.328): el autor concluye que el techo es el conteo de parametros y no el presupuesto de pasos.
- Los runs 1 y 2 no son comparables de forma limpia: cambian datos, schedule y pasos simultaneamente, y el harness del run 2 sustituyo el slice held-out de Tatoeba por el de Wikipedia.
- El run 2 empeora en Tatoeba (1.81028 frente a 1.75301), lo que indica que mas datos no implican mejor ajuste en todos los dominios.
- En el barrido de tamano, los modelos de hidden 128, 192 y 256 divergieron con lr fijo 5e-3 sin warmup ni clipping; esos resultados no son mediciones validas.
- Obligacion share-alike potencial: el slice de Wikipedia es CC-BY-SA-4.0, por lo que el checkpoint del run 2 podria arrastrar obligaciones de atribucion y share-alike. El autor lo registra como posicion razonada, no como opinion legal, y deja la cuestion abierta.
- Licencia `proprietary-exclusive-movies-ltd`: restricciones de uso comercial no detalladas en la informacion disponible.
- Los pesos del checkpoint run-2 estan en un dataset privado de Kaggle y no en el repositorio de Hugging Face.
- No hay informacion sobre sesgos, riesgo de alucinacion en generacion abierta ni evaluaciones de calidad mas alla de BPB y accuracy de siguiente byte.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Reference-LM-arz
- Pesos (dataset privado de Kaggle): https://www.kaggle.com/datasets/midom80802000/mr-ex-asi-reference-lm-weights
- Tatoeba (fuente de datos, CC-BY-2.0-FR): https://tatoeba.org
- Wikipedia en arabe, dump 20231101 (fuente de datos, CC-BY-SA-4.0): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada

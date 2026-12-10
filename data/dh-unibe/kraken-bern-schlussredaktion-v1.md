# dh-unibe/kraken-bern-schlussredaktion-v1

## Resumen

kraken-bern-schlussredaktion-v1 es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés) desarrollado por DH Bern (Universidad de Berna) y entrenado con la librería kraken. Su tarea es transcribir automáticamente imágenes de páginas manuscritas históricas a texto digitalizado. El modelo se ha ajustado (fine-tuning) sobre el corpus de la Disputa de Berna de 1528, concretamente sobre el proyecto `A_V_1447_Schlussredaktion_train`, que comprende 118 páginas y 3.457 líneas transcritas.

El modelo parte de un linaje de ajustes sucesivos: `kraken-bern-hertwig-v2` (no publicado), que a su vez deriva de `kraken-cursive_inzigkofen` y de CATMuS Medieval. No es un modelo de lenguaje generativo ni un transformer de gran escala, sino una red convolucional recurrente (CRNN) con capas convolucionales, max-pooling y capas LSTM bidireccionales, según la especificación de arquitectura declarada en la model card. Su relevancia radica en que ofrece un lector adicional especializado para pipelines de transcripción histórica, con métricas declaradas sobre su propio conjunto de validación.

El repositorio tiene un tamaño de 0,0 GB, 23 descargas y ningún "like" en el momento de la consulta. La licencia del repositorio es MIT, aunque los pesos derivan de modelos de terceros bajo CC BY 4.0, lo que impone obligaciones de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + LSTM bidireccional) según especificación kraken `[256,64,0,1 Cr4,2,8,4,2 Cr4,2,32,1,1 Mp4,2,4,2 Cr3,3,64,1,1 Mp1,2,1,2 S1(1x0)1,3 Lbx256 Do0.5 Lbx256 Do0.5 Lbx256 Do0.5 Cr255,1,85,1,1]` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio); pesos derivados bajo CC BY 4.0 |
| Formato de pesos | CoreML (`.mlmodel`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de kraken para HTR: una pila de capas convolucionales con activaciones, max-pooling y una secuencia de capas LSTM bidireccionales (`Lbx256`) con dropout de 0,5 entre ellas, finalizando con una capa convolucional de salida de 85 clases. La especificación incluye normalización NFD y normalización de espacios en blanco. El entrenamiento se realizó con batch de 16, scheduler coseno, tasa de aprendizaje 0,0005, hasta 150 épocas con parada temprana (mínimo 15 épocas, paciencia 10), aumento de datos activado y semilla 42, sobre GPU `cuda:0`.

Los datos de entrenamiento provienen del dataset `dh-unibe/image-text_bern-disputation-1528`, proyecto `A_V_1447_Schlussredaktion_train`: 118 páginas y 3.457 líneas transcritas. La evaluación se hizo sobre una partición sembrada a nivel de página (`partition=0.9`, `seed=42`), de modo que ninguna página contribuye con líneas a ambos lados. El modelo publicado son los pesos del mejor checkpoint de validación, no la última época. El consumo energético declarado es de 0,058 kWh (58 Wh) en las tarjetas gráficas, con 1 g de CO2e en base market-based y 7 g en base location-based.

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) sobre imágenes de páginas.
- Segmentación de líneas y decodificación OCR integradas en el comando `kraken -i page.jpg page.txt segment -bl ocr -m <modelo>`.
- Salida de texto plano por página.
- Especialización en escritura cursiva de documentos del siglo XVI (Disputa de Berna, 1528).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está entrenado sobre un corpus concreto y no declara cobertura idiomática.
- No dispone de modo "thinking", visión general, audio ni otras capacidades fuera del HTR.

## Casos de uso

- Digitalización de actas de disputas teológicas del siglo XVI: el modelo transcribe páginas manuscritas del corpus de Berna 1528, adecuado por su ajuste específico sobre ese fondo y su tasa de error declarada sobre páginas no vistas del mismo conjunto de escribanos.
- Pipeline de humanidades digitales con múltiples lectores: la model card lo describe como "cuarto lector" del pipeline `ruemlang`, de modo que se puede combinar su salida con la de otros modelos HTR para votación o corrección por consenso.
- Investigación sobre escritura cursiva alemana de época moderna temprana: sirve como punto de partida para fine-tuning sobre nuevos escribanos o fondos documentales relacionados.
- Transcripción asistida de corpus documentales: integrado en flujos kraken, permite generar transcripciones preliminares que después revisa un paleógrafo, reduciendo el trabajo manual sobre las 3.457 líneas de referencia.
- Evaluación comparativa de modelos HTR: al publicar CER y WER sobre una partición sembrada y documentar la procedencia, permite reproducir la evaluación y comparar con otros lectores del mismo corpus.
- Docencia y formación en HTR: el repositorio incluye el `metadata.json` verbatim del entrenador, lo que facilita usar el modelo como ejemplo reproducible de un ajuste kraken completo con hiperparámetros y partición documentados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición de validación del dataset `dh-unibe/image-text_bern-disputation-1528`, configuración `A_V_1447_Schlussredaktion_train` (seeded split):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 16,67 % (0,166654) |
| WER (Word Error Rate) | 41,98 % (0,4198) |
| Muestras evaluadas | no disponible |
| Caracteres evaluados | 13.213 |
| Errores de carácter | 2.202 |

El autor advierte que la partición de validación es una partición sembrada de los proyectos de entrenamiento: mide el modelo sobre páginas no vistas pero con escribanos ya presentes en el entrenamiento, y no es una puntuación sobre un benchmark compartido ni transferible a otro corpus. Se espera una tasa de error mayor con un escribano nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una CRNN de tamaño moderado y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en `cuda:0` sin especificar el modelo de GPU.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio y la arquitectura CRNN es plausible, pero no se confirma en la información proporcionada.
- Opciones de despliegue: kraken (comando `kraken`), con descarga de pesos vía `huggingface_hub`. El formato de pesos es CoreML (`.mlmodel`), lo que condiciona el entorno de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | CER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-bern-schlussredaktion-v1 | CRNN kraken | no aplica | 16,67 % (validación propia) | MIT (repo) + CC BY 4.0 (linaje) | Público en Hugging Face |
| kraken-bern-hertwig-v2 | CRNN kraken | no aplica | no disponible | no disponible | No publicado |
| kraken-cursive_inzigkofen | CRNN kraken | no aplica | no disponible | CC BY 4.0 | Público (Zenodo) |
| CATMuS Medieval | no disponible | no aplica | no disponible | CC BY 4.0 | Público (Zenodo) |

No se dispone de métricas comparables de los modelos del linaje en la información proporcionada; la comparación se limita a procedencia, licencia y disponibilidad.

## Limitaciones y advertencias

- El CER del 16,67 % y el WER del 41,98 % se miden sobre la partición de validación del propio corpus de entrenamiento, con escribanos ya vistos; no son transferibles a otros fondos ni a nuevos escribanos.
- El WER es elevado (41,98 %), lo que implica una tasa alta de palabras incorrectas; el texto generado requiere revisión humana en producción.
- El modelo está especializado en un único fondo documental (Disputa de Berna, 1528, proyecto A_V_1447); su rendimiento fuera de ese contexto no está caracterizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; en HTR el riesgo equivalente es la sustitución o invención de caracteres, que las métricas CER/WER reflejan parcialmente.
- Restricciones de licencia: el repositorio es MIT, pero los pesos derivan de `kraken-cursive_inzigkofen` y CATMuS Medieval bajo CC BY 4.0; la atribución (título, creadores, DOI) es obligatoria al usar o redistribuir los pesos.
- La model card incluye una corrección del 19.11.2026: una frase sobre la procedencia de los datos se había copiado del modelo base; los datos reales de entrenamiento son A V 1447 (Schlussredaktion), no A V 1443 (Hertwig).
- El formato de pesos es CoreML, lo que puede limitar la portabilidad a entornos no Apple o requerir conversión.
- El cálculo de energía y carbono es un suelo: excluye overhead del centro de datos, CPU, memoria, almacenamiento, red y fabricación del hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dh-unibe/kraken-bern-schlussredaktion-v1
- Dataset: https://huggingface.co/datasets/dh-unibe/image-text_bern-disputation-1528
- Código de entrenamiento: https://github.com/thodel/training-atr-models
- Modelo base del linaje (Cursive HTR Inzigkofen): https://doi.org/10.5281/zenodo.18207767
- CATMuS Medieval: https://doi.org/10.5281/zenodo.15030337
- Fuente de energía renovable de la Universidad de Berna: https://klima.unibe.ch/betrieb/energie/index_ger.html
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

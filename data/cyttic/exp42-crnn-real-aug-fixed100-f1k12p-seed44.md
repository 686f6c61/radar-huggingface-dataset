# cyttic/exp42-crnn-real-aug-fixed100-f1k12p-seed44

## Resumen

`exp42-crnn-real-aug-fixed100-f1k12p-seed44` es un modelo de reconocimiento de texto manuscrito (OCR/HTR) basado en una arquitectura CRNN con decodificacion CTC, entrenado por el autor `cyttic` dentro de su serie de experimentos piloto denominada exp42. El modelo esta especializado en transcribir lineas manuscritas del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), un corpus de registros historicos en hebreo manuscrito. El identificador indica que se trata de un reentrenamiento desde cero (finetune from scratch) con semilla 44, sobre 374 lineas reales de 12 paginas adaptadas, con aumento de datos activado en tiempo de entrenamiento.

El modelo cuenta con 5.329.926 parametros de pesos completos segun los metadatos del Hub y se distribuye en formato safetensors con licencia MIT. Su relevancia reside en que ejemplifica un flujo de trabajo reproducible de investigacion (semilla fijada, esquema de entrenamiento fijo de 100 epocas, particiones de validacion explicitas) aplicado a la transcripcion de documentos historicos, un dominio donde los modelos OCR genericos rinden deficientemente. No se ha publicado informacion sobre arquitectura detallada, contexto, idiomas soportados ni capacidades de generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado con lineas manuscritas del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC (Connectionist Temporal Classification), un esquema clasico para reconocimiento de texto en imagenes de lineas: las capas convolucionales extraen caracteristicas visuales de la imagen de entrada, las capas recurrentes modelan la secuencia y la cabeza CTC alinea la salida con la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo se ha reentrenado desde cero (`finetune from scratch`) con semilla 44 dentro del experimento exp42.

Los datos de entrenamiento son 374 lineas reales del dataset Pinkas procedentes de 12 paginas adaptadas, con aumento de datos activado durante el entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`, con rotacion A1 fold 1). Las paginas de validacion retenidas son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El esquema de entrenamiento es fijo a 100 epocas, con seleccion del modelo final sin ajuste de hiperparametros guiado por las paginas de desarrollo. No se indica en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u optimizacion equivalente.

## Capacidades

- Reconocimiento de lineas de texto manuscrito (HTR) sobre imagenes del dataset Pinkas.
- Decodificacion CTC con estrategia greedy en la evaluacion de las paginas de desarrollo.
- Entrenamiento con aumento de datos de rotacion, lo que favorece la robustez frente a inclinaciones leves del texto.
- No se dispone de informacion sobre capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue o modos de razonamiento especial.

## Casos de uso

- Digitalizacion de registros historicos manuscritos: el modelo transcribe lineas de texto de paginas escaneadas del tipo Pinkas, reduciendo el trabajo manual de catalogacion en archivos historicos.
- Evaluacion comparativa de tecnicas de aumento de datos: al estar la configuracion de entrenamiento y la semilla fijadas de forma explicita, sirve como punto de control reproducible para medir el impacto de la rotacion y otras tecnicas de data augmentation.
- Reentrenamiento o adaptacion a otros corpus historicos: su tamano reducido (5,33 M de parametros) permite reentrenarlo desde cero en hardware modesto con un conjunto pequeno de lineas anotadas.
- Prototipado de pipelines HTR: el archivo `dev_predictions.tsv` y `results.json` incluidos en el repo facilitan la inspeccion de errores y el diseno de post-procesado.
- Investigacion academica sobre HTR en escritura hebrea historica: el modelo es una referencia con licencia permisiva (MIT) y dados de Pinkas (CC-BY-4.0) para reproducir y comparar resultados.
- Integracion en herramientas de indexacion de documentos: como componente de un pipeline de OCR de linea que alimenta un indice de busqueda sobre fondos historicos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a las paginas de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1476 |
| WER (Word Error Rate) | 0,4698 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas, pero con 5,33 M de parametros el modelo en precision completa ocupa aproximadamente 21 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte para el runtime elegido; probablemente suficiente incluso con CPU para inferencia por lotes.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no disponibles en la informacion (no se documentan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors sugiere inferencia con PyTorch).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de HTR con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 374 lineas de 12 paginas del dataset Pinkas; su generalizacion a otras colecciones o estilos de escritura es incierta.
- CER de 0,1476 y WER de 0,4698 en desarrollo indican un error sustancial por palabra que requerira post-procesado o revision humana en produccion.
- Riesgo de alucinacion en la transcripcion: la decodificacion CTC puede producir sustituciones y omisiones en lineas con degradacion, contraste pobre o rotaciones severas.
- El ajuste de hiperparametros no se guio por las paginas de desarrollo, por lo que los resultados de desarrollo no garantizan seleccion optima del modelo.
- La licencia MIT del modelo permite uso comercial, pero los datos Pinkas estan bajo CC-BY-4.0 y exigen atribucion; conviene verificar obligaciones de atribucion en despliegues derivados.
- No se documentan idiomas soportados oficialmente ni especificaciones de normalizacion del texto de salida.
- El repo tiene un tamano de 0,0 GB registrado y cero descargas y likes, por lo que se trata de un artefacto de investigacion sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k12p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa en la informacion proporcionada.

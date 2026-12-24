# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43

## Resumen

Este repositorio contiene un modelo CRNN para reconocimiento de texto manuscrito (line reader) entrenado con el conjunto de datos HHD en su particion Option-B (`cyttic/hhd-optionb-split`). El modelo lo publica la organizacion `cyttic` dentro de la ejecucion `crnn_wgsaug_hhdft_aug_s43` (semilla 43) y parte del preentrenamiento `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

La arquitectura sigue el esquema PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, con funcion de perdida CTC para decodificar lineas de texto a partir de imagenes. El modelo cuenta con 5.329.926 parametros y se distribuye en formato safetensors junto con artefactos de evaluacion (`results.json`, `test_predictions.tsv`) y registros de entrenamiento.

El entrenamiento se estructuro en dos fases: una primera con el 80 % de los escritores de entrenamiento (mejor epoca 75 sobre el 20 % restante) y una segunda de 75 epocas sobre las 4821 lineas de entrenamiento completas. Sobre el conjunto de test de 955 lineas, con decodificacion greedy y entrada con estiramiento de contraste, el resultado indicado es CER 0,0616 y WER 0,2718.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Arquitectura CRNN de reconocimiento de lineas manuscritas: cinco bloques convolucionales que extraen caracteristicas de la imagen de entrada, seguidos de una BiLSTM de tres capas que modela la secuencia resultante y un cabezal con funcion de perdida CTC. No se dispone de informacion detallada sobre dimensiones de los filtros, canales o compresion temporal.

El entrenamiento uso el split Option-B de HHD (`cyttic/hhd-optionb-split`) y partio del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se aplico aumentacion de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La fase 1 entrenó con un 80 % de los escritores de entrenamiento obteniendo mejor epoca en la 75 sobre el 20 % de escritores retenidos; la fase 2 se ejecuto durante 75 epocas sobre las 4821 lineas de entrenamiento completas. En test (955 lineas), con decodificacion greedy e imagen con estiramiento de contraste, se reportan CER 0,0616 y WER 0,2718. No se documentan detalles sobre tamano del dataset de validacion, regimen de aprendizaje, tipo de optimizador ni si hubo ajuste fino adicional.

## Capacidades

- Reconocimiento de texto en imagenes de lineas manuscritas (transcripcion linea a linea).
- Modelado secuencial mediante BiLSTM y alineamiento con CTC, adecuado para lineas con longitud variable.
- Robustez ante variaciones de estilo de escritura tras el entrenamiento con aumentacion (prefijo `aug` en la ejecucion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: no aplica.
- Otras modalidades (voz, video): no disponible.

## Casos de uso

- Transcripcion de manuscritos historicos: dado un conjunto de imagenes de lineas, el modelo devuelve una transcripcion alineada con CTC util para digitalizar fondos documentales.
- Procesado de formularios cumplimentados a mano: gracias al reconocimiento por linea, es posible extraer campos manuscritos en sistemas de gestion documental.
- Revision asistida de anotaciones: el archivo `test_predictions.tsv` permite comparar predicciones con ground truth para control de calidad de datasets.
- Digitalizacion de registros administrativos: con CER 0,0616 y WER 0,2718 sobre el benchmark HHD, el modelo puede servir como linea base para pipelines OCR en produccion con revision humana posterior.
- Generacion de corpus etiquetado para entrenamiento de modelos: usar el modelo sobre nuevas lineas para preetiquetar y acelerar la creacion de datasets de escritura manuscrita.
- Busqueda en archivos manuscritos: combinado con un motor de indice, permite buscar palabras clave en transcripciones generadas sobre colecciones digitalizadas.
- Integracion en aplicaciones de lectura de notas: para entornos de investigacion en lectura de manuscritos donde el uso no comercial esta permitido (la licencia CC BY-NC-SA 4.0 impide el uso comercial directo).

## Benchmarks y rendimiento

| Dataset | Metrica | Resultado |
|---|---|---|
| HHD Option-B test (955 lineas) | CER | 0,0616 |
| HHD Option-B test (955 lineas) | WER | 0,2718 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 millones de parametros, el modelo ocupa ~21 MB en fp32 y ~11 MB en fp16, por lo que cabe en cualquier GPU consumer; la VRAM efectiva dependera del tamano de los lotes de imagenes procesadas y del activado intermedio.
- GPU recomendadas: cualquier RTX consumer (por ejemplo RTX 3060 en adelante) es suficiente; en entornos de servidor, A100 o H100 solo tendrian sentido con lotes muy grandes.
- Opciones de despliegue: no se documentan servidores de inferencia especificos (vLLM, llama.cpp, TGI no aplican por ser un modelo vision-secuencia). Se puede cargar directamente en PyTorch con el formato safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | CER (HHD test) |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43 | 5.329.926 | no disponible | CC BY-NC-SA 4.0 | safetensors | 0,0616 |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no disponible | no disponible | safetensors | no disponible |
| Otros modelos OCR/HTR de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia CC BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- No se documentan idiomas soportados; el vocabulario de caracteres del modelo no se especifica y puede ser limitado.
- La metrica reportada se obtiene con un preprocesado especifico (estiramiento de contraste) y decodificacion greedy; no se han publicado resultados con otros preprocesados.
- El modelo es un linea-reader, no un reconocedor de pagina completa ni un sistema de segmentacion; su uso requiere un paso previo de deteccion de lineas.
- No se han publicado resultados sobre sesgos ni sobre robustez fuera de la distribucion del dataset HHD.
- Riesgo de alucinacion tipica de modelos CTC: confusion de caracteres visualmente similares, especialmente en lineas de baja calidad.
- No se documentan cuantizaciones oficiales; convertir a formatos de baja precision puede impactar la precision reportada.
- El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43
- Dataset HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia indicada en la model card)
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (referencia indicada en la model card)

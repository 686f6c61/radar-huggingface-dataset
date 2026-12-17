# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-s43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de un experimento de curva de aprendizaje dentro de una serie de pruebas sobre el conjunto de datos HHD (split Option-B), cuyo objetivo es medir el rendimiento de una red entrenada desde cero con un presupuesto muy limitado de datos: 100 líneas de texto procedentes de 11 escritores.

El modelo sigue el estilo PyLaia, con 5 bloques convolucionales y una BiLSTM de 3 capas, y cuenta con 5.329.926 parámetros. Su interés radica en documentar cómo se degrada o se sostiene el reconocimiento de texto manuscrito cuando se reduce drásticamente el volumen de entrenamiento, sirviendo como referencia metodológica para investigaciones sobre eficiencia en OCR de manuscritos históricos. No es un modelo de propósito general ni un modelo de lenguaje: es un lector de líneas especializado en un dominio concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no secuencial en el sentido de LLM) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN clásica: 5 bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una BiLSTM de 3 capas que modela las dependencias secuenciales, y una capa de salida con decodificación CTC (Connectionist Temporal Classification) para alinear las predicciones con la transcripción sin necesidad de segmentación manual por carácter. Es el esquema habitual en herramientas como PyLaia para reconocimiento de escritura manuscrita.

El entrenamiento se realizó desde cero (from scratch) sobre el split Option-B del dataset HHD (`cyttic/hhd-optionb-split`), en la ejecución denominada `lc_hhdonly_n100_s43` con semilla 43. El conjunto de entrenamiento consistió en 100 líneas de 11 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. La mejor época fue la 35, evaluada sobre el 20 % fijo de escritores de desarrollo, sin fase 2. Se aplicó aumento de datos durante el entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. En test (955 líneas, decodificación greedy, entrada con contraste estirado) se obtuvieron CER 0,2248 y WER 0,7377.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea completa mediante OCR.
- Decodificación CTC greedy sobre imágenes de líneas de texto.
- Funcionamiento con entradas normalizadas mediante estiramiento de contraste.
- Entrenamiento robustecido con aumento de datos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo puede transcribir líneas de documentos manuscritos del dominio HHD, aunque su CER de 0,2248 lo hace adecuado solo para prototipos o para evaluar curvas de aprendizaje, no para producción sin revisión humana.
- Investigación sobre eficiencia de datos en OCR: sirve como punto de referencia para estudiar cuánto rendimiento se obtiene con solo 100 líneas de entrenamiento frente a presupuestos mayores.
- Validación de pipelines de OCR: puede integrarse en pruebas comparativas de herramientas PyLaia para medir el impacto del aumento de datos y del número de escritores en el entrenamiento.
- Análisis de degradación por escritor: al estar entrenado con 11 escritores, permite estudiar la generalización a escritores no vistos en el conjunto de test.
- Educación y reproducción de experimentos: el repositorio incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que facilita reproducir y auditar el experimento.
- Benchmarking de arquitecturas CRNN: puede compararse con otras variantes CRNN o con modelos Transformer de OCR en el mismo split HHD Option-B.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2248 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,7377 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor época | 35 | Sobre 20 % fijo de escritores de desarrollo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el modelo es muy ligero y probablemente quepa en cualquier GPU consumer, pero no se ha confirmado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo, aunque no hay datos oficiales.
- Opciones de despliegue: no disponible; al ser un modelo PyLaia/CRNN con pesos safetensors, requeriría un entorno compatible con PyLaia o una implementación propia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (OCR de líneas manuscritas con CRNN sobre HHD Option-B) en la información disponible.

## Limitaciones y advertencias

- CER de 0,2248 y WER de 0,7377 en test: el rendimiento es bajo para uso en producción sin revisión humana.
- Entrenado con solo 100 líneas de 11 escritores, lo que limita severamente la generalización a otros escritores y dominios.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- No se especifican idiomas soportados; el dominio está restringido al dataset HHD.
- No hay información sobre sesgos, alucinaciones (en el sentido de OCR, errores de transcripción) ni restricciones adicionales más allá de la licencia.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos no están realmente disponibles o que el repo está vacío.
- No se dispone de pipeline declarado en Hugging Face, por lo que la integración directa con `transformers` no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s43
- Dataset referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)

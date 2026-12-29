# cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43

## Resumen

`cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el usuario de Hugging Face `cyttic`. Forma parte del experimento `exp44`, cuyo objetivo es validar un metodo de entrenamiento con paginas no etiquetadas sobre un segundo manuscrito hebreo medieval. El modelo fue preentrenado desde cero con 50.000 lineas sinteticas (conjunto local `mt_glyph_c_f0_50k`) y evaluado en fold 0 con semilla 43.

El manuscrito objetivo es la *Mishneh Torah* conservada en la British Library (Londres, Or. 10037, siglo XV, escritura sefardi). Sobre dos paginas de desarrollo (152 lineas) obtiene un CER de 0,2059 y un WER de 0,8303 en decodificacion greedy. La relevancia actual es metodologica: documenta una linea de trabajo reproducible para HTR hebreo con datos sinteticos y evaluacion abierta, con licencia MIT y pesos en safetensors.

El repositorio tiene 5.329.926 parametros segun los metadatos del Hub, un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el manuscrito objetivo es hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC para reconocimiento de lineas de texto manuscrito: capas convolucionales para extraer caracteristicas de la imagen de linea seguida de capas recurrentes que modelan la secuencia y una decodificacion CTC que alinea la salida con las transcripciones sin necesidad de segmentacion por caracter. El repositorio corresponde a la ejecucion `c_f0_pre_s43`: preentrenamiento desde cero, semilla 43, fold 0.

El entrenamiento usa 50.000 lineas sinteticas del conjunto local `mt_glyph_c_f0_50k`, generadas para el experimento. El metodo evaluado en `exp44` es el de paginas no etiquetadas, aplicado a un segundo manuscrito. Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (dirigido por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, CC BY-SA 4.0) y las imagenes de la British Library y la National Library of Israel (proyecto Ktiv). No se documentan en la informacion disponible detalles sobre la composicion del dataset sintetico, el numero total de tokens o pasos, ni si se aplico RLHF o DPO (no aplica habitualmente en HTR).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (transcripcion a caracteres).
- Decodificacion CTC greedy para obtener la secuencia de salida.
- Entrenamiento y evaluacion especificos para escritura hebrea sefardi del siglo XV.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingues ni de vision general fuera del HTR de lineas.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo transcribe lineas de imagenes de la *Mishneh Torah* y otros codices con escritura sefardi, sirviendo como base para pipelines de HTR sobre fondos de la British Library o la National Library of Israel.
- Investigacion en HTR con datos sinteticos: el modelo permite reproducir el experimento `exp44` (preentrenamiento con 50.000 lineas sinteticas y evaluacion en fold 0 con semilla 43) para comparar metodos de paginas no etiquetadas.
- Generacion de transcripciones preliminares para revision humana: con CER 0,2059 y WER 0,8303 en desarrollo, las salidas pueden usarse como borrador que un transcriptor corrige, reduciendo el tiempo de tecleo.
- Construccion de corpus de entrenamiento: las transcripciones del modelo pueden filtrarse y usarse como pseudoetiquetas para ampliar conjuntos de lineas etiquetadas en hebreo.
- Benchmarking de lectores CRNN CTC: el modelo actua como linea base de ~5,3 millones de parametros para comparar arquitecturas y estrategias de aumento de datos en HTR hebreo.
- Evaluacion de tecnicas de aprendizaje semi-supervisado: al estar entrenado con paginas no etiquetadas, sirve para medir el impacto de esa senal frente a modelos entrenados solo con etiquetas.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | 2 paginas de desarrollo, 152 lineas, greedy | 0,2059 |
| WER | 2 paginas de desarrollo, 152 lineas, greedy | 0,8303 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; con 5.329.926 parametros, en precision completa (float32) los pesos ocupan aproximadamente 21 MB, por lo que la inferencia es viable en CPU y en GPU de gama baja.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) y en GPU de datacenter (A100, H100) sin restricciones de memoria.
- Cabe en consumer GPU: si, practicamente en cualquier modelo con al menos 1 GB de VRAM libre para el modelo y los activos de inferencia.
- Opciones de despliegue: los pesos estan en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para HTR de lineas). El despliegue requeriria cargar los pesos con PyTorch y el codigo de definicion del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de HTR hebreo con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Los resultados se miden sobre solo 2 paginas de desarrollo (152 lineas): la generalizacion a otras paginas, manuscritos o escribas no esta establecida.
- El WER de 0,8303 indica una tasa de acierto por palabra baja; no es apto para transcripcion automatica sin revision humana.
- No se especifican los idiomas soportados y el modelo esta especializado en escritura hebrea sefardi; no hay evidencia de rendimiento en otros idiomas o escrituras.
- No se publican las imagenes de lineas ni los conjuntos sinteticos, lo que limita la reproduccion exacta del entrenamiento y la evaluacion.
- La licencia MIT cubre los pesos, pero las transcripciones usadas estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel; hay que revisar los terminos de uso de las imagenes antes de reutilizarlas en produccion.
- Riesgo de alucinacion en HTR: una decodificacion CTC greedy puede producir secuencias plausibles pero incorrectas en pasajes danados o con abreviaturas.
- No hay informacion sobre sesgos conocidos ni sobre el tamano o diversidad del dataset sintetico.
- El repositorio registra 0 descargas y 0 likes y no declara pipeline, lo que sugiere un estado experimental sin validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed43
- Repositorio de transcripciones (HTR School Vienna, 2025): https://github.com/HTR-School-Vienna/2025-hebrew

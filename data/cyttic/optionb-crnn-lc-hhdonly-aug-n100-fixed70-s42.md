# cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-fixed70-s42` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada para leer líneas completas de escritura manuscrita y transcribirlas a texto. La arquitectura sigue el estilo de PyLaia: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`), ejecutado desde cero con semilla 42 y entrenado con solo 100 líneas procedentes de 11 escritores. El interés de la publicación no es el rendimiento absoluto, sino documentar cómo evoluciona el rendimiento con muy pocos datos etiquetados y con un calendario fijo de 70 épocas.

Es relevante ahora porque el repositorio incluye artefactos verificables de la evaluación (predicciones de test, JSON de resultados y registros de entrenamiento), lo que permite auditar la métrica publicada (CER 0,2155 y WER 0,7468 sobre 955 líneas de test) y reproducir el análisis de datos escasos en HTR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + 3 capas BiLSTM, estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; lectura de líneas de imagen de ancho variable) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (soporte de caracteres determinado por el vocabulario de entrenamiento, no documentado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN de reconocimiento de línea: 5 bloques convolucionales extraen características visuales de la imagen de entrada y una pila de 3 BiLSTM modela la secuencia resultante, con decodificación CTC para alinear las etiquetas sin segmentación a nivel de carácter. El diseño sigue la convención de PyLaia, un framework ampliamente utilizado en HTR sobre corpus históricos.

El entrenamiento se realizó desde cero en la partición HHD Option-B, con la ejecución `lc_hhdonly_n100_fixed70_s42` y semilla 42. Se usaron 100 líneas de entrenamiento provenientes de 11 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 42) y un calendario fijo de 70 épocas con selección del modelo final. Los escritores de desarrollo no participaron en el entrenamiento. Se aplicó *data augmentation* durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). La evaluación se llevó a cabo con decodificación greedy y entrada con contraste estirado (*contrast-stretched*) sobre 955 líneas de test.

## Capacidades

- Transcripción de líneas de escritura manuscrita a texto mediante decodificación CTC greedy.
- Reconocimiento a nivel de línea completa, sin necesidad de segmentación previa en palabras o caracteres.
- Robustez básica a variabilidad visual gracias al *augmentation* aplicado en entrenamiento.
- Capacidad de adaptación a vocabularios restringidos del dominio de entrenamiento (corpus HHD).
- No dispone de interfaz de chat, *tool calling*, capacidades multimodales de imagen general ni generación de texto libre: su salida es exclusivamente la secuencia de caracteres transcrita.
- No se han documentado capacidades multilingües ni multiescritura específicas.

## Casos de uso

- Procesamiento de archivos manuscritos históricos: el modelo puede integrarse en pipelines de digitalización de fondos documentales para generar transcripciones automáticas previas a la revisión humana, dentro del dominio del corpus HHD.
- Línea base (*baseline*) en experimentos de aprendizaje con pocos datos: sirve como referencia reproducible (misma arquitectura, semilla y calendario) para comparar estrategias de *augmentation*, preentrenamiento o selección de escritores.
- Evaluación de técnicas de aumento de datos: el *augmentation* está activado y documentado, lo que permite medir su impacto frente a ejecuciones sin aumento sobre exactamente el mismo subconjunto de 100 líneas.
- Investigación sobre curvas de aprendizaje en HTR: los registros de entrenamiento, `results.json` y `test_predictions.tsv` permiten analizar la convergencia y el error por muestra a lo largo del calendario de 70 épocas.
- Filtrado de calidad documental: los CER/WER por línea de `test_predictions.tsv` pueden usarse para identificar páginas o líneas que requieren revisión manual urgente.
- Prototipado de OCR asistido en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU y servir de punto de partida para adaptaciones ligeras a nuevos corpus de escritura.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,2155 | Test (955 líneas) | Greedy, entrada con contraste estirado |
| WER | 0,7468 | Test (955 líneas) | Greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,33 millones de parámetros; menos de 0,1 GB de pesos), contando activaciones de la BiLSTM para líneas de ancho variable.
- GPU recomendadas: no es necesaria GPU; funciona correctamente en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) ofrece margen sobrado.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portátiles, Raspberry Pi con PyTorch).
- Opciones de despliegue: inferencia directa con PyTorch a partir de `model.safetensors`; no hay conversiones publicadas a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas no aplican a un modelo CRNN).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto / tarea | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s42` | 5,33 M | MIT | Lectura de línea manuscrita (HHD Option-B) | CER 0,2155 / WER 0,7468 en 955 líneas de test | Hugging Face |
| Arquitectura PyLaia CRNN genérica (referencia) | no disponible | no disponible | Lectura de línea manuscrita | no disponible | no disponible |
| Otros modelos de la serie `cyttic` con más líneas de entrenamiento | no disponible | MIT (según el repositorio) | Lectura de línea manuscrita | no disponible | Hugging Face |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 11 escritores: el modelo está fuertemente sobreajustado a ese subconjunto y no se espera generalización a escritores, estilos o corpus nuevos.
- El WER de 0,7468 indica que la mayoría de palabras contienen al menos un error; el modelo no es apto para producción sin revisión humana.
- No hay documentación del vocabulario de caracteres ni de los idiomas cubiertos; las transcripciones pueden omitir o confundir símbolos no presentes en el entrenamiento.
- Riesgo elevado de alucinación en el sentido de inserciones o sustituciones de caracteres plausibles en pasajes ambiguos, inherente a la decodificación CTC greedy.
- La métrica se obtuvo con entrada *contrast-stretched* y decodificación greedy; cambiar el preprocesado o usar búsqueda por haz puede alterar significativamente los resultados.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero la falta de datos sobre datos de entrenamiento (procedencia y permisos del corpus HHD) debe verificarse antes de reutilizar el modelo en productos.
- Los pesos están publicados únicamente en `safetensors`; no hay versiones cuantizadas ni exportaciones a formatos de inferencia alternativos.
- El repositorio tiene 0 descargas y 0 *likes*, y el tamaño reportado es de 0,0 GB: conviene comprobar que los artefactos se han subido correctamente antes de depender de ellos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s42
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- PyLaia (framework de referencia de la arquitectura): no disponible en la información proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada

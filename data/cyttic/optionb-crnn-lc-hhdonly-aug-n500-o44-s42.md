# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-o44-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con 5 bloques convolucionales y una BiLSTM de 3 capas, entrenada con pérdida CTC al estilo de PyLaia. El modelo cuenta con aproximadamente 5,33 millones de parámetros y se distribuye en formato safetensors bajo licencia MIT.

El modelo no es un LLM ni un modelo multimodal conversacional: es un reconocedor de líneas de texto manuscrito entrenado desde cero sobre el conjunto de datos HHD (Hispanic Handwriting Dataset) con la partición "Option-B" (`cyttic/hhd-optionb-split`). La ejecución `lc_hhdonly_n500_o44_s42` corresponde a un experimento de curva de aprendizaje con 500 líneas de entrenamiento procedentes de 50 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 44), semilla 42 y sin fase 2. Sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) alcanza un CER de 0,1133 y un WER de 0,4576.

Su relevancia es de carácter experimental: sirve como referencia reproducible para estudiar el efecto del número de escritores y del diseño de la partición en HTR con muy pocos datos etiquetados, con entrenamiento desde cero y sin preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con pérdida CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de secuencias generativas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible en los metadatos; el dataset de origen (HHD) es de escritura hispana |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura combina extractores convolucionales con modelado secuencial recurrente y decodificación CTC. Los 5 bloques convolucionales procesan la imagen de la línea para producir una secuencia de características en el eje temporal, que alimenta una BiLSTM de 3 capas. La salida se entrena con pérdida CTC estándar, siguiendo el esquema de PyLaia, lo que permite alinear imagen y transcripción sin segmentación a nivel de carácter. Los pesos se guardan en `model.safetensors` y el repositorio incluye además `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`), con una curva de aprendizaje de 500 líneas de entrenamiento pertenecientes a 50 escritores seleccionados por subconjuntos anidados (`SUBSET_SEED` 44, semilla 42). El mejor checkpoint corresponde a la época 116 evaluado sobre el 20 % fijo de escritores de desarrollo, y no se aplicó fase 2. Se activó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La evaluación de test se hizo con decodificación greedy y entrada con contraste estirado.

## Capacidades

- Reconocimiento de líneas de texto manuscrito mediante decodificación CTC a nivel de carácter.
- Reconocimiento de escritura fonética híbrida, gracias a las 3 capas de BiLSTM y a la decodificación CTC que permite transcribir secuencias largas de caracteres.
- Funciona correctamente con entradas realzadas por contraste, según el procedimiento de test documentado.
- Robustez limitada a datos de entrenamiento reducidos: 500 líneas de 50 escritores.
- No soporta generación de texto libre, razonamiento, código, matemáticas ni capacidades multimodales fuera del reconocimiento de imagen a texto de líneas.
- No hay soporte documentado de tool calling, agentes o modo thinking.

## Casos de uso

- Investigación en HTR de bajos recursos: reproduce experimentos de curva de aprendizaje con particiones por escritor para estudiar el efecto de la identidad del escritor en la generalización.
- Reconocimiento de líneas manuscritas en textos en español o hispano: al entrenarse sobre HHD, el modelo puede transcribir líneas de escritura hispana mediante decodificación CTC.
- Base para fine-tuning en colecciones propias: al partir de un modelo de 5,3 M de parámetros con licencia MIT, es un punto de partida ligero que puede adaptarse a nuevas colecciones de manuscritos.
- Evaluación de pipelines de preprocesado: permite comparar el impacto del realce de contraste y del aumento de datos en la precisión de transcripción.
- Generación de datos para entrenamiento de modelos mayores: las predicciones CTC del modelo pueden servir como pseudoetiquetas preliminares en procesos de destilación.
- Prototipado de herramientas de digitalización a pequeña escala: modelos CRNN pequeños se despliegan con facilidad en CPU para transcribir líneas en entornos de recursos limitados.

## Benchmarks y rendimiento

Los resultados documentados por el autor sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) son los siguientes:

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1133 |
| WER (Word Error Rate) | 0.4576 |

No se han publicado resultados de benchmarks adicionales con los que comparar en la información disponible. Los datos corresponden a un modelo entrenado con tan solo 500 líneas de entrenamiento, por lo que deben interpretarse en ese contexto.

## Requisitos de hardware

- Inferencia ligera: con 5,33 millones de parámetros, el modelo ocupa del orden de decenas de megabytes en fp32 (el repositorio figura como 0.0 GB), por lo que cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no hay requisitos específicos documentados; cabe en cualquier GPU consumer (RTX 20/30/40, GTX) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Opciones de despliegue: el repositorio solo incluye safetensors; hay que cargar los pesos en un framework de Python (PyTorch) con decodificación CTC implementada. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-o44-s42 | 5.329.926 | CRNN CTRC (5 conv + 3 BiLSTM) | MIT | Hugging Face (safetensors) |
| Otros modelos HTR del mismo autor (variantes CRNN/LC) | no disponible | CRNN CTC (PyLaia) | no disponible | Hugging Face |
| Modelos de referencia tipo CRNN de PyLaia | no disponible | CRNN CTC | no disponible | no disponible |

No se dispone de resultados comparativos de benchmarks en la información proporcionada, por lo que no es posible comparar métricas entre modelos.

## Limitaciones y advertencias

- Alto WER (0.4576) incluso con CER moderado (0.1133): la transcripción por palabra es poco fiable en el conjunto de test documentado.
- Entrenado solo con 500 líneas y 50 escritores: la generalización a escritores no vistos y a dominios distintos está fuertemente limitada.
- No hay documentación sobre sesgos ni sobre cobertura de idiomas; los idiomas soportados figuran como no disponibles en los metadatos, aunque el dataset de origen es de escritura hispana.
- Riesgo de alucinación: aunque el CTC de carácter acota las inserciones, las confusiones entre caracteres similares proprio de HTR y los errores de alineación pueden producir transcripciones incorrectas, especialmente en líneas con caligrafía atípica o baja calidad.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantía alguna de rendimiento en producción.
- No se documentan cuantizaciones ni un pipeline oficial de Hugging Face (campo pipeline no disponible); la integración requiere código propio.
- Repositorio con 0 descargas y 0 likes: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s42
- Conjunto de datos de la partición HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card como `cyttic/hhd-optionb-split`)
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos o demos) relevantes para este modelo.

# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42

## Resumen

optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, handwriting text recognition) basado en una arquitectura CRNN con capa CTC, desarrollado por el usuario cyttic. Concretamente, se trata de una red convolucional recurrente de estilo PyLaia compuesta por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con 5.329.926 parámetros totales. El modelo está entrenado sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) para leer líneas de texto manuscrito.

El modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina en dos fases: una primera fase sobre el 80 % de los escritores de entrenamiento (mejor época 71 evaluada sobre el 20 % restante) y una segunda fase de 71 épocas sobre las 4821 líneas de entrenamiento completas. En test (955 líneas, decodificación greedy con entrada de contraste estirado) alcanza un CER de 0,0620 y un WER de 0,2727, lo que lo sitúa como un modelo especializado y reproducible (semilla 42, run `crnn_wgsaug_hhdft_aug_s42`) para transcripción de líneas manuscritas en el dominio HHD.

Su relevancia es acotada pero clara: es un checkpoint de investigación con licencia CC BY-NC-SA 4.0, sin descargas ni likes registrados, pensado para experimentos de HTR y comparativas de augmentación (augmentation activa en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`) más que para despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificación CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen por línea, no de texto) |
| Tipos de cuantización | no disponible (repo en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea de transcripción de escritura manuscrita sobre el dataset HHD) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas, en la línea de PyLaia: 5 bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de 3 capas que modela la secuencia y una cabeza conectada a decodificación CTC. El modelo tiene 5.329.926 parámetros según los metadatos del Hub. No se dispone de información sobre mecanismos de atención, decodificación especulativa ni otras innovaciones técnicas más allá de la propia arquitectura recurrente-convolucional.

El entrenamiento se realizó sobre el split `cyttic/hhd-optionb-split` con la run `crnn_wgsaug_hhdft_aug_s42` (semilla 42) y parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se empleó un esquema en dos fases: fase 1 con el 80 % de los escritores de entrenamiento, donde la mejor época (71) se seleccionó sobre el 20 % restante de escritores; y fase 2 con 71 épocas sobre el conjunto completo de 4821 líneas de entrenamiento. Laumentación en tiempo de entrenamiento está activada mediante `exp42_pinkas/pinkas_augment.py`. No se documenta el número total de tokens, la composición detallada del dataset ni procesos de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante decodificación CTC.
- Lectura de líneas de imagen manuscrita en el dominio del dataset HHD.
- Decodificación greedy, con resultado conocido sobre entrada de contraste estirado (CER 0,0620, WER 0,2727 en test).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- Capacidades especiales: no disponibles más allá de la tarea de transcripción de líneas (no hay modo visión general, audio ni thinking mode documentados).

## Casos de uso

- Digitalización de archivos históricos: transcripción línea a línea de imágenes escaneadas de manuscritos para construir corpus de texto consultables, aprovechando el entrenamiento específico sobre HHD y el CER de 0,0620 en test.
- Pipeline de HTR en dos etapas: usar el modelo como lector de líneas tras un paso de segmentación de página en documentos manuscritos, dado que opera a nivel de línea y no de página completa.
- Evaluación comparativa de técnicas de augmentación: al estar documentada la augmentación (`pinkas_augment.py`) y la semilla 42, sirve como referencia reproducible en experimentos de HTR frente a otros checkpoints.
- Investigación en modelos de escritura manuscrita: benchmark de arquitecturas CRNN/BiLSTM frente a alternativas transformer en datasets de escritura histórica.
- Generación de datos pseudoetiquetados: usar el modelo para anotar automáticamente líneas manuscritas con un WER del 27,27 % como paso de preetiquetado antes de revisión humana.
- Prototipado académico de sistemas de lectura de documentos: integración en notebooks o scripts de investigación con PyTorch y safetensors para validar una línea base CTC en un corpus propio.
- Análisis de errores por escritor: los artefactos publicados (`test_predictions.tsv`, `results.json`, logs de entrenamiento) permiten auditar predicciones y estudiar sesgos por escritor en el split de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas propias del autor sobre su split de test.

| Métrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,0620 | Test HHD Option-B (955 líneas) | Decodificación greedy, entrada de contraste estirado |
| WER | 0,2727 | Test HHD Option-B (955 líneas) | Decodificación greedy, entrada de contraste estirado |

No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje, que no son aplicables a un modelo HTR de líneas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 5,33 millones de parámetros el peso en FP32 ronda los 21 MB, por lo que la inferencia es extremadamente ligera y cabe en cualquier GPU consumer, incluso en CPU para lotes pequeños.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente, y también GPU de datacenter como A100 o H100 para procesamiento masivo por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de VRAM libres, dado el tamaño reducido del modelo.
- Opciones de despliegue: no se documentan; el repo contiene `model.safetensors` y presupone carga con PyTorch y la librería de PyLaia o código propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa se limita a características estructurales conocidas de la arquitectura.

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42 | 5.329.926 | CRNN (5 conv + BiLSTM 3 capas) + CTC | no disponible (línea de imagen) | cc-by-nc-sa-4.0 | Hub de Hugging Face (0 descargas) |
| Checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | no disponible | CRNN + CTC | no disponible | no disponible | Hub de Hugging Face |
| Otros modelos HTR tipo PyLaia / HTR-Flor | no disponible | CRNN / transformer | no disponible | no disponible | no disponible en esta búsqueda |

No se han encontrado en la información proporcionada modelos comparables con métricas publicadas para contrastar CER/WER.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, además de atribución; no apta para producción comercial sin permiso del autor.
- Riesgo de alucinación y errores de transcripción: el WER en test es de 0,2727, por lo que aproximadamente una de cada cuatro palabras puede ser incorrecta; requiere revisión humana en usos críticos.
- Dominio muy restringido: el modelo está entrenado y evaluado únicamente sobre el split HHD Option-B; su generalización a otras escrituras, idiomas o formatos de documento no está documentada.
- Idiomas no disponibles: no se especifican los idiomas cubiertos por el modelo.
- Entrada de línea, no de página: la inferencia espera imágenes de línea presegmentadas y, según el autor, con contraste estirado; no incluye detección ni segmentación de líneas.
- Sin datos de benchmarks externos ni comparativas: la única evidencia de rendimiento es la reportada por el autor (CER 0,0620, WER 0,2727 sobre 955 líneas de test).
- Repositorio con 0 descargas y 0 likes: no hay señales de uso comunitario ni validación independiente.
- Contexto y cuantizaciones no documentados: no hay información sobre límites de longitud de secuencia ni formatos optimizados para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s42
- Split de datos HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (referenciado en la model card)
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos para este modelo.

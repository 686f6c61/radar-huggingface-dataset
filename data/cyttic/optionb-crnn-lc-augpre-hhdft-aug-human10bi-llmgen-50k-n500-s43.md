# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43

## Resumen

`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43` es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) a nivel de linea, desarrollado por el autor `cyttic` y publicado bajo licencia MIT. No es un modelo de lenguaje: se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, disenada para transcribir imagenes de lineas de texto manuscrito a cadenas de caracteres.

El modelo emplea un diseno al estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas y una capa de decodificacion CTC. Con 5.329.926 parametros, es un modelo compacto pensado para entrenamiento e inferencia en entornos con recursos limitados. Forma parte de un estudio de curvas de aprendizaje (*learning curve*) sobre el split HHD Option-B, en concreto la ejecucion `lc_wgsaug_n500_s43`, centrada en medir el rendimiento con solo 500 lineas de entrenamiento procedentes de 29 escritores.

Su relevancia es metodologica y experimental: cuantifica cuanto puede rendir un CRNN pequeno con un volumen de datos muy reducido (500 lineas) y aumenta la informacion mediante *data augmentation* en tiempo de entrenamiento. El checkpoint parte de un modelo preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y alcanza en test un CER de 0,1022 y un WER de 0,4228 sobre 955 lineas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada por lineas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: una torre convolucional de cinco bloques extrae caracteristicas de la imagen de la linea, una BiLSTM de tres capas modela la secuencia temporal y una capa lineal con decodificacion CTC greedy produce la transcripcion. El modelo sigue el esquema de PyLaia, con pooling en altura para colapsar la dimension vertical y preservar la horizontal. No incorpora mecanismos de atencion ni decodificacion especulativa.

El entrenamiento se realizo sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_wgsaug_n500_s43` con semilla 43. Se usaron 500 lineas de entrenamiento de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 42) y un conjunto de desarrollo fijo del 20 por ciento de escritores. El mejor epoch fue el 44, sin fase 2. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se aplico *augmentation* en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La evaluacion en test se hizo con decodificacion greedy sobre entrada con *contrast stretch*.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion imagen a texto).
- Decodificacion CTC greedy para generar la secuencia de caracteres.
- Entrenado especificamente para el dominio HHD (escritura historica manuscrita).
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.
- No dispone de modo *thinking*, vision general, audio ni otras capacidades fuera del HTR.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas de manuscritos del corpus HHD, adecuado para proyectos de preservacion documental que requieran un CRNN ligero y entrenable con pocos datos.
- Linea base en estudios de curvas de aprendizaje: sirve como referencia reproducible (semilla 43, 500 lineas) para comparar el efecto del volumen de datos en HTR.
- Prototipado rapido en HTR: sus 5,3 millones de parametros permiten iterar y desplegar en CPU o GPU modesta sin infraestructura pesada.
- Investigacion en *data augmentation*: el checkpoint documenta el uso de `pinkas_augment.py`, util para reproducir experimentos de aumento de datos.
- Evaluacion comparativa de arquitecturas CRNN: punto de comparacion para arquitecturas basadas en transformers o attention en HTR con presupuesto de datos bajo.
- Experimentos de ajuste fino con pocos escritores: el modelo parte de un preentrenamiento y puede adaptarse a nuevos conjuntos pequenos de escritores.

## Benchmarks y rendimiento

Resultados en test (955 lineas, decodificacion greedy, entrada con *contrast stretch*):

| Metrica | Valor |
|---|---|
| CER | 0,1022 |
| WER | 0,4228 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo cabe holgadamente en menos de 1 GB en precision completa.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; tambien A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors`; integracion en pipelines PyLaia; exportacion a ONNX no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado con solo 500 lineas de 29 escritores: alta probabilidad de sobreajuste a esos escritores y baja generalizacion a otros estilos.
- WER elevado (0,4228) frente al CER (0,1022), lo que indica errores frecuentes a nivel de palabra pese a caracteres mayoritariamente correctos.
- Dominio restringido a escritura manuscrita del corpus HHD; no es un modelo de lenguaje ni un OCR general.
- Riesgo de alucinacion de caracteres propio de la decodificacion CTC en lineas ambiguas o de baja calidad.
- Idiomas soportados no documentados; probablemente limitado al idioma del corpus de entrenamiento.
- Licencia MIT permite uso comercial, pero el rendimiento con tan pocos datos desaconseja su uso en produccion sin reentrenamiento.
- Sin datos de sesgos ni evaluacion de robustez fuera del split de test.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s43
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k

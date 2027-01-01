# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44`, publicado por el usuario `cyttic`, es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con capa de salida CTC, entrenado para leer texto manuscrito en hebreo procedente del dataset Pinkas. El modelo se ha entrenado desde cero con la semilla 44 sobre un conjunto sintetico propio (`cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k`), con aumento de datos activado durante el entrenamiento.

Se trata de un experimento de la serie "exp42" centrada en lectura de manuscritos historicos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El modelo cuenta con aproximadamente 5,33 millones de parametros y se distribuye en formato `safetensors` bajo licencia MIT.

Su relevancia es acotada: no es un modelo de lenguaje generalista ni un asistente conversacional, sino un modelo especializado de reconocimiento de lineas manuscritas en hebreo que, en las paginas de desarrollo declaradas, obtiene un CER de 0,2327 y un WER de 0,7016 (decodificacion greedy sobre 3 paginas y 108 lineas con estiramiento de contraste). Es util como punto de partida para investigacion en HTR (Handwritten Text Recognition) hebreo, no como modelo de produccion maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no autorregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en hebreo manuscrito del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC orientada a reconocimiento de lineas de texto. El preentrenamiento se realizo desde cero ("pretrain from scratch") con la semilla 44, sin partir de pesos preentrenados de ningun backbone. El entrenamiento incorpora aumento de datos activado mediante el modulo `exp42_pinkas/pinkas_augment.py` del proyecto "Pinkas pilot (exp42)", incluyendo una variante de aumento "A1 rotation fold 1" (rotacion).

El conjunto de entrenamiento es sintetico y propio (`cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k`), generado con caracteristicas "cleanread" y "glyph", que en la nomenclatura del autor apunta a generacion sintetica con glifos de estilo manuscrito y lectura limpia. Las paginas retenidas (held-out) del dataset Pinkas son: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No consta informacion sobre numero total de tokens, ciclo de entrenamiento, funcion de perdida adicional a CTC ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (HTR) sobre lineas o paginas escaneadas del dataset Pinkas.
- Transcripcion linea a linea mediante decodificacion greedy con capa CTC.
- Generacion de predicciones por linea en formato tabular (`dev_predictions.tsv`).
- Soporte de aumento de datos y evaluacion reproducible mediante `results.json` y registros de entrenamiento incluidos en el repo.
- No dispone de tool calling, function calling, razonamiento multi-paso, generacion autoregresiva, vision general ni modo de pensamiento.

## Casos de uso

- Investigacion en HTR hebreo historico: servir como linea base reproducible (semilla 44, datos sinteticos definidos) para comparar mejoras de arquitectura o de aumento de datos sobre el dataset Pinkas.
- Revision de registros manuscritos historicos: transcripcion automatica asistida de lineas de documentos judios antiguos digitalizados, con posterior correccion humana dada la tasa de error actual.
- Generacion de datos sinteticos y control de calidad del pipeline: usar el modelo para validar que el conjunto `heb-pinkasglyph-cleanread-f1k3p-llmgen-50k` produce lecturas coherentes frente a paginas retenidas.
- Pruebas de robustez de preprocesado: comparar el efecto de estiramiento de contraste (contrast-stretched) y rotaciones sobre un mismo modelo CRNN en corpus manuscrito.
- Integracion en herramientas de transcripcion de archivo: como componente de un pipeline mayor que preprocese paginas, recorte lineas y aplique este lector para obtener texto preliminar.
- Estudio de modelos ultraligeros: con 5,3 millones de parametros, es candidato para experimentos de despliegue en entornos con recursos muy limitados o para ejecucion en CPU dentro de servidores de digitalizacion.

## Benchmarks y rendimiento

Solo se han publicado metricas de evaluacion sobre el conjunto de desarrollo del propio autor (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2327 | 3 paginas de desarrollo, 108 lineas, contrast-stretched, greedy |
| WER | 0,7016 | 3 paginas de desarrollo, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parametros los pesos en safetensors ocupan del orden de decenas de megabytes, pero no se indica el tamaño exacto ni el pico de memoria durante el reconocimiento.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para inferencia, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: si, dado el numero de parametros, aunque no se especifica requisito ni se ha validado en la informacion disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de HTR hebreo ni metricas de terceros. Como referencia interna del propio proyecto, las unicas cifras existentes son las del conjunto de desarrollo (CER 0,2327, WER 0,7016).

## Limitaciones y advertencias

- Rendimiento bajo en las paginas de desarrollo: CER 0,2327 y WER 0,7016 implican que aproximadamente una de cada cuatro letras y siete de cada diez palabras son erroneas, lo que exige revision humana en cualquier uso real.
- El entrenamiento se ha realizado con datos sinteticos; el salto de dominio a manuscritos reales no pertenecientes a las paginas retenidas no esta evaluado.
- El alcance idiomatico no esta declarado en los metadatos del Hub ("no disponibles"), por lo que no se garantiza soporte fuera del corpus hebreo de Pinkas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir transcripciones plausibles incorrectas en lineas degradadas o con contraste pobre.
- La licencia MIT permite uso comercial, pero el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), por lo que debe respetarse la atribucion correspondiente.
- Modelo experimental ("Pinkas pilot", semilla 44): sin descargas ni likes en el momento de la ficha, sin garantias de mantenimiento ni de soporte.
- No se especifican requisitos de version de dependencias, preprocesado obligatorio ni formato de entrada esperado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k
- Dataset sintetico asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible (solo referencia bibliografica en la model card)

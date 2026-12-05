# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-s44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`, publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo está entrenado desde cero sobre el *split* Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), dentro de un experimento de curva de aprendizaje denominado `lc_hhdonly_n500_s44`, con semilla 44.

El modelo forma parte de un estudio de curva de aprendizaje: se entrena únicamente con 500 líneas de texto manuscrito procedentes de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`) y se evalúa sobre un conjunto de desarrollo fijo del 20 % de escritores. No hay una segunda fase de entrenamiento. El resultado publicado es un CER de 1.0000 y un WER de 1.0000 sobre el conjunto de test (955 líneas, decodificación greedy, entrada con estiramiento de contraste), lo que indica que el modelo no llega a converger con tan pocos datos.

Es relevante ahora como artefacto de investigación reproducible: documenta un punto concreto de una curva de aprendizaje en HTR y sirve de referencia negativa (rendimiento nulo) para comparar con configuraciones de más datos o más épocas. No es un modelo pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con función de pérdida CTC para alinear secuencias sin segmentación previa a nivel de carácter. Es el esquema habitual en la herramienta PyLaia.

El entrenamiento se realizó desde cero sobre el *split* Option-B del conjunto HHD, con un subconjunto de 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores, `SUBSET_SEED 42`). Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y se seleccionó la mejor época sobre un conjunto de desarrollo fijo del 20 % de escritores. No hubo fase 2 de entrenamiento. La mejor época registrada fue la 1. Los resultados se publican junto con `results.json`, `test_predictions.tsv` y los registros de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC greedy.
- Salida de secuencia de caracteres alineada con la imagen de entrada.
- Aumento de datos integrado en el pipeline de entrenamiento (no en inferencia).
- No dispone de *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües documentadas.
- No incluye modo de razonamiento (*thinking*), visión general ni audio.
- Capacidad efectiva de reconocimiento: nula en la evaluación publicada (CER y WER de 1.0000).

## Casos de uso

- Referencia negativa en estudios de curvas de aprendizaje: sirve para documentar el punto de 500 líneas y 29 escritores en el que un CRNN no converge, y comparar con configuraciones de más datos.
- Reproducibilidad de experimentos HTR: el repositorio incluye `results.json`, `test_predictions.tsv` y registros de entrenamiento, lo que permite replicar el experimento con la misma semilla (44) y el mismo *split*.
- Validación de pipelines de evaluación: útil para comprobar que un *harness* de evaluación CTC calcula CER y WER correctamente cuando el modelo predice vacío o incorrecto.
- Estudio del efecto del aumento de datos: al estar entrenado con `pinkas_augment.py`, permite aislar la contribución del aumento frente a configuraciones sin aumento.
- Docencia sobre arquitecturas CRNN-CTC: el modelo es pequeño (5,3 M de parámetros) y cabe en cualquier equipo, lo que facilita su uso en entornos formativos para inspeccionar pesos y activaciones.
- Análisis de sensibilidad al número de escritores: al usar subconjuntos anidados de escritores, permite estudiar cómo varía el rendimiento con la diversidad de estilos de escritura.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 1.0000 | Test HHD Option-B (955 lineas) | Greedy |
| WER | 1.0000 | Test HHD Option-B (955 lineas) | Greedy |

No se han publicado comparaciones con otros modelos en la información disponible. Los valores de CER y WER de 1.0000 indican que el modelo no acierta ningún carácter ni palabra en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en safetensors (5,3 M de parámetros, aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; también es viable en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en portátiles sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no hay variantes GGUF ni integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-s44 | 5,3 M | no disponible | 1.0000 | MIT | Hugging Face |
| Otros modelos CRNN-CTC de PyLaia | no disponible | no disponible | no disponible | variable | no disponible |
| Modelos HTR transformer (p. ej. TrOCR) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Rendimiento nulo en la evaluación publicada: CER y WER de 1.0000 sobre 955 líneas de test.
- Entrenado con solo 500 líneas de 29 escritores; la mejor época fue la 1, lo que sugiere falta de datos o de convergencia.
- No hay información sobre sesgos por estilo de escritura, idioma o alfabeto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la decodificación CTC puede producir secuencias espurias.
- Licencia MIT: permite uso comercial, pero el rendimiento documentado desaconseja cualquier uso en producción.
- Sin variantes cuantizadas ni pipelines de despliegue documentados.
- No hay información sobre el conjunto de caracteres ni el idioma del corpus HHD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-s44
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorio de aumento de datos referenciado en la model card: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL)
- PyLaia (framework de referencia): no se proporciona URL en la información disponible

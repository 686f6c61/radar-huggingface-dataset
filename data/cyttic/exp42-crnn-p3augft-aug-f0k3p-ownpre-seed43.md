# cyttic/exp42-crnn-p3augft-aug-f0k3p-ownpre-seed43

## Resumen

`exp42-crnn-p3augft-aug-f0k3p-ownpre-seed43` es un modelo de reconocimiento optico de caracteres manuscritos (HTR) desarrollado por el usuario `cyttic` en el marco experimental "Pinkas pilot (exp42)". Se trata de un lector CRNN con CTC (red convolucional recurrente con Connectionist Temporal Classification) entrenado sobre lineas manuscritas del corpus Pinkas, un conjunto de registros historicos manuscritos publicado en Zenodo en 2019.

El modelo parte de un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43`, con semilla 43, y se entrena sobre 108 lineas reales de 3 paginas de adaptacion. Incluye augmentation durante el entrenamiento (rotacion A1 con fold 0) y reserva 6 paginas como conjunto de validacion. Sobre el conjunto dev (108 lineas, contraste estirado, decodificacion greedy) obtiene CER 0.1481 y WER 0.4843.

Es relevante porque documenta un flujo completo, reproducible y de licencia MIT para transcripcion de manuscritos historicos con un modelo pequeno (5,33 M de parametros), desplegable en cualquier GPU convencional o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con salida CTC: un extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza de clasificacion a nivel de caracter, entrenada con la funcion de perdida CTC para transcribir lineas sin segmentacion previa a nivel de caracter. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43` con semilla 43, seguido de una fase de entrenamiento sobre 108 lineas reales procedentes de 3 paginas de adaptacion del corpus Pinkas.

El entrenamiento utiliza augmentation activado (`exp42_pinkas/pinkas_augment.py`), con rotacion A1 y fold 0. Las paginas dejadas fuera para evaluacion son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se detalla el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF/DPO (no aplicable en un modelo CTC).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea sobre el dominio Pinkas (registros manuscritos historicos).
- Decodificacion CTC greedy para la generacion de transcripciones.
- Alineacion implicita caracter a imagen sin requerir segmentacion manual.
- Evaluada en terminos de CER (error a nivel de caracter) y WER (error a nivel de palabra).
- Especifica al dominio del corpus Pinkas; no se documentan capacidades genericas fuera de ese conjunto de datos.

## Casos de uso

- Transcripcion de registros manuscritos historicos del corpus Pinkas: el modelo convierte lineas de imagen en texto con las metricas CER y WER documentadas, permitiendo digitalizar archivos historicos sin transcripcion manual.
- Procesado en lote de colecciones documentales: al ser un modelo de 5,33 M de parametros, se puede ejecutar en CPU o GPU de consumo para pasar paginas completas segmentadas por lineas en pipelines de digitalizacion.
- Investigacion en HTR (Handwritten Text Recognition): sirve como linea base reproducible por la semilla (43), el checkpoint de origen y los ficheros `dev_predictions.tsv` y `results.json`.
- Comparacion de tecnicas de augmentation: el modelo documenta el efecto de la rotacion A1 (fold 0) y el ajuste fino sobre 108 lineas reales, util para estudiar adaptacion de dominio en HTR.
- Integracion en un flujo de validacion humano: las predicciones (`dev_predictions.tsv`) y los errores CER/WER permiten identificar lineas con mayor riesgo y priorizar su revision.
- Portafolio de modelos pequenos para despliegue en entornos con recursos limitados: al no requerir GPU dedicada, encaja en entornos embebidos o servidores de bajo coste.

## Benchmarks y rendimiento

Resultados sobre el conjunto dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0.1481 |
| WER | 0.4843 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) al no tratarse de un modelo generativo de texto.

## Requisitos de hardware

- 5,33 M de parametros: el peso en `safetensors` ocupa el orden de decenas de MB (repo reportado 0.0 GB en el Hub; no se especifica el tamano exacto).
- Cabe con holgura en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso integradas) y en CPU.
- No se documentan cuantizaciones alternativas (no disponible); el despliegue se basa en `safetensors`.
- Opciones de despliegue: inferencia directa con PyTorch/transformers sobre los pesos safetensors; el pipeline y el codigo de inferencia no estan publicados en el Hub (pipeline: no disponible). No se reporta soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k3p-ownpre-seed43 | 5,33 M | no aplica | CER 0.1481 / WER 0.4843 en dev Pinkas | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43 | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint de origen) |
| Otros modelos HTR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas frente a alternativas genericas de HTR en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de dominio: entrenado sobre lineas del corpus Pinkas; su rendimiento fuera de ese tipo de documentos no esta garantizado.
- WER alto (0.4843) frente al CER moderado (0.1481): los errores a nivel de palabra son considerables, por lo que la transcripcion requiere revision humana para uso final.
- Conjunto de evaluacion pequeno (3 paginas, 108 lineas) y filtrado (contraste estirado, decodificacion greedy): los resultados pueden no ser representativos de otras condiciones de imagen.
- No se documenta el comportamiento de idioma ni de sesgos; los datos son manuscritos historicos.
- Licencia MIT en el modelo, pero los datos fuente (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que se debe atribuir en derivados.
- El pipeline y el codigo de preprocesamiento/augmentation no estan en el Hub; reproducir la inferencia puede requerir acceder al repositorio experimental del autor.
- Riesgo de alucinacion: al ser un modelo discriminativo con salida de caracteres CTC, no genera texto libre, pero puede producir transcripciones incorrectas inadvertidas en lineas con calidad de imagen pobre.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-ownpre-seed43
- Checkpoint de origen: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed43
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3499424 (referencia citada como "Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0)"; URL exacta no proporcionada en la informacion)

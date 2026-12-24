# cyttic/exp42-crnn-real-f0k3p-seed44

## Resumen

El modelo `exp42-crnn-real-f0k3p-seed44`, publicado por el usuario cyttic en Hugging Face, es un lector basado en red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado para reconocimiento de texto manuscrito sobre lineas de documentos historicos del conjunto de datos Pinkas. Forma parte del experimento o piloto denominado `exp42`, en concreto la ejecucion `crnn_f0k3p_real_s44` con semilla 44, y ha sido entrenado desde cero (finetune from scratch) sobre 108 lineas reales de Pinkas procedentes de 3 paginas adaptadas.

El modelo tiene 5.329.926 parametros, se distribuye en formato safetensors y se publica bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial. Su relevancia es acotada: se trata de un artefacto de investigacion concreto, con 0 descargas y 0 likes en el momento de la consulta, orientado a validar una arquitectura CRNN+CTC en un dominio muy especifico (manuscritos hebraicos historicos del dataset Pinkas).

Los resultados publicados en la model card reportan, sobre 3 paginas de validacion (108 lineas, con contraste estirado y decodificacion greedy) un CER de 0,3546 y un WER de 0,8134, lo que refleja un rendimiento propio de un experimento exploratorio mas que de un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre documentos manuscritos del corpus Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con capa de salida CTC, un diseno habitual para reconocimiento de texto en imagenes (OCR/HWR), especialmente para lineas de escritura manuscrita. La combinacion de capas convolucionales para extraccion de caracteristicas visuales, capas recurrentes para modelar la secuencia y la funcion de perdida CTC permite alinear secuencias de longitud variable sin necesidad de segmentacion a nivel de caracter. Se proporcionan 5.329.926 parametros totales, un tamano propio de un modelo ligero orientado a lectura de lineas.

El entrenamiento se ha realizado desde cero (finetune from scratch) con la semilla 44 sobre 108 lineas reales del corpus Pinkas de 3 paginas adaptadas, sin aumento de datos durante el entrenamiento (train-time augmentation: off). Se usa un esquema de validacion por pliegue de rotacion A1 (fold 0), con paginas reservadas para evaluacion: pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de documentos historicos (OCR/HWR) mediante CRNN + CTC.
- Decodificacion greedy de secuencias de caracteres a partir de imagenes de linea.
- Procesamiento de imagenes con contraste estirado (contrast-stretched), segun la evaluacion reportada.
- No se han documentado capacidades de generacion de texto, razonamiento, codigo, matematicas o vision general mas alla del reconocimiento de texto.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Reconocimiento de lineas en corpus historicos de investigacion: el modelo puede aplicarse a la transcripcion asistida de lineas manuscritas procedentes del dataset Pinkas, sirviendo como linea base reproducible para comparar arquitecturas CRNN frente a otros enfoques en un dominio concreto.
- Prototipado academico de OCR/HWR: sirve como punto de partida para experimentos de reconocimiento de lineas con CTC, dado su tamano reducido (5,3 millones de parametros) y su codigo/registros publicados (results.json, dev_predictions.tsv, train log).
- Analisis de errores en reconocimiento de manuscritos: las predicciones de validacion publicadas (dev_predictions.tsv) permiten estudiar patrones de confusion del modelo y guiar mejoras de arquitectura o preprocesado.
- Evaluacion de tecnicas de preprocesado de imagen: el modelo ha sido evaluado con imagenes contrast-stretched, por lo que puede utilizarse para medir el impacto de variantes de preprocesado en CER y WER.
- Reproduccion de experimentos con control de semilla: al estar etiquetado con semilla 44 y pliegue de rotacion concreto, es util para estudios de reproducibilidad en investigacion de HWR.
- Pedagogia y formacion en vision por computador: su tamano pequeno permite ejecutarlo y estudiarlo en entornos educativos para explicar el funcionamiento de CRNN + CTC en reconocimiento de secuencias visuales.
- No se recomienda su uso en produccion de atencion al cliente, generacion de codigo ni tareas generales de lenguaje, ya que sus capacidades documentadas se limitan al reconocimiento de lineas manuscritas y su rendimiento es propio de un experimento exploratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion (3 paginas, 108 lineas, contrast-stretched, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3546 |
| WER (Word Error Rate) | 0,8134 |
| Lineas de validacion | 108 |
| Paginas de validacion | 3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no corresponde a la categoria de modelo a la que esos benchmarks aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros, el peso en punto flotante de 32 bits rondaria los 21 MB y en 16 bits unos 11 MB, ademas del espacio para activaciones de la CRNN.
- GPU recomendadas: no disponibles; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso es ejecutable en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos cientos de megabytes de VRAM libres, aunque el dato no se especifica en la informacion proporcionada.
- Opciones de despliegue: no documentadas para este modelo concreto; al ser safetensors, requeriria cargarlo con el codigo o frameworks propios del pipeline CRNN. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (estos entornos no son habituales para CRNN+CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (lectores CRNN+CTC sobre el dataset Pinkas) ni resultados de referencia con los que contrastar el CER de 0,3546 y el WER de 0,8134.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia, con atribucion.
- Corpus y dominio muy restringidos: entrenado sobre 108 lineas reales de 3 paginas adaptadas del dataset Pinkas; la generalizacion a otros documentos o escrituras no esta validada.
- Rendimiento bajo en validacion: CER de 0,3546 y WER de 0,8134, propios de un experimento exploratorio, no aptos para produccion.
- Decodificacion greedy y evaluacion sobre imagenes contrast-stretched: el rendimiento puede variar con otras condiciones de imagen o decodificacion.
- Riesgo de sobreajuste: sin aumento de datos en entrenamiento y con un conjunto de entrenamiento muy pequeno (108 lineas).
- Idiomas soportados no documentados; no se puede asumir transferencia a otros idiomas o alfabetos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de transcripciones incorrectas sistematicas en texto manuscrito.
- Ausencia de soporte documentado para despliegue estandar (vLLM, Ollama, etc.), lo que complica su integracion en pipelines convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/ (referencia proporcionada como "The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0)"; no se incluye URL directa en la informacion disponible)

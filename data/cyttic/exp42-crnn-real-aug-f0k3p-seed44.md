# cyttic/exp42-crnn-real-aug-f0k3p-seed44

## Resumen

`exp42-crnn-real-aug-f0k3p-seed44` es un modelo CRNN (red neuronal convolucional recurrente) con decodificacion CTC para reconocimiento de texto manuscrito (OCR/HWR) en documentos historicos del dataset Pinkas. Lo publica el usuario `cyttic` en Hugging Face como parte del piloto experimental `exp42`, y corresponde a la ejecucion `crnn_f0k3p_real_aug_s44` entrenada desde cero con semilla 44.

El problema que aborda es el reconocimiento de lineas manuscritas en documentos manuscritos historicos (hebreo sefardi, segun la naturaleza del dataset Pinkas), con datos limitados: el entrenamiento se realizo con 108 lineas reales procedentes de 3 paginas adaptadas y aumentacion de datos activada en tiempo de entrenamiento. El modelo reporta en su conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) un CER de 0.2293 y un WER de 0.6432, lo que lo situa como una linea base experimental, no como un modelo listo para produccion.

Su relevancia es acotada: se trata de un artefacto de investigacion con 5.329.926 parametros, 0 descargas y 0 likes en el Hub, sin pipeline declarado ni idiomas especificados. Resulta util como referencia reproducible de un pipeline CRNN+CTC con aumento de datos para un corpus manuscrito de bajo recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (convolucional + recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es el dataset Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de CRNN: extractor convolucional de caracteristicas sobre la imagen de la linea de texto, seguido de capas recurrentes y una cabeza de salida entrenada con la funcion de perdida CTC, que permite alinear secuencias sin segmentacion a nivel de caracter. La decodificacion empleada en la evaluacion es greedy.

El entrenamiento se realizo desde cero (`finetune from scratch`) sobre 108 lineas reales de 3 paginas adaptadas del dataset Pinkas, con semilla 44 y aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, variante A1 con plegado de rotacion 0). Las paginas reservadas para evaluacion son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se informa del numero de tokens, de la composicion del dataset ni de fases de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en imagenes de documentos historicos (dataset Pinkas).
- Transcripcion con decodificacion CTC greedy a partir de la salida del modelo.
- Entrenamiento con aumento de datos (rotacion y transformaciones de imagen) para mejorar la robustez con pocas muestras.
- Evaluacion reproducible mediante CER y WER sobre paginas de desarrollo con estirado de contraste.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking ni capacidades de audio.
- No se declara soporte multilingue explicito ni idiomas en los metadatos del Hub.

## Casos de uso

- Digitalizacion de libros manuscritos historicos: el modelo transcribe lineas de paginas del dataset Pinkas, lo que permite generar transcripciones preliminares de fondos documentales para su posterior revision humana.
- Investigacion en OCR manuscrito de bajo recurso: sirve como linea base reproducible (semilla 44, configuracion `crnn_f0k3p_real_aug`) para comparar el efecto del aumento de datos frente a entrenamientos sin aumento.
- Generacion de datos de entrenamiento preliminares: las predicciones CTC sobre paginas no vistas pueden emplearse como pseudoetiquetas para entrenar o validar modelos mayores, siempre tras filtrado por confianza.
- Indexacion y busqueda en archivos historicos: la transcripcion automatica de lineas permite construir indices de texto aproximados para recuperacion documental, aceptando el WER elevado como coste de la primera pasada.
- Validacion de pipelines de preprocesado: el modelo permite medir el impacto de tecnicas como el estirado de contraste en el CER, ya que la evaluacion se realiza con ese preprocesado.
- Analisis de dominio lingüistico e historico: investigadores pueden analizar la distribucion de errores por linea (fichero `dev_predictions.tsv`) para estudiar las dificultades de la escritura manuscrita del corpus Pinkas.
- Prototipado de transcripcion asistida: integrar el modelo en una interfaz de correccion donde el revisor humano enmienda las predicciones, dado que el CER de 0.2293 no permite uso sin supervision.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2293 | Desarrollo: 3 paginas, 108 lineas, estirado de contraste, greedy |
| WER | 0.6432 | Desarrollo: 3 paginas, 108 lineas, estirado de contraste, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y estos no aplican a un modelo de reconocimiento de texto en imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parametros, en precision completa (FP32) el peso ocupa aproximadamente 21 MB, mas las activaciones del extractor convolucional, que dependen de la altura de la imagen de linea. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con al menos 2-4 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 o GPUs integradas con soporte CUDA si se ajusta el tamano de lote.
- Opciones de despliegue: no se documentan (vLLM, TGI, Ollama o llama.cpp no son aplicables de forma estandar a un CRNN con safetensors; seria necesario un servidor de inferencia propio con PyTorch).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k3p-seed44 | 5.329.926 | no disponible | CER 0.2293, WER 0.6432 en dev (108 lineas) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| Modelos CRNN+CTC clasicos (p. ej. CRNN de Shi et al.) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros runs exp42 de cyttic | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas del mismo corpus o tarea.

## Limitaciones y advertencias

- El modelo se entrena con solo 108 lineas reales de 3 paginas, por lo que su generalizacion fuera de las paginas de desarrollo es muy limitada.
- El WER de 0.6432 y el CER de 0.2293 en desarrollo indican un rendimiento insuficiente para uso sin revision humana.
- Las metricas se obtienen sobre paginas reservadas del mismo corpus Pinkas con estirado de contraste y decodificacion greedy; no hay evaluacion en otros dominios ni idiomas.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; el material derivado debe compartirse con la misma licencia y con atribucion.
- No se declara sesgo de generacion (no es un modelo generativo) ni el riesgo de alucinacion tipico de LLM, pero si existe riesgo de transcripciones incorrectas silenciosas en lineas degradadas.
- Ausencia de pipeline declarado en el Hub: no se puede consumir con la API estandar de inferencia sin adaptacion.
- No se documentan versiones cuantizadas ni formatos GGUF/ONNX, lo que dificulta el despliegue fuera de PyTorch.
- Los datos de entrenamiento provienen del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0); conviene verificar los terminos de reutilizacion en uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0 (referencia citada en la model card; sin URL directa en la informacion proporcionada)

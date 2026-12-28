# cyttic/exp42-crnn-real-aug-f0k6p

## Resumen

`exp42-crnn-real-aug-f0k6p` es un checkpoint experimental publicado por el usuario `cyttic` en Hugging Face. Según su model card, corresponde al run `crnn_f0k6p_real_aug_s42` del proyecto "Pinkas pilot (exp42)" y consiste en un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado desde cero (fine-tuning from scratch) con semilla 42 sobre 190 lineas reales procedentes del dataset Pinkas.

El modelo resuelve reconocimiento de texto sobre imagenes de documentos historicos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El entrenamiento incorpora aumento de datos en tiempo de entrenamiento (train-time augmentation) mediante el script `exp42_pinkas/pinkas_augment.py`, con la variante A1 de rotacion y plegado 0. Se evalua sobre 6 paginas retenidas y reporta, en 3 paginas de desarrollo (108 lineas, contraste estirado y decodificacion greedy), un CER de 0,1797 y un WER de 0,5471.

Es relevante porque ejemplifica un pipeline OCR especializado en patrimonio documental con licencia permisiva MIT, aunque se trata de un artefacto de investigacion con metricas todavia altas de error y sin datos publicados sobre arquitectura interna, contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; detalle de capas no disponible |
| Parametros totales | 5.329.926 (metadatos Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision a secuencia, no LLM) |
| Tipos de cuantizacion | no disponible; pesos en safetensors |
| Idiomas soportados | no disponibles en metadatos; el dataset Pinkas contiene texto manuscrito historico |
| Licencia | MIT (modelo); dataset Pinkas bajo CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "crnn CTC reader", es decir, una CRNN que procesa imagenes de lineas de texto y emite una secuencia de caracteres mediante CTC. El run se denomina `crnn_f0k6p_real_aug_s42`, con finetune from scratch, semilla 42 y 190 lineas reales de Pinkas correspondientes a 6 paginas adaptadas. No se detalla en la informacion disponible el numero de capas convolucionales, el tipo de capa recurrente (LSTM, GRU u otra), el vocabulario de salida ni el tamano de entrada.

El entrenamiento uso aumento de datos en tiempo de entrenamiento (A1: rotacion con plegado 0) definido en `exp42_pinkas/pinkas_augment.py`. Las paginas retenidas son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. La evaluacion reportada se realizo sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy. No consta informacion sobre RLHF, DPO u otras tecnicas de alineacion, ni sobre el volumen exacto de tokens o imagenes de entrenamiento.

## Capacidades

- Reconocimiento de texto en imagenes de lineas manuscritas del dataset Pinkas (OCR offline).
- Decodificacion sequencial caracter a caracter mediante CTC con estrategia greedy.
- Inferencia sobre recortes de linea aislados; no se documenta deteccion de lineas ni segmentacion de pagina.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni modelo de lenguaje generativo.
- No se documenta modo de pensamiento ni modalidades de audio o vision general (solo OCR sobre imagenes de linea).

## Casos de uso

- Transcripcion de registros historicos del Pinkas: el modelo puede procesar recortes de linea de las paginas escaneadas y producir transcripciones preliminares que un paleografo revisa manualmente, dado el CER de 0,1797 reportado.
- Preetiquetado para anotacion humana: util para generar transcripciones iniciales en corpus historicos y reducir el trabajo de anotacion, siempre con revision posterior por el WER de 0,5471.
- Experimentacion con aumento de datos en OCR historico: el script `pinkas_augment.py` permite reproducir el pipeline de entrenamiento con rotaciones y ajustes de contraste para comparar configuraciones.
- Linea base de investigacion en CRNN+CTC: sirve como punto de partida reproducible (semilla 42) para evaluar mejoras de arquitectura o datos sobre el mismo conjunto de paginas retenidas.
- Evaluacion comparativa de modelos OCR: las predicciones almacenadas en `dev_predictions.tsv` permiten reproducir el calculo de CER y WER frente a otros lectores.
- Integracion en un pipeline de digitalizacion documental offline: al pesar en safetensors y no requerir servicios externos, puede ejecutarse en un entorno local para preprocesar lotes de imagenes de linea.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1797 |
| WER | 0,5471 |

No se han publicado resultados de benchmarks adicionales (comparativas con otros modelos, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros en safetensors, el modelo es pequeno y cabe en memoria de CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente por el tamano del modelo.
- Cabe en GPU consumer y tambien en CPU; no se reportan requisitos minimos.
- Opciones de despliegue: no se documentan (no hay conversion a GGUF, ONNX ni soporte en vLLM, llama.cpp u Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no disponible.

## Limitaciones y advertencias

- Calidad limitada: CER de 0,1797 y WER de 0,5471 sobre 108 lineas de desarrollo, lo que implica errores frecuentes por palabra.
- Entrenamiento con solo 190 lineas reales de 6 paginas, por lo que la generalizacion a otras colecciones o estilos de escritura es incierta.
- No se documentan idiomas soportados ni el vocabulario de caracteres, lo que dificulta evaluar su aplicabilidad fuera del dataset Pinkas.
- No se documenta deteccion ni segmentacion de lineas; requiere entrada pre-recortada.
- Riesgo de sobreajuste a los ajustes de preprocesado del desarrollo (contraste estirado), segun la propia model card.
- Licencia MIT para el modelo, pero el dataset Pinkas esta bajo CC-BY-4.0, lo que exige atribucion si se redistribuye o entrena con el.
- Es un experimento ("pilot", "exp42", "from scratch", semilla 42) sin documentacion de produccion, sin pipeline y sin descargas ni likes en el Hub.
- No hay informacion sobre sesgos, evaluacion independiente, ni disponibilidad de resultados.json fuera del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k6p
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Archivos citados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento y script `exp42_pinkas/pinkas_augment.py`; no se proporcionan enlaces externos adicionales.

# cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p

## Resumen
`exp42-crnn-p3augft-aug-unlabself-f2k3p` es un modelo OCR de reconocimiento de texto manuscrito en linea (line-level) desarrollado por el usuario `cyttic` en el seno del proyecto o experimento "exp42 / Pinkas pilot". Se trata de un lector configurado como CRNN con entrenamiento CTC, afinado (fine-tune) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k` con semilla 42, para reconocer lineas manuscritas del dataset Pinkas.

El modelo cuenta con aproximadamente 5,33 millones de parametros y se distribuye en formato `safetensors` bajo licencia MIT. Su relevancia es limitada fuera del contexto de investigacion para el que fue creado: es una iteracion experimental de un pipeline OCR sobre escritura manuscrita historica, no un modelo de proposito general.

No resuelve tareas de generacion de texto libre, razonamiento ni agente; su uso previsto es el reconocimiento automatico de texto manuscrito en lineas de imagen y su evaluacion mediante CER/WER. La model card reporta un CER de 0,1431 y un WER de 0,4604 sobre tres paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de lineas, no LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible en los metadatos; la tarea es reconocimiento de escritura manuscrita del dataset Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN con decodificacion CTC, orientada a reconocimiento de lineas de texto manuscrito. Hereda los pesos del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k` y se afina sobre datos adicionales del corpus Pinkas.

El ajuste se realizo con la semilla 42 y el identificador de ejecucion `both_f2_s42`. El conjunto de entrenamiento combino 83 lineas reales procedentes de 3 paginas de adaptacion del corpus Pinkas con 121 lineas de otras paginas cuyas etiquetas fueron generadas por el modelo de 3 paginas (sin transcripciones humanas). La augmentation de entrenamiento esta activada mediante `exp42_pinkas/pinkas_augment.py`, con rotacion A1 y fold 2. Las paginas reservadas para validacion son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`.

## Capacidades
- Reconocimiento de texto manuscrito por linea mediante CRNN + CTC.
- Generacion de transcripciones en formato secuencia a partir de imagenes de linea.
- Entrenamiento con datos parcialmente autoetiquetados (pseudolabels generadas por un modelo previo).
- Evaluacion con CER y WER (reportados en `results.json` y `dev_predictions.tsv`).
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni uso como agente.
- Capacidades multilingues: no documentadas.
- Capacidades multimodales: solo vision (imagen a texto) en el dominio restringido del corpus Pinkas.

## Casos de uso
- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas manuscritas en imagenes para alimentar repositorios textuales o pipelines de investigacion en paleografia. Su CER de 0,1431 en dev lo hace util como primer paso de transcripcion asistida, no como sustituto de transcripcion humana.
- Investigacion en OCR manuscrito: permite reproducir y comparar experimentos de fine-tuning con datos pseudoetiquetados (121 lineas autoetiquetadas) frente a entrenamiento solo supervisado.
- Generacion de etiquetas debiles a escala: al funcionar con lineas sin transcripcion previa, puede usarse para preetiquetar nuevas paginas del corpus y alimentar iteraciones futuras del modelo.
- Benchmark interno de modelos CRNN CTC: sirve como checkpoint de referencia en una linea base de experimentos (exp42) para medir el efecto de la augmentation y del self-training.
- Prototipado de sistemas de lectura de libros manuscritos con ventanas de linea: el modelo acepta imagenes de linea individuales y devuelve una cadena, apropiado para integraciones ligeras en scripts de preprocessing.
- Analisis de errores y postprocesado de OCR: `dev_predictions.tsv` permite comparar hipotesis y gold para identificar patrones de confusion (particularmente con WER 0,4604, alto respecto al CER).

## Benchmarks y rendimiento
La model card reporta metricas de validacion sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1431 |
| WER (dev) | 0,4604 |
| Lineas de evaluacion | 108 |
| Paginas de evaluacion | 3 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita, pero con 5,33 millones de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer (incluso integrada). En FP32 los pesos ocupan aproximadamente 21 MB; en FP16, unos 11 MB.
- GPU recomendadas: ninguna especifica; cualquier GPU con al menos 1-2 GB de memoria libre es suficiente para inferencia por lineas.
- Cabe en consumer GPU: si, en practicamente cualquier modelo (GTX 1060 o superior, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: no se documentan (no hay indicacion de vLLM, llama.cpp, Ollama ni TGI; por la arquitectura CRNN CTC, lo habitual seria ejecutar el modelo en PyTorch/TorchScript o exportar a ONNX). No disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-unlabself-f2k3p | 5,33 M | no aplica (OCR por linea) | CER 0,1431; WER 0,4604 | MIT | Hugging Face (`cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p`) |
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Modelos OCR manuscrito tipo Kraken / Calamari / TrOCR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas con modelos externos en la informacion proporcionada.

## Limitaciones y advertencias
- WER de 0,4604 frente a CER de 0,1431: el error a nivel de palabra es muy alto, lo que limita el uso directo en produccion sin revision humana.
- Entrenamiento con etiquetas generadas por el propio modelo anterior (121 lineas sin transcripcion): riesgo de propagacion de errores y sesgo hacia los patrones del modelo generador.
- Dominio muy restringido: el corpus Pinkas y sus condiciones de adquisicion; no hay evidencia de generalizacion a otras manos, idiomas, idiomas de escritura o resoluciones.
- Las metricas de dev se obtuvieron con las paginas de validacion declaradas y con contraste estirado y decodificacion greedy; no se reportan variaciones LangChain ni resultados en test independiente.
- No hay informacion sobre sesgos ni sobre idiomas soportados; el modelo no debe asumirse multilingue.
- Licencia MIT: permite uso comercial y derivados, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que en redistribucion de resultados derivados del mismo debe mantenerse la atribucion correspondiente.
- El repositorio indica un tamano de 0.0 GB y 0 descargas; es un artefacto de investigacion de uso muy especifico y puede no incluir documentacion suficiente para despliegues autonomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0). Enlace directo a Zenodo no disponible en la informacion proporcionada.
- Paper / blog / demo del modelo: no disponible en la informacion proporcionada.

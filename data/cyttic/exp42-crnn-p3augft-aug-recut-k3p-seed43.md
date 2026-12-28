# cyttic/exp42-crnn-p3augft-aug-recut-k3p-seed43

## Resumen

El modelo `exp42-crnn-p3augft-aug-recut-k3p-seed43`, desarrollado por el usuario cyttic, es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con cabecera CTC, orientado al reconocimiento de texto manuscrito historico en lineas del dataset Pinkas. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43`, ejecutado con semilla 43 sobre 83 lineas reales de Pinkas procedentes de 3 paginas de adaptacion.

El modelo cuenta con 5.329.926 parametros y se distribuye en formato `safetensors` bajo licencia MIT. No es un modelo de lenguaje generativo, sino un reconocedor de lineas de texto entrenado especificamente para el dominio Pinkas, por lo que su relevancia es acotada a proyectos de transcripcion de manuscritos historicos y a la reproducibilidad de experimentos de OCR.

En la particion de desarrollo declarada por el autor (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy) obtiene un CER de 0,1732 y un WER de 0,5270, lo que indica un rendimiento moderado con margen claro de mejora, especialmente en errores a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN, es decir, una red convolucional que extrae caracteristicas visuales de la imagen de la linea seguida de una capa recurrente y una cabecera CTC que produce la secuencia de caracteres sin necesidad de segmentacion previa a nivel de caracter. El modelo no emplea mecanismos de atencion transformer ni decodificacion especulativa; la decodificacion utilizada en la evaluacion es greedy sobre las salidas CTC.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43` y se ajusta en dos etapas con 83 lineas reales de 3 paginas de adaptacion del corpus Pinkas, semilla 43, denominacion de ejecucion `new_k3p_ft_s43`. Se aplica aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas individuales (OCR de lineas).
- Decodificacion CTC greedy de secuencias de caracteres sin segmentacion explicita.
- Robustez parcial a variaciones visuales gracias al aumento de datos aplicado durante el ajuste.
- Especializacion en el dominio del corpus Pinkas (manuscritos historicos).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni multimodalidad de audio.
- No adopta un modo de razonamiento con etiquetas think.

## Casos de uso

- Digitalizacion de manuscritos historicos tipo Pinkas: el modelo recibe recortes de linea y devuelve una transcripcion directa, adecuado por su entrenamiento especifico en este corpus.
- Linea base para experimentos de investigacion en OCR historico: el checkpoint incluye `results.json` y `dev_predictions.tsv`, lo que facilita reproducir y comparar variantes (preentrenamiento, ajuste fino, semillas).
- Transcripcion asistida con revision humana: dado el CER de 0,1732, puede integrarse en un flujo donde un operador corrige transcripciones, reduciendo el coste frente a tecleado manual.
- Evaluacion comparativa de tecnicas de aumento de datos: sirve para medir el efecto de `pinkas_augment.py` frente a checkpoints sin aumento.
- Preprocesado para modelos posteriores: las transcripciones generadas pueden alimentar pipelines de indexacion documental o busqueda sobre archivos historicos.
- Estudio de robustez a variaciones de contraste: los resultados se reportan con contraste estirado, lo que permite usarlo como referencia en pruebas de degradacion de imagen.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev Pinkas (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,1732 |
| Dev Pinkas (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,5270 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos no aplican a un modelo OCR de dominio especifico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumidora, incluso en CPU.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU desde GTX 1060 o superior es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumidora: si, practicamente en cualquier modelo actual (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje estandar. Probablemente requiere cargar la arquitectura CRNN con PyTorch y el archivo `model.safetensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-recut-k3p-seed43 | 5,3 M | no aplica | CER 0,1732 / WER 0,5270 (dev Pinkas) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Tesseract LSTM | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Repositorio oficial |
| Kraken (OCR historico) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Repositorio oficial |

Los modelos comparables son aproximados, ya que no se dispone de resultados de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- CER de 0,1732 y WER de 0,5270 sobre 108 lineas de desarrollo: el rendimiento en palabras es bajo, lo que exige revision humana en uso real.
- Evaluacion sobre un conjunto muy pequeno (3 paginas), con riesgo de sobreajuste a esas paginas y de variabilidad elevada en la estimacion.
- Entrenado sobre 83 lineas reales de Pinkas: el dominio es muy estrecho y no hay evidencia de generalizacion a otros corpus o caligrafias.
- No se documentan los idiomas soportados; las caracteristicas del corpus Pinkas sugieren texto historico en hebreo, pero no esta confirmado en la model card.
- Sin informacion sobre sesgos, alucinaciones o robustez fuera de las condiciones de contraste estirado.
- Licencia MIT: permite uso comercial y modificacion con atribucion; tener en cuenta que los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0 y pueden requerir atribucion separada.
- Descargas y likes a cero en el momento de la ficha: sin validacion comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, enlace directo no disponible.
- Resultados y predicciones del checkpoint: `results.json` y `dev_predictions.tsv`, presentes en el repositorio de Hugging Face.

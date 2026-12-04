# cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, publicado por el usuario cyttic, no es un modelo de lenguaje generativo pese a lo que sugiere el sufijo "llmgen" en el identificador. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con cabeza CTC para reconocimiento optico de caracteres (OCR) de escritura manuscrita hebrea, entrenado sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k1p-llmgen-50k`. El autor lo describe como un "Pinkas pilot" (experimento 42), con inicializacion desde cero y semilla 42.

El modelo forma parte de una linea de experimentacion sobre el corpus Pinkas, un conjunto de documentos manuscritos hebreos historicos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019). Su objetivo es leer lineas de texto manuscrito y transcribirlas a caracteres mediante decodificacion CTC voraz (greedy). Con 5.329.926 parametros, es un modelo muy pequeno, orientado a investigacion y no a produccion.

La relevancia actual es limitada y acotada al ambito de la investigacion en HTR (handwritten text recognition) sobre escritura hebrea historica. Los resultados reportados por el propio autor son muy pobres: CER de 0,7454 y WER de 1,0000 sobre las paginas de desarrollo, lo que indica que el modelo apenas acierta una fraccion de los caracteres y falla por completo a nivel de palabra. Debe interpretarse como un punto de partida experimental, no como una herramienta utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito historico, inferido del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de texto: una pila de capas convolucionales que extraen caracteristicas visuales de la imagen de la linea de texto, seguidas de capas recurrentes que modelan la secuencia horizontal, y una capa de salida con funcion de perdida CTC (Connectionist Temporal Classification) que permite alinear secuencias de longitud variable sin segmentacion explicita a nivel de caracter. La decodificacion empleada en la evaluacion es voraz (greedy), sin modelo de lenguaje externo ni beam search.

El entrenamiento parte de cero ("pretrain from scratch"), con semilla 42, sobre un conjunto sintetico generado por el propio autor (`cyttic/heb-pinkasglyph-k1p-llmgen-50k`, 50.000 muestras segun el nombre). No se documentan en la informacion disponible el numero de tokens o muestras efectivamente utilizadas, la composicion del dataset sintetico, ni si hubo etapas de ajuste fino, aumento de datos o regularizacion adicional. El autor incluye en el repositorio un log de entrenamiento, pero su contenido no se detalla en la model card.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de linea mediante CTC.
- Transcripcion de imagenes de lineas de texto a secuencias de caracteres.
- Entrenado sobre glifos sinteticos derivados del corpus Pinkas, con preprocesado de estiramiento de contraste (contrast-stretched) en las paginas de evaluacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto: no produce respuestas conversacionales.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales.
- Capacidad multilingue: limitada al hebreo manuscrito del dominio Pinkas.

## Casos de uso

- Investigacion en HTR hebreo historico: servir como linea base reproducible (semilla 42, hiperparametros documentados) para comparar futuras arquitecturas CRNN frente a modelos transformer en el mismo corpus.
- Experimentacion con datos sinteticos: evaluar hasta que punto un conjunto sintetico de glifos (`heb-pinkasglyph-k1p-llmgen-50k`) transfiere al dominio real de paginas manuscritas, midiendo la brecha entre entrenamiento sintetico y evaluacion en paginas reales.
- Estudio de preprocesado: el autor aplica estiramiento de contraste sobre las paginas de desarrollo; el modelo puede usarse para medir el impacto de distintas normalizaciones de imagen en la tasa de error de caracteres.
- Docencia y prototipado en OCR: por su tamano minimo (5,3 M de parametros) y licencia MIT, es adecuado para demostraciones de pipelines CTC en asignaturas de vision por computador, sin requisitos de hardware.
- Reproduccion de experimentos: dado que el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar y reproducir el experimento completo.
- Analisis de fallos en decodificacion CTC: con WER de 1,0000 y CER de 0,7454, el modelo es un caso de estudio util para diagnosticar problemas de alineacion, colapso de etiquetas o desajuste entre distribuciones sintetica y real.

## Benchmarks y rendimiento

Los unicos resultados publicados por el autor en la model card son los de desarrollo (3 paginas, 108 lineas, decodificacion greedy, imagenes con estiramiento de contraste):

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,7454 | 3 paginas, 108 lineas, greedy |
| WER | 1,0000 | 3 paginas, 108 lineas, greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 21 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en dispositivos embebidos.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un entorno de inferencia compatible con la arquitectura (por ejemplo, PyTorch con el codigo de definicion del modelo). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a transformers generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (CRNN-CTC para HTR hebreo) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7454 y WER de 1,0000 sobre las paginas de desarrollo indican que el modelo no es utilizable en produccion.
- Evaluacion sobre solo 3 paginas y 108 lineas: la muestra es demasiado pequena para extraer conclusiones robustas sobre su comportamiento general.
- Entrenamiento exclusivamente sintetico: probable brecha de dominio respecto a manuscritos reales, lo que explica en parte el mal rendimiento en las paginas de desarrollo.
- Especializado en hebreo manuscrito historico: no es un modelo de lenguaje general y no debe usarse para generacion de texto, traduccion ni tareas conversacionales.
- Riesgo de alucinacion en sentido OCR: la decodificacion CTC puede producir secuencias de caracteres plausibles pero incorrectas, especialmente con un WER del 100 %.
- Licencia MIT: permite uso comercial y modificacion, pero el corpus de origen (Pinkas Dataset, Zenodo 2019) esta bajo CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente a Rabaev, Kurar Barakat y El-Sana.
- Sin datos sobre sesgos: no se documentan analisis de sesgo, y el dominio es demasiado especifico para extrapolar.
- Repositorio con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Dataset sintetico referenciado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019, CC-BY-4.0): https://zenodo.org/records/3266440 (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)

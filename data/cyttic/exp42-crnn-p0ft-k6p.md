# cyttic/exp42-crnn-p0ft-k6p

## Resumen

exp42-crnn-p0ft-k6p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos anotados manualmente. El modelo es un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y entrenado sobre 136 líneas reales del Pinkas extraídas de 6 páginas adaptadas.

El modelo tiene 5.329.926 parámetros (aproximadamente 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros para visión por computador. No es un modelo de lenguaje generativo ni un transformer de gran escala: es un lector de líneas de texto manuscrito, diseñado para transcribir imágenes de líneas a secuencias de caracteres. Su relevancia radica en su aplicación a la digitalización de patrimonio documental histórico, un nicho donde los modelos generalistas de OCR rinden mal debido a la caligrafía, la antigüedad del soporte y las particularidades ortográficas del hebreo histórico.

El modelo se publica con licencia MIT y pesos en formato safetensors. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento. Los resultados reportados en la model card son modestos: CER de 0,2702 y WER de 0,7456 sobre las páginas de desarrollo, lo que indica que se trata de un experimento piloto más que de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila de capas convolucionales extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia temporal de esos rasgos y una cabeza de clasificacion con perdida CTC produce la transcripcion alineada sin necesidad de segmentacion previa a nivel de caracter. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ajusta finamente con semilla 42 sobre 136 lineas reales del corpus Pinkas procedentes de 6 paginas adaptadas. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de esas 136 lineas, ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales.

El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), un conjunto de documentos manuscritos hebreos historicos. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy. El nombre del run (`crnn_p0ft_k6_s42`) sugiere un ajuste fino de pocas epocas sobre un subconjunto pequeno, coherente con un experimento piloto.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen: transcribe lineas completas de escritura manuscrita hebrea del corpus Pinkas a secuencias de caracteres.
- Decodificacion CTC: produce transcripciones alineadas sin segmentacion previa por caracter.
- Ajuste especifico de dominio: especializado en el estilo caligrafico y las condiciones de imagen del Pinkas (contraste estirado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue generico: su dominio es el hebreo manuscrito historico del corpus de entrenamiento.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla del OCR de lineas.

## Casos de uso

- Digitalizacion de patrimonio documental hebreo: el modelo puede transcribir lineas de manuscritos historicos del estilo Pinkas para alimentar proyectos de archivo digital, aprovechando su ajuste especifico al dominio.
- Investigacion en HWR historico: sirve como linea base reproducible (semilla 42, checkpoint publico) para comparar tecnicas de preprocesado o arquitecturas CRNN en documentos hebreos.
- Prototipado de pipelines de OCR para archivos: al ser un modelo de 5,3 millones de parametros, puede integrarse en flujos de bajo coste computacional para pretranscribir y luego revisar manualmente.
- Anotacion asistida: las predicciones (`dev_predictions.tsv`) permiten a paleografos corregir transcripciones en lugar de escribir desde cero, reduciendo el esfuerzo en documentos de caligrafia dificil.
- Experimentacion academica con CTC: util para estudiar el efecto del ajuste fino con pocas lineas (136) sobre un modelo preentrenado mayor.
- Filtrado y busqueda en corpus historicos: una vez transcritas las lineas, se pueden indexar para busqueda textual en archivos digitalizados, aunque con la advertencia de la alta tasa de error actual.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2702 |
| WER (Word Error Rate) | 0,7456 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 millones de parametros, aproximadamente 21 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un CRNN con CTC, requeriria un runtime de PyTorch o similar y un pipeline de preprocesado de imagen propio, no compatible directamente con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos en la informacion proporcionada. Como referencia cualitativa, los sistemas OCR genericos (Tesseract, Kraken, TrOCR) cubren el reconocimiento de texto impreso o manuscrito en varios idiomas, pero no estan especificamente ajustados al corpus Pinkas; la comparacion cuantitativa con este modelo no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0ft-k6p | 5.329.926 | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2702 y WER de 0,7456 indican que aproximadamente una de cada cuatro letras y tres de cada cuatro palabras se transcriben mal; no es apto para produccion sin revision humana.
- Entrenamiento con muy pocos datos: solo 136 lineas reales de 6 paginas, lo que limita la generalizacion a otros manuscritos, estilos caligraficos o condiciones de imagen distintas del Pinkas.
- Dominio estrecho: especializado en hebreo manuscrito historico del corpus Pinkas; no debe esperarse un buen rendimiento en otros idiomas, escrituras o documentos modernos.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de baja calidad de imagen.
- Sesgos: no documentados en la informacion disponible; al derivar de un corpus historico concreto, hereda sus sesgos de estilo y contenido.
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset) es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribucion si se redistribuyen datos derivados.
- Caveat para produccion: es un experimento piloto; la model card no documenta robustez, calibracion ni pruebas fuera de las 3 paginas de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; URL exacta no disponible)

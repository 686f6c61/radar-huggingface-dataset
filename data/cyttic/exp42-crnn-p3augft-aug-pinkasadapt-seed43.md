# cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed43

## Resumen

exp42-crnn-p3augft-aug-pinkasadapt-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) de línea de texto manuscrito, desarrollado por el autor cyttic bajo el identificador de experimento exp42. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, afinada a partir del checkpoint cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k, y especializada en la lectura de líneas manuscritas del corpus histórico Pinkas. El modelo resuelve la transcripción de texto manuscrito en documentos históricos, un problema clásico de visión por computador aplicada a patrimonio documental.

Con 5.329.926 parámetros totales, es un modelo muy compacto que prioriza la eficiencia sobre la escala. El ajuste fino se realizó con 564 líneas reales del corpus Pinkas correspondientes a 18 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento. Sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación voraz) alcanza un CER de 0,0888 y un WER de 0,3141.

Su relevancia radica en que demuestra que un modelo de menos de 6 millones de parámetros puede obtener tasas de error de carácter por debajo del 9 % en un dominio tan específico como la escritura manuscrita histórica, siempre que se disponga de un ajuste fino cuidadoso y aumento de datos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscritos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el diseño estándar para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea manuscrita, una capa recurrente modela la secuencia temporal de esas características y una cabecera CTC produce la transcripción sin necesidad de alineamiento explícito entre píxeles y caracteres. El modelo parte del checkpoint preentrenado exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k y se afina con semilla 43 sobre 564 líneas reales del corpus Pinkas repartidas en 18 páginas de adaptación.

Durante el entrenamiento se aplicó aumento de datos mediante el script exp42_pinkas/pinkas_augment.py. El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye, además de los pesos, el fichero results.json, las predicciones de desarrollo en dev_predictions.tsv y el registro de entrenamiento, lo que facilita la reproducibilidad del experimento. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (transcripción a nivel de carácter).
- Decodificación CTC de secuencias, sin necesidad de segmentación previa por caracteres.
- Adaptación a un dominio específico (manuscritos Pinkas) mediante ajuste fino con pocas muestras (564 líneas).
- Robustez parcial frente a variaciones de contraste, gracias al estiramiento de contraste aplicado en la evaluación y al aumento de datos en entrenamiento.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo multilingüe de propósito general: su ámbito es el corpus Pinkas.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de documentos tipo Pinkas para construir índices de búsqueda textual, aprovechando su especialización en este tipo de escritura.
- Proyectos de humanidades digitales con presupuesto computacional mínimo: al tener 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para instituciones con recursos limitados.
- Generación de transcripciones preliminares para revisión humana: con un CER de 0,0888 en desarrollo, sirve como primera pasada que un paleógrafo corrige después, reduciendo el tiempo de transcripción manual.
- Investigación en OCR histórico: como punto de partida (fine-tuning) para otros corpus manuscritos con características similares, dado que parte de un checkpoint preentrenado y su licencia MIT permite reutilización.
- Evaluación comparativa de pipelines de OCR: el repositorio incluye results.json y dev_predictions.tsv, lo que permite reproducir la métrica y comparar contra otros modelos sobre el mismo conjunto de desarrollo.
- Prototipado rápido en entornos embebidos o de borde: su tamaño reducido permite desplegarlo en dispositivos con poca memoria para tareas de lectura de líneas en campo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0888 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación voraz |
| WER | 0,3141 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación voraz |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable dado que se trata de un modelo de OCR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 5,3 millones de parámetros (aproximadamente 21 MB en fp32 y 10 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con PyTorch; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-pinkasadapt-seed43 | 5,3 M | no aplica | CER 0,0888 / WER 0,3141 (dev) | MIT | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | no aplica | no disponible en esta ficha | MIT | Hugging Face |
| CRNN clásico (Shi et al.) | ~8 M | no aplica | no disponible en esta ficha | variable | Repositorios académicos |

La comparación con TrOCR es pertinente por categoría (OCR de línea), pero no se dispone de resultados de benchmarks de TrOCR sobre el mismo conjunto Pinkas en la información proporcionada, por lo que no es posible una comparación numérica directa. El modelo aquí descrito es aproximadamente 60 veces más pequeño que TrOCR base, lo que supone una ventaja clara en eficiencia a costa de una especialización muy estrecha.

## Limitaciones y advertencias

- Especialización extrema: entrenado y evaluado únicamente sobre el corpus Pinkas; su rendimiento fuera de ese dominio no está caracterizado.
- Conjunto de desarrollo muy pequeño (108 líneas de 3 páginas), por lo que las métricas tienen alta varianza y no deben extrapolarse sin validación adicional.
- WER de 0,3141 indica que aproximadamente uno de cada tres tokens de palabra se transcribe incorrectamente, lo que exige revisión humana en producción.
- Riesgo de alucinación de caracteres: los modelos CTC pueden producir secuencias plausibles pero incorrectas en zonas de imagen degradadas.
- No se dispone de información sobre sesgos; al tratarse de un corpus histórico concreto, puede heredar sesgos de la muestra de entrenamiento (estilo de escritura, autor, época).
- Licencia MIT permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que conviene revisar las condiciones de atribución si se redistribuyen datos derivados.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación libre; su única entrada es una imagen de línea.
- El repositorio tiene 0 descargas y 0 likes, y no se ha actualizado desde su creación; no hay garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3234823 (referencia citada en la model card; URL exacta no verificada en la información disponible)

# cyttic/exp42-crnn-p0ft-k3p

## Resumen

exp42-crnn-p0ft-k3p es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic dentro de su serie de experimentos "exp42". Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ha entrenado además con 83 líneas reales del dataset Pinkas.

El modelo es deliberadamente pequeño (5.329.926 parámetros) y su ámbito de aplicación es muy específico: la transcripción de líneas manuscritas del dominio Pinkas. No es un modelo de lenguaje general ni un OCR multiuso; es una pieza de un pipeline de investigación en reconocimiento de escritura histórica. Su relevancia radica en que documenta un experimento reproducible con métricas publicadas (CER 0.3257, WER 0.8229 en el conjunto de desarrollo) sobre datos de acceso abierto.

La información disponible es escasa: la model card se limita a describir la configuración del run y los resultados, sin detallar la arquitectura interna, los datos de entrenamiento completos ni los idiomas soportados. Esta ficha refleja únicamente lo que el autor ha hecho público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de líneas de texto: una pila convolucional extrae características de la imagen de la línea y una capa recurrente modela la secuencia, con CTC para alinear sin segmentación explícita a nivel de carácter. La model card no detalla el número de capas, el tamaño de las convoluciones ni la dimensionalidad de la capa recurrente.

El entrenamiento parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 42, sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifican el número total de tokens, la composición completa del dataset ni si se aplicaron técnicas de aumento de datos, salvo la mención a páginas con "contrast-stretched" en la evaluación.

## Capacidades

- Reconocimiento de líneas de texto manuscrito del dominio Pinkas (documentos históricos hebreos).
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC greedy.
- Fine-tuning sobre un checkpoint previo de la misma familia, lo que permite reutilizar el pipeline de entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento (thinking mode) ni capacidades multimodales más allá de la entrada de imagen de línea.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo está entrenado específicamente para este dominio y puede integrarse en un pipeline de digitalización de documentos históricos hebreos.
- Investigación en HWR histórica: sirve como punto de partida reproducible (semilla 42, métricas publicadas) para experimentos de fine-tuning en reconocimiento de escritura manuscrita.
- Evaluación comparativa de arquitecturas CRNN+CTC: al ser un modelo pequeño con resultados documentados, es útil como baseline en estudios de OCR histórico.
- Generación de transcripciones auxiliares para revisión humana: dado su CER de 0.3257, puede emplearse como primera pasada que un transcriptor corrige después.
- Reproducción de experimentos: el repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar y auditar el run.
- Docencia y prototipado: su tamaño reducido (5,3 M de parámetros) permite ejecutarlo en hardware modesto para demostraciones de OCR con CTC.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas, greedy) | 0.3257 |
| WER (dev, 3 paginas, 108 lineas, greedy) | 0.8229 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 5,3 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, e incluso en CPU para inferencia por líneas.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el lote de imágenes de línea es suficiente.
- Cabe en GPU consumer: sí, por el tamaño del modelo.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son aplicables a un CRNN de OCR); el despliegue requeriría el código de inferencia del autor, no incluido en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN+CTC para OCR histórico) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para líneas manuscritas del corpus Pinkas; no es un OCR general ni un modelo de lenguaje.
- CER de 0.3257 y WER de 0.8229 en desarrollo: la tasa de error es alta, por lo que las transcripciones requieren revisión humana.
- Evaluación sobre solo 3 páginas (108 líneas): la muestra es pequeña y las métricas pueden no generalizar.
- No se documentan sesgos, pero al tratarse de un corpus histórico concreto, el rendimiento fuera de ese dominio será previsiblemente pobre.
- Licencia MIT para el modelo; los datos Pinkas tienen licencia CC-BY-4.0, que debe respetarse en cualquier uso derivado.
- No se especifican idiomas soportados ni limitaciones de contexto; la entrada es imagen de línea, no texto.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el dato es impreciso; conviene verificar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019): no disponible en la información proporcionada (referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, CC-BY-4.0).

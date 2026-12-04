# cyttic/exp42-crnn-p0ft-pinkasadapt-seed43

## Resumen

`exp42-crnn-p0ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el grupo cyttic. Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC entrenado para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo parte del checkpoint `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ha afinado sobre 564 líneas reales del Pinkas repartidas en 18 páginas de adaptación, con semilla 43.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica: la transcripción de líneas manuscritas históricas. No es un modelo de lenguaje generativo ni un transformer multimodal, sino un lector de líneas especializado que produce secuencias de caracteres a partir de imágenes. Su relevancia es acotada: sirve como pieza de un pipeline de digitalización de manuscritos y como punto de partida para experimentos de adaptación de dominio en HTR.

La model card reporta un CER de 0,1640 y un WER de 0,5339 sobre 3 páginas de desarrollo (108 líneas, con estiramiento de contraste y decodificación greedy). El repositorio es prácticamente vacío en tamaño (0,0 GB) y no registra descargas ni interacciones, lo que sugiere un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC, una arquitectura clasica en HTR que combina capas convolucionales para extraer rasgos visuales de la imagen de la linea con capas recurrentes para modelar la secuencia de caracteres, y una cabeza CTC que alinea la secuencia de salida con la imagen sin necesidad de segmentacion explicita. No es un transformer ni un modelo híbrido SSM.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y aplica un afinamiento sobre 564 lineas reales del Pinkas distribuidas en 18 paginas de adaptacion, con semilla 43. La model card no detalla el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO (no aplicable en HTR). Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas del corpus Pinkas.
- Transcripcion de secuencias de caracteres mediante decodificacion CTC.
- Adaptacion de dominio: afinado sobre lineas reales a partir de un modelo preentrenado en datos sinteticos o de otro dominio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible; el modelo esta especializado en el dominio Pinkas.
- No dispone de modo de razonamiento, vision general, audio ni otras capacidades multimodales fuera del reconocimiento de lineas.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas del corpus Pinkas y puede integrarse en un pipeline de digitalizacion de archivos hebreos historicos, donde un CRNN CTC es adecuado por su bajo coste computacional y su tolerancia a la variabilidad de escritura.
- Investigacion en HTR: sirve como baseline reproducible (semilla 43, checkpoint concreto) para comparar estrategias de adaptacion de dominio sobre el Pinkas Dataset.
- Experimentos de afinamiento con pocos datos: con solo 564 lineas de adaptacion, el modelo demuestra un flujo de trabajo de *fine-tuning* de bajo coste que puede replicarse en otros corpus pequenos.
- Generacion de transcripciones para revision humana: las predicciones (`dev_predictions.tsv`) pueden servir como borrador que un paleografo corrige, reduciendo el tiempo de transcripcion manual.
- Evaluacion de tecnicas de preprocesado: la model card menciona estiramiento de contraste en las paginas de desarrollo, por lo que el modelo es util para medir el impacto de preprocesados de imagen en el CER/WER.
- Docencia y prototipado en vision por computador: por su tamano (5,3 M de parametros) puede ejecutarse en CPU o GPU de gama baja para demostrar el funcionamiento de un CRNN CTC en tareas de secuencia.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1640 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,5339 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 para los pesos, aproximadamente 21 MB).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser un CRNN con pesos safetensors, requeriria un runtime compatible con la arquitectura (por ejemplo, PyTorch) y no es directamente compatible con vLLM, llama.cpp u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de HTR ni resultados de otros sistemas sobre el mismo corpus.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado solo sobre el corpus Pinkas; el rendimiento fuera de ese dominio no esta caracterizado.
- WER elevado (0,5339) en el conjunto de desarrollo, lo que indica que mas de la mitad de las palabras contienen errores; requiere revision humana para uso documental.
- El CER de 0,1640 se obtuvo con estiramiento de contraste y decodificacion greedy; sin ese preprocesado el rendimiento puede degradarse.
- Evaluacion sobre solo 108 lineas de 3 paginas, muestra pequena que limita la fiabilidad estadistica de las metricas.
- Riesgo de alucinacion: en HTR se manifiesta como sustituciones o inserciones de caracteres plausibles pero incorrectos; no debe tratarse la salida como transcripcion fiable sin validacion.
- Sesgos conocidos: no disponibles; probablemente refleja las caracteristicas de escritura y los escribanos presentes en el Pinkas Dataset.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion en usos derivados.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB reportado: verificar la integridad y disponibilidad real de los pesos antes de usarlo en produccion.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada.

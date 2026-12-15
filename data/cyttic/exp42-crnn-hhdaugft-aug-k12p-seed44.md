# cyttic/exp42-crnn-hhdaugft-aug-k12p-seed44

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del proyecto "Pinkas pilot (exp42)". El modelo está especializado en la lectura de líneas manuscritas del dataset Pinkas (documentos históricos hebreos), y se obtiene mediante ajuste fino (*fine-tuning*) del checkpoint previo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44 y 326 líneas reales de 12 páginas adaptadas del corpus Pinkas.

Con 5.329.926 parámetros, es un modelo compacto orientado a transcripción de líneas de texto manuscrito, no un modelo generativo de lenguaje. Su relevancia radica en su aplicación a la digitalización de patrimonio documental histórico, un dominio donde los modelos OCR genéricos rinden mal por la caligrafía, el idioma y el estado de conservación de los manuscritos. El autor reporta un CER de 0,1172 y un WER de 0,3894 sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación voraz (*greedy*).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del dataset Pinkas, presumiblemente hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC, un esquema clasico para reconocimiento de texto en imagen: capas convolucionales para extraer caracteristicas visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que permite alinear la salida con la transcripcion sin segmentacion previa a nivel de caracter. El checkpoint se obtiene por ajuste fino desde `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, sobre 326 lineas reales de 12 paginas adaptadas del corpus Pinkas.

El entrenamiento emplea aumento de datos en tiempo de entrenamiento (archivo `exp42_pinkas/pinkas_augment.py`). Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se documentan en la informacion disponible el numero total de tokens, la composicion completa del dataset ni el uso de RLHF o DPO (no aplicables a un modelo CTC discriminativo).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR a nivel de linea) mediante decodificacion CTC.
- Transcripcion de documentos historicos del corpus Pinkas con estirado de contraste como preprocesado.
- Salida de transcripcion con metricas de evaluacion CER y WER sobre paginas de desarrollo.
- No es un modelo generativo: no soporta generacion de texto libre, razonamiento, codigo ni matematicas.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- Capacidades multilingues no documentadas; el entrenamiento se limita al dominio Pinkas.
- No se documentan modos especiales (thinking mode, vision general, audio).

## Casos de uso

- Digitalizacion de manuscritos historicos hebreos: el modelo transcribe lineas de documentos del corpus Pinkas, adecuado por su entrenamiento especifico en 326 lineas reales de ese dominio y su bajo coste computacional (5,3 M de parametros).
- Procesamiento por lotes en pipelines de archivo: al ser un CRNN compacto con pesos safetensors, puede integrarse en un flujo de segmentacion de lineas seguida de transcripcion linea a linea.
- Evaluacion comparativa de modelos OCR en patrimonio documental: sirve como linea base reproducible (semilla 44, checkpoint previo identificado) con metricas CER/WER publicadas en el repositorio.
- Investigacion en ajuste fino con aumento de datos: el codigo de aumento (`pinkas_augment.py`) y el checkpoint previo permiten reproducir y extender el experimento.
- Prototipado en entornos con recursos limitados: 5,3 M de parametros permiten inferencia en CPU o GPU de gama baja para pruebas de concepto.
- Generacion de transcripciones de referencia para anotacion asistida: las predicciones de desarrollo (`dev_predictions.tsv`) pueden usarse para preanotar lineas y revisar manualmente.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1172 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |
| WER | 0,3894 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se proporcionan comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 M de parametros en safetensors, la huella de pesos es del orden de decenas de MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN CTC, requeriria un runtime de vision personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos OCR en la informacion proporcionada. Como referencia estructural, el propio autor documenta el checkpoint previo `cyttic/optionb-crnn-hhdonly-aug-s42`, del que este modelo es un ajuste fino, pero no se ofrecen metricas de ese checkpoint para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k12p-seed44 | 5.329.926 | no aplica (OCR de lineas) | CER 0,1172 / WER 0,3894 (dev) | MIT | Hugging Face |
| optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 326 lineas reales de 12 paginas del corpus Pinkas; el rendimiento fuera de ese dominio (otras caligrafias, idiomas o formatos) no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion en transcripcion: como todo modelo CTC, puede producir caracteres erroneos o sustituciones; el WER de 0,3894 indica una tasa de error de palabra alta que exige revision humana en produccion.
- Evaluacion limitada: solo 3 paginas de desarrollo (108 lineas) con preprocesado especifico (estirado de contraste) y decodificacion greedy; no hay validacion en conjuntos mas amplios.
- Idioma no documentado en metadatos: el campo de idiomas figura como no disponible; la naturaleza hebrea del corpus Pinkas es una inferencia del dataset citado, no un dato explicito del modelo.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas Dataset) son CC-BY-4.0, lo que puede requerir atribucion en usos derivados.
- No es un modelo de lenguaje: no debe usarse para generacion, razonamiento ni tareas de texto general.
- Sin pipeline declarado en el Hub: la integracion requiere implementar el preprocesado y la decodificacion CTC manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p-seed44
- Checkpoint previo: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.

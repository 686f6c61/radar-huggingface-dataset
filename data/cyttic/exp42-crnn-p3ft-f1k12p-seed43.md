# cyttic/exp42-crnn-p3ft-f1k12p-seed43

## Resumen

exp42-crnn-p3ft-f1k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura hebrea histórica, concretamente en el corpus Pinkas de manuscritos de los siglos XVII-XIX. Lo desarrolla el grupo cyttic como parte de una serie de experimentos (exp42) orientados al reconocimiento de texto manuscrito en documentos históricos. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, no de un transformer generativo.

El modelo es un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`, entrenado con 374 líneas reales del Pinkas procedentes de 12 páginas adaptadas, con semilla 43. Con 5.329.926 parámetros, es un modelo muy compacto pensado para transcripción de líneas de manuscrito, no para generación de texto libre.

Su relevancia es acotada pero concreta: proporciona una línea base reproducible para OCR de manuscritos hebreos históricos, con métricas de validación publicadas (CER 0,1418 y WER 0,4667 sobre 108 líneas de validación) y artefactos de evaluación incluidos en el repositorio (predicciones de dev y log de entrenamiento). No está pensado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo historico del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabeza CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia y la decodificacion CTC alinea la salida con la transcripcion sin necesidad de segmentacion explicita a nivel de caracter. No se dispone de mas detalle sobre el numero de capas, canales o unidades recurrentes en la informacion proporcionada.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` y se afina con 374 lineas reales del Pinkas provenientes de 12 paginas adaptadas, con semilla 43 y sin aumento de datos en tiempo de entrenamiento ("train-time augmentation: off"). Se aplica una particion A1 con rotacion de pliegue 1; las paginas retenidas para evaluacion son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen del corpus Pinkas (hebreo historico).
- Transcripcion a nivel de linea con decodificacion CTC (greedy en la evaluacion reportada).
- Fine-tuning reproducible: se documentan semilla, particion y paginas retenidas.
- Evaluacion incluida: `results.json` y `dev_predictions.tsv` permiten reproducir las metricas de validacion.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo de texto ni multimodal en el sentido de vision-lenguaje general.
- No se documentan capacidades multilingues mas alla del dominio objetivo.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos historicos: el modelo convierte lineas de imagen del Pinkas en texto, sirviendo como primer paso para digitalizacion de archivos.
- Linea base de investigacion en OCR historico: al publicar semilla, particion y predicciones, permite comparar variantes de preentrenamiento y fine-tuning de forma reproducible.
- Preetiquetado para anotacion humana: las predicciones pueden usarse como borrador que un paleografo corrige, reduciendo el coste de transcripcion manual.
- Estudio de robustez a variaciones de pagina: la particion por paginas retenidas permite analizar el comportamiento ante paginas no vistas.
- Integracion en pipelines de digitalizacion: al ser un modelo de 5,3 M de parametros, puede ejecutarse en CPU o GPU modesta dentro de flujos de procesamiento por lotes.
- Experimentacion con aumento de datos y decodificacion: sirve como punto de partida para probar estrategias de augmentation (desactivado en este run) y decodificadores alternativos al greedy.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1418 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,4667 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN CTC); requeriria un wrapper de inferencia propio sobre el checkpoint safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (OCR de manuscritos hebreos historicos con arquitectura CRNN-CTC) en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado con 374 lineas de 12 paginas del Pinkas; no se espera generalizacion fuera de ese corpus o estilo de escritura.
- WER elevado (0,4667) en validacion: la tasa de error a nivel de palabra es alta, lo que limita su uso sin revision humana.
- Sin aumento de datos en entrenamiento ("train-time augmentation: off"), lo que puede reducir robustez ante variaciones de iluminacion, rotacion o ruido.
- Evaluacion con decodificacion greedy y contraste estirado: los resultados pueden no trasladarse a otras condiciones de imagen.
- No se documentan sesgos especificos, pero al operar sobre un corpus historico puede heredar particularidades de ese material.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas plausibles; requiere validacion humana en produccion.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion.
- Sin informacion sobre idiomas soportados ni cuantizaciones; no apto para tareas generativas o de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Pinkas Dataset (Zenodo 2019): https://zenodo.org/records/3235759 (referencia citada en la model card; URL no verificada en la informacion proporcionada)

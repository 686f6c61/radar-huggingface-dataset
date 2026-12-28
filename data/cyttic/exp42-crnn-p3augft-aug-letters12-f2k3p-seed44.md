# cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed44

## Resumen

exp42-crnn-p3augft-aug-letters12-f2k3p-seed44 es un modelo de reconocimiento de texto manuscrito (OCR) basado en una arquitectura CRNN con decodificacion CTC, desarrollado por el usuario cyttic. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, entrenado sobre 83 lineas reales del dataset Pinkas correspondientes a 3 paginas de adaptacion, con semilla 44.

El modelo forma parte de la serie experimental "Pinkas pilot (exp42)" y su objetivo es leer lineas manuscritas del corpus Pinkas (documentos historicos hebreos). Con 5.329.926 parametros, es un modelo compacto orientado a inferencia ligera. Su relevancia radica en que demuestra un flujo de adaptacion de dominio sobre un backbone preentrenado con datos sinteticos generados por LLM, empleando aumento de datos en tiempo de entrenamiento.

En el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste e inferencia greedy) alcanza un CER de 0.1506 y un WER de 0.4912. El repositorio incluye pesos en safetensors, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas, no de contexto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre manuscrito del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con salida CTC, disenada para reconocimiento de texto en imagenes de lineas manuscritas. Parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, un backbone preentrenado con glifos y lineas generadas por LLM, y se ajusta fino sobre 83 lineas reales del corpus Pinkas repartidas en 3 paginas de adaptacion.

El entrenamiento incorpora aumento de datos en tiempo de ejecucion mediante `exp42_pinkas/pinkas_augment.py`, con rotacion A1 en pliegue 2. Las paginas retenidas para evaluacion (held-out) son pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1. El conjunto de desarrollo consta de 3 paginas y 108 lineas, evaluadas con estiramiento de contraste e inferencia greedy. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR de linea completa).
- Decodificacion CTC con inferencia greedy.
- Adaptacion de dominio a un corpus historico concreto (Pinkas) mediante finetune sobre un backbone preentrenado.
- Aumento de datos de entrenamiento (rotacion y transformaciones recogidas en el script de augmentacion).
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling.
- No se documenta soporte multilingue explicito.
- No se documentan modos especiales como thinking, audio ni agentes.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas manuscritas del corpus Pinkas en un pipeline de OCR por lineas, reduciendo el trabajo manual de transcripcion de documentos de archivo.
- Transcripcion asistida de manuscritos hebreos: dado su ajuste especifico sobre Pinkas, es adecuado para preanotar lineas que despues revisa un paleografo humano.
- Integracion en pipelines de procesamiento de documentos: al ser un CRNN compacto de 5,3 millones de parametros, puede ejecutarse en CPU o GPU modestas dentro de un flujo por lotes que segmenta paginas en lineas y aplica el reconocedor.
- Evaluacion de tecnicas de aumento de datos: el modelo sirve como referencia reproducible (semilla 44, script de augmentacion y `results.json`) para comparar estrategias de data augmentation en OCR de manuscritos.
- Investigacion en adaptacion de dominio: al partir de un backbone preentrenado con datos generados por LLM y ajustarse con solo 83 lineas reales, es un caso de estudio para transferencia con pocos datos etiquetados.
- Validacion de metricas de reconocimiento: el repositorio incluye `dev_predictions.tsv`, lo que permite reproducir y auditar los valores de CER y WER reportados en el conjunto de desarrollo.
- Prototipado de lectores CTC: el checkpoint puede reutilizarse como punto de partida para finetunes sobre otros corpus de manuscritos con la misma arquitectura.

## Benchmarks y rendimiento

Los unicos resultados reportados en la informacion disponible corresponden al conjunto de desarrollo (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0.1506 |
| Dev (3 paginas, 108 lineas) | WER | 0.4912 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o centenas de megabytes en precision completa, dado que el modelo tiene 5.329.926 parametros; no se publican cifras exactas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4090) es sobrada para inferencia.
- Cabe en GPU consumer: si, y previsiblemente tambien en CPU para procesamiento por lotes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vision con pesos safetensors, requiere un runner propio (PyTorch) que cargue el checkpoint y aplique el preprocesado de lineas descrito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con el checkpoint base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-letters12-f2k3p-seed44 | 5.329.926 | no disponible | Dev CER 0.1506, WER 0.4912 | MIT | Hugging Face (cyttic) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (cyttic) |

No hay comparativa con otros modelos CRNN del mismo corpus disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena sobre un corpus historico concreto (Pinkas), por lo que su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: los modelos CTC no generan texto libre, pero pueden producir transcripciones erroneas en lineas con caligrafia, contraste o rotacion atipicos; el WER de 0.4912 en dev indica un margen de error considerable a nivel de palabra.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el ajuste se realiza sobre 83 lineas reales de 3 paginas, lo que limita la generalizacion a otras paginas o manos.
- Restricciones de licencia: licencia MIT para el modelo; los datos Pinkas proceden de Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0), por lo que su reutilizacion debe respetar la atribucion CC-BY-4.0.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere pesos no publicados o muy ligeros; no se documenta pipeline de inferencia ni codigo de preprocesado en el Hub, por lo que la integracion requiere trabajo adicional. Las metricas provienen de un conjunto de desarrollo pequeno (108 lineas), con estiramiento de contraste y decodificacion greedy, y no deben extrapolarse sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL).

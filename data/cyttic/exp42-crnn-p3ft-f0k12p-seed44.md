# cyttic/exp42-crnn-p3ft-f0k12p-seed44

## Resumen

`exp42-crnn-p3ft-f0k12p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, entrenado sobre 428 líneas reales del dataset Pinkas procedentes de 12 páginas de adaptación, con semilla 44.

El modelo está especializado en la lectura de texto manuscrito histórico del corpus Pinkas, un conjunto de manuscritos hebreos anotados publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana. Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción línea a línea mediante CTC, no un modelo generativo de propósito general.

Su relevancia es acotada: se trata de un experimento de investigación (run `crnn_f0k12p_p3ft_s44`, pilot exp42) con 0 descargas y 0 likes en el Hub, sin pipeline declarado ni idiomas especificados. Su interés radica en documentar el rendimiento de un lector CRNN ajustado sobre un subconjunto pequeño de líneas reales de Pinkas, con métricas de desarrollo publicadas (CER 0,1413 y WER 0,4642 sobre 3 páginas y 108 líneas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion linea a linea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es Pinkas, manuscrito hebreo) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC, un esquema clasico para reconocimiento de texto en imagen: capas convolucionales para extraer caracteristicas visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que produce la transcripcion sin necesidad de segmentacion previa a nivel de caracter. El identificador `f0k12p` sugiere una configuracion de filtros o kernel concreto, aunque no se detalla en la informacion disponible.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` y se ajusta con 428 lineas reales de Pinkas extraidas de 12 paginas de adaptacion. La aumentacion de datos en tiempo de entrenamiento esta desactivada (`Train-time augmentation: off`). El particionado corresponde a un pliegue de rotacion A1 (`A1 rotation fold 0`), con paginas reservadas para evaluacion: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La semilla empleada es 44. No se especifica el numero de tokens, la composicion completa del dataset ni si se aplico RLHF o DPO (no aplica en un modelo CTC de transcripcion).

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante decodificacion CTC.
- Transcripcion de lineas del corpus Pinkas (manuscrito historico hebreo).
- Decodificacion greedy evaluada en el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado).
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a Pinkas.
- No se documentan capacidades de vision general, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas de texto de paginas de Pinkas, lo que permite convertir imagenes de manuscritos en texto editable para archivos y bibliotecas.
- Investigacion en HTR (handwritten text recognition): sirve como linea base reproducible (semilla 44, pliegue A1) para comparar variantes de CRNN sobre el mismo subconjunto de 428 lineas.
- Extraccion de texto para corpus linguisticos: la salida CTC linea a linea facilita la alineacion con transcripciones de referencia para estudios filologicos.
- Evaluacion de tecnicas de preprocesado: el modelo se evalua con contraste estirado en las paginas de desarrollo, por lo que es util para medir el impacto de mejoras de imagen en el CER.
- Prototipado de pipelines OCR ligeros: con 5,3 millones de parametros, puede integrarse en entornos con recursos limitados para transcripcion por lotes de lineas.
- Verificacion de ajustes finos sobre pocos datos: permite estudiar como 428 lineas reales afectan al rendimiento respecto al checkpoint base `p3pre-pinkasglyph-f0k12p-llmgen-50k`.
- Reproduccion de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita auditar y replicar el run.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas de desarrollo del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1413 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,4642 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros en precision completa (FP32) los pesos ocupan aproximadamente 21 MB, por lo que la huella de memoria es minima y el cuello de botella sera la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del modelo; no se detalla cual.
- Opciones de despliegue: no disponible; el repositorio solo incluye `model.safetensors`, sin configuracion de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoria (CRNN/CTC para HTR sobre Pinkas).

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Modelo de investigacion con 0 descargas y 0 likes; sin pipeline declarado ni idiomas especificados en el Hub.
- Entrenado con solo 428 lineas reales de 12 paginas de adaptacion: riesgo alto de sobreajuste y de generalizacion limitada a otras paginas o manuscritos.
- El CER de 0,1413 y el WER de 0,4642 en desarrollo indican una tasa de error de palabra elevada, insuficiente para transcripcion automatica sin revision humana.
- Evaluacion realizada con contraste estirado y decodificacion greedy; el rendimiento puede degradarse con otras condiciones de imagen o con decodificacion distinta.
- Sin aumentacion de datos en entrenamiento, lo que reduce la robustez ante variaciones de rotacion, ruido o trazo.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias de CTC; no es un modelo generativo, pero puede producir transcripciones incorrectas.
- No se documentan sesgos especificos ni cobertura multilingue; el dominio se limita al corpus Pinkas.
- El tamano del repositorio figura como 0.0 GB, lo que puede indicar un problema de empaquetado o de metadatos; conviene verificar la integridad de `model.safetensors` antes de usarlo en produccion.
- No hay informacion sobre la configuracion de arquitectura exacta, el vocabulario de salida ni el preprocesado de imagen requerido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.

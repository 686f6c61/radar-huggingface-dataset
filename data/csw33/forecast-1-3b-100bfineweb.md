# CSW33/Forecast-1.3B-100BFineWeb

## Resumen

Forecast 1.3B es un modelo de lenguaje autorregresivo de tipo recurrente desarrollado por CSW33 y entrenado desde cero sobre 100.000 millones de tokens de texto en inglés procedentes del dataset FineWeb-Edu. A diferencia de un transformer estándar, el modelo predice la siguiente observación latente y escribe el error de predicción en la dirección utilizada para hacer dicha predicción; su estado recurrente mantiene un tamano fijo a medida que crece la secuencia.

Con 1.298.372.352 parámetros (aproximadamente 1,3B), 24 capas, una anchura oculta de 2.048 y 16 cabezas de atención por capa, el modelo emplea un vocabulario de 32.000 tokens y una longitud de secuencia de entrenamiento de 4.096 tokens. Es un modelo base orientado a compleción de texto, sin ajuste de instrucciones, y distribuido en FP32 con pesos en safetensors (5,2 GB en el repositorio del Hub).

Su relevancia radica en explorar una alternativa arquitectónica a los transformers convencionales, con estado recurrente de tamano constante, lo que en principio permite procesar secuencias crecientes sin que la memoria de estado escale linealmente con la longitud. Se trata de un modelo muy reciente (publicado el 29 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que no existen todavía resultados públicos de evaluación ni una comunidad consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje recurrente (recurrent language model); 24 capas, anchura oculta 2.048, 16 cabezas por capa, vocabulario de 32.000 tokens |
| Parametros totales | 1.298.372.352 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos, configuracion y model card) |
| Formato de pesos | safetensors (model.safetensors, FP32, 5,2 GB); requiere config.json y el cargador PyTorch propio del repositorio Forecast |

## Arquitectura y entrenamiento

Forecast 1.3B es un modelo de lenguaje recurrente entrenado desde cero. En lugar de predecir directamente el siguiente token, el modelo predice la siguiente observación latente y escribe el error de predicción en la dirección empleada para realizar esa predicción. El estado recurrente tiene tamano fijo independientemente de la longitud de la secuencia, lo que constituye la principal innovacion tecnica declarada.

La configuración arquitectonica consta de 24 capas, una anchura oculta de 2.048 y 16 cabezas por capa. La proyeccion de salida comparte la matriz de embeddings de tokens (weight tying), lo que reduce el numero de parametros no compartidos. El entrenamiento se realizo con secuencias de 4.096 tokens sobre 100.000 millones de tokens de texto en inglés de FineWeb-Edu, un corpus educativo de alta calidad filtrado por contenido. No se documenta en la informacion disponible el uso de tecnicas de alineacion como RLHF, DPO o SFT, ni detalles sobre la composicion exacta del dataset, el numero de GPUs, el presupuesto de computo o el curriculum de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en inglés: el modelo es un modelo base para complecion de texto, no un modelo de chat ni de instrucciones.
- Capacidad de modelado de lenguaje en secuencias de hasta 4.096 tokens.
- Estado recurrente de tamano constante durante la generacion, lo que evita que el estado interno escale con la longitud de la secuencia.
- Inferencia acelerada en GPUs CUDA compatibles con BF16 mediante el backend `fla` del repositorio de implementacion.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, generacion de codigo especializada ni modo de razonamiento explícito (etiquetas think).
- Multilingue: solo inglés segun los metadatos del modelo.
- Proyeccion de salida compartida con la matriz de embeddings (weight tying) como optimizacion de parametros.

## Casos de uso

- Complecion de texto en inglés para aplicaciones de escritura asistida: el modelo predice continuaciones coherentes a partir de un prefijo, adecuado para autocompletar párrafos o frases en herramientas editoriales.
- Generacion de texto sintetico para aumento de datos en inglés: al ser un modelo base entrenado sobre FineWeb-Edu, puede generar texto de estilo educativo util para experimentos de investigacion o para construir datasets sinteticos controlados.
- Experimentacion en arquitecturas recurrentes: el modelo sirve como referencia reproducible para investigar modelos de estado fijo frente a transformers convencionales, permitiendo comparar rendimiento y uso de memoria en secuencias de hasta 4.096 tokens.
- Evaluacion de llamadas a modelos base en entornos de investigacion: util para estudios de perplejidad, dinámicas de estado recurrente o efectos de la cuantizacion en modelos pequenos.
- Linea base para modelos instructivos: al ser un modelo base y estar bajo licencia MIT, puede usarse como punto de partida para experimentos de fine-tuning (por ejemplo con datasets de instrucciones) en proyectos academicos o personales.
- Despliegue experimental en entornos con GPU de consumo: con 1,3B parametros y pesos en FP32, el modelo puede cargarse en GPUs de consumo con suficiente VRAM (16 GB o mas) para pruebas de generacion de texto y estudios de latencia, aunque el estado recurrente puede requerir un backend especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No consta ninguna evaluacion cuantitativa en el Hub ni la model card. No se dispone de datos de MMLU, HumanEval, GSM8K, HellaSwag, perplejidad en validacion, ni comparaciones con modelos de referencia. Cualquier cifra que no aparezca en esta ficha debe considerarse no verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 5,2 GB solo para los pesos (1.298.372.352 parametros x 4 bytes), mas memoria para activaciones y estado recurrente; en BF16 (si se convierte tras cargar), alrededor de 2,6 GB para pesos. No se dispone de datos medidos.
- GPU recomendadas: no disponible. Cualquier GPU CUDA compatible con BF16 (por ejemplo A100, H100, L4, RTX 4090) puede usar el backend `fla` para inferencia acelerada segun el repositorio.
- GPU de consumo: el modelo cabe en VRAM en GPUs de consumo de 16 GB o 24 GB (por ejemplo RTX 4090, RTX 5080) en FP32; en GPUs de 8-12 GB seria necesario convertir o reducir precision, algo no documentado oficialmente.
- Opciones de despliegue: el cargador YAML/PyTorch propio del repositorio `CSW33/Forecast`; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, y no hay ficheros GGUF publicados.
- Latencia y throughput: no disponible. No se publican numeros de tokens por segundo, TTFT ni tiempos de prefill.
- Requiere un `tokenizer.json` de Llama 2 obtenido localmente de una copia autorizada; no se distribuye con los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forecast 1.3B | 1.298.372.352 | 4.096 tokens | Recurrente (estado fijo) | MIT | Hugging Face (pesos safetensors) |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables identificados en la informacion proporcionada. Se trata de un modelo de arquitectura recurrente no estandar dentro de la familia de modelos de 1,3B parametros, y no se ha facilitado una comparativa oficial con transformers de tamano equivalente (Pythia, Qwen, Llama, etc.).

## Limitaciones y advertencias

- Modelo base: no ha sido ajustado para instrucciones ni conversacion; el texto generado puede no seguir comandos y puede continuar la entrada de forma impredecible.
- Solo inglés: la model card y los metadatos indican exclusivamente inglés; no hay soporte documentado para castellano u otros idiomas.
- Riesgo de alucinacion y de contenido sesgado o dañino: no se documentan evaluaciones de seguridad, sesgo ni toxicidad; el entrenamiento con FineWeb-Edu no garantiza ausencia de sesgos.
- Longitud de contexto limitada: 4.096 tokens de entrenamiento; no hay evidencia de generalizacion a secuencias mucho mas largas pese al estado recurrente de tamano fijo.
- Dependencia externa del tokenizador: requiere un `tokenizer.json` de Llama 2 de una copia autorizada; el repo no incluye el tokenizador y su licencia queda sujeta a los terminos del proveedor, distinta de la MIT del modelo.
- Requiere codigo propio: la inferencia utiliza el cargador PyTorch del repositorio Forecast, no un formato estandar (ni GGUF ni safetensors cargable por transformers); esto complica la integración en herramientas existentes.
- Licencia MIT para pesos, configuracion y model card, pero el dataset y el tokenizador tienen sus propios terminos que deben revisarse antes de uso comercial.
- Estado del arte sin validar: modelo muy reciente (publicado el 29/12/2026) con 0 descargas y 0 likes; no existen resultados de benchmarks ni revisiones independientes que permitan verificar su rendimiento.
- Precisión de pesos: los pesos se publican en FP32, lo que aumenta la huella de memoria; no hay cuantizaciones oficiales probadas.
- SHA-256 de `model.safetensors`: `b202386efbd756a466dc30f497e13d192dcb34a4fd1e76481a98743c410758a3` (util para verificar integridad).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSW33/Forecast-1.3B-100BFineWeb
- Repositorio de implementacion: https://github.com/CSW33/Forecast
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper o blog tecnico: no disponible
- Demostracion online: no disponible

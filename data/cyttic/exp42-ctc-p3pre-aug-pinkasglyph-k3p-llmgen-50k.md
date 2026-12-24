# cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k

## Resumen

`exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` es un modelo de reconocimiento de texto manuscrito (OCR/HTR) desarrollado por el usuario `cyttic` dentro del proyecto experimental "Pinkas pilot" (experimento 42, run `vit_p3pre_aug_k3`). Se trata de un lector basado en Vision Transformer con cabecera CTC, entrenado desde cero (pretrain from scratch) con similla 42 sobre un conjunto sintetico generado por LLM denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, orientado a glifos de escritura hebrea historica del tipo Pinkas (registros manuscritos de comunidades judias).

El modelo resuelve la tarea de transcripcion linea a linea de paginas manuscritas: recibe imagenes de texto y produce la secuencia de caracteres correspondiente mediante decodificacion greedy. Con 87.279.756 parametros (unos 87,3 M) y un tamano de repositorio de 0,3 GB en formato safetensors, es un modelo compacto pensado para investigacion academica en reconocimiento de escritura historica, no para produccion general.

Su relevancia actual es limitada y de nicho: se publica como artefacto reproducible de un experimento concreto (augmentation en tiempo de entrenamiento activada mediante `exp42_pinkas/pinkas_augment.py`) y con metricas de desarrollo modestas (CER 0,4080 y WER 0,9152 sobre 3 paginas y 108 lineas), lo que lo situa como una linea base experimental mas que como un modelo listo para uso. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 (aproximadamente 87,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, procesa imagenes de linea de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el dataset de entrenamiento es de glifos hebreos, segun la model card) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer con salida CTC (`vit CTC reader`), entrenado desde cero con semilla 42 sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k3p-llmgen-50k`. El entrenamiento incluye augmentation en tiempo de entrenamiento, implementada en `exp42_pinkas/pinkas_augment.py`. Los datos de referencia del dominio proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos historicos.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion detallada del dataset sintetico, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo CTC de reconocimiento). La innovacion tecnica declarada se limita al pipeline de augmentation y a la generacion sintetica de glifos mediante LLM. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR/OCR) linea a linea mediante decodificacion greedy con cabecera CTC.
- Transcripcion de glifos de escritura hebrea historica del dominio Pinkas (registros manuscritos).
- Procesamiento de imagenes de paginas con contraste estirado (contrast-stretched), segun la evaluacion de desarrollo.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara modo de razonamiento (thinking), vision general, audio ni capacidades multimodales mas alla de la lectura de imagenes de texto.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en glifos hebreos.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo puede transcribir lineas de manuscritos tipo Pinkas para alimentar bases de datos de investigacion genealogica e historica, aunque con la precision actual (CER 0,4080) requeriria revision humana.
- Linea base para experimentos de HTR: sirve como referencia reproducible (semilla 42, configuracion fija) para comparar tecnicas de augmentation o datos sinteticos en reconocimiento de escritura historica.
- Generacion de datos sinteticos y validacion de pipelines: el par modelo + dataset `heb-pinkasglyph-k3p-llmgen-50k` permite probar pipelines de entrenamiento CTC de extremo a extremo en entornos con pocos recursos (0,3 GB de pesos).
- Prototipado academico de OCR para lenguas de bajos recursos: su tamano reducido (87,3 M de parametros) permite iterar rapidamente en GPU consumer sobre corpus pequenos.
- Evaluacion de robustez frente a augmentation: al incluir `pinkas_augment.py`, el modelo facilita estudiar el efecto de tecnicas de aumento de datos en dominios de escritura historica.
- Investigacion sobre glifos sinteticos generados por LLM: permite analizar hasta que punto datos sinteticos `llmgen` transfieren a paginas reales del Pinkas Dataset.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4080 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,9152 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no corresponden a la tarea del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros en safetensors (repo de 0,3 GB), la inferencia en fp32 requiere aproximadamente 0,35 GB de pesos, mas memoria para activaciones de imagen, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente por el tamano del modelo; no se especifican GPU de referencia (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40 o incluso integradas con suficiente memoria).
- Opciones de despliegue: no disponible; al ser un ViT con cabecera CTC y pesos safetensors, requeriria un runtime de vision personalizado (no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k | 87,3 M | No aplica (vision) | HTR hebreo (ViT+CTC) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas de HTR historico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Precision limitada: CER 0,4080 y WER 0,9152 sobre solo 3 paginas de desarrollo (108 lineas), lo que indica un rendimiento insuficiente para transcripcion automatica sin revision humana.
- Evaluacion muy reducida: el conjunto de desarrollo es demasiado pequeno para extrapolar el rendimiento a corpus reales.
- Dominio restringido: entrenado sobre glifos sinteticos de tipo Pinkas; probable degradacion fuera de ese dominio o con otras manos, tintas y soportes.
- Sesgos conocidos: no disponibles de forma explicita; al derivar de un corpus historico concreto, hereda las caracteristicas de ese material.
- Riesgo de alucinacion: en modelos CTC la salida esta restringida al vocabulario de caracteres, pero puede producir transcripciones erroneas plausibles; requiere validacion.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir igual; ademas, los datos de referencia del Pinkas Dataset son CC-BY-4.0.
- Caveat de produccion: no se declara pipeline, runtime ni cuantizaciones; el despliegue requeriria implementar el preprocesado de imagen (contraste estirado, segmentacion de lineas) y la decodificacion CTC.
- Idiomas: no declarados en los metadatos del Hub; la model card sugiere hebreo, pero no se especifica el conjunto de caracteres.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset sintetico referenciado: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (no se proporciona URL directa en la informacion disponible)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); DOI no disponible en la informacion proporcionada.

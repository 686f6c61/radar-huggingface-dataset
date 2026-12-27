# cogniflex/litmus-text-en

## Resumen

Litmus Text (English) es un clasificador binario de deteccion de texto generado por IA para ingles, desarrollado por Cogniflex. Se construye sobre el encoder DeBERTa-v3-base de Microsoft (184 M de parametros) y anade una cabeza de clasificacion de dos capas (Dropout, Linear 768 a 256, ReLU, Dropout, Linear 256 a 2) sobre el token `[CLS]`. La salida es una probabilidad en dos clases: 0 para texto humano y 1 para texto generado por IA.

El modelo resuelve el problema de distinguir texto humano de texto sintetico en un contexto donde los generadores han mejorado mucho: la model card declara un AUROC de 0,9982 y un TPR@1%FPR de 98,36 % sobre el split `core` de su propio benchmark, frente a valores de 0,68-0,94 de varios detectores publicos comparados. Es relevante porque el entrenamiento include generaciones de nueve sistemas distintos (GPT, Claude, Gemini, DeepSeek, Qwen, Mistral, GLM, MiniMax) y evalua con generadores no vistos en entrenamiento (Grok y Kimi), lo que reduce el riesgo de sobreajuste a un unico proveedor.

El contexto de entrada esta limitado a 512 tokens, la licencia es Apache 2.0 y el peso en fp16 ocupa 368 MB, con latencias de 533 ms (p50) y 902 ms (p95) en CPU con dos hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con cabeza de clasificacion MLP sobre el token `[CLS]` |
| Parametros totales | 184.028.930 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length=512` en tokenizacion y entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, fp16 recomendado; 368 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), revision `v1.0` |
| Tarea | `text-classification` binaria (0 = humano, 1 = IA) |
| Modelo base | `microsoft/deberta-v3-base` |
| Tamano del repositorio | 0,4 GB |
| Calibracion | Temperatura 1,997; umbral por defecto 0,5 para FPR/TPR |
| Descargas / likes | 43 / 0 |

## Arquitectura y entrenamiento

El encoder es DeBERTa-v3-base, con representaciones desenredadas de atencion y contenido y embedding de posicion relativa revertido. Sobre la salida del primer token se aplica `Dropout(0,3) -> Linear(hidden_size, 256) -> ReLU -> Dropout(0,3) -> Linear(256, 2)`. El preprocesado normaliza todos los espacios en blanco antes de tokenizar, tanto en entrenamiento como en inferencia; segun la model card, esto elimina un atajo que el modelo original aprendia a partir de saltos de linea ausentes en corpus humanos. La inferencia debe hacerse con `padding` y `truncation` a 512 tokens y en modo `eval()`.

El entrenamiento usa 148.960 filas con clases globalmente equilibradas y un tope de 15.000 filas por fuente humana, con perdida de entropia cruzada sin ponderar; los autores advierten de que la distribucion no es equilibrada dentro de cada fuente (RAID y MAGE son mayoritariamente IA). El texto humano es anterior a 2022 y procede de RAID, correos AESLC, ELI5, resenas de polaridad de Amazon, la mitad humana de `rasbt/human-vs-ai-50k`, MAGE, CNN/DailyMail, arXiv, PG-19, Wikipedia, WritingPrompts y FineWeb (2019 y 2021). El texto IA procede de RAID (solo ataques limpios, de parafraseo y de sinonimos), MAGE, `rasbt/human-vs-ai-50k` sin las filas de Kimi (reservado como generador de benchmark) y 3.137 generaciones via OpenRouter replicadas tres veces de `deepseek-v4-flash`, `gemma-4-31b-it`, `gpt-6-luna`, `qwen3.8-flash`, `mistral-small-2603`, `claude-haiku-5.5`, `gemini-3.1-flash-lite`, `glm-5.3-flash` y `minimax-m3.1-flash`. El 45 % de los prompts pedian estilo humano o casual, y se eliminaron Markdown y preambulos de asistente.

La mitad de las muestras se recortaron aleatoriamente a 40-320 palabras. Los splits se generan con MD5 de los identificadores de documento fuente, y el texto humano extra anterior a 2022 se deduplica frente al benchmark con shingles de 8-gramas. El ajuste se hizo en fp16 sobre dos GPU Kaggle T4, dos epocas, learning rate 2e-5, tamano de lote 32, 6 % de warmup, 512 tokens y 6.000 filas de validacion; duro unas 3,1 horas y alcanzo un AUROC de validacion de 0,996.

## Capacidades

- Clasificacion binaria de autoridad: devuelve, mediante softmax, la probabilidad de que un texto en ingles haya sido generado por IA.
- Deteccion de ataques de evasion incluidos en entrenamiento: parafraseo y sustitucion de sinonimos (subconjunto de RAID).
- Cobertura de quince generos en el split `core` de evaluacion y de diecinueve generadores en el conjunto de entrenamiento.
- Generalizacion a generadores no vistos: Grok (`x-ai/grok-4.3`) y Kimi (`moonshotai/kimi-k2.6`) se mantienen fuera del entrenamiento.
- Entrada corta: fragmentos de hasta 512 tokens, con recortes aleatorios de 40-320 palabras durante el entrenamiento.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un cabezal clasificador.
- Inferencia en CPU viable para volumen medio: 533 ms de mediana con dos hilos en fp16.

## Casos de uso

- Moderacion de contenido en foros y comentarios: clasificar cada envio de hasta 512 tokens antes de publicarlo, usando el umbral 0,5 o uno mas alto para reducir falsos positivos sobre texto humano; la latencia de CPU permite integrarlo en la cola de moderacion sin GPU.
- Revision editorial y control de calidad de encargos: verificar que un articulo recibido de un colaborador no es texto sintetico generado por un modelo no declarado, troceando el documento en fragmentos de 512 tokens.
- Deteccion de envios masivos en formularios: puntuar respuestas abiertas de encuestas o candidaturas para marcar las que superan el umbral y pasarlas a revision humana, con la advertencia de que solo aplica a ingles.
- Filtrado de datos para entrenamiento: descartar documentos sinteticos en corpus ingleses antes de usarlos en el ajuste de otros modelos, para evitar contaminacion por texto generado.
- Auditoria academica y de publicaciones: senalar como senal complementaria (no como prueba) los textos que el clasificador marque con alta probabilidad, dentro de un proceso humano con apelacion; los controles pre-2022 del benchmark sirven para acotar la tasa de falsos positivos esperada.
- Evaluacion de proveedores y pipelines de generacion: comparar la tasa de deteccion sobre salidas propias de distintos modelos y validar que la mezcla de prompts y estilos no degrada el sistema.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| `cogniflex/litmus-text-en-bench`, split `core` | AUROC | 0,9982234651841575 |
| `cogniflex/litmus-text-en-bench`, split `core` | TPR@1%FPR | 0,9836423118865867 |
| Validacion durante el entrenamiento | Mejor AUROC | 0,996 |

Comparativa publicada en la model card sobre el split `core` (umbral 0,5; FPR y TPR calculados con ese umbral):

| Detector | AUROC | TPR a 1 % FPR |
|---|---:|---:|
| litmus-text-en v1.0 (este modelo) | 0,9982 | 98,36 % |
| litmus-text-lite-en v2.0 | 0,9976 | 97,06 % |
| tropa | 0,9843 | 78,08 % |
| fakespot | 0,9407 | 68,27 % |
| superannotate | 0,9255 | 18,21 % |
| desklib | 0,9239 | 59,00 % |
| rasbt | 0,8880 | 55,51 % |
| litmus-text-lite-en v1.0 | 0,7859 | 8,62 % |
| fastdetect* | 0,7838 | 22,79 % |
| binoculars* | 0,7177 | 8,40 % |
| hello_simpleai | 0,6802 | 3,82 % |

No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas: el modelo no es generativo. La latencia en CPU (dos hilos, fp16) es de 533 ms p50 y 902 ms p95.

## Requisitos de hardware

- VRAM en fp16: unos 368 MB de pesos (0,37 GB); con activaciones y lotes pequenos, menos de 1 GB. En fp32, aproximadamente 736 MB de pesos.
- GPU recomendadas: cualquier GPU consumer reciente basta (RTX 3060, RTX 4060, RTX 4090); en servidor, T4, L4, A100 o H100 estan sobredimensionadas para un encoder de 184 M.
- CPU: viable y recomendada para volumen moderado; 533 ms p50 por texto con dos hilos, sin medicion publicada de throughput agregado.
- Despliegue: la model card proporciona un script de PyTorch con `transformers` y `safetensors`. No se documentan recetas oficiales para vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no se distribuye; el checkpoint va envuelto en un modulo `RoBERTaDetector` propio, por lo que hay que instanciarlo manualmente en lugar de usar `AutoModelForSequenceClassification`.
- Cuantizacion: no se han publicado pesos cuantizados ni aceleracion medida para int8 o int4.
- Limitacion de lote: la latencia se ha medido por secuencia de dos textos; no hay datos de escalado con batching.

## Comparativa con modelos similares

| Modelo | Encoder | Parametros | Contexto | AUROC | TPR@1%FPR | Licencia | CPU p50 / p95 |
|---|---|---|---|---|---|---|---|
| cogniflex/litmus-text-en v1.0 | DeBERTa-v3-base | 184 M | 512 tokens | 0,9982 | 98,36 % | Apache 2.0 | 533 / 902 ms (2 hilos) |
| cogniflex/litmus-text-lite-en v2.0 | RoBERTa-base | 125 M | no disponible | 0,9976 | 97,06 % | no disponible | 332 / 618 ms (2 hilos) |
| tropa | no disponible | no disponible | no disponible | 0,9843 | 78,08 % | no disponible | no disponible |
| fakespot | no disponible | no disponible | no disponible | 0,9407 | 68,27 % | no disponible | no disponible |
| desklib | no disponible | no disponible | no disponible | 0,9239 | 59,00 % | no disponible | no disponible |
| rasbt | no disponible | no disponible | no disponible | 0,8880 | 55,51 % | no disponible | no disponible |

La diferencia clave frente a Lite es el tamano y el encoder: Litmus Text usa DeBERTa-v3-base y Lite usa RoBERTa-base, con un 36 % menos de latencia en CPU. Cogniflex tambien publica un detector de imagenes, `cogniflex/sepia-image`, para la parte visual.

## Limitaciones y advertencias

- Solo admite ingles: el sufijo `-en` identifica el idioma y no hay evaluacion en otros idiomas. Aplicarlo a texto en castellano u otros idiomas no es valido.
- Ventana maxima de 512 tokens: documentos largos deben trocearse y agregarse; la model card no especifica una regla de agregacion (por ejemplo, maximo o media de puntuaciones) ni su efecto sobre el FPR.
- Riesgo de falsos positivos sobre texto humano con estilo pulido o traducido, y falsos negativos sobre IA editada, humanos colaborando en la redaccion o generadores ausentes de la mezcla de entrenamiento.
- Los textos humanos de entrenamiento son anteriores a 2022 y los de FineWeb se limitan a 2019 y 2021; el rendimiento puede degradarse frente a texto humano contemporaneo con marcas de estilo de la era de los asistentes conversacionales.
- El benchmark principal es propio (`cogniflex/litmus-text-en-bench`) y las metricas figuran como `verified: false`; la comparativa con otros detectores tambien la publica el autor. No hay replicacion independiente.
- La calibracion depende de una temperatura de 1,997; el umbral 0,5 produce el FPR y TPR declarados, pero cualquier cambio de umbral exige recalibrar en el dominio de destino.
- Requiere un preprocesado especifico: normalizar todos los espacios en blanco y recortar con `max_length=512`. No hacerlo altera las probabilidades y degrada el resultado.
- No es prueva de autoria: no debe usarse como evidencia concluyente en procesos academicos o legales sin revision humana y posibilidad de apelacion.
- La licencia Apache 2.0 permite uso comercial, pero la model card no indica garantia alguna de precisión en produccion ni acuerdos de nivel de servicio.
- No se han publicado pesos cuantizados, recetas oficiales para servidores de inferencia (vLLM, TGI, Ollama) ni datos de rendimiento con lotes grandes.
- No hay informacion sobre sesgos por demografia, dialecto o registro mas alla del balanceo global de clases y el tope de 15.000 filas por fuente humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/litmus-text-en
- Variante lite: https://huggingface.co/cogniflex/litmus-text-lite-en
- Detector de imagenes de la familia: https://huggingface.co/cogniflex/sepia-image
- Dataset de generaciones: https://huggingface.co/datasets/cogniflex/litmus-text-en-generations
- Dataset de evaluacion: https://huggingface.co/datasets/cogniflex/litmus-text-en-bench
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio fuente citado (receta de entrenamiento, commit `cc438d6`): no disponible como enlace en la informacion proporcionada

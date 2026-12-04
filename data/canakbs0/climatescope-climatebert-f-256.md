# canakbs0/climatescope-climatebert-f-256

## Resumen

ClimateScope-ClimateBERT-F-256 es un clasificador binario de parrafos de texto en ingles que distingue si un fragmento de un informe corporativo de sostenibilidad o ESG contiene una divulgacion climatica sustantiva (emisiones GEI, alcances 1/2/3, objetivos net-zero, riesgos fisicos o de transicion, gobernanza TCFD/ISSB) frente a texto ESG no climatico (seguridad, gobernanza general, recursos humanos, agua, residuos, contaminantes locales). Lo desarrolla el usuario de Hugging Face canakbs0 como primera etapa ("gatekeeper") de una arquitectura de dos fases denominada ClimateScope.

El modelo es un fine-tuning del checkpoint climatebert/distilroberta-base-climate-f, un DistilRoBERTa de 82,3 millones de parametros que ya habia recibido 48 horas de preentrenamiento adaptativo de dominio (DAPT) sobre literatura climatica publica. Sobre esa base se entrena una cabeza de clasificacion con 452 parrafos de entrenamiento y 118 de validacion, en FP32 y con una longitud maxima de 256 tokens.

Su relevancia practica es la reduccion de coste en pipelines de analisis ESG: segun el autor, filtra entre el 77,6 % y el 82 % de las palabras de un informe antes de pasarlas a un LLM de extraccion estructurada en la segunda etapa, lo que abarata y acelera el proceso completo. El modelo es pequeno (317,4 MB en safetensors), se ejecuta en CPU de portatil y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, 6 capas) con cabeza de clasificacion binaria |
| Parametros totales | 82.300.418 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento; el backbone admite hasta 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 317,4 MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone climatebert/distilroberta-base-climate-f, un DistilRoBERTa de 6 capas y 82,3 millones de parametros que incorpora preentrenamiento adaptativo de dominio sobre 48 horas de texto climatico publico. Sobre el se anade una cabeza de clasificacion binaria (0 = no climatico, 1 = climatico) y se afina con descenso de gradiente estandar, sin RLHF ni DPO, ya que se trata de una tarea supervisada de clasificacion.

El conjunto de entrenamiento consta de 452 parrafos narrativos ("body") procedentes de 8 empresas de 6 sectores (131 positivos, 321 negativos), y la validacion de 118 parrafos de 2 empresas no vistas (Phillips 66 y Triple Flag Precious Metals, 49 positivos). Los hiperparametros se seleccionaron mediante un barrido de learning rate (1e-5, 2e-5, 3e-5) y una ablacion de longitud (256 frente a 512): finalmente 3e-5 con decaimiento lineal, warmup_ratio 0.06, batch efectivo de 32 (8 x 4 de acumulacion), hasta 8 epocas con early stopping (paciencia 3 sobre Macro F1 de validacion), weight_decay 0.01, optimizador AdamW y precision FP32 (sin fp16 ni bf16). El entrenamiento se ejecuto en dos GPU T4 de Kaggle y se confirma con tres semillas (42, 123, 2025); el checkpoint publicado corresponde a la semilla 42. El split de test "sagrado" (Shell plc y Sims Limited, n=180) no se toco durante la seleccion de modelo.

## Capacidades

- Clasificacion binaria de parrafos: decide si un parrafo narrativo contiene divulgacion climatica sustantiva o no.
- Deteccion de tematicas climaticas concretas: emisiones GEI, alcances 1/2/3, objetivos net-zero, riesgos fisicos y de transicion, gobernanza TCFD/ISSB y transicion energetica.
- Discriminacion frente a ESG no climatico: seguridad, gobernanza, recursos humanos, agua, residuos y contaminantes atmosfericos locales se etiquetan como negativos.
- Filtrado de alta recall orientado a pre-filtrado: prioriza no perder parrafos positivos antes de una etapa posterior de extraccion con LLM.
- Inferencia en CPU y GPU: funciona en portatil sin acelerador, lo que permite procesar informes completos localmente.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador de texto puro.
- Capacidad multilingue limitada al ingles; el autor declara explicitamente fuera de alcance el texto no ingles.

## Casos de uso

- Pre-filtrado de informes ESG corporativos: se pasa cada parrafo narrativo del PDF por el modelo y solo los positivos avanzan a la etapa 2 (extraccion estructurada con un LLM), logrando una reduccion de palabras del orden del 77-82 % y un ahorro proporcional en coste de tokens.
- Extraccion selectiva de tablas Markdown: identificando las paginas con parrafos positivos ("positive_pages") se puede limitar la conversion a Markdown y el parseo de tablas a esas secciones, reduciendo ruido y tiempo de proceso.
- Analisis de divulgacion TCFD/ISSB: el modelo separa los parrafos que abordan gobernanza climatica, estrategia, gestion de riesgos y metricas de los que tratan otros asuntos de gobernanza, util para auditar la cobertura de los cuatro pilares.
- Seguimiento de compromisos net-zero: al aislar los parrafos con objetivos de descarbonizacion se pueden construir series temporales de menciones y comparar la evolucion entre ejercicios de una misma empresa.
- Procesamiento por lotes en infraestructura modesta: con 12,72 parrafos/s en CPU de portatil, un informe de 500 parrafos se procesa en unos 39 segundos, lo que permite integrarlo en un script nocturno sin GPU.
- Triaje en pipelines de due diligence: en un analisis de cartera de decenas de empresas, el filtro previo reduce el volumen que llega a los modelos caros y permite priorizar que informes requieren revision humana.
- Etiquetado asistido para construir corpus: las predicciones con umbral 0.50 pueden servir como pre-etiquetado de grandes volumenes de texto ESG, que luego se revisan manualmente para ampliar el conjunto de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el split de test no visto de Shell plc y Sims Limited (n=180, umbral 0.50):

| Modelo | Max len | Semillas | Macro F1 | Recall (1) | Precision (1) | PR-AUC | Reduccion de palabras |
|---|---:|---|---:|---:|---:|---:|---:|
| ClimateScope-ClimateBERT-F-256 (este modelo) | 256 | 42, 123, 2025 | 0,9275 ± 0,0045 | 0,8682 ± 0,0134 | 0,9107 ± 0,0124 | 0,9633 ± 0,0014 | 77,6 ± 0,4 % |
| ClimateBERT-F @512 | 512 | 42 | 0,9236 | 0,8837 | 0,8837 | 0,9599 | 76,7 % |
| DistilRoBERTa + mini-DAPT propio | 512 | 42 | 0,9018 | 0,7674 | 0,9429 | 0,9520 | 80,3 % |
| DistilRoBERTa sin DAPT | 512 | 42 | 0,8946 | 0,7674 | 0,9167 | 0,9471 | 78,8 % |
| DeBERTa-v3-base (184 M) | 512 | 42 | 0,8704 | 0,8837 | 0,7451 | 0,9040 | 72,9 % |
| TF-IDF + regresion logistica | — | 42 | 0,8438 | 0,6279 | 0,9310 | 0,8686 | 83,7 % |
| ClimateBERT zero-shot | 512 | 42 | 0,6242 | 1,0000 | 0,3945 | 0,7135 | 42,3 % |

Desglose por empresa (semilla 42): Shell plc (n=90, 30 positivos) Macro F1 0,9084, recall 0,8000, precision 0,9600, PR-AUC 0,9831 (TP=24, FP=1, FN=6, TN=59); Sims Limited (n=90, 13 positivos) Macro F1 0,9383, recall 1,0000, precision 0,8125, PR-AUC 0,9886 (TP=13, FP=3, FN=0, TN=74).

Benchmark externo con etiquetado humano (climatebert/climate_detection, test, n=400): precision 1,0000, PR-AUC 0,9625, recall 0,5531, Macro F1 0,6202. El autor atribuye el recall mas bajo a que su frontera de "climatico" es mas estricta que el prior mas amplio de sostenibilidad de ClimateBERT.

Latencia declarada: 237,19 parrafos/s en Tesla T4 con batch 16 (4,22 ms/parrafo, unos 2,1 s para un informe de 500 parrafos); 12,72 parrafos/s en CPU de portatil con batch 16 (78,64 ms/parrafo, unos 39,3 s para 500 parrafos).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia con batch pequeno; el checkpoint pesa 317,4 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta mediciones en Tesla T4. Tambien funciona en A100, H100 y RTX 4090 sin aprovechar su capacidad, dado el tamano del modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1650 o incluso iGPU con suficiente memoria compartida.
- Despliegue: compatible con la pipeline text-classification de Transformers, con Text Generation Inference (TGI) para clasificacion, con ONNX Runtime y con llama.cpp/Ollama solo si se convierte a GGUF (no se publican pesos GGUF). vLLM no es la via natural para un encoder de clasificacion de este tamano.
- Throughput: 237,19 parrafos/s en T4 (batch 16); 12,72 parrafos/s en CPU de portatil (batch 16).
- Almacenamiento: 0,3 GB de repositorio; el modelo completo en FP32 ocupa 317,4 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro F1 (test del autor) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| ClimateScope-ClimateBERT-F-256 | 82,3 M | 256 | Clasificacion climatica binaria | 0,9275 | Apache 2.0 | Hugging Face (0 descargas) |
| climatebert/distilroberta-base-climate-f (base) | 82,3 M | 512 | Clasificacion climatica (zero-shot en el test del autor) | 0,6242 | No disponible en la informacion | Hugging Face |
| DeBERTa-v3-base afinado (E4 del autor) | 184 M | 512 | Clasificacion climatica binaria | 0,8704 | No disponible en la informacion | No disponible |
| TF-IDF + regresion logistica (E1 del autor) | No aplica | No aplica | Clasificacion climatica binaria | 0,8438 | No disponible en la informacion | No disponible |

La comparativa se limita a las variantes evaluadas por el propio autor; no se dispone de datos de otros clasificadores climaticos publicos con los que contrastar en igualdad de condiciones.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeno (452 parrafos de 8 empresas) y el de validacion tambien (118 parrafos de 2 empresas); la generalizacion a otros sectores, idiomas o formatos de informe no esta demostrada.
- El test "sagrado" solo cubre dos empresas (Shell plc y Sims Limited, n=180); las metricas pueden no reproducirse en otras companias.
- Seis de los diez errores del test son falsos negativos en Shell plc, todos ellos por divulgaciones implicitas; el modelo tiende a perder texto climatico redactado de forma indirecta.
- El benchmark externo climate_detection muestra un recall de 0,5531: en dominios con un prior de sostenibilidad mas amplio, el modelo deja pasar mas de la mitad de los positivos.
- Solo ingles. El autor declara fuera de alcance el texto no ingles, el texto escaneado o con OCR corrupto y las filas de tabla sin limpiar; se entreno exclusivamente con parrafos narrativos limpios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: el umbral 0.50 es un parametro de diseno y debe recalibrarse si cambia la distribucion de entrada.
- No debe usarse para puntuacion ESG automatizada, asesoramiento de inversion, determinacion de greenwashing ni certificacion regulatoria sin revision humana; el propio autor lo excluye explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base climatebert/distilroberta-base-climate-f debe verificarse por separado; su licencia no se detalla en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- El autor no publica pesos cuantizados ni variantes GGUF/ONNX, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canakbs0/climatescope-climatebert-f-256
- Modelo base: https://huggingface.co/climatebert/distilroberta-base-climate-f
- Dataset de evaluacion externa: https://huggingface.co/datasets/climatebert/climate_detection
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.

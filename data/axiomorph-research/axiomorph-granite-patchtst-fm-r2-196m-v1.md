# axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1

## Resumen

Axiomorph-Granite-PatchTST-FM-R2-196M-v1 es un modelo fundacional de series temporales de 195,6 millones de parametros, desarrollado por axiomorph-research como derivado compacto de ibm-granite/granite-timeseries-patchtst-fm-r2 y de Axiomorph-Granite-PatchTST-FM-R2-v1. Su proposito es la prediccion probabilistica zero-shot de series temporales: dado un historial, emite 99 cuantiles (0,01 a 0,99) monotonicos, lo que permite construir intervalos de prediccion calibrados sin reentrenamiento.

La relevancia del modelo radica en que reduce un 49,15 % los parametros respecto a su padre de 384,6 M (30 capas) manteniendo la misma arquitectura PatchTST con 15 capas Conformer, anchura oculta de 1024, 16 cabezas de atencion y una ventana de contexto de 8192 pasos. En el benchmark GIFT-Eval de 97 configuraciones obtiene 0,48183 de CRPS normalizado y 18,820 de MSIS medio, superando a Chronos-2, Granite-PatchTST-FM-r1, Granite-FlowState-r1.1 y TimesFM-2.5, con una latencia por lotes 1,24 veces menor en A100-80GB.

Se distribuye bajo licencia Apache-2.0 en un checkpoint safetensors de 746 MB en float32, cargable con PatchTSTFMForPrediction de tsfm_public y trust_remote_code=False.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTST con capas Conformer (15 capas), d_model=1024, 16 cabezas de atencion |
| Parametros totales | 195.550.352 (195,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 pasos |
| Tipos de cuantizacion | float32 (nativo y recomendado); bfloat16 y float16 para computo/exportacion (la model card se trunca en este punto) |
| Idiomas soportados | no aplica (modelo de series temporales; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 746 MB en float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura PatchTST con backbone de capas Conformer: fragmenta la serie temporal en parches, los proyecta a un espacio de 1024 dimensiones con 16 cabezas de atencion y procesa hasta 8192 pasos de contexto. La salida es una distribucion probabilistica nativa de 99 cuantiles monotonicos en el rango 0,01..0,99, pensada para forecasting con intervalos calibrados. Incluye normalizacion RevIN, cuya precision numerica se preserva en float32.

El entrenamiento es estrictamente zero-shot respecto a los benchmarks evaluados: la model card indica que el post-procesado uso unicamente Salesforce/GiftEvalPretrain (con testdata_leakage: "No") y series temporales sinteticas multi-regimen, sin solapamiento con los splits de test de GIFT-Eval ni con fev-bench. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este dominio). El modelo es un derivado afinado (base_model:finetune) de Axiomorph-Granite-PatchTST-FM-R2-v1, a su vez derivado de ibm-granite/granite-timeseries-patchtst-fm-r2.

## Capacidades

- Forecasting probabilistico zero-shot de series temporales univariadas y multivariadas con 99 cuantiles monotonicos (0,01..0,99).
- Ventana de contexto larga de 8192 pasos, util para estacionalidades de periodo largo.
- Intervalos de prediccion calibrados medidos por MSIS (18,820 de media en GIFT-Eval).
- Rollouts multi-paso iterativos con verificacion de estabilidad numerica.
- Robustez ante regimenes extremos: series constantes, valores faltantes o NaN, tendencias lineales y con deriva, cambios de nivel (step shifts) y escalas de 1e6, con 0 salidas no finitas y 0 violaciones de orden de cuantiles.
- Carga directa con PatchTSTFMForPrediction de tsfm_public sin trust_remote_code.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es un modelo numerico especializado en series temporales.

## Casos de uso

- Prediccion de demanda en retail y energia: el modelo emite cuantiles que permiten dimensionar stock o reservas de generacion con intervalos de confianza calibrados, sin reentrenar por serie gracias a su caracter zero-shot.
- Monitorizacion de infraestructura y SRE: forecasting de metricas (latencia, CPU, trafico) con ventana de 8192 pasos para detectar desviaciones respecto a la banda de cuantiles esperada.
- Planificacion financiera y presupuestaria: proyecciones de ingresos o gastos con bandas P1-P99 que cuantifican el riesgo de escenarios extremos.
- Modelo co-residente junto a un LLM local: su huella de 746 MB en float32 cabe en GPUs consumer de 8 GB o en equipos Apple Silicon de 16 GB de memoria unificada, permitiendo que un asistente local consulte predicciones numericas.
- Despliegue en edge y mini-PC: el checkpoint inferior a 1 GB facilita inferencia local en cajas edge o dispositivos con memoria limitada.
- Evaluacion comparativa de pipelines de forecasting: al ser un modelo de referencia zero-shot con resultados publicados en GIFT-Eval y fev-bench, sirve como baseline reproducible para validar modelos propios.
- Analisis de series con datos faltantes: los stress tests verifican comportamiento estable con NaN y huecos, adecuado para sensores con perdidas intermitentes.

## Benchmarks y rendimiento

Resultados oficiales en el suite GIFT-Eval de 97 configuraciones (CRPS y MASE normalizados frente a Seasonal_Naive; menor es mejor):

| Modelo | Parametros | Licencia | Norm CRPS | Norm MASE | Mean MSIS | Victorias frente a este modelo |
|---|---:|---|---:|---:|---:|---:|
| Granite-PatchTST-FM-r2 (padre IBM) | 384,6 M | Apache-2.0 | 0,46717 | 0,68460 | 19,802 | 39/97 |
| Axiomorph-Granite-PatchTST-FM-R2-196M-v1 | 195,6 M | Apache-2.0 | 0,48183 | 0,70338 | 18,820 | — |
| Chronos-2 | 120 M | Apache-2.0 | 0,48542 | 0,69779 | 19,707 | 50/97 |
| Granite-PatchTST-FM-r1 | 384,6 M | Apache-2.0 | 0,48765 | 0,71706 | 19,322 | 63/97 |
| Granite-FlowState-r1.1 | no disponible | Apache-2.0 | 0,49013 | 0,70139 | 31,474 | 66/97 |
| TimesFM-2.5 | 200 M | Apache-2.0 | 0,49029 | 0,70503 | 22,253 | 64/97 |
| Chronos-2-Synth | 120 M | Apache-2.0 | 0,49584 | 0,72031 | 19,118 | — |
| Moirai-2.0 (recursivo) | 11 M | Apache-2.0 | 0,53448 | 0,77088 | 21,127 | — |

Desglose por horizonte en GIFT-Eval:

| Horizonte | Configuraciones | Norm CRPS | Norm MASE | Mean MSIS |
|---|---:|---:|---:|---:|
| Corto | 55 | 0,50134 | 0,67858 | 21,951 |
| Medio | 21 | 0,45737 | 0,72368 | 15,010 |
| Largo | 21 | 0,45748 | 0,75105 | 14,429 |
| Global | 97 | 0,48183 | 0,70338 | 18,820 |

Verificacion pareada en fev-bench (18 tareas) frente al padre de 384,6 M y 30 capas:

| Metrica | 196M (15 capas) frente a padre 384,6M (30 capas) |
|---|---|
| Parametros | 195.550.336 (-49,15 %, safetensors de 746 MB) |
| Latencia GPU por lotes (64 x 1024 -> 96, A100-80GB, FP32) | 122,1 ms frente a 151,6 ms (1,24x mas rapido) |
| Ratio MASE pareado | 1,0062x (+0,62 %, 7/18 victorias; media 1,681 frente a 1,710) |
| Ratio SQL pareado | 1,0109x (+1,09 %; media 1,3543 frente a 1,3536) |
| Violaciones no finitas / de orden en stress tests | 0 / 0 (5/5 comprobaciones superadas) |

## Requisitos de hardware

- VRAM estimada para inferencia: 746 MB en float32 (recomendado); bfloat16/float16 reducen la huella aproximadamente a la mitad (la model card se trunca en ese apartado).
- GPU verificada: NVIDIA A100-80GB, donde se midio la latencia de 122,1 ms para un lote 64 x 1024 -> 96 en float32.
- Cabe en GPUs consumer de 8 GB como modelo co-residente junto a un LLM principal, y en equipos Apple Silicon de 16 GB de memoria unificada.
- Despliegue en mini-PC y cajas edge: el checkpoint inferior a 1 GB lo hace viable en entornos con memoria limitada.
- Opciones de despliegue: carga nativa mediante transformers y PatchTSTFMForPrediction de tsfm_public con trust_remote_code=False; el tag endpoints_compatible indica compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 122,1 ms por lote de 64 series de 1024 pasos con horizonte 96 en A100-80GB FP32; 1,24x mas rapido que el padre de 30 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Norm CRPS (GIFT-Eval) | Mean MSIS | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Axiomorph-Granite-PatchTST-FM-R2-196M-v1 | 195,6 M | 8192 pasos | 0,48183 | 18,820 | Apache-2.0 | Hugging Face |
| Granite-PatchTST-FM-r2 (IBM) | 384,6 M | no disponible | 0,46717 | 19,802 | Apache-2.0 | Hugging Face |
| Chronos-2 | 120 M | no disponible | 0,48542 | 19,707 | Apache-2.0 | Hugging Face |
| TimesFM-2.5 | 200 M | no disponible | 0,49029 | 22,253 | Apache-2.0 | Hugging Face |
| Moirai-2.0 (recursivo) | 11 M | no disponible | 0,53448 | 21,127 | Apache-2.0 | Hugging Face |

Frente al padre IBM de 384,6 M, este modelo cede 0,01466 puntos de CRPS normalizado pero mejora el MSIS (18,820 frente a 19,802) y reduce parametros y latencia a la mitad aproximadamente. Frente a Chronos-2 y TimesFM-2.5, de tamano comparable, obtiene mejor CRPS y mejor MSIS, con 50/97 y 64/97 victorias pareadas respectivamente.

## Limitaciones y advertencias

- La model card esta truncada en la seccion de representaciones numericas: los datos de bfloat16/float16 y cualquier apartado posterior no estan disponibles.
- El modelo no procesa texto ni idiomas: no debe usarse para tareas de NLP, generacion o razonamiento.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- Aunque se declara zero-shot estricto, las garantias dependen de la afirmacion del autor sobre ausencia de solapamiento con GIFT-Eval y fev-bench; no hay auditoria externa publicada.
- El rendimiento en series fuera de los regimenes evaluados (por ejemplo, periodicidades superiores a la ventana de 8192 pasos o dominios muy distintos del pretrain) no esta documentado.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar los terminos del modelo base IBM Granite del que deriva.
- Los datos de latencia corresponden a una unica configuracion de hardware (A100-80GB, FP32) y a un tamano de lote concreto; no hay garantias de rendimiento en otros dispositivos.
- No se dispone de informacion sobre sesgos, ya que el dominio es numerico y no textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1
- Modelo base Axiomorph: https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1
- Modelo base IBM Granite: https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.

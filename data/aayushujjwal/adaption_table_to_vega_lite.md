# aayushujjwal/adaption_table_to_vega_lite

## Resumen

`adaption_table_to_vega_lite` es un adaptador LoRA (PEFT) entrenado mediante supervisión fina (SFT) sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo de tipo híbrido Nemotron H de 120.000 millones de parámetros. Lo desarrolla el usuario `aayushujjwal` utilizando AutoScientist, la plataforma de Adaption Labs, y su propósito específico es transformar tablas de datos en especificaciones de visualización Vega-Lite.

El adaptador está pensado para una única tarea de dominio: la generación de código Vega-Lite a partir de tablas. No es un modelo generalista, sino un ajuste fino de bajo rango (r=64) que modifica las proyecciones de atención del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`) para especializarlo en análisis y visualización de datos. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors con precisión FP32.

Es relevante como ejemplo de un flujo de trabajo de adaptación automatizada (AutoScientist) sobre un modelo grande MoE, orientado a una tarea concreta de generación de código declarativo. La licencia es "other" y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido Nemotron H (modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base declara 120B en su nombre |
| Parametros activos | No disponible (el modelo base es MoE según su nombre: A12B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se guarda en FP32; no se declara cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (PEFT / LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo de arquitectura híbrida Nemotron H con mezcla de expertos (MoE), según la nomenclatura del modelo base. El ajuste es un LoRA con rango 64, alpha 128, dropout 0 y módulos entrenables `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se realizó en precisión mixta BF16 con pesos maestros LoRA en FP32, guardados directamente como tensores float32 sin cuantización.

Los hiperparámetros declarados incluyen 3 épocas, learning rate 0,0002, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max_grad_norm 1, `train_on_inputs` desactivado y batch size "max". El entrenamiento se hizo con SFT en formato de chat sobre 19.320 filas de datos adaptados, con una distribución de dominios dominada por `data-analysis-visualization` (52%), seguida de `code` (12%), `corporate-business` (10%), `math` (5%), `technology` (5%), `science` (4%) y otros dominios minoritarios.

La evaluación declarada mide la tasa de victoria frente al modelo base en un conjunto de test retenido dentro de la distribución y en un conjunto más amplio de dominio. El único resultado proporcionado es una tasa de victoria del 18% en `data-analysis-visualization`.

## Capacidades

- Generación de especificaciones Vega-Lite a partir de tablas de datos, tarea principal para la que fue ajustado.
- Generación de código en el dominio de análisis y visualización de datos.
- Razonamiento matemático y de análisis de datos, heredado del modelo base y reforzado parcialmente por el dataset de entrenamiento.
- Conversación en formato chat (el entrenamiento usa `data_format: chat`).
- Capacidades multilingües: limitadas al inglés según la metadata declarada.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación automática de gráficos Vega-Lite desde tablas: el adaptador recibe una tabla en formato textual o estructurado y produce una especificación Vega-Lite válida, reduciendo el trabajo manual de definir codificación de canales, escalas y marcas.
- Integración en pipelines de business intelligence: un servicio que reciba consultas o extractos de datos y devuelva visualizaciones listas para renderizar en un frontend basado en Vega-Lite.
- Asistentes de análisis exploratorio: dado un conjunto de datos tabular, el modelo propone visualizaciones adecuadas (barras, líneas, dispersión) como paso previo a la inspección humana.
- Generación de código en notebooks: el adaptador puede insertarse en un flujo de análisis para convertir DataFrames en celdas con especificaciones Vega-Lite.
- Automatización de informes: generación de visualizaciones estandarizadas a partir de tablas de resultados en informes periódicos.
- Prototipado rápido de dashboards: producción de especificaciones Vega-Lite que luego se ajustan manualmente, acelerando la creación de paneles.
- Evaluación de técnicas de adaptación LoRA sobre modelos MoE grandes: el adaptador sirve como referencia reproducible del flujo AutoScientist con hiperparámetros documentados.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| data-analysis-visualization | 18% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` para inferencia.
- VRAM estimada para el modelo base en BF16: no disponible en la información proporcionada; por el tamaño declarado (120B) no cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base se requerirían GPUs de centro de datos (A100, H100 o similares).
- No cabe en GPU de consumo (RTX 4090, etc.) en precisión completa.
- Opciones de despliegue: el ejemplo de la model card usa `transformers`, `peft` y `accelerate`, con `merge_and_unload()` para fusionar el adaptador en el modelo base. No se declaran opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia, el único punto de comparación documentado es el propio modelo base, frente al cual el adaptador obtiene una tasa de victoria del 18% en `data-analysis-visualization`.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (tablas a Vega-Lite); su uso fuera de ese dominio no está respaldado por evaluación.
- La tasa de victoria frente al modelo base es del 18% en el dominio evaluado, lo que indica una mejora moderada y no una superioridad generalizada.
- El idioma declarado es únicamente inglés.
- La licencia es "other"; no se especifican los términos de uso comercial en la información disponible, por lo que debe revisarse antes de un uso en producción.
- El adaptador depende del modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`; sus requisitos de hardware y licencia se heredan del base.
- Riesgo de alucinación en especificaciones Vega-Lite: no se han publicado evaluaciones de validez sintáctica o semántica de las visualizaciones generadas.
- No se declaran sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repositorio no tiene descargas ni likes registrados, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aayushujjwal/adaption_table_to_vega_lite
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Adaption Labs: https://adaptionlabs.ai

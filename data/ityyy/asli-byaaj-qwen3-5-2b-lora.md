# Ityyy/asli-byaaj-qwen3.5-2b-lora

## Resumen

AsliByaaj (असली ब्याज, "interés real") es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario Ityyy. Su función es extraer los términos de una oferta de préstamo escrita en inglés, hindi o hinglish y devolverlos como JSON estructurado con nueve campos (principal, meses, tipo de tasa, tasa, tipo de comisión, valor de comisión, GST sobre comisión, seguro y otros cargos). El cálculo del APR real no lo hace el modelo: lo delega en un motor determinista (`apr_engine.py`) que aplica el método del Key Facts Statement del RBI (TIR mensual x 12 sobre el importe neto desembolsado).

El adaptador es relevante porque ataca un problema concreto del mercado crediticio indio: según los datos del autor, la tasa anunciada infravalora el APR real en unos 11,7 puntos porcentuales de media, y hasta 22,6 pp en ofertas "x% flat al mes". El repositorio ocupa 0,1 GB, se distribuye en formato PEFT/safetensors y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi y hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-2B con LoRA de rango 16 y alpha 32 aplicado a las capas de atención (la model card se corta en ese punto). El modelo base es un transformer de 2.000 millones de parámetros; el adaptador añade un conjunto reducido de pesos entrenables que especializan al modelo en una tarea de extracción estructurada. La inferencia se realiza con decodificación greedy y la plantilla de chat con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

El entrenamiento se hizo sobre datos sintéticos generados por el propio autor, con una pérdida que llegó aproximadamente a cero, lo que indica un ajuste muy fuerte a la familia de tareas del generador. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La evaluación se realizó con `evaluate_extract.py` y `kaggle_eval_v2.py`, comparando contra el modelo base con instrucción de esquema y dos ejemplos few-shot, y contra un adaptador de Qwen3-4B-Base entrenado con Adaption AutoScientist (10 épocas, lr 1e-5).

## Capacidades

- Extracción de términos de préstamo a JSON con nueve campos: principal, meses, rate_type, rate_pct, fee_type, fee_value, gst_on_fee, insurance y other_charges.
- Comprensión de ofertas en inglés, hindi y hinglish.
- Manejo de tres tipos de préstamo: flat_annual, flat_monthly y reducing_annual.
- Salida JSON válida en el 100% de los casos en el conjunto de test del generador (n=400) y en el 97,5% de un conjunto externo de 40 ofertas escritas a mano.
- No realiza cálculos matemáticos: el APR se calcula externamente con `apr_engine.py`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Extracción de condiciones en comparadores de préstamos: el adaptador convierte ofertas en texto libre (correos, SMS, fichas de app) en JSON estructurado que alimenta un motor de cálculo de APR, permitiendo comparar productos de distintos prestamistas con una métrica homogénea.
- Cumplimiento normativo y transparencia: un prestamista o intermediario puede usar el modelo para verificar que el Key Facts Statement que entrega al cliente refleja el APR real según el método del RBI, detectando discrepancias entre la tasa anunciada y la efectiva.
- Atención al cliente en banca: integrado en un chatbot, el modelo extrae los términos de la oferta que el usuario pega en la conversación y devuelve un desglose del coste real, reduciendo la carga de agentes humanos.
- Análisis de cartera de ofertas: procesar lotes de mensajes de prestamistas para construir un dataset de tasas efectivas y detectar patrones de publicidad engañosa en el mercado indio.
- Generación de fichas explicativas multilingües: a partir del JSON extraído, un pipeline posterior puede generar explicaciones en hindi o inglés para el solicitante, usando `asli_pipeline.explain(terms, lang)`.
- Validación en pipelines de originación: el modelo actúa como primer paso de extracción en un flujo de crédito, donde el JSON se valida contra el esquema y se pasa al motor de APR antes de la decisión final.
- Investigación sobre crédito responsable: el adaptador permite medir de forma automatizada la brecha entre tasa anunciada y APR real en muestras grandes de ofertas, un insumo para estudios regulatorios.

## Benchmarks y rendimiento

Conjunto de test del generador (n=400: 100 de test_in, test_template, test_stress y test_wild; decodificación greedy):

| Modelo | JSON valido | Todos los campos exactos | APR a 0,5 pp (IC 95%) | MAE pp | Precision de banda | Neto exacto |
|---|---|---|---|---|---|---|
| Base + few-shot | 96,0% | 53,5% | 70,2% (65,6-74,5) | 4,34 | 86,0% | 59,2% |
| Este adaptador | 100% | 99,8% | 100% (99,0-100) | 0,00 | 100% | 100% |

Ofertas escritas a mano fuera del generador (n=19):

| Modelo | JSON valido | Todos los campos exactos | APR a 0,5 pp (IC 95%) | MAE pp | Precision de banda | Neto exacto |
|---|---|---|---|---|---|---|
| Base + few-shot | 100% | 42,1% | 68,4% (46,0-84,6) | 0,76 | 89,5% | 63,2% |
| Este adaptador | 94,7% | 89,5% | 89,5% (68,6-97,1) | 1,80 | 84,2% | 94,7% |

Test externo adicional (n=40 ofertas con estilos no vistos: correos, tarjetas de app, SMS, notas de agente, líneas tipo hoja de cálculo):

| Modelo (n=40) | JSON valido | Todos los campos exactos | APR a 0,5 pp (IC 95%) | MAE pp | Precision de banda | Neto exacto |
|---|---|---|---|---|---|---|
| Qwen3.5-2B base + esquema + 2 few-shot | 97,5% | 45,0% | 67,5% (52,0-79,9) | 2,29 | 87,5% | 57,5% |
| Qwen3-4B-Base, Adaption AutoScientist (10 epocas, lr 1e-5) | 92,5% | 65,0% | 72,5% (57,2-83,9) | 0,78 | 87,5% | 70,0% |
| Este adaptador | 97,5% | 87,5% | 95,0% (83,5-98,6) | 0,04 | 97,5% | 95,0% |

Desglose del adaptador en el test de n=40: por idioma, inglés 92,9%, hindi 92,3%, hinglish 100%; por tipo de préstamo, flat_annual 100%, flat_monthly 92,9%, reducing_annual 95,0%. El autor advierte que el intervalo de confianza del adaptador solo roza el extremo superior del adaptador de 4B (83,5 frente a 83,9), por lo que la ventaja sobre el modelo de 4B es sugerente pero no concluyente, y que n=40 es pequeño.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 2B, el peso en fp16 ronda los 4 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"` con `torch.float16`, lo que permite ejecución en GPU consumer con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente sí (modelo base de 2B), aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | APR a 0,5 pp (n=40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-2B + LoRA) | 2B + LoRA | No disponible | 95,0% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B base + few-shot | 2B | No disponible | 67,5% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base + Adaption AutoScientist | 4B + LoRA | No disponible | 72,5% | No disponible | No disponible |

El adaptador supera claramente al modelo base con few-shot y, en el conjunto externo de 40 ofertas, también al adaptador de 4B, aunque con intervalos de confianza que se tocan en el extremo superior.

## Limitaciones y advertencias

- El resultado del 100% en 400 filas se obtuvo sobre datos sintéticos del propio generador del autor; la pérdida de entrenamiento llegó a cero, lo que indica sobreajuste a esa familia de tareas. En ofertas reales de prestamistas cabe esperar una precisión menor.
- Los conjuntos externos son pequeños (19 y 40 ofertas) y escritos por el autor con ayuda de IA; las cifras por idioma y tipo de préstamo se apoyan en 6-14 filas cada una.
- Alcance limitado: solo cuotas mensuales y cargos iniciales. No cubre moratorias, prepagos, recargos por demora, tasas flotantes ni calendarios irregulares.
- Las bandas de veredicto (<12 baja, 12-24 moderada, 24-36 alta, 36-60 muy alta, >=60 extrema) y la regla de "18% GST sobre la comisión solo cuando se indica como extra" son decisiones del autor, no normas del RBI.
- El modelo no es asesoramiento financiero; el autor recomienda verificar el Key Facts Statement del prestamista.
- En el conjunto de 19 ofertas manuscritas, el adaptador produjo una salida JSON inválida y su precisión de banda fue inferior a la del modelo base.
- El adaptador debe cargarse con `AutoModelForImageTextToText`; la clase solo de texto ignora el adaptador silenciosamente ("missing adapter keys").
- No se documentan sesgos conocidos ni restricciones adicionales de licencia comercial más allá de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Ityyy/asli-byaaj-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub con `apr_engine.py`, `asli_pipeline.py`, `evaluate_extract.py` y `test_hand2.jsonl`: no disponible (la model card los menciona sin URL)
- Dataset de Kaggle con `test_hand2.jsonl`: no disponible (la model card lo menciona sin URL)

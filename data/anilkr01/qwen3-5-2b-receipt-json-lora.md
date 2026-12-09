# anilkr01/qwen3.5-2b-receipt-json-lora

## Resumen

El modelo `anilkr01/qwen3.5-2b-receipt-json-lora` es un adaptador LoRA de extraccion de informacion estructurada publicado por el desarrollador independiente anilkr01. Se construye sobre el modelo base `unsloth/Qwen3.5-2B` (un modelo vision-lenguaje de 2 mil millones de parametros bajo licencia Apache 2.0) y su unica tarea es convertir texto OCR de recibos y facturas en un objeto JSON con una estructura fija: `line_items`, `subtotal`, `tax` y `total`. El adaptador se entrena con 800 recibos del split de entrenamiento del dataset CORD v2 en indonesio, mapeando las etiquetas al esquema de salida.

La relevancia del modelo radica en su relacion calidad-coste: con solo 30 minutos de entrenamiento en una GPU T4 gratuita y un adaptador de 0,1 GB, el autor reporta un rendimiento en el split de test de CORD v2 (100 recibos) que queda a la par de modelos propietarios de gran tamano como Claude Sonnet 5.5 (diferencia de -0,11 puntos, intervalo de confianza que cruza cero) y a unos 2 puntos de Gemini 4 Argon, una diferencia que el propio autor califica de no estadisticamente fiable. Esto lo convierte en un caso de estudio interesante para tareas de extraccion de informacion acotadas y de dominio especifico, donde un modelo pequeno ajustado puede competir con alternativas mucho mas caras.

El adaptador se distribuye como pesos PEFT (formato safetensors) y requiere cargar el modelo base en 16 bits, sin cuantizacion, junto con la libreria Unsloth para la inferencia. Soporta ingles e indonesio, y el modo de razonamiento (thinking) se mantiene desactivado tanto en entrenamiento como en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B, vision-lenguaje) con adaptador LoRA r16 / α16 sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no declara numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se entrena y evalua en 16 bits sin cuantizacion; no se documentan otras opciones |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-2B`, un modelo base de tipo vision-lenguaje que el autor carga mediante `FastVisionModel` de Unsloth. El ajuste fino emplea LoRA con rango 16 y alpha 16 sobre las proyecciones de atencion y MLP del modelo de texto, en precision de 16 bits sin cuantizacion. El entrenamiento usa el split de train de CORD v2 como texto OCR (800 recibos en indonesio), con las etiquetas mapeadas al esquema JSON de salida, durante 5 epocas (250 actualizaciones), tasa de aprendizaje 2e-4, batch de 2 con 8 pasos de acumulacion de gradiente, calculo de perdida solo sobre la respuesta y fp16 en una GPU T4. El modo thinking se mantiene desactivado (`enable_thinking=False`) tanto en entrenamiento como en inferencia.

El adaptador publicado corresponde a la semilla 1234, epoca 5, seleccionada por tener la mejor puntuacion de validacion (91,47). Se entrenaron de forma identica las semillas 3407 y 42, y los resultados publicados agregan las tres semillas (3 seeds pooled). El autor documenta el sha256 del adaptador (`748e6ba763f4f6bf9c0f554c564035a1a3e3e3c958eded307e48ebfdc8b2d185`) y una metodologia de evaluacion con el split de test ejecutado una sola vez bajo un bloqueo comprometido de antemano, con intervalos de confianza bootstrap al 95% sobre documentos.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de recibos y facturas en un unico objeto JSON con las claves `line_items`, `subtotal`, `tax` y `total`.
- Generacion de JSON valido: el autor reporta un 100% de JSON valido en el adaptador de la semilla 1234 y un 99,3% en el pool de tres semillas.
- Manejo de valores ausentes: usa `null` para cualquier valor que el documento no muestre, tanto a nivel de campo como dentro de cada item.
- Normalizacion numerica: produce numeros JSON sin simbolos de moneda ni separadores de miles, con punto como marca decimal.
- Generacion de texto general: hereda las capacidades del modelo base Qwen3.5-2B, aunque el adaptador esta especializado en la tarea de extraccion.
- Capacidades multilingues: entrenado y evaluado con recibos en indonesio; la model card declara soporte para ingles e indonesio.
- Modo thinking desactivado: la inferencia recomendada usa decodificacion greedy sin modo de razonamiento.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de tickets de compra en aplicaciones de finanzas personales: el adaptador recibe el texto OCR de un recibo y devuelve los items con descripcion, cantidad, precio unitario e importe, ademas de subtotal, impuestos y total, lo que permite categorizar gastos automaticamente sin intervencion manual.
- Automatizacion de contabilidad de gastos en pymes: integrado en un pipeline que recibe el OCR de facturas de proveedores, el modelo genera el JSON que alimenta el sistema de registro contable, reduciendo el trabajo de transcripcion manual.
- Procesamiento por lotes de recibos en indonesio: dado que el entrenamiento usa CORD v2 (recibos indonesios), es adecuado para operaciones en ese mercado, como la conciliacion de gastos de una cadena de restaurantes o comercios locales.
- Extraccion en el borde (edge) o en hardware modesto: al ser un adaptador sobre un modelo de 2B, puede desplegarse en infraestructura de bajo coste, incluida una GPU T4, lo que facilita su uso en entornos con presupuesto limitado.
- Generacion de datos sinteticos o aumento de datasets financieros: el JSON estructurado producido puede usarse para construir bases de datos de transacciones a partir de corpus de recibos escaneados.
- Evaluacion comparativa de pipelines de OCR a JSON: el modelo sirve como referencia de linea base economica frente a APIs propietarias, ya que el autor publica predicciones crudas y un script de re-puntuacion en su repositorio de GitHub.
- Prototipado rapido de sistemas de extraccion documental: al requerir solo 30 minutos de entrenamiento en una T4, el flujo de ajuste es replicable para adaptar el modelo a otros esquemas de recibos o facturas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de CORD v2 (100 recibos), con tres semillas agregadas:

| Sistema | Seleccion (media de F1 cabecera e items) | F1 cabecera | F1 items | Exactos (%) | JSON valido (%) |
|---|---|---|---|---|---|
| Este adaptador (semilla 1234) | 90,35 | 97,27 [93,6-99,5] | 83,43 [74,3-90,8] | 76 | 100 |
| Pool de 3 semillas (cifra principal) | 89,66 | 97,02 [94,3-99,0] | 82,30 [73,9-89,5] | 73 | 99,3 |
| Qwen3.5-2B sin ajustar, 3-shot (validacion) | 56,72 | 76,40 | 37,04 | 10 | 100 |

Comparacion con modelos propietarios en los mismos recibos de test, como diferencia pareada respecto al pool de 3 semillas:

| Modelo comparado | Diferencia pareada | Intervalo de confianza 95% |
|---|---|---|
| Gemini 4 Argon | +1,95 | [-0,94, +5,13] |
| Claude Sonnet 5.5 | -0,11 | [-3,33, +3,27] |
| Gemini 3.8 Flash | -3,28 | [-7,91, +1,27] |

Notas metodologicas: la seleccion es la media de F1 de cabecera y F1 de items; los items se emparejan uno a uno por (descripcion, cantidad, importe) tras normalizar numeros y texto; el criterio de exactitud tambien exige el precio unitario; los intervalos son bootstrap al 95% sobre documentos; la dispersion entre semillas en test fue de 88,67 / 89,94 / 90,35. Claude Sonnet 5.5 se ejecuto a traves de la CLI de Claude, no de la API. Ninguno de los resultados esta verificado de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base en 16 bits (sin cuantizacion, como recomienda el autor), un modelo de 2B requiere aproximadamente 4-5 GB de VRAM solo para los pesos, mas el overhead de activaciones y del adaptador. No se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: el autor entreno y evaluo en una GPU T4 (16 GB). Para inferencia en produccion son adecuadas GPUs como T4, L4, A10G o RTX 4090; el modelo base de 2B cabe holgadamente en estas.
- GPU de consumo: si, el modelo de 2B en 16 bits cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070). No se documentan pruebas con cuantizacion de 4 bits, aunque seria tecnicamente posible con el modelo base.
- Opciones de despliegue: la ruta verificada por el autor usa Unsloth (`FastVisionModel`) junto con PEFT para cargar el adaptador. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La inferencia recomendada es greedy, con modo thinking desactivado, sin penalizacion de repeticion y con un maximo de 640 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CORD v2 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-2B + LoRA) | 2B (base) | No disponible | 89,66 (media F1 cabecera e items, 3 semillas) | Apache 2.0 | Hugging Face, pesos abiertos |
| Claude Sonnet 5.5 | No disponible | No disponible | 89,77 (diferencia de -0,11 respecto al adaptador) | Propietaria | API/CLI de Anthropic |
| Gemini 4 Argon | No disponible | No disponible | 91,61 (diferencia de +1,95 respecto al adaptador) | Propietaria | API de Google |
| Gemini 3.8 Flash | No disponible | No disponible | 86,38 (diferencia de -3,28 respecto al adaptador) | Propietaria | API de Google |

La comparacion se limita a la tarea especifica de extraccion de recibos a JSON sobre CORD v2; no se dispone de datos comparativos en otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Las diferencias con los modelos propietarios no son estadisticamente significativas segun los intervalos de confianza publicados, salvo que el autor no lo afirma en ningun caso.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador solo se ha entrenado y evaluado para extraer JSON de recibos y facturas con el esquema concreto (`line_items`, `subtotal`, `tax`, `total`); no es un modelo de proposito general.
- Sesgo linguistico y de dominio: el entrenamiento usa CORD v2, compuesto por recibos indonesios. El rendimiento en otros idiomas, formatos de recibo o paises no esta evaluado y podria degradarse notablemente.
- Riesgo de alucinacion: aunque el autor reporta un 100% de JSON valido en la semilla publicada, la exactitud total es del 76% en esa semilla (73% en el pool), por lo que un 24-27% de recibos no se reconstruyen exactamente. El autor recomienda validar el JSON y reintentar una vez, devolviendo error si falla.
- Dependencia del prompt: la model card insiste en usar exactamente el system prompt de entrenamiento; desviarse de el puede degradar la calidad de la extraccion.
- Resultados no verificados: todas las metricas del model-index tienen `verified: false` y proceden del propio autor; no hay evaluacion independiente.
- Requisito de carga sin cuantizacion: la ruta verificada exige cargar el modelo base en 16 bits con Unsloth y PEFT; no se documenta el comportamiento con cuantizacion de 4 u 8 bits.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tambien es Apache 2.0 segun la model card; conviene revisar los terminos del modelo base de forma independiente.
- Advertencia de produccion: al ser un adaptador de un autor independiente con 35 descargas y 0 likes, carece de validacion comunitaria; para produccion conviene replicar la evaluacion con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anilkr01/qwen3.5-2b-receipt-json-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset CORD v2 OCR: https://huggingface.co/datasets/christinamaria/cord-v2-ocr
- Repositorio con codigo, predicciones crudas y script de re-puntuacion: https://github.com/anilkr09/qwen3.5-2b-receipt-json
- No se han encontrado otros enlaces (papers, blogs o demos) en la informacion disponible.

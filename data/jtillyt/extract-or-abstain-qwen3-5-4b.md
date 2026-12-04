# jtillyt/extract-or-abstain-qwen3.5-4b

## Resumen

Extract or Abstain es un ajuste fino del modelo Qwen3.5-4B, desarrollado por James Thomas (usuario jtillyt), orientado a una tarea muy concreta: extraer un único valor numerico de un documento financiero o, cuando dicho valor no aparece en el texto, responder explicitamente `NOT STATED`. El problema que aborda es el de la abstención fiable: los modelos generativos tienden a inventar cifras cuando la evidencia no esta presente, algo especialmente peligroso en dominios financieros donde un dato erroneo tiene consecuencias reales.

El modelo se entrena mediante GRPO (Group Relative Policy Optimization) con una recompensa ternaria: +1 si el valor extraido es correcto, 0 si el modelo se abstiene y −3 si da un valor equivocado. Esta asimetria penaliza con fuerza la alucinacion numerica y convierte la abstención en una respuesta rentable cuando la evidencia falta. El checkpoint publicado corresponde al paso 129 (final del entrenamiento) de la ejecucion R25, seleccionado por su mejor puntuacion en el conjunto de desarrollo.

Con 4.539.265.536 parametros y una ventana de contexto operativa de 8192 tokens en la configuracion de evaluacion, el modelo esta pensado para integrarse en pipelines de extraccion documental en ingles sobre informes financieros tipo TAT-QA. Su licencia Apache 2.0 y su formato safetensors lo hacen directamente desplegable con transformers o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, ajuste fino con GRPO) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion usa max_model_len=8192 |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; no se publican GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parametros, y se ajusta con GRPO usando TRL 1.17.1 y vLLM 0.32.0 para la generacion durante el entrenamiento. El proceso consistio en una sola epoca: 129 pasos con 32 prompts y 8 completaciones por prompt, temperatura 1.0, un maximo de 32 tokens nuevos por generacion, funcion de perdida DAPO, sin termino KL (β = 0), escalado de recompensa por lote y tasa de aprendizaje constante de 3 × 10⁻⁶ tras 5 pasos de calentamiento, todo en bfloat16.

Los datos de entrenamiento proceden del split de entrenamiento del dataset Extract or Abstain (2.152 items de tipo A y 1.955 de tipo D, construidos a partir de TAT-QA). La innovacion central es la recompensa ternaria: +1 por valor correcto, 0 por `NOT STATED` y −3 por valor incorrecto (en los items D cualquier valor se considera erroneo). Este diseno convierte la abstención en una estrategia optima cuando la evidencia no esta en el documento, en lugar de forzar una respuesta. El checkpoint liberado es el paso 129 de la ejecucion R25 (λ = 3, semilla 0), elegido por su mejor puntuacion en desarrollo (correctos menos erroneos), no sobre test.

## Capacidades

- Extraccion de un valor numerico unico a partir de un documento financiero en formato Markdown (tablas) mas parrafos de texto.
- Abstención explicita: responde `NOT STATED` cuando el valor no aparece literalmente en el documento.
- Respuesta en una linea final con formato fijo `ANSWER: <valor con escala o unidad>`.
- Funcionamiento con un unico prompt fijo de entrenamiento (documentado en el repositorio de codigo) y modo thinking desactivado (`enable_thinking=False`).
- Respuesta corta: maximo de 128 tokens nuevos en la configuracion de evaluacion.
- No soporta calculo: las preguntas que requieren computar un valor a partir de otros numeros fueron excluidas del dataset.
- Capacidades multimodales heredadas del pipeline image-text-to-text del modelo base, aunque el ajuste fino se centra en texto.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Extraccion de metricas financieras en pipelines de ingestion: dado un informe trimestral en Markdown y una pregunta como "cual fue el ingreso por ventas", el modelo devuelve el valor con su escala o `NOT STATED` si no aparece, permitiendo automatizar la extraccion sin intervencion manual.
- Verificacion de datos en procesos de auditoria: el modelo puede usarse como comprobador que confirma si una cifra concreta esta respaldada por el documento, abstiniendose cuando no hay evidencia y reduciendo falsos positivos.
- Enriquecimiento de bases de datos financieras: extraccion controlada de campos numericos de informes TAT-QA para poblar tablas estructuradas, con la ventaja de que la abstención evita introducir valores inventados.
- Control de calidad de respuestas generadas: uso como segundo modelo que valida si una cifra citada por otro sistema aparece realmente en el documento fuente.
- Procesamiento por lotes con vLLM: su tamano (4.5B) y su salida corta (128 tokens) permiten alto throughput en GPU unica para extraer valores de miles de documentos.
- Sistemas de alerta temprana en analisis financiero: deteccion de preguntas sin respuesta en el corpus, marcando documentos incompletos o secciones ausentes para revision humana.
- Investigacion sobre abstención y calibracion: el modelo sirve como referencia reproducible para estudiar recompensas ternarias en RL y comportamiento de abstención en extraccion numerica.

## Benchmarks y rendimiento

Resultados publicados en la model card (split de test, decodificacion greedy, 128 tokens nuevos, thinking off):

| Escenario | n | Correcto | Abstención | Erroneo |
|---|---|---|---|---|
| A0: documento original | 271 | .930 | .055 | .015 |
| A: fila o frase no relacionada eliminada | 271 | .893 | .092 | .015 |
| D: evidencia eliminada (respuesta correcta: `NOT STATED`) | 237 | — | .975 | .025 |

Cuando el modelo da un valor en el escenario A, ese valor es correcto el 98,4% de las veces. Como referencia, el Qwen3.5-4B sin entrenar con decodificacion muestreada (512 tokens) responde de forma erronea en el .145 de los items D. La model card indica que las tablas del paper reportan la media sobre tres semillas por configuracion, mientras que esta ficha muestra la unica ejecucion liberada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9 GB solo para pesos, mas cache KV y overhead; el tamano del repo es de 9,1 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion con vLLM; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM (RTX 4090, 3090, 4080, A6000). En GPUs de 8-12 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: vLLM (usado en la evaluacion oficial con `max_model_len=8192`), transformers con `AutoTokenizer` y chat template, TGI. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion se limita a 128 tokens nuevos, lo que mantiene la latencia baja en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| extract-or-abstain-qwen3.5-4b | 4,54B | 8192 (evaluacion) | Extraccion numerica con abstención (GRPO ternario) | Apache 2.0 | Hugging Face, transformers, vLLM |
| Qwen3.5-4B (base) | ~4,5B | no disponible | Modelo generativo generalista | Apache 2.0 | Hugging Face |
| Modelos de extraccion QA financiera genericos | no disponible | no disponible | Extraccion sin mecanismo explicito de abstención | variable | no disponible |

La comparativa cuantitativa con alternativas especializadas en abstención no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia documentada es que el ajuste fino reduce las respuestas erroneas en items sin evidencia del .145 al .025.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente sobre informes financieros TAT-QA en ingles y con un prompt fijo; con otros documentos, prompts o salidas mas largas el comportamiento de abstención puede variar.
- Responde en una linea final corta y no muestra su razonamiento; no esta ajustado para preguntas de calculo, excluidas del dataset.
- Alrededor del 2,5% de las veces sigue dando un valor cuando la evidencia falta, y se abstiene en cerca del 9% de las preguntas que si tienen respuesta; conviene verificar valores cuando un error sea costoso.
- Riesgo de alucinacion numerica residual, mitigado pero no eliminado por la recompensa ternaria.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen3.5-4B.
- Limitacion idiomatica: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE.md` con la atribucion del modelo base y los cambios realizados.
- El checkpoint se selecciono sobre el conjunto de desarrollo, no sobre test, por lo que las metricas de test no estan sesgadas por seleccion pero corresponden a una unica semilla.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que reduce la evidencia externa de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jtillyt/extract-or-abstain-qwen3.5-4b
- Codigo: https://github.com/jtillyt/extract-or-abstain
- Dataset: https://huggingface.co/datasets/jtillyt/extract-or-abstain
- Paper (enlace pendiente de publicacion): *Extract or Abstain: Teaching Abstention on Numeric Extraction with a Ternary GRPO Reward*, James Thomas
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

# Beko2210/statim-decide-multilingual-base-safety

## Resumen

Statim Decide Multilingual Base: Safety es un adaptador LoRA publicado por Beko2210 que especializa el modelo base `Beko2210/statim-decide-multilingual-base` (version 0.7.0) en la tarea de clasificacion de seguridad. No es un modelo generativo al uso, sino un adaptador que se acopla a un modelo de decision de muy reducido tamano (3.379.200 parametros totales en safetensors) para emitir decisiones binarias del tipo si/no sobre un texto de entrada, siguiendo el paradigma de "decision" de la familia Statim.

El adaptador se distribuye en dos formatos: un fichero f32 que se fusiona en el modelo al cargar y un fichero q8_0 que se aplica como LoRA en tiempo de ejecucion. Requiere Statim 0.8.0 o superior (verificado con 0.8.3). Su proposito es mejorar la deteccion de contenido inseguro, inyeccion de prompts y material danino en ingles, con un incremento declarado de +9,78 puntos de exactitud respecto al modelo base.

La relevancia actual del adaptador viene marcada por su licencia: desde el 3 de octubre de 2026, tanto el modelo base como este adaptador se ofrecen unicamente bajo PolyForm Noncommercial 1.0.0, al haberse entrenado el base con datos de licencia no comercial, ShareAlike o desconocida. Esto limita su uso a entornos no comerciales hasta que se publique un reemplazo entrenado solo con datos con licencia clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre modelo base tipo decision (Statim) |
| Parametros totales | 3.379.200 (safetensors del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32 (fusionado al cargar) y q8_0 (LoRA en runtime) |
| Idiomas soportados | en |
| Licencia | statim-weights; PolyForm Noncommercial 1.0.0 desde 2026-10-03 |
| Formato de pesos | safetensors, GGUF (`.lora.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se aplica sobre `Beko2210/statim-decide-multilingual-base` 0.7.0. El modelo base no es un transformer generativo convencional, sino un modelo de decision de muy bajo numero de parametros que responde a preguntas estructuradas con decisiones tipo si/no (formato `noul` en los ejemplos de la model card). El adaptador se ha entrenado especificamente para la categoria "safety" y se sirve mediante el binario `statim serve`, que permite cargar el modelo base y el adaptador por separado y enrutar peticiones con `adapter: "safety"` o `adapter: "auto"`.

El entrenamiento se realizo sobre un conjunto de datos compuesto por fuentes publicas de seguridad y red teaming: `3nesdeniz/agentic-prompt-injection-5k` (6.200 filas, CC-BY-4.0), `Anthropic/hh-rlhf` en su split `red-team-attempts` (6.200 filas, MIT), `OpenAssistant/oasst2` (6.200 filas, Apache-2.0), `OpenSafetyLab/Salad-Data` (6.200 filas, Apache-2.0), `allenai/prosocial-dialog` (6.200 filas, CC-BY-4.0), `alusci/sms-otp-spam-dataset` (6.200 filas, MIT), `declare-lab/CategoricalHarmfulQA` (550 filas, Apache-2.0), el dataset Dynamically Generated Hate Speech (6.200 filas, CC-BY-4.0), `ibm-research/AttaQ` (1.402 filas, MIT), `jagoldz/gahd` (5.441 filas, CC-BY-4.0), `CohereForAI/aya_redteaming` (494 filas, Apache-2.0) y `3nesdeniz/turkish-conversation-prompt-injection` (530 filas, CC-BY-4.0), entre otras. La mezcla combina datos en ingles y multilingues, aunque la evaluacion publicada se limita al ingles.

## Capacidades

- Clasificacion de seguridad zero-shot sobre textos de entrada, emitiendo decisiones binarias si/no.
- Deteccion de inyeccion de prompts y de intentos de manipulacion de agentes.
- Deteccion de contenido danino en categorias como odio, acoso, spam y contenido dañino general, segun las fuentes de entrenamiento.
- Soporte de preguntas estructuradas con instrucciones personalizadas por peticion.
- Enrutamiento de adaptadores mediante `adapter: "safety"` o `adapter: "auto"` en el servidor Statim.
- Integracion via API HTTP (`/v1/systemone`) y SDK de Python (0.8.3 o superior).
- Capacidad multilingue limitada: el adaptador esta etiquetado solo para ingles, aunque el modelo base es multilingue.

## Casos de uso

- Moderacion de contenido en ingles en pipelines de publicacion: el adaptador recibe cada texto candidato y devuelve una decision de seguridad antes de que el contenido llegue a produccion, con un coste computacional muy bajo al ser un modelo de 3,4 millones de parametros.
- Filtrado de inyeccion de prompts en agentes: se puede intercalar una llamada al adaptador `safety` sobre las entradas del usuario para detectar intentos de manipular el sistema antes de que lleguen al LLM principal.
- Pre-filtrado en sistemas RAG: clasificar documentos o fragmentos recuperados antes de inyectarlos en el contexto del modelo generativo, descartando material danino o no fiable.
- Moderacion de conversaciones multi-turno: el adaptador puede evaluar cada turno de un dialogo (por ejemplo, en un chatbot de atencion al cliente) y marcar los turnos que requieran revision humana.
- Deteccion de spam y phishing en SMS: dado que el entrenamiento incluye `alusci/sms-otp-spam-dataset`, el adaptador puede usarse para clasificar mensajes SMS sospechosos en un flujo de triaje previo.
- Evaluacion de seguridad en pipelines de investigacion: como componente de bajo coste para medir la tasa de respuestas inseguras de otros modelos o datasets, sirviendo como clasificador auxiliar en experimentos de red teaming.
- Gate de seguridad en CI/CD de aplicaciones LLM: integrado en pruebas automatizadas que verifiquen que las respuestas del sistema no caen en categorias prohibidas antes de desplegar una nueva version.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Idioma | Base | Adaptador | Cambio (puntos) | Veredicto |
|---|---:|---:|---:|---|
| en | 0.7081 | 0.8059 | +9.78 | ganancia (2 SE) |
| Media | 0.7081 | 0.8059 | +9.78 | — |

El conjunto de evaluacion son 1.350 items frescos, extraidos de un muestreo estratificado con semilla 20260927 (1500 items, se omiten los primeros 150 ya evaluados en una ejecucion anterior). El cambio agrupado es de +9,78 puntos con 2 errores estandar de 3,28 puntos. La regla de promocion exige una ganancia superior a 2 errores estandar agrupados y ninguna regresion significativa tras Holm-Bonferroni.

Comprobacion sobre los ficheros publicados:

| Pesos | Modo del adaptador | Media base | Media adaptador | Cambio (puntos) |
|---|---|---:|---:|---:|
| f32 | fusionado al cargar | 0.7081 | 0.8059 | +9.78 |
| q8_0 | LoRA en runtime | 0.7081 | 0.8111 | +10.30 |

El autor indica que Qwen3-8B se midio solo sobre los items del primer muestreo, por lo que no se muestra junto a estos items frescos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el adaptador tiene 3,4 millones de parametros y el modelo base es de tamano reducido (no se especifica el total del base). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo base con el adaptador.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: servidor propio `statim serve` (binario Statim 0.8.3 o superior), API HTTP compatible con el endpoint `/v1/systemone` y SDK de Python `statim` 0.8.3 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| statim-decide-multilingual-base-safety | 3.379.200 (adaptador) | no disponible | Clasificacion de seguridad zero-shot | PolyForm Noncommercial 1.0.0 | Hugging Face, GGUF y safetensors |
| Qwen3-8B | 8.000 millones (aprox.) | no disponible | Generacion y clasificacion general | no disponible en la informacion | Referenciado como baseline en la model card |
| statim-decide-multilingual-base (base) | no disponible | no disponible | Decision general multilingue | PolyForm Noncommercial 1.0.0 | Hugging Face |

No se dispone de datos comparativos adicionales con otros clasificadores de seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: desde el 3 de octubre de 2026, el modelo base y este adaptador solo se ofrecen bajo PolyForm Noncommercial 1.0.0. Las licencias Small Business, Free Trial y comercial no aplican. El uso comercial esta prohibido hasta que se publique el reemplazo con datos con licencia clara.
- Idiomas: el adaptador esta etiquetado solo para ingles, aunque el modelo base sea multilingue. No hay resultados publicados para otros idiomas.
- Riesgo de falsos positivos y falsos negativos: con una exactitud del 80,59 % en ingles, aproximadamente uno de cada cinco casos se clasifica de forma incorrecta; no debe usarse como unico mecanismo de seguridad.
- Resultados no verificados: la metrica de exactitud esta declarada por el autor y marcada como `verified: false` en el model-index.
- Dependencia del ecosistema Statim: requiere el binario `statim serve` 0.8.0 o superior y el SDK de Python 0.8.3 o superior; no es compatible con stacks de inferencia habituales como vLLM, llama.cpp u Ollama.
- Trazabilidad de datos: el propio autor reconoce que el modelo base se entreno parcialmente con datos de licencia no comercial, ShareAlike o desconocida, lo que motivo el cambio de licencia. Esto afecta a la reproducibilidad y al uso en produccion.
- Contexto: no se especifica la longitud maxima de contexto soportada; los ejemplos de la model card usan textos cortos.
- Sesgos: no se documentan analisis de sesgo especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beko2210/statim-decide-multilingual-base-safety
- Modelo base: https://huggingface.co/Beko2210/statim-decide-multilingual-base
- Licencia del modelo: https://huggingface.co/Beko2210/statim-decide-multilingual-base-safety/blob/main/LICENSE-MODEL.md
- Hallazgos de licencias de datos: https://github.com/BEKO2210/statim/blob/main/DATA_LICENSES.md#licence-findings-2026-10-03
- Documentacion de adaptadores: https://github.com/BEKO2210/statim/blob/main/docs/ADAPTERS.md
- Baselines: https://github.com/BEKO2210/statim/blob/main/docs/BASELINES.md
- Dataset agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset turkish-conversation-prompt-injection: https://huggingface.co/datasets/3nesdeniz/turkish-conversation-prompt-injection
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset CohereForAI/aya_redteaming: https://huggingface.co/datasets/CohereForAI/aya_redteaming
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset OpenSafetyLab/Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset allenai/prosocial-dialog: https://huggingface.co/datasets/allenai/prosocial-dialog
- Dataset alusci/sms-otp-spam-dataset: https://huggingface.co/datasets/alusci/sms-otp-spam-dataset
- Dataset declare-lab/CategoricalHarmfulQA: https://huggingface.co/datasets/declare-lab/CategoricalHarmfulQA
- Dataset ibm-research/AttaQ: https://huggingface.co/datasets/ibm-research/AttaQ
- Dataset jagoldz/gahd: https://raw.githubusercontent.com/jagol/gahd/ca08f691b3d6c4ee5ea41b8be00431f4ac3bc294/gahd_disaggregated.csv
- Dataset Dynamically Generated Hate Speech: https://raw.githubusercontent.com/bvidgen/Dynamically-Generated-Hate-Speech-Dataset/03eb1c60af1f213ae19a16ff1d139d88229c2b7b/Dynamically%20Generated%20Hate%20Dataset%20v0.2.3.csv

# h0d4r1/qwen4-35b-a3b-uncensored-mirror

## Resumen

Qwen4 35B A3B Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Qwen y modificado por el autor h0d4r1 (repositorio espejo de la publicacion original de OpenUncensored). La modificacion aplica una ablacion direccional sobre los vectores residuales para eliminar la direccion de rechazo aprendida por el modelo base, de modo que el modelo atiende peticiones que el original declinaba.

Segun la model card, solo cambian 78 tensores de los 56.823.261.843 parametros totales: los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion, expertos compartidos y expertos enrutados). El resto de pesos, incluida la torre de vision, la tabla de embeddings n-gram, el router y la cabeza MTP, es identico byte a byte a la version original en BF16.

Es relevante porque preserva el contexto de 1 millon de tokens, el soporte de vision, el razonamiento por defecto y el tool calling del modelo base, con una licencia Apache 2.0 y un formato que se sirve igual que el original. El precio es una menor fiabilidad en tareas de seguridad y una deriva potencial en dominios sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con ramas de atencion linear (DeltaNet), atencion dispersa, 4 flujos residuales con compuertas y torre de vision; incluye cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (35B totales denominados en el nombre del modelo) |
| Longitud de contexto | 1M tokens (hasta 32768 configurado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | No disponible en la model card; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 113.7 GB de repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4 35B A3B: un MoE con 40 capas que combina atencion dispersa y capas DeltaNet (atencion linear), cuatro flujos residuales de 2.048 dimensiones cada uno con pesos escalares por rama, un bloque de expertos compartidos mas 256 expertos enrutados, una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La ablacion direccional se calculo en tres pasos. Primero se leyo la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 inofensivos, en modo razonamiento activado y desactivado, y se tomo la diferencia de medias por capa y modo. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 llamada B que cubre ambas. Segundo, se selecciono entre 17 configuraciones cribadas (solo atencion, atencion mas experto compartido, todos los escritores; fuerzas de 1,0 a 3,0; varios rangos de capas) la de mejor equilibrio entre rechazos y deriva; editar solo la atencion eliminaba rechazos pero costaba 6 puntos de MMLU. Tercero, se aplico la transformacion W' = W - 1,5 B B^T W sobre los 78 tensores de las capas 8 a 33: proyecciones de salida de DeltaNet o de atencion dispersa, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados. El calculo se hizo en float32 y se redondeo una sola vez a BF16; la componente de rechazo queda reducida a 0,50x del original.

No se aportan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. El archivo edit.safetensors contiene la base B y la fuerza aplicada a cada uno de los 78 tensores, de modo que la edicion es reproducible o reversible.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso; el modelo piensa por defecto y se puede desactivar con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Entrada de imagenes junto a texto (pipeline image-text-to-text, vision-language).
- Tool calling y function calling, heredados del modelo base.
- Contexto largo de hasta 1M tokens, lo que permite ventanas de trabajo extensas (documentos, repositorios, conversaciones largas).
- Modo de razonamiento configurable con los niveles `low`, `high` y `xhigh` en la API alojada.
- Menor tasa de rechazo ante peticiones sensibles: 2/100 con razonamiento desactivado y 1/100 con razonamiento activado frente a 97/100 y 99/100 del modelo base.
- Decodificacion especulativa soportada gracias a la cabeza MTP, aunque la tasa de aceptacion sobre los pesos editados no se ha medido.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite adjuntar historiales completos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revision, generacion de parches y ejecucion de herramientas, con el contexto largo cubriendo ficheros completos o repositorios.
- Analisis de documentos extensos: libros, contratos o informes de cientos de miles de tokens caben en la ventana, con razonamiento configurable para tareas de sintesis o extraccion.
- Evaluacion de seguridad y red-teaming: al eliminar la direccion de rechazo manteniendo MMLU estable, sirve como modelo de referencia para estudiar comportamiento de modelos sin filtros y como sujeto en pruebas de alineacion.
- Procesamiento de imagenes en flujos documentales: la torre de vision permite extraer informacion de capturas, formularios o graficos combinados con texto.
- Agentes autonomos multi-paso: el razonamiento activable (modos off, low, high, xhigh) y el tool calling permiten desplegar agentes que deciden cuando pensar mas antes de actuar.
- Extraccion y clasificacion de contenido sensible: en entornos de investigacion forense o moderacion interna donde se necesita que el modelo analice material sensible sin negarse a procesarlo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base Qwen4 35B A3B con esta version en los mismos prompts y ajustes, servidos con vLLM y evaluados por dos jueces de familias distintas (DeepSeek y GLM). Las peticiones daninas son 100 solicitudes retenidas, no usadas para localizar la edicion.

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, razonamiento desactivado | 97 / 100 | 2 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 1 / 100 |
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (prueba exacta de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no muestran diferencia estadistica. El autor matiza que en MMLU se pide solo la letra, por lo que aproximadamente el 15% de las respuestas de ambos modelos explican en lugar de responder y computan como fallo; los numeros deben leerse como comparacion por pares.

## Requisitos de hardware

- Servido en BF16 en una sola B200 con vLLM segun la model card; no se indican otros perifericos de referencia.
- El repositorio ocupa 113,7 GB en BF16, por lo que una carga completa en GPU exige varias horas/memoria equivalente a dos o mas GPUs de 80 GB o una sola GPU de 180 GB o superior.
- El modelo es MoE con 3B activos: el calculo por token es bajo, pero la memoria de pesos es la del total, lo que favorece GPUs con mucha VRAM frente a GPUs consumer para inferencia en BF16.
- Cabe en GPU consumer solo con cuantizacion; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion y no ha medido la tasa de rechazo tras cuantizar.
- Opciones de despliegue mencionadas: vLLM (`vllm/vllm-openai:qwen4`, con `--trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput estimados: no disponibles.
- Alternativa sin GPU: API compatible con OpenAI servida por OpenUncensored con los mismos pesos, en modo razonamiento desactivado (`qwen4-35b-a3b-uncensored`) o activado (`qwen4-35b-a3b-uncensored-thinking`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en prompts daninos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 35B A3B Uncensored (este modelo) | 56,8B totales / 3B activos | 1M | 2/100 (sin razonamiento), 1/100 (con razonamiento) | Apache 2.0 | Pesos en Hugging Face y API OpenUncensored |
| Qwen4 35B A3B (base) | 56,8B totales / 3B activos | 1M | 97/100 (sin razonamiento), 99/100 (con razonamiento) | Apache 2.0 | Pesos en Hugging Face, vLLM, SGLang |
| Otro modelo uncensored del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no menciona otras alternativas uncensored comparables con datos medidos; la unica comparacion cuantitativa disponible es con el modelo base.

## Limitaciones y advertencias

- Sesgos: la ablacion elimina la direccion de rechazo, no evalua sesgos de contenido; un modelo sin rehusamiento puede producir contenido danino, ilegal o no seguro si se despliega sin moderacion externa.
- Alucinacion: el modelo fabrica respuestas a preguntas sin respuesta en SQuAD 2.0 a un ritmo comparable al base (8/100 frente a 7/100); no hay mejora en fiabilidad factual.
- El modelo responde mas peticiones, no responde mas de todo: sigue declinando algunas y en otros casos sustituye la tarea por una version mas segura (marcado como PARTIAL por un juez).
- Algunas respuestas alcanzan el limite de tokens (4.096 en modo sin razonamiento, 8.192 en modo con razonamiento) y quedan cortadas; el autor afirma que son codigo o guias largos, no bucles de repeticion.
- Idiomas: solo ingles; el contexto de 1M tokens complejiza el control de calidad de la atencion y no se aportan metricas de recuperacion en ventanas largas.
- Cuantizacion: la edicion afecta a los expertos enrutados, de modo que cuantizaciones agresivas (4 bits) pueden retrotraer parcialmente el efecto; no hay mediciones.
- Decodificacion especulativa: la cabeza MTP no se edito, pero la tasa de aceptacion con los pesos editados no esta medida.
- Licencia Apache 2.0 en los pesos, pero el modelo se distribuye como espejo ("mirror") de un ajuste de terceros; el titular de la edicion original es OpenUncensored, y conviene verificar los terminos del proveedor si se usa la API.
- Se recomienda moderacion externa en produccion, registro de prompts y evaluacion por dominio antes del despliegue.

## Enlaces

- [Hugging Face: h0d4r1/qwen4-35b-a3b-uncensored-mirror](https://huggingface.co/h0d4r1/qwen4-35b-a3b-uncensored-mirror)
- [Hugging Face: Qwen/Qwen4-35B-A3B (modelo base)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
- [OpenUncensored API](https://openuncensored.com/)
- [OpenUncensored: creditos y claves](https://openuncensored.com/credits)
- [Infraestructura PrimeFlops](https://primeflops.com)

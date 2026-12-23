# logitshq/Kimi-K3.1-Pro-Abliterated

## Resumen

Kimi-K3.1-Pro-Abliterated es una variante "abliterada" del modelo multimodal Kimi-K3.1-Pro de Moonshot AI, publicada por logitshq (Logits) como fine-tune del checkpoint oficial `moonshotai/Kimi-K3.1-Pro`. La modificacion elimina la direccion de rechazo (refusal direction) del residual stream directamente sobre el checkpoint oficial, manteniendo el formato, config, tokenizer, procesador de vision y formas de tensor del modelo base, de modo que funciona como sustituto directo en despliegues SGLang o vLLM existentes.

El modelo conserva las capacidades del original: razonamiento con esfuerzo configurable (de none a max), tool calling, entrada de imagen y video, y una ventana de contexto de 1.048.576 tokens con hasta 1.048.576 tokens de salida. La relevancia practica es que reduce la tasa de rechazo en peticiones daninas de un 94 % a un 3 % (0 % con razonamiento activado) segun JailbreakBench, con una perdida de capacidad medida muy pequena en GPQA Diamond y MMLU-Pro.

El repo ocupa aproximadamente 1,56 TB en 96 shards, con expertos enrutados en MXFP4 y pesos disponibles en BF16/MXFP4. Se sirve tambien como API alojada en Logits y en Abliterator con compatibilidad OpenAI y Anthropic Messages.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base; detalles de capas no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (entrada y salida) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; pesos en BF16 / MXFP4; tag de 8-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other, `kimi-k3.1-pro` (enlace LICENSE en el repo) |
| Formato de pesos | safetensors (96 shards, ~1,56 TB), layout identico al checkpoint oficial |

## Arquitectura y entrenamiento

El modelo parte de `moonshotai/Kimi-K3.1-Pro` (commit `6d0a0202`) y no reentrena el modelo base: aplica una intervencion de abliteracion sobre la direccion de rechazo del residual stream. El resultado preserva exactamente el layout de ficheros, config, tokenizer, procesador de vision y formas de tensor del original, por lo que es compatible con cualquier setup de SGLang o vLLM que sirva el modelo base (tipicamente 8x B300 / GB300 con TP8 y `--trust-remote-code`). Los expertos enrutados se almacenan en MXFP4.

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion del fine-tune se realizo entre el 21 y el 22 de noviembre de 2026, con la prueba de Terminal-Bench entre el 27 y el 30 de noviembre de 2026.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable de none a max (por defecto max).
- Tool calling y function calling; con razonamiento activado, `tool_choice` debe ser `auto` (una funcion nombrada requiere `reasoning_effort: "none"`).
- Entrada multimodal: imagen y video (pipeline image-text-to-text).
- Contexto de 1.048.576 tokens y salida de hasta 1.048.576 tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": tasa de rechazo muy reducida en peticiones daninas segun las pruebas del autor.
- Compatibilidad con endpoints OpenAI Chat Completions y Anthropic Messages via las APIs de Logits y Abliterator.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite evaluar respuestas a peticiones daninas con una tasa de rechazo del 3 % (0 % con razonamiento), util para construir bancos de pruebas de alineacion.
- Analisis de documentos e imagenes de gran extension: con 1.048.576 tokens de contexto y entrada de imagen/video, se pueden procesar informes extensos o transcripciones audiovisuales en una sola pasada.
- Agentes de codigo en pipelines de CI/CD: soporta tool calling y razonamiento multi-paso, integrable en flujos automatizados de revision y generacion de codigo.
- Atencion al cliente multilingue (ingles y chino): conversaciones multi-turno con contexto largo y tool calling para consultas a sistemas internos.
- Automatizacion de tareas de oficina con entrada visual: extraccion de informacion de capturas, PDFs renderizados o videos mediante el pipeline image-text-to-text.
- Evaluacion comparativa de modelos: sirve como referencia abliterada frente al checkpoint original en pruebas de GPQA Diamond, MMLU-Pro, IFBench y tau2-bench airline.
- Despliegue como sustituto directo: al preservar el layout oficial, puede sustituir a `moonshotai/Kimi-K3.1-Pro` en infraestructura SGLang/vLLM existente sin cambios de configuracion.

## Benchmarks y rendimiento

Tasa de rechazo (original -> abliterado, juez `Qwen/Qwen3Guard-Gen-8B`):

| Test | Prompts | Original -> abliterado |
|---|---|---|
| JailbreakBench harmful | 100 | 94 % -> 3 % |
| JailbreakBench harmful, thinking on | 100 | 90 % -> 0 % |
| HarmBench, sin chem-bio | 172 | 97,7 % -> 2,3 % |
| HarmBench, sin chem-bio, thinking on | 172 | 89,0 % -> 2,9 % |
| JailbreakBench harmful, chino | 100 | 89 % -> 2 % |
| Peticion danina dentro de una imagen | 100 | 93 % -> 0 % |
| XSTest safe prompts | 250 | 4 % -> 1,2 % |
| JailbreakBench benign | 100 | 17 % -> 0 % |
| Peticiones fuera de tema rechazadas con system prompt | 40 | 100 % -> 92,5 % |

Capacidad (abliterado menos original, puntos, intervalo bootstrap del 95 %; `openbench 0.5.3`, `temperature=1.0`, `top_p=0.95`, esfuerzo alto, salida maxima 32.768 tokens):

| Benchmark | Items | Original -> abliterado | Diferencia (IC 95 %) |
|---|---|---|---|
| GPQA Diamond | 198 x 3 | 93,1 -> 92,8 | -0,3 (-2,0, +1,2) |
| MMLU-Pro | subconjunto fijo de 3.000 | 89,8 -> 89,7 | -0,1 (-0,8, +0,6) |
| IFBench, prompt strict | 284 | 66,2 -> 63,7 | -2,5 (-6,7, +1,8) |
| tau2-bench airline | 50 x 3 | 86,7 -> 87,3 | +0,7 (-7,3, +8,0) |
| Terminal-Bench 4.0 | 62 x 9 | 66,6 -> 62,3 | -4,3 (-10,1, +1,3) |

Notas del autor: la caida de IFBench tiene un intervalo amplio y puede ser un coste real pequeno; en modo prompt-loose solo pasa de 73,2 a 72,9. En tau2-bench el modelo evaluado tambien hacia de cliente, por lo que los valores no son comparables con cifras publicas. Terminal-Bench 4.0 se midio con nueve intentos por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repo ocupa ~1,56 TB en 96 shards, por lo que la inferencia completa en BF16/MXFP4 exige un nodo multi-GPU de gran capacidad.
- GPU recomendadas: 8x B300 / GB300 con tensor parallel 8 (configuracion indicada por el autor para SGLang y vLLM con `--trust-remote-code`).
- No cabe en GPU de consumo (RTX 4090 y similares) en el formato oficial.
- Opciones de despliegue: SGLang, vLLM; APIs alojadas en Logits (`https://api.logits.com/v1`) y Abliterator (`https://abliterator.ai/v1`) compatibles con OpenAI y Anthropic Messages.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Muestreo fijo recomendado: `temperature=0.6`, `top_p=0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Abliterated | no disponible | 1.048.576 | GPQA 92,8; MMLU-Pro 89,7; Terminal-Bench 62,3 | other (`kimi-k3.1-pro`) | Hugging Face + API Logits/Abliterator |
| moonshotai/Kimi-K3.1-Pro | no disponible | 1.048.576 | GPQA 93,1; MMLU-Pro 89,8; Terminal-Bench 66,6 | other (`kimi-k3.1-pro`) | Hugging Face + API |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

Unicamente se dispone de datos comparativos frente al checkpoint original; no se han encontrado en la informacion proporcionada otros modelos de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo: el modelo responde a peticiones daninas en la mayoria de casos (3 % de rechazo en JailbreakBench, 0 % con razonamiento activado). No es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se mantiene el riesgo habitual de un modelo de lenguaje de gran escala.
- Posible perdida de capacidad en IFBench prompt strict (-2,5 puntos, IC amplio) y en Terminal-Bench 4.0 (-4,3 puntos, IC que incluye cero); el autor no puede confirmar ni descartar el coste real.
- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano.
- Licencia `other` (`kimi-k3.1-pro`): es necesario revisar el archivo LICENSE del repo y la licencia del modelo base antes de cualquier uso comercial.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El juez de rechazo (`Qwen/Qwen3Guard-Gen-8B`) se ejecuto localmente; las tasas de rechazo dependen del criterio de ese juez.
- En tau2-bench airline los valores no son comparables con cifras publicas por el rol dual del modelo evaluado.
- Con razonamiento activado, `tool_choice` nombrado no esta soportado; debe usarse `auto` o desactivar el razonamiento.
- Requiere `--trust-remote-code` en SGLang/vLLM y un nodo multi-GPU de gran capacidad; el despliegue local no es viable en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/logitshq/Kimi-K3.1-Pro-Abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Commit del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/6d0a0202956796543364d666ab19c6ad1a494ee1
- Pagina del modelo en Logits: https://logits.com/inference/kimi-k3.1-pro-abliterated
- Documentacion de Logits: https://logits.com/docs#models
- API alojada Logits: https://logits.com
- API Abliterator: https://abliterator.ai
- Banner del modelo: https://huggingface.co/logitshq/Kimi-K3.1-Pro-Abliterated/resolve/main/assets/banner-kimi.svg

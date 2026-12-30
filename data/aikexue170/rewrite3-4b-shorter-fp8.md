# aikexue170/rewrite3-4b-shorter-fp8

## Resumen

`rewrite3-4b-shorter-fp8` (publicado en el Hub como `aikexue170/rewrite3-4b-shorter-fp8`) es una cuantizacion FP8 W8A8 del modelo rewrite3-exp-4B de la serie rewrite3, desarrollada en torno al ecosistema Qwen3.5. Su tarea es reescribir texto generado por IA (concretamente narrativa web) para eliminar patrones propios de la generacion automatica manteniendo el significado original.

El modelo se apoya en un proceso de razonamiento encadenado (CoT) aprendido durante el entrenamiento: primero analiza frase a frase el texto de entrada, diagnosticando que patrones de "estilo IA" presenta y como piensa corregirlos, y despues emite la version reescrita. La variante "shorter" impone que la salida sea siempre mas corta que la entrada (ratio objetivo entre 0,4 y 1,0, mediana en torno a 0,7), de forma que el modelo comprime la prosa redundante en lugar de expandirla.

Con 4.659.865.088 parametros de pesos completos y un repositorio de 5,8 GB en un unico archivo safetensors cuantizado, esta ficha esta orientada a desarrolladores que quieran integrar un modulo de reescritura ligero en pipelines de edicion de texto, agentes conversacionales o herramientas de autor asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B con cabecera MTP para decodificacion especulativa |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurada en el script de vLLM) |
| Tipos de cuantizacion | FP8 W8A8 (ModelOpt), cabecera MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Heredada de Qwen3.5 (terminos exactos no disponibles) |
| Formato de pesos | safetensors (un unico archivo) |
| Modelo base | Qwen3.5-4B + LoRA SFT fusionado |
| Cabecera MTP | Entrenada por separado, integrada en los pesos (72,8% teacher-forced top1, 83,7% accept_proxy) |
| Etiquetas | safetensors, qwen3_5, modelopt, region:us |
| Descargas | 76 |
| Fecha de creacion | 2026-11-02 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B sobre la que se aplica SFT con LoRA y posterior fusion. Ademas, incorpora una cabecera de Multi-Token Prediction (MTP) entrenada de forma independiente, integrada en los pesos y preservada en bf16 durante la cuantizacion para no degradar la aceleracion por decodificacion especulativa. El historial de entrenamiento descrito en la model card parte de 20.000 piezas de narrativa web humana de referencia; a partir de 100+ patrones de "estilo IA" (sintaxis, ritmo, tono, imagenes, transiciones, explicaciones redundantes) se generaron pares (bueno, degradado) empleando modelos como `deepseek v4.1 flash 1017`. Sobre esos pares se realizo un analisis por frases con el modelo profesor `jevnovel3 27B` para obtener una puntuacion de probabilidad por frase, y `gemini 4 argon` se uso para encadenar ese analisis en un CoT que el modelo aprende a reproducir.

La innovacion principal es que la CoT esta entrenada como parte del modelo, no como un prompt externo: la respuesta consta de un bloque analitico seguido del texto reescrito, separados por etiquetas think. Esta variante experimental (`exp`) esta definida con el objetivo "shorter": la salida tiene que ser mas corta que la entrada, con proporcion objetivo entre 0,4 y 1,0 y mediana aproximada de 0,7. La cadena analitica esta pensada para que el modelo detecte donde debe aplicar cambios drasticos y donde no.

## Capacidades

- Reescritura condensada de prosa: reescribe frase a frase el texto de entrada respetando el significado y acortando el resultado a entre el 40% y el 100% de la longitud original.
- Modo de razonamiento integrado: emite un analisis previo y despues la reescritura, separados por etiquetas think.
- Deteccion de patrones de "estilo IA": frases plantilla, ritmo mecanico, tono exagerado, coletillas explicativas, paralelismos forzados.
- Aprendizaje de la senal de puntuacion `jevnovel`: reacciona a las puntuaciones incrustadas en la entrada (formato `【0.04】` o `【NA】`), calibrando la agresividad de la reescritura segun la puntuacion.
- Decodificacion especulativa: cabecera MTP integrada que acelera la generacion en configuraciones de vLLM compatibles.
- Generalizacion a entradas largas: maneja fragmentos de varios miles de caracteres sin troceo manual.
- Miembro de un ecosistema con backend oficial (SillyTavern, API, front-end web).

## Casos de uso

- Desintoxicar narrativa generada por IA: pasar capitulos producidos por modelos generativos por el reescritor antes de publicarlos, reduciendo plantillas y recomendaciones tipicas de ese estilo.
- Edicion asistida de manuscritos: integrar el modelo en un editor de texto para que haga una primera pasada de estilo sobre los parrafos marcados, dejando la modificacion final al autor humano.
- Preprocesado para revisiones editoriales: condensar textos redundantes hasta un 30-60% antes de enviarlos a revision humana o a modelos de extraccion de argumentos.
- Integracion en extensiones tipo SillyTavern: usar el backend `bei-leng/rewrite` para corregir turnos generados en chats de rol, eliminando la voz mecanica sin tocar el contenido.
- Servicio SaaS de reescritura de textos cortos: exponer el modelo via vLLM con cuantizacion FP8 y un max_tokens de 6144 para cubrir las cadenas analiticas frecuentes (3.000-4.000 tokens).
- Generacion de pares de entrenamiento: usar el modelo como reescritor de bajo coste en pipelines de destilacion o clasificacion de texto (datos AIGC etiquetados como "humanizados").
- Investigacion sobre estilo: usar la salida analitica para estudiar que rasgos transcribe un modelo teacher de 27B en una cabecera de 4B, comparando puntuaciones de `jevnovel` con decisiones del reescritor.
- Despliegue en entornos con recursos limitados: la version FP8 W8A8 en un unico archivo permited espiegues de baja latencia en GPU消费者的, incluyendo notebooks con 16 GB o GPUs de gama alta de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantificada aportada por la model card corresponde a la cabecera MTP: 72,8% de acierto top-1 en modo teacher-forced y 83,7% de accept_proxy.

## Requisitos de hardware

- VRAM estimada: ~5,5-6,5 GB en FP8 W8A8 (pesos de 4,66B en 1 byte por parametro mas overhead de activaciones y cache KV).
- Cabe en GPUs de consumo como RTX 4090 (24 GB) y en GPUs profesionales de 16-24 GB; con Cuantizacion adicional (GGUF Q4) puede bajar a ~3-4 GB si se convierte el checkpoint.
- GPUs recomendadas para servidor: A100 40/80 GB, H100, L40S; no son imprescindibles dado el tamano del modelo.
- H100 / A100: sobradas para mantener la ventana de 32.768 tokens (cache KV de Qwen3.5 con atencion GQA, valores exactos no disponibles).
- Despliegue: vLLM >= 0.28 (soporta MTP de Qwen3.5), llama.cpp, Ollama, TGI.
- Cabecera MTP: reduce la latencia en decodificacion autoregresiva; instrucciones de vLLM en la model card usan `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'` con `--max-model-len 32768 --gpu-memory-utilization 0.85`.
- Parametros recomendados de generacion: `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`. Valores mas bajos de `max_tokens` producen salidas truncadas sin cuerpo reescrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,66B | 32.768 | Reescritura con CoT + puntuacion externa | Heredada de Qwen3.5 | Repo safetensors FP8 en HF |
| rewrite2-4b (anterior generacion) | 4B | no disponible | Reescritura sin CoT | no disponible | [beileng/rewrite2-4b-gguf](https://huggingface.co/beileng/rewrite2-4b-gguf) |
| jev-novel-3-0.8b-fp8 (modelo auxiliar) | ~0.8B | no disponible | Sistema de puntuacion por frase | no disponible | [beileng/jev-novel-3-0.8b-fp8](https://huggingface.co/beileng/jev-novel-3-0.8b-fp8) |

## Limitaciones y advertencias

- Version experimental: la model card indica que la version oficial de rewrite3 tendra mejoras notables y que este lote exp no recibira actualizaciones.
- Si virtud de la definicion "shorter", la salida sera siempre igual o mas corta que la entrada; no es adecuada para tareas que requieran cuanto mas mejor (Zflower expansion, resumen literal, traduccion de textos largos a idiomas mas verbosos).
- Los textos de entrada deben llevar puntuaciones `jevnovel` incrustadas en formato `【0.04】`; sin puntuaciones (`【NA】`) el modelo suele ser mas conservador y modifica menos.
- La cadena CoT puede consumir 3.000-4.000 tokens; un `max_tokens` bajo deja la salida sin cuerpo reescrito.
- Licencia heredada de Qwen3.5: es necesario revisar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion: no existe evaluacion publica del grado de distorsion semantica introducido por la reescritura.
- Sesgos: el entrenamiento emplea 20.000 piezas de narrativa web china en su mayoria, por lo que el sesgo idiomático y cultural hacia output en chino puede ser significativo.
- No apta como modelo de proposito general: es un especialista en reescritura/condensacion de prosa; no debe usarse para codigo, matematicas, razonamiento logico ni tool calling, capacidades que la model card no documenta.
- Riesgo de romper reglas de formato: al reescribir pueden perderse marcadores, citas, listas u otra estructura del texto fuente.

## Enlaces

- Hub: https://huggingface.co/aikexue170/rewrite3-4b-shorter-fp8
- Backend oficial (rewrite): https://github.com/bei-leng/rewrite
- Generacion anterior rewrite2: https://huggingface.co/beileng/rewrite2-4b-gguf
- Modelo de puntuacion jevnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8

# kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por inclusionAI, con 127.486.405.600 parámetros totales y una ventana de contexto de 262.144 tokens segun los metadatos del archivo GGUF. Esta ficha cubre la cuantizacion comunitaria publicada por kingjones777 bajo el identificador `kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF`, un empaquetado en formato GGUF de 4 bits optimizado especificamente para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Strix Halo, 128 GB de memoria unificada).

La aportacion tecnica principal de esta cuantizacion es el uso del formato ROCmFP4 (4,25-4,5 bits por peso), desarrollado para GPUs AMD, junto con una receta de cuantizacion que protege la cabeza de salida LM head en Q6_K y los embeddings en Q5_K, manteniendo los routers en FP32. El resultado son dos archivos de aproximadamente 68-70 GB que permiten ejecutar un modelo MoE de mas de 127.000 millones de parametros en un unico equipo Strix Halo con memoria unificada.

Es relevante ahora porque demuestra que un modelo de 127.000 millones de parametros puede servirse localmente con velocidades practicas (459,1 tok/s de procesamiento de prompt y 45,19 tok/s de generacion a 1k de contexto) en hardware AMD de consumo/prosumer, aunque requiere un fork especifico de llama.cpp (Super Roc) que no es compatible con llama.cpp, Ollama o LM Studio de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE; arquitectura `bailingmoe3` (43 bloques, `nextn_predict_layers = 1`, cabeza MTP en `blk.42`) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 (configuracion del modelo); 131.072 cargados en la medicion de referencia |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits por peso) en expertos, atencion, capas recurrentes, expertos compartidos y capas feed-forward; Q6_K en `output.weight`; Q5_K en `token_embd.weight`; routers en FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 106, `Q4_0_ROCMFP4_STRIX_LEAN`) |
| Bits por peso medios | 4,28 (archivo I) / 4,37 (archivo MTP) |
| Tamano del repositorio | 137,8 GB |
| Tamano del archivo principal | 68.136.565.408 bytes (68,13 GB) |
| Revision SHA-256 | `cbf2521b08a6dca0bddf386ae418436b87a0569fc23b380ee2abc83cf093abd4` |
| Tensores | 938 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia `bailingmoe3` con 43 bloques y una cabeza de prediccion multi-token (MTP) en el bloque 42 (`nextn_predict_layers = 1`). El campo `tie_word_embeddings = false` implica que la matriz de salida (`output.weight`) es un tensor independiente de los embeddings de entrada, lo que permite cuantizarlos de forma diferenciada. El modelo incluye capas recurrentes ademas de capas de atencion, segun la descripcion de los tensores cuantizados de la model card.

No hay informacion disponible en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones internas del modelo base mas alla de la presencia de la cabeza MTP y de capas recurrentes.

La innovacion relevante de esta publicacion reside en la cuantizacion: el formato ROCmFP4 usa una escala por cada 32 pesos (4,25 bits por peso) o dos escalas por cada 32 pesos (4,5 bits por peso) y esta disenado para GPUs AMD. La receta `STRIX_LEAN` mantiene los routers en FP32, fuerza el LM head a Q6_K y los embeddings a Q5_K, y verifica ambos tensores por nombre exacto (`output.weight`, que no debe confundirse con `attn_output.weight`).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking: desactivado por defecto en el comando de referencia, activable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Tool calling / function calling: en las mediciones de referencia se obtuvo 7/8 en modo requerido y 7/8 en modo automatico.
- Capacidad de prediccion multi-token mediante la cabeza MTP incluida en el archivo `Ling-3.0-flash-ROCmFP4-STRIX-MTP-Q4_0.gguf`.
- Procesamiento de contexto largo: se cargaron 131.072 tokens en las pruebas y la configuracion del modelo admite hasta 262.144.
- Cache de prompt entre turnos: en el turno 2 se reutilizaron 6.972 de 6.996 tokens.
- Generacion de codigo: 41,6 tok/s de media en dos prompts de codigo.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en el repositorio).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en un unico equipo: con 131.072 tokens de contexto cargados y 45,19 tok/s de generacion, el modelo puede mantener conversaciones extensas con historial largo enteramente en memoria unificada, sin depender de la nube.
- Generacion de codigo asistida en escritorio: los 41,6 tok/s medidos en prompts de codigo permiten autocompletado y generacion de funciones en un flujo interactivo tipo IDE, con la ventaja de disponer de 262.144 tokens de ventana para incluir varios archivos de contexto.
- Agentes con tool calling: el resultado de 7/8 en llamadas a herramientas en modo requerido y en modo automatico lo hace apto para flujos de agente que invocan APIs o funciones locales, siempre que el consumidor sea compatible con el chat template del modelo.
- Analisis de documentos largos: informes, contratos o codebases que superen los 100.000 tokens caben en la ventana de contexto, y la cache de prompt (6.972/6.996 tokens reutilizados en el segundo turno) reduce el coste de las preguntas sucesivas sobre el mismo documento.
- Servidor local compatible con la API estilo OpenAI: el tag `endpoints_compatible` y el comando `superroc serve --host 127.0.0.1 --port 8080` permiten exponer el modelo como endpoint HTTP local para integrarlo en herramientas existentes.
- Prototipado e investigacion en hardware AMD: para equipos con RDNA 3, RDNA 3.5 o RDNA 4 existe un build de vista previa (AMD Preview 1); el modelo sirve para evaluar el rendimiento del formato ROCmFP4 fuera de gfx1151, aunque no hay velocidades publicadas para esas GPU.
- Despliegue con Lemonade: la model card incluye instrucciones para configurar `lemonade config set llamacpp.rocm_bin` y usar `lemonade pull` y `lemonade chat` con el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos publicados son mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0, una peticion a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---:|
| Tiempo de carga (s) | 203 |
| Procesamiento de prompt, p1k (tok/s) | 459,1 |
| Procesamiento de prompt, p8k (tok/s) | 202,6 |
| Generacion, p1k (tok/s) | 45,19 |
| Generacion, p8k (tok/s) | 39,79 |
| Generacion de codigo (tok/s) | 41,6 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6.972 / 6.996 |
| Contexto cargado (tokens) | 131.072 |
| Drafter (decodificacion especulativa) | desactivado |

## Requisitos de hardware

- Memoria necesaria: los archivos pesan 68,13 GB (variante I) y 69,69 GB (variante MTP), por lo que se necesita un equipo con al menos esa cantidad de memoria disponible; la medicion de referencia se hizo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada y 131.072 tokens de contexto cargados.
- GPUs recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el unico con velocidades medidas. Hay un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, se pueden dejar capas en memoria del sistema a costa de menor velocidad.
- GPU de consumo: las GPU consumer NVIDIA no son compatibles con este paquete, ya que los tipos de tensor `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` requieren un fork de llama.cpp con soporte ROCmFPX.
- Motores de despliegue: Super Roc 0.20.0 (motor de inferencia local para Strix Halo, con subcomando `serve` y `llm`), Lemonade (como cliente que usa el binario ROCm de llama.cpp de Super Roc) y builds de llama.cpp con soporte ROCmFPX. No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y rendimiento: 203 s de carga; 459,1 tok/s (p1k) y 202,6 tok/s (p8k) de procesamiento; 45,19 tok/s (p1k) y 39,79 tok/s (p8k) de generacion; 41,6 tok/s generando codigo; decodificacion especulativa desactivada en las mediciones.

## Comparativa con modelos similares

No hay datos suficientes en la informacion disponible para comparar el rendimiento con modelos equivalentes de inclusionAI o de otros fabricantes. La model card menciona otras dos cuantizaciones del mismo checkpoint publicadas por el mismo autor, que se comparan a continuacion solo en terminos del empaquetado:

| Build | Bits | Uso previsto | Destino |
|---|---:|---|---|
| 106 STRIX_LEAN (este) | ~4,28-4,37 | Servido por defecto; mejor calidad por GB | Strix Halo, gfx1151 |
| Research 106 | 4 bits, cabeza sin proteger | Trabajo de comparacion, no para servir | gfx1151 |
| Research Q6 AGENT (114) | 8 bits | Mayor fidelidad, mayor tamano y menor velocidad | gfx1151 |

Comparativa con otros modelos de parametros y contexto comparables: no disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor ROCmFP4 no existen en llama.cpp mainline, por lo que el modelo no carga en Ollama, LM Studio ni llama.cpp estandar; se requiere Super Roc o un build con ROCmFPX.
- Riesgo de cuantizacion incorrecta en compilaciones propias: el ftype 106 no protege la cabeza de salida por si solo; sin `--output-tensor-type` explicito, `output.weight` queda en 4 bits y se degrada la calidad sin que se note externamente.
- La cabeza de salida y los embeddings son tensores independientes (`tie_word_embeddings = false`); verificarlos por nombre exacto y no por subcadena, ya que `attn_output.weight` contiene el texto de `output.weight`.
- Etiquetado de Hugging Face: los tipos de tensor ROCmFP4 no estan soportados por el Hub, por lo que su etiqueta de cuantizacion puede mostrar un valor distinto al real.
- Memoria: el modelo necesita aproximadamente 68-70 GB, lo que lo hace inviable en GPU de consumo sin memoria unificada o sin descarga parcial a memoria del sistema, que reduce el rendimiento.
- Idiomas y sesgos: no se detalla la cobertura linguistica ni los sesgos conocidos; al ser una cuantizacion a ~4,3 bits, puede introducir degradaciones en tareas sensibles a la precision numerica.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion del modelo base ni de la version cuantizada.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes de terceros (ROCmFPX, llama.cpp/ggml, Super Roc) mantienen sus propias condiciones, no detalladas en la informacion disponible.
- Uso en produccion: las mediciones se hicieron con una sola peticion concurrente; no hay datos de rendimiento con batching ni de comportamiento bajo carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes para GPU AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos y trabajos de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Toolboxes de Strix Halo de kyuz0: https://github.com/kyuz0

# kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF es una cuantización de 4 bits del modelo instruct inclusionAI/Ling-3.0-flash, publicada por el usuario kingjones777. El objetivo concreto de esta build es servir el modelo en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada, empleando los tipos de tensor ROCmFP4 de ROCmFPX sobre llama.cpp. El repositorio ocupa 137,8 GB e incluye ficheros GGUF de un modelo MoE de arquitectura `bailingmoe3` con 127.486.405.600 parámetros totales y 938 tensores.

La relevancia de esta ficha no está en el modelo base, sino en la receta de cuantización: cuerpo en 4 bits, embeddings de tokens en Q5_K y cabeza LM protegida en Q6_K, con una longitud de contexto declarada de 262.144 tokens (el comando de ejemplo carga 131.072). El autor publica métricas medidas en su propio equipo: 459,1 tok/s de procesamiento de prompt y 45,19 tok/s de generación en el motor Super Roc 0.20.0.

Es importante señalar que esta build no es portable: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no están en llama.cpp mainline, por lo que no carga en llama.cpp estándar, Ollama ni LM Studio. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `bailingmoe3` (43 bloques, 35 capas KDA + 7 de atención completa según la model card; 938 tensores) |
| Parametros totales | 127.486.405.600 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (metadato `ctx` del GGUF); 131.072 cargados en el ejemplo de servicio |
| Tipos de cuantizacion | ftype 106 `Q4_0_ROCMFP4_STRIX_LEAN`; cuerpo 4 bits, `token_embd.weight` en Q5_K (13), `output.weight` en Q6_K (14); 4,28 BPW |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp, requiere build con soporte ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura etiquetada como `bailingmoe3`. El GGUF resultante tiene 43 bloques y `nextn_predict_layers = 1`, es decir, una cabeza MTP (multi-token prediction) en `blk.42`, que en el inventario de tensores aparece como 938 entradas. La model card menciona 35 capas KDA (atención lineal) frente a 7 capas de atención completa, lo que apunta a una arquitectura híbrida entre atención lineal y atención estándar. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o fases de alineamiento posteriores.

En cuanto a la cuantización, el autor parte de `inclusionAI/Ling-3.0-flash` en la revisión `42766a814ab117e75e2e61465d5e131b72d931a3`, convertido a un GGUF BF16 de 255.091.083.232 bytes (938 tensores) y posteriormente cuantizado con `llama-quantize --output-tensor-type q6_K` y el tipo `Q4_0_ROCMFP4_STRIX_LEAN`. El detalle técnico destacado es que `tie_word_embeddings = false`, por lo que `output.weight` es un tensor independiente y la protección de la cabeza es efectiva; el autor verifica que `output.weight` queda en Q6_K y `token_embd.weight` en Q5_K por nombre exacto de tensor. También documenta un parche al conversor porque el emisor original nombra los tensores de compuerta KDA como `blk.N.ssm_f_a` / `ssm_g_a` (nombres residuales de kimi-linear), mientras el runtime espera `blk.N.ssm_f` / `ssm_g`; el resultado verificado es 35 pares `ssm_f`/`ssm_g` sin restos `_a`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento con etiquetas think: desactivado por defecto en el comando de ejemplo (`--think off`) y activable por petición mediante `chat_template_kwargs.enable_thinking`.
- Tool calling / function calling: la model card reporta 7/8 en modalidad requerida y 7/8 en modo automático.
- Generación de código: se reporta un rendimiento de 41,6 tok/s como media de dos prompts de código.
- Caché de prompt: 6.972 de 6.996 tokens reutilizados en el segundo turno.
- Cabeza MTP (`nextn_predict_layers = 1`) presente en el fichero, aunque el drafter figura como "off" en las mediciones.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio local de chat en un equipo Strix Halo: el modelo se sirve con `superroc serve` con contexto de 131.072 tokens y un rendimiento medido de 45,19 tok/s de generación, suficiente para uso interactivo de un solo usuario en una máquina de 128 GB de memoria unificada.
- Asistente de programación en local: con 41,6 tok/s en prompts de código y soporte de tool calling (7/8), encaja en flujos de autocompletado y edición asistida dentro de un IDE sin salida a la nube.
- Procesamiento de documentos largos: el contexto de 262.144 tokens del GGUF permite resumir, extraer y responder preguntas sobre documentos extensos, con la salvedad de que el procesamiento de prompt cae de 459,1 tok/s (p1k) a 202,6 tok/s (p8k).
- Integración con Lemonade como backend local: la model card documenta la configuración `llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull Ling-3.0-flash`, lo que permite usar el modelo desde una interfaz compatible con OpenAI.
- Agentes multi-paso con herramientas: la combinación de tool calling, modo think activable por petición y contexto largo permite construir agentes que encadenan llamadas a funciones; la fiabilidad reportada en tool calls es 7/8, por lo que conviene validar los argumentos en el orquestador.
- Evaluación comparativa de recetas de cuantización: el autor publica tres builds del mismo checkpoint (106 STRIX_LEAN, Research 106 y Research Q6 AGENT 114), lo que permite medir el impacto de la protección de la cabeza LM y del ancho de bits en la calidad, siempre sobre hardware gfx1151.
- Prototipado de inferencia en AMD RDNA 3/3.5/4: existe una build de vista previa de Super Roc para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, aunque sin velocidades publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son de rendimiento de inferencia, medidas por el autor en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 203 s |
| Prompt tok/s (p1k) | 459,1 |
| Prompt tok/s (p8k) | 202,6 |
| Generacion tok/s (p1k) | 45,19 |
| Generacion tok/s (p8k) | 39,79 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cached / prompt) | 6.972 / 6.996 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Además, la sección "Receipts" del autor reporta para el fichero construido: 68.136.565.408 bytes, `general.file_type` 106, 4,28 BPW, y una medición de decodificación de 30,7 t/s con prompt a 107,9 t/s. Esa cifra de 30,7 t/s es distinta de los 45,19 t/s del motor Super Roc; la model card no explica la discrepancia, por lo que conviene tratar ambas como mediciones independientes en condiciones no detalladas.

## Requisitos de hardware

- VRAM/memoria: el fichero GGUF pesa 68.136.565.408 bytes (unos 63,5 GiB); el repositorio completo ocupa 137,8 GB. En el ejemplo se sirve en un equipo con 128 GB de memoria unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). El motor Super Roc está ajustado para esa gfx1151.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria de sistema a menor velocidad.
- GPU NVIDIA: no disponible; los tipos de tensor ROCmFP4 son específicos de ROCm y no se declara soporte.
- Despliegue: Super Roc (llama.cpp con ROCmFPX), con integración documentada en Lemonade. No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput: ver tabla de benchmarks; 203 s de carga, 45,19 tok/s de generación a p1k y 39,79 tok/s a p8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN (esta build) | 127,5 mil millones (MoE) | 262.144 (GGUF) | 45,19 tok/s gen en Ryzen AI Max+ 395 | MIT | GGUF solo para llama.cpp con ROCmFPX |
| Ling-3.0-flash Research 106 (misma cuenta) | 127,5 mil millones (MoE) | no disponible | no disponible | MIT | GGUF, cabeza sin proteger; uso comparativo |
| Ling-3.0-flash Research Q6 AGENT (114) (misma cuenta) | 127,5 mil millones (MoE) | no disponible | no disponible | MIT | GGUF en 8 bits, mayor fidelidad y más lento |
| inclusionAI/Ling-3.0-flash (base) | 127,5 mil millones (MoE) | no disponible | no disponible | MIT | Checkpoint BF16 original |

No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no están en llama.cpp mainline, por lo que la build no carga en llama.cpp estándar, Ollama ni LM Studio.
- Dependencia de un motor concreto: las velocidades publicadas corresponden a Super Roc 0.20.0 sobre gfx1151; en otras GPU AMD solo hay build de vista previa y sin métricas.
- La protección de la cabeza LM no es automática: ftype 106 no protege `output.weight` por sí solo; si se reconstruye el fichero sin `--output-tensor-type q6_K` se obtiene una cabeza en 4 bits con calidad inferior e idéntica apariencia externa.
- Tool calling con tasa de acierto 7/8: uno de cada ocho intentos falla en las mediciones del autor, por lo que en producción conviene validar y reintentar las llamadas a herramientas.
- Discrepancia de rendimiento sin explicar entre las dos mediciones publicadas (45,19 tok/s frente a 30,7 tok/s de decodificación).
- Caída de throughput con prompts largos: de 459,1 a 202,6 tok/s entre p1k y p8k.
- Requiere 203 s de carga y unos 63,5 GiB de memoria para el fichero, lo que descarta GPU de consumo con menos memoria.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT: permisiva para uso comercial, pero las licencias y condiciones del modelo base `inclusionAI/Ling-3.0-flash` no se detallan en la información disponible y conviene verificarlas por separado.
- El modelo es de tipo MoE con 127,5 mil millones de parámetros totales; el número de parámetros activos no está declarado, lo que impide estimar con precisión el coste por token.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad reportadas: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4 y trabajo previo sobre llama.cpp): https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0

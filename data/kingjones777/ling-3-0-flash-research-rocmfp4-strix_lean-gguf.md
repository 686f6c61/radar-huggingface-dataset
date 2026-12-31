# kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF

## Resumen
Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF es una cuantización en formato ROCmFP4 del checkpoint base `inclusionAI/Ling-3.0-flash`, publicada por el usuario kingjones777 y orientada a GPUs AMD (específicamente Strix Halo / Ryzen AI Max+ 395, arquitectura gfx1151). El modelo original es un MoE de tipo `bailingmoe3` con 127.486.405.600 parámetros totales y una longitud de contexto declarada de 262.144 tokens, según los metadatos del archivo GGUF (938 tensores, 43 bloques).

La versión publicada pesa 68,02 GB con una media de 4,27 bits por peso, usando el formato ROCmFP4 (4,25 a 4,5 bits por peso con escalas compartidas cada 32 pesos), un token embedding en Q5_K y routers en FP32. No es un modelo nuevo ni un ajuste distinto: es el mismo checkpoint alineado de inclusionAI, reempaquetado con una receta de cuantización concreta pensada para medir el coste de decisiones de cuantización en hardware AMD.

Su relevancia es doble: por un lado, permite ejecutar un MoE de ~127B en un equipo de escritorio con 128 GB de memoria unificada (Strix Halo) a velocidades publicadas de ~45 tok/s de generación y ~453 tok/s de prefilling; por otro, se publica explícitamente como build de investigación, no de producción, con una limitación importante (cabeza de salida en 4 bits). Requiere un build de llama.cpp con soporte ROCmFPX, por lo que no carga en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo `bailingmoe3` (transformer con capas recurrentes según la model card; 43 bloques, 938 tensores) |
| Parametros totales | 127.486.405.600 (~127,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (metadato GGUF); 131.072 tokens cargados en la medición publicada |
| Tipos de cuantizacion | ROCmFP4 (4,25–4,5 bits/peso), Q5_K para embedding de entrada, Q8_0 y FP32 para routers y draft head; media 4,27 bits por peso; `general.file_type` 106 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp y con el motor Super Roc) |

## Arquitectura y entrenamiento
El archivo corresponde a la arquitectura `bailingmoe3`, un modelo de mezcla de expertos con 43 bloques y 938 tensores. Los metadatos indican `nextn_predict_layers = 1`, es decir, una cabeza MTP (multi-token prediction) en el bloque 42, lo que habilita decodificación especulativa nativa con un draft head integrado. En esta cuantización el draft head está almacenado en Q8_0 (14 MB) y los routers que seleccionan expertos se mantienen en FP32 (0,22 GB), una decisión habitual para preservar la calidad del enrutamiento.

La cuantización emplea el formato ROCmFP4, diseñado para GPUs AMD, con una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso). Los expertos, la atención, las capas recurrentes, los expertos compartidos, las capas feed-forward, la cabeza de salida y el draft head se almacenan en ROCmFP4; el embedding de entrada en Q5_K. En total, 67,50 GB en ROCmFP4, 0,28 GB en Q5_K y 0,22 GB en FP32.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original; esos datos pertenecen a la ficha de `inclusionAI/Ling-3.0-flash` y no se han facilitado aquí. Tampoco se ha encontrado información sobre la arquitectura de atención de Namazu (linear, híbrida o estándar) aparte de la mención a "capas recurrentes".

## Capacidades
- Generación de texto, razonamiento y código en un MoE de ~127B de parámetros totales.
- Modo de "pensamiento" desactivable y activable por petición mediante `chat_template_kwargs.enable_thinking` (la model card menciona "thinking" sin especificar la etiqueta exacta; las mediciones publicadas se han hecho con `--think off`).
- Soporte de tool calling / function calling: la model card publica un resultado de 7/8 en tool calls diarios, tanto en modo *required* como *auto*.
- Conversaciones multi-turno con caché de prompt: se reporta 6972 tokens en caché de 6996 en el segundo turno.
- Contexto largo operativo de 131.072 tokens en la configuración medida.
- Posible decodificación especulativa mediante la cabeza MTP (`nextn_predict_layers = 1`), aunque las mediciones publicadas se hicieron con el drafter desactivado.
- Es un modelo únicamente de texto: no consta soporte de visión ni audio, ni capacidades multilingües declaradas.

## Casos de uso
- Ejecución de un MoE de ~127B en un equipo local con 128 GB de memoria unificada (Strix Halo / Ryzen AI Max+ 395): es el caso para el que está diseñada esta cuantización, con ~45 tok/s de generación y ~453 tok/s de prefilling en peticiones individuales.
- Investigación sobre el impacto de la cuantización de la cabeza de salida: este build mantiene `output.weight` en Q4_0_ROCMFP4_FAST y permite medir frente a la variante de servicio con Q6_K (coste documentado de 1,3 tok/s y 116 MB).
- Experimentos reproducibles sobre formatos ROCmFP4: el repo fija ftype 106 y proporciona el hash sha256 del archivo, lo que facilita la reproducibilidad en estudios de cuantización.
- Asistentes conversacionales multi-turno en local: la caché de prompt (6972/6996 tokens en el segundo turno) reduce el coste de re-procesar el contexto en conversaciones largas.
- Integración en flujos agenticos con tool calling: el 7/8 en tool calls sugiere uso en agentes de una o varias herramientas en entornos de desarrollo o automatización, siempre con verificación.
- Procesado de documentos grandes con ventana de 131K tokens: resúmenes, extracción y preguntas sobre documentos extensos sin troceado, aprovechando los 262.144 tokens de contexto máximo declarados.
- Evaluación de modelos en hardware AMD con 64–128 GB: como build de referencia para comparar RDNA 3, RDNA 3.5 y RDNA 4 antes de adoptar el build de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento medidos que sí se publican son de velocidad y de tool calling:

| Metrica | Valor | Entorno |
|---|---|---|
| Tiempo de carga | 124 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 |
| Prompt tok/s (p1k) | 453,3 | idem |
| Prompt tok/s (p8k) | 203,8 | idem |
| Generación tok/s (p1k) | 44,99 | idem |
| Generación tok/s (p8k) | 40,0 | idem |
| Generación de código tok/s | 41,6 (media de 2 prompts) | idem |
| Tool calls (required / auto) | 7/8 / 7/8 | idem |
| Caché de prompt turno 2 | 6972 / 6996 tokens | idem |
| Contexto cargado | 131.072 tokens | idem |
| Decode (comparativa) | 32,0 tok/s (research, head 4 bits) vs 30,7 tok/s (serving, head Q6_K) | idem |

No hay tasas de acierto de benchmark publicadas, por lo que no es posible comparar calidad frente a modelos similares.

## Requisitos de hardware
- VRAM/memoria estimada: 68,02 GB para los pesos en ROCmFP4; 64,86 GiB de dry-run → +6,235 MiB (4,27 BPW). Con caché KV y overhead, se recomienda un sistema con 96–128 GB de memoria total o de GPU. Strix Halo con 128 GB es el objetivo.
- GPU objetivo principal: iGPU de Ryzen AI Max+ 395 (gfx1151, Strix Halo). No hay medidas publicadas para otras GPUs.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build de preview [AMD Preview 1](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1). Si la GPU tiene menos memoria que el modelo, se puede mantener parte de las capas en memoria del sistema, a menor velocidad.
- No cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090) ni en A100 80 GB sin desbordar a memoria del sistema; no consta soporte de esta cuantización en CUDA, porque ROCmFP4 es un formato de AMD.
- Opciones de despliegue: motor Super Roc (recomendado por el autor), con integración mediante Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`); llama.cpp requiere un build con ROCmFPX. No es compatible con llama.cpp de mainline, Ollama ni LM Studio.
- Latencia y throughput estimados: ~45 tok/s de generación a 1K de prompt, ~40 tok/s a 8K, ~41,6 tok/s en código, 453 tok/s de prefilling a 1K y 203,8 tok/s a 8K, medidos con una petición a la vez en Super Roc 0.20.0 el 23-11-2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN (este) | ~127,5 B totales (MoE) | 262.144 (131K cargados) | ROCmFP4, 4,27 BPW, GGUF | MIT | Hugging Face; Super Roc / llama.cpp ROCmFPX |
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF | ~127,5 B totales (MoE) | no disponible | ROCmFP4 con head Q6_K, 68,14 GB | MIT | Hugging Face; Super Roc / llama.cpp ROCmFPX |
| inclusionAI/Ling-3.0-flash (base) | ~127,5 B totales (MoE) | no disponible | pesos originales (no GGUF) | no disponible | Hugging Face |
| Otros MoE ~100B+ en GGUF (modelos de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar calidad o rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias
- Build de investigación, no de servicio: la model card indica explícitamente que no debe usarse para producción. La diferencia clave es que la cabeza de salida (`output.weight`) está en Q4_0_ROCMFP4_FAST en lugar de Q6_K, y el autor advierte de que una cabeza en 4 bits puede degradar evaluaciones propias de 4/5 a 1/5.
- Requiere un build de llama.cpp con ROCmFPX. llama.cpp estándar, Ollama y LM Studio no cargan estos tipos de tensor.
- Las únicas medidas de rendimiento publicadas son de Strix Halo con Super Roc 0,20,0; otras GPUs AMD están en modo preview sin tasas de velocidad publicadas.
- El formato ROCmFP4 no es nativo en CUDA, por lo que no es portable a GPUs NVIDIA.
- Idiomas soportados no documentados; no se puede asumir calidad multilingüe.
- No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K), por lo que no hay evidencia pública de calidad general.
- Sin datos de parametros activos ni de la arquitectura de atención, no se puede estimar el coste de inferencia teórico ni la naturaleza de las "capas recurrentes" declaradas en la model card.
- Riesgo de alucinación habitual en modelos de lenguaje: no se ha publicado evaluación de fidelidad.
- Licencia MIT tanto en el modelo base como en la cuantización, sin restricciones comerciales declaradas, aunque la model card desaconseja el uso en producción de esta variante concreta por el riesgo de calidad de la cabeza en 4 bits.
- Las cifras de tool calls (7/8) proceden de una evaluación propia del autor con dos modos, no de un benchmark público.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Build de servicio recomendado: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de pruebas en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX (formatos ROCm-FP4 y trabajo previo en llama.cpp): https://github.com/charlie12345/ROCmFPX

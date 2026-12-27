# Hob-forge/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.116 millones de parámetros desarrollado por NVIDIA Labs, publicado en formato GGUF y redistribuido en cuantizaciones protegidas por el usuario Hob-forge. Se trata de un modelo híbrido con arquitectura *looped*: un bloque recurrente de 24 capas que se aplica entre 1 y 4 veces por token (`K = 1..4`) combinando Gated DeltaProduct (SSM) con atención. Su ventana de contexto nativa es de 256K tokens.

El modelo resuelve el cuello de botella clásico de los transformers de 4B en tareas de razonamiento largo: en lugar de ampliar el número de capas, repite el mismo bloque recurrente para ganar profundidad efectiva con coste de parámetros constante. Esto se combina con *Elastic Latent Recurrence*, que permite al usuario elegir el número de bucles en tiempo de inferencia.

La ficha que nos ocupa no es el modelo original, sino un paquete de **cuantizaciones GGUF de precisión protegida** (`F16prot`) para `llama.cpp`: Q8_0, Q6_K y Q5_K_M, con 70 tensores sensibles mantenidos en F16, atención y embeddings en Q8_0 y 306 tensores de normas/biases/estados SSM en F32. La precisión se mantiene porque, al recircular activaciones hasta 4 veces por token, el ruido de cuantización en las proyecciones SSM se amplifica entre bucles. Es relevante ahora porque permite ejecutar un modelo con contexto de 131K en una GPU de 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida *looped*: Gated DeltaProduct (SSM) + atención, bloque recurrente de 24 capas con K = 1..4 bucles por token (Elastic Latent Recurrence) |
| Parámetros totales | 4.116.202.816 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256K nativo; configuraciones verificadas a 131K y 32K |
| Tipos de cuantización | GGUF Q8_0-F16prot, Q6_K-F16prot, Q5_K_M-F16prot; el modelo base incluye BF16 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `license: other` en el Hub) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Detalle por fichero:

| Fichero | Cuantización | Tamaño | Mean KL vs BF16 | Max KL vs BF16 | Desglose de tensores (774) |
|---|---|---|---|---|---|
| `dory2_0_4b-Q8_0-F16prot.gguf` | Q8_0 | 4,65 GiB (4,99 GB) | 0,00074 | 0,06270 | 398 Q8_0 · 70 F16 · 306 F32 |
| `dory2_0_4b-Q6_K-F16prot.gguf` | Q6_K | 4,22 GiB (4,53 GB) | 0,00334 | 0,15414 | 281 Q6_K · 117 Q8_0 · 70 F16 · 306 F32 |
| `dory2_0_4b-Q5_K_M-F16prot.gguf` | Q5_K_M | 4,07 GiB (4,36 GB) | 0,00645 | 0,10546 | 264 Q5_K · 17 Q6_K · 117 Q8_0 · 70 F16 · 306 F32 |

Tamaño total del repo: 5,0 GB. Se incluye `SHA256SUMS.txt` y `LICENSE` (OpenMDW-1.1 literal).

## Arquitectura y entrenamiento

El modelo es un *looped LLM* híbrido: un único bloque de 24 capas que contiene proyecciones SSM (Gated DeltaProduct, con estado rectangular `S_k = 64`, `S_v = 32`) y capas de atención, y que se aplica de 1 a 4 veces por token. Cuanto mayor es K, mayor profundidad efectiva y mayor coste de cómputo, sin incrementar el número de parámetros. El mecanismo *Elastic Latent Recurrence* expone K como parámetro configurable en tiempo de inferencia mediante `--override-kv dory2.num_loops=int:<n>`, y permite elegir el modo de caché KV recurrente entre `per_loop` (una entrada de caché por bucle, más memoria) y `last_loop` (solo el último bucle, que mantiene el coste de memoria de K = 1).

La cuantización de este repo no implica reentrenamiento: se obtiene directamente de `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf` con `llama-quantize`, forzando `ssm_.*`, `ffn_gate_inp` y `output.weight` a F16, `attn_.*` y los embeddings de token a Q8_0, y dejando las normas, biases y vectores de estado SSM en F32. Los valores de KL se midieron contra el BF16 de referencia sobre 4 fragmentos de calibración, y cada cuantización superó 3 de 3 sondas de viveza/razonamiento. No se publican en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni detalles del preentrenamiento.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`--jinja`) y modo *reasoning* activable mediante etiquetas think.
- Modo directo sin razonamiento explícito mediante `chat_template_kwargs: {"enable_thinking": false}`, pensado para extracción, tool calling y respuestas de baja latencia.
- Razonamiento en profundidad variable: K = 1..4 bucles por token configurable en despliegue.
- Aritmética verificada en pruebas del autor (operación `3602` correcta).
- Tool calling / function calling verificado (llamada a `get_weather`).
- Generación de código Python ejecutable verificado (problema `merge_intervals`).
- Recuperación *needle in a haystack* con 3 agujas en contexto largo, en modo sin razonamiento.
- Contexto largo nativo de 256K tokens y despliegues verificados a 131K y 32K.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada con historial largo:** con 256K tokens de contexto nativo (131K verificados) se pueden mantener conversaciones multi-turno con transcripciones y documentación adjunta sin truncar, y el modo `enable_thinking: false` reduce la latencia en respuestas sencillas.
- **Asistente de código con razonamiento configurable:** el modelo genera Python ejecutable y soporta tool calling; con K = 2 se obtiene un equilibrio razonable entre calidad y coste, y con K = 4 se gana profundidad de razonamiento en tareas de depuración complejas.
- **Agentes con llamadas a herramientas en local:** la verificación de tool calling (`get_weather`) y la compatibilidad con `llama-server` permiten montar un agente multi-paso sobre un endpoint HTTP local compatible con la API de OpenAI.
- **Análisis de documentos extensos en portátil o equipo de gama media:** con Q5_K_M (4,07 GiB) y 32K de contexto cabe en GPU de 8 GB; la cuantización protegida evita la degradación que el bucle SSM provocaría en cuantizaciones agresivas.
- **Extracción de información estructurada de baja latencia:** el modo directo sin etiquetas think está pensado precisamente para extracción y respuestas rápidas, donde el sobrecoste de razonamiento no aporta.
- **Investigación sobre modelos recurrentes:** al exponer K como parámetro de inferencia, el modelo sirve para estudiar el compromiso entre número de bucles, calidad y memoria (comparando `per_loop` frente a `last_loop`).
- **Despliegue con privacidad de datos:** la ejecución íntegra en GPU local mediante `llama.cpp` evita enviar documentos sensibles a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas publicadas son de fidelidad de cuantización y de verificación funcional:

| Métrica | Q8_0-F16prot | Q6_K-F16prot | Q5_K_M-F16prot |
|---|---|---|---|
| Mean KL vs BF16 | 0,00074 | 0,00334 | 0,00645 |
| Max KL vs BF16 | 0,06270 | 0,15414 | 0,10546 |
| Tamaño | 4,65 GiB | 4,22 GiB | 4,07 GiB |

Verificación funcional de Q8_0-F16prot en una RTX 5070 de 12 GB:

| Configuración | VRAM a 131K | Aritmética (`3602`) | Tool call (`get_weather`) | Python (`merge_intervals`) | Recall 3 agujas (sin thinking) |
|---|---|---|---|---|---|
| K = 1 (`per_loop`) | ~8,1 GiB | Correcto | Correcto | Correcto | Correcto |

El resto de filas de la tabla de verificación (K = 2, K = 4) no están disponibles en la información proporcionada. Sí se indica que `last_loop` a K = 4 ocupa ~8,32 GiB a 131K frente a ~10,64 GiB con `per_loop`, un ahorro de 2,31 GiB.

## Requisitos de hardware

- **VRAM estimada:** Q8_0-F16prot con K = 1 y 131K de contexto: ~8,1 GiB. Con K = 4 y `last_loop` a 131K: ~8,32 GiB. Con K = 4 y `per_loop` a 131K: ~10,64 GiB.
- **GPU verificada:** una única RTX 5070 de 12 GB, con `-ngl 99 -c 131072 -fa on -ctk q8_0 -ctv q8_0`.
- **Configuración para 8 GB:** reducir a `-c 32768` o usar `dory2_0_4b-Q5_K_M-F16prot.gguf` (4,07 GiB). No se especifican modelos concretos de GPU de 8 GB.
- **GPU de datacenter (A100, H100) y consumer de gama alta (RTX 4090):** no evaluadas en la documentación, aunque el peso del modelo (4-5 GB) deja margen amplio para cachés KV de contexto extendido; el límite real es la caché de atención recurrentemente duplicada por bucle con `per_loop`.
- **Despliegue:** exclusivamente `llama.cpp` con soporte `dory2` (PR #32766, rama `nemotron-academia` de `shan18/llama.cpp`), usando `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- **Requisito de compilación:** si se porta el PR a un árbol antiguo de `llama.cpp`, el kernel CUDA `ggml/src/ggml-cuda/gated_delta_net.cu` debe instanciar la plantilla para `int S_k` e `int S_v` (estado GDP rectangular `S_k = 64`, `S_v = 32`).
- **Ajustes recomendados:** `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --repeat-penalty 1 --reasoning on`, con `max_tokens >= 2048`; temperatura 0 con thinking activo puede provocar sobre-razonamiento en prompts de código.
- **Latencia y throughput:** no disponibles (solo se indica que el modo sin thinking es el de baja latencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B F16prot (este repo) | 4,12B | 256K | Híbrida looped SSM + atención | OpenMDW-1.1 | GGUF, requiere `llama.cpp` con PR #32766 |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` (upstream BF16) | 4,12B | 256K | Igual | OpenMDW-1.1 | GGUF oficial de NVIDIA |
| Otras cuantizaciones GGUF de Dory 2.0 4B sin protección F16 | 4,12B | 256K | Igual | OpenMDW-1.1 | Disponibles en el ecosistema; no citadas en la información |
| Modelos de ~4B con contexto 128K-256K (p. ej. familia Llama/Qwen) | 4B aprox. | 128K-256K | Transformer denso | Variable | No disponible como comparación directa en la información suministrada |

No se dispone de datos de rendimiento de terceros que permitan comparar calidad o velocidad con modelos de tamaño equivalente; la única referencia cuantitativa es la divergencia KL frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- **Dependencia de un PR no fusionado:** el soporte `dory2` no está en `ggml-org/llama.cpp` master; hay que compilar la rama `nemotron-academia` o portar el PR #32766. Sin ese kernel, el modelo no carga en `llama.cpp` estándar, Ollama ni servidores que no lo soporten.
- **Licencia:** OpenMDW-1.1 se etiqueta como `license: other` en el Hub; es obligatorio revisar el fichero `LICENSE` incluido antes de uso comercial. No se detallan en la información disponible las restricciones concretas.
- **Idiomas:** no se especifican los idiomas soportados; no hay evidencia publicada de rendimiento en castellano.
- **Sesgos y alucinaciones:** no hay datos publicados sobre sesgos, tasa de alucinación ni evaluación de seguridad.
- **Sobre-razonamiento con decoding voraz:** temperatura 0.0 con thinking activado puede alargar innecesariamente las respuestas en código; se recomienda la configuración de muestreo de NVIDIA.
- **Memoria dependiente de K:** con `per_loop`, cada bucle adicional multiplica la caché KV de atención; K = 4 a 256K puede exceder GPUs de 12 GB. Usar `last_loop` o reducir contexto.
- **Precisión de cuantización:** incluso Q5_K_M mantiene Max KL de 0,10546 frente a BF16; en tareas muy sensibles conviene Q8_0-F16prot (Mean KL 0,00074).
- **Postura de la comunidad:** el repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los KL declarados.
- **Procedencia:** este repositorio es una redistribución de terceros; el mantenimiento y la corrección de errores dependen de `Hob-forge`, mientras que el modelo base lo mantiene NVIDIA.

## Enlaces

- https://huggingface.co/Hob-forge/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- https://github.com/ggml-org/llama.cpp/pull/32766
- https://github.com/shan18/llama.cpp (rama `nemotron-academia`)

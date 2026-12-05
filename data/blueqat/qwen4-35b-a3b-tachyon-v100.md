# blueqat/Qwen4-35B-A3B-Tachyon-V100

## Resumen

Qwen4-35B-A3B-Tachyon-V100 es una conversión y cuantización del modelo Qwen/Qwen4-35B-A3B realizada por blueqat para que pueda ejecutarse en una única GPU NVIDIA V100 de 32 GB mediante su motor de inferencia Tachyon-v100. Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 256 expertos (8 enrutados más 1 compartido), aproximadamente 3B de parámetros activos por token, y combina capas Gated DeltaNet con Qwen Sparse Attention, hiperconexiones (4 flujos residuales), una tabla de embeddings n-gram de 20B parámetros en la capa 2 y una cabeza MTP (multi-token prediction) de 2B.

El interés de esta ficha no reside en un modelo nuevo, sino en la adaptación de ingeniería: hace posible servir un MoE de gran tamaño en hardware Volta (sm_70) que habitualmente queda fuera del soporte de los kernels modernos de atención. Para ello, blueqat publica pesos en formato GGUF con un layout de tensores propio (arquitectura `qwen4moe`) que solo carga Tachyon-v100, no llama.cpp, e incluye decodificación especulativa mediante la cabeza MTP y una tabla n-gram leída desde la memoria del host.

El resultado es un paquete de inferencia listo para servir por HTTP con contexto de hasta 98.304 tokens, licencia Apache 2.0, soporte de inglés y japonés, y un modo de razonamiento configurable (`xhigh`, `high`, `low`, `off`). El repositorio ocupa 43,5 GB y contiene los pesos cuantizados Q4_K_M, la cabeza MTP en Q8_0 y la tabla n-gram en Q8_0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos, 8 enrutados + 1 compartido) con capas Gated DeltaNet y Qwen Sparse Attention, hiperconexiones de 4 flujos residuales, embeddings n-gram en capa 2 y cabeza MTP |
| Parámetros totales | 20.480.458.752 (según safetensors del repo); el modelo base se denomina 35B-A3B |
| Parámetros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | Hasta 98.304 tokens en la configuración de ejemplo (`--ctx 98304`) |
| Tipos de cuantización | Q4_K (expertos y embedding de tokens), Q6_K (lm_head), Q8_0 (resto de matrices, MTP y tabla n-gram), F32 (norms, pesos de inyección de hiperconexiones y parámetros SSM) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con layout propio de Tachyon-v100 (arquitectura `qwen4moe`); incompatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos, de los cuales 8 se enrutan por token más uno compartido, lo que da unos 3B de parámetros activos sobre un total nominal de 35B. La arquitectura incorpora capas Gated DeltaNet (un mecanismo de estado recurrente lineal) combinadas con Qwen Sparse Attention, hiperconexiones con 4 flujos residuales en lugar de una única conexión residual, una tabla de embeddings n-gram de 20B parámetros situada en la capa 2 y una cabeza MTP de 2B parámetros para decodificación especulativa.

La conversión de blueqat no reentrena el modelo: parte de los safetensors bf16 originales y aplica conversión a GGUF, cuantización con matriz de importancia (imatrix) recogida sobre 65.536 tokens de los cuadernos públicos blueqat-tutorials (tutoriales de computación cuántica en japonés e inglés y su código), reordenación de las cabezas de valor de Gated DeltaNet, almacenamiento de los pesos RMSNorm como `w + 1` y división del `gate_up_proj` fusionado de expertos en gate y up. La tabla n-gram se empaqueta aparte en Q8_0 (160.003.584 filas × 128) y se lee desde el host mediante page cache o `pread`, nunca en la GPU, con 16 filas consultadas por token. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`xhigh`, `high` por defecto, `low`, `off`; `medium` se trata como `high`).
- Decodificación especulativa mediante la cabeza MTP con `--mtp-k 3` y `--draft-min-p 0.3`, que acelera la generación aceptando tokens del borrador.
- Soporte de contexto largo: hasta 98.304 tokens en la configuración de referencia, con reserva de páginas KV por petición.
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Servicio HTTP con claves de API (`keys.json`), precalentamiento de system prompt (`--prewarm-dir`) y caché de prefijo en host (`--host-cache-gib`).
- Cuantización de caché KV a 8 bits mediante `--kv8`, que reduce el consumo de VRAM a costa de una ligera variación en la precisión.
- No incluye torre de visión en los GGUF publicados, pese a que el modelo base podría tenerla; la model card indica explícitamente que los ficheros no contienen vision tower.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Servicio de razonamiento largo en hardware Volta: el modelo permite ejecutar un MoE de ~3B activos con contexto de 98.304 tokens en una sola V100 de 32 GB, un escenario habitual en clústeres universitarios y de investigación con GPUs antiguas que no pueden usar kernels de atención modernos.
- Procesamiento de documentación técnica en japonés e inglés: la tabla n-gram y el vocabulario BPE compartido con la serie Qwen3.5/3.6 facilitan tareas de resumen y extracción sobre corpus bilingües, aprovechando el contexto largo para documentos extensos.
- Atención al cliente automatizada multi-turno: con 98.304 tokens de ventana y caché de prefijo en host, se pueden mantener conversaciones largas con un system prompt precalentado mediante `--prewarm-dir`, reduciendo la latencia del primer token.
- Evaluación comparativa de modelos Qwen en entornos con restricciones de VRAM: el paquete incluye la cabeza MTP y la tabla n-gram separadas, lo que permite medir el impacto de la decodificación especulativa y del embedding n-gram en la precisión y la velocidad sin reentrenar.
- Generación de código y tutoriales técnicos: el corpus de calibración son cuadernos de computación cuántica con código, por lo que el modelo es adecuado para completar y explicar fragmentos de código en ese dominio, aunque no se documenta un rendimiento específico en HumanEval.
- Despliegue por lotes con razonamiento activado: la model card documenta 40 preguntas de QuantumBench con `max_tokens` 81.920 y 8 peticiones en vuelo, resueltas en 12 minutos con `--kv8` y `--kv-tokens 245760`, un patrón replicable para evaluaciones de razonamiento a gran escala.
- Integración en pipelines internos vía HTTP: el servidor Tachyon expone un endpoint con claves de API, lo que permite conectarlo a orquestadores existentes sin depender de llama.cpp ni de TGI.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de evaluación es una prueba interna sobre 40 preguntas de QuantumBench con razonamiento activado:

| Configuración | Tiempo total | Respuestas correctas |
|---|---|---|
| `--kv-tokens 131072 --max-seqs 4` | 47 minutos | 31 de 40 |
| `--kv-tokens 245760 --max-seqs 8 --max-running 8 --max-vram-gib 31.4` | 21 minutos | 31 de 40 |
| Igual que la anterior más `--kv8` | 12 minutos | 33 de 40 |

Estos datos corresponden a una conversión anterior sin imatrix, con una sola muestra por pregunta y variación entre ejecuciones. No se han publicado resultados de benchmarks en la información disponible para el resto de tareas.

## Requisitos de hardware

- VRAM estimada: el fichero principal Q4_K_M ocupa 20,8 GB; la cabeza MTP Q8_0, 0,9 GB. La tabla n-gram Q8_0 (21,8 GB) se lee desde la memoria del host, no desde la GPU. Con caché KV de 131.072 tokens y `--max-vram-gib 31.4` la configuración cabe en una V100 de 32 GB.
- GPU recomendadas: NVIDIA V100 de 32 GB (sm_70), el objetivo declarado del proyecto. No se documenta soporte para A100, H100 ni RTX 4090; el motor Tachyon-v100 está orientado específicamente a Volta.
- GPU de consumo: no se indica compatibilidad con GPUs consumer; el layout GGUF propio impide usar llama.cpp u Ollama.
- Opciones de despliegue: exclusivamente el servidor `tachyon serve` del repositorio blueqat/tachyon-v100, con parámetros `--gguf`, `--mtp-gguf`, `--ple-dir`, `--draft-vocab`, `--keys`, `--ctx`, `--max-seqs`, `--max-running`, `--kv-tokens`, `--kv8`, `--host-cache-gib` y `--thinking-default`.
- Latencia y throughput: no se publican tokens por segundo. La model card solo aporta los tiempos agregados de la prueba de QuantumBench descritos en la sección anterior, medidos con temperatura 0 y 400 tokens de salida para las pruebas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tachyon-V100 (este) | 20.480.458.752 totales, ~3B activos | Hasta 98.304 tokens | Apache 2.0 | GGUF `qwen4moe`, solo Tachyon-v100 | Optimizado para V100 32 GB; incluye MTP e imatrix |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible en la información | Apache 2.0 | Safetensors bf16, ecosistema estándar | Pesos originales sin cuantizar; requiere hardware con soporte de los kernels de Gated DeltaNet y Sparse Attention |
| Qwen3.6 (referencia de la model card) | No disponible | No disponible | No disponible | GGUF Q4_K_M y MTP de ggml-org | Medido con el mismo motor, script y GPU; sirve como línea base de velocidad en la propia model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de formato: los GGUF usan el layout propio `qwen4moe` y no cargan en llama.cpp; a la inversa, Tachyon no lee los GGUF `qwen4exp` generados por llama.cpp. Esto limita la portabilidad del artefacto.
- Dependencia de una versión concreta del motor: se requiere Tachyon-v100 en el commit 63e72e8 o posterior para soporte de Qwen4.
- Idiomas: solo inglés y japonés declarados; el rendimiento en castellano no está documentado.
- Visión: los GGUF publicados no incluyen torre de visión, aunque el modelo base pudiera tenerla.
- Tool calling y agentes: no se documenta soporte de function calling ni de razonamiento multi-paso con herramientas.
- Riesgo de alucinación: no se aportan evaluaciones de fidelidad ni de tasas de alucinación; la prueba de QuantumBench con 31-33 aciertos sobre 40 sugiere un margen de error apreciable en razonamiento.
- Gestión de KV: Tachyon reserva páginas KV para el prompt más `max_tokens` al admitir una petición, por lo que con `max_tokens` largos (por ejemplo 81.920 en modo thinking) solo caben una o dos peticiones en `--kv-tokens 131072`; es necesario ampliar `--kv-tokens` y ajustar `--max-seqs` y `--max-running`.
- Cuantización: el uso de Q4_K con imatrix calibrada sobre tutoriales de computación cuántica puede introducir sesgos hacia ese dominio; no se han publicado evaluaciones de la pérdida de calidad frente al bf16 original.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue queda atado al motor Tachyon-v100 y a su propia documentación y gestión de claves.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blueqat/Qwen4-35B-A3B-Tachyon-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Tachyon-v100: https://github.com/blueqat/tachyon-v100
- Commit con soporte de Qwen4: https://github.com/blueqat/tachyon-v100/commit/63e72e85a87dded1d836718e97c75e1206c91a5e
- Cuadernos de calibración: https://github.com/blueqat/blueqat-tutorials

# MIRALABS/Ornith-1.5-35B-A3B-W4A16-SYM

## Resumen

Ornith-1.5-35B-A3B-W4A16-SYM es una recuantizacion simetrica W4A16 de 4 bits del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, publicada por MIRALABS en formato compressed-tensors (pack-quantized) para su uso en vLLM. El modelo base es un fine-tune de la familia Qwen3.5/3.6 A3B MoE con arquitectura de mezcla de expertos y capacidad de entrada imagen-texto.

La aportacion principal de esta version es la compatibilidad con vLLM en GPU NVIDIA: el checkpoint asimetrico original (ulkaa/Ornith-1.5-35B-A3B-AWQ-INT4) solo estaba validado para SGLang en Intel Arc, porque los kernels MoE WNA16 de vLLM exigen cuantizacion simetrica inevitablemente. MIRALABS recuantiza las proyecciones de expertos MoE (40 capas x 256 expertos x 3 proyecciones = 30.720 modulos) con group size 32 y zero-points eliminados, manteniendo la torre de vision y la cabeza MTP en BF16.

Con 1.304 descargas y 25,6 GB de repositorio, interesa a desarrolladores que necesiten desplegar un MoE multimodal de ~35B parametros totales y ~3B activos en GPU de consumo o servidores NVIDIA con vLLM, sacrificando algo de fidelidad numerica frente al BF16 a cambio de reduccion de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo qwen3_5_moe, multimodal imagen-texto, con cabeza MTP y torre de vision |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (la configuracion de ejemplo de vLLM usa max-model-len 32768) |
| Tipos de cuantizacion | W4A16 simetrico, group size 32, int4, formato compressed-tensors / pack-quantized; torre de vision y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de ornith-ai/Ornith-1.5-35B-A3B) |
| Formato de pesos | safetensors (compressed-tensors / pack-quantized); archivo adicional model-mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades multimodales, derivado de la familia Qwen3.5/3.6 A3B MoE y afinado por ornith-ai. Esta version concreta es una recuantizacion, no un nuevo entrenamiento: cada proyeccion de experto enrutado se desquantizo exactamente a float32 a partir del checkpoint asimetrico original (W = (q - zp) * s), se recuantizo de forma simetrica alrededor de cero con nuevas escalas por grupo (s_new = amax(W, grupo 32) / 7.5, almacenada en bf16) y codigos limitados a [-8, 7], empaquetados de 8 en 8 en int32. Los zero-points se eliminaron y la configuracion paso a symmetric: true con zp_dtype: null.

vLLM reconstruye cada peso como (q - 8) * s_new en el kernel CompressedTensorsWNA16MarlinMoEMethod (backend Marlin). Todo lo no cuantizado es identico byte a byte al checkpoint fuente: torre de vision BF16, atencion linear y full, expertos compartidos, normalizaciones, lm_head, embeddings, sesgos, parametros A_log/dt_bias/conv1d y la cabeza MTP completa. El coste de calidad es un paso adicional de recuantizacion (~amax/15 por grupo) sobre la cuantizacion AWQ original. No hay datos disponibles sobre tokens de entrenamiento, composicion del dataset ni alineacion (RLHF/DPO) de esta version.

## Capacidades

- Generacion de texto y conversacion multiturno con pipeline image-text-to-text.
- Comprension de imagenes y video (el ejemplo de despliegue limita a 1 imagen y 1 video por prompt, con max_pixels 401408).
- Razonamiento multi-paso: la model card verifica aritmetica multi-paso, razonamiento silogistico y codigo Python con memoizacion.
- Parsers de razonamiento y tool calling integrados en la configuracion de vLLM ("model-built-in").
- Cabeza MTP (multi-token prediction) preservada en BF16 para decodificacion especulativa.
- Capacidades multilingues no disponibles (no documentadas).
- Salida determinista en modo greedy divergira respecto al BF16 por la cuantizacion de 4 bits.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo acepta imagenes junto al texto (por ejemplo, capturas de error o fotos de productos) y mantiene conversaciones multiturno; con max-model-len de 32768 en vLLM puede manejar historiales largos con adjuntos.
- Triaje de tickets con adjuntos visuales: clasificacion y respuesta inicial de incidencias donde el usuario envia capturas; la torre de vision en BF16 mantiene la calidad en la parte visual mientras los expertos comprimidos abaratan la generacion.
- Asistente de codigo con razonamiento: la model card valida generacion de Python con memoizacion; los parsers de razonamiento y tool calling integrados permiten integrarlo en agentes que llaman a herramientas (ejecucion de tests, consulta a repositorios).
- Razonamiento aritmetico y logico en pipelines internos: se ha verificado aritmetica multi-paso y silogismos en vLLM, util para validadores automaticos o generacion de explicaciones sobre reglas de negocio.
- Despliegue en servidores con GPU Ampere: en dos RTX 3090 con tensor-parallel-size 2 ocupa ~20 GB por GPU, lo que permite servir el modelo en hardware de gama profesional antigua sin depender de fp8 ni de H100.
- Prototipado de agentes con multi-token prediction: la cabeza MTP en BF16 permitida por vLLM puede activarse para decodificacion especulativa y reducir latencia en flujos de agente multi-paso.
- Evaluacion comparativa de cuantizaciones: al ser deterministico y estar documentado el script de conversion (ornith_asym_to_sym.py), sirve como referencia para medir la deriva de calidad frente al checkpoint BF16 en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion cualitativa ("coherence gate") en vLLM: aritmetica multi-paso correcta, silogistico correcto, Python con memoizacion correcto y color dominante correcto en una imagen basica.

## Requisitos de hardware

- Memoria: el ejemplo de despliegue ocupa ~20 GB por GPU en dos RTX 3090 con tensor-parallel-size 2, es decir, en torno a 40 GB de VRAM total entre ambas tarjetas.
- GPU recomendadas: NVIDIA Ampere (RTX 3090 verificada) o posteriores con soporte de Marlin; la cuantizacion W4A16 simetrica se sirve con kernels WNA16, sin necesidad de fp8.
- Uso en GPU de consumo: cabe en dos RTX 3090; con una sola tarjeta no hay datos verificados en la informacion disponible, aunque el tamanio de repo de 25,6 GB sugiere que necesitaria al menos una GPU de 24-32 GB.
- Backend de despliegue: vLLM >= 0.19 con CompressedTensorsWNA16MarlinMoEMethod (Marlin). No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Ajustes recomendados: --max-model-len 32768, --gpu-memory-utilization 0.90, --limit-mm-per-prompt '{"image":1,"video":1}', --mm-processor-kwargs '{"max_pixels":401408}' y --kv-cache-dtype auto en Ampere (sin fp8).
- Latencia y throughput: no disponibles de forma numerica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Servidor validado | Licencia |
|---|---|---|---|---|---|
| MIRALABS/Ornith-1.5-35B-A3B-W4A16-SYM | 35B totales / 3B activos | no disponible (ejemplo: 32768) | W4A16 simetrico, group 32 | vLLM (NVIDIA, Marlin) | MIT |
| ulkaa/Ornith-1.5-35B-A3B-AWQ-INT4 | 35B totales / 3B activos | no disponible | W4A16 asimetrico, int8 zero-points | SGLang en Intel Arc | MIT |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (original) | Hugging Face transformers | MIT |

La diferencia clave entre las tres variantes es el backend de despliegue: el checkpoint BF16 es la referencia de calidad, la version AWQ asimetrica solo esta validada para SGLang en Intel Arc y esta version simetrica es la unica de las tres que loads y ejecuta en vLLM sobre NVIDIA. No hay modelos comparables de terceros documentados en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad por doble cuantizacion: se parte de un checkpoint AWQ ya cuantizado y se aplica una recuantizacion simetrica adicional (~amax/15 por grupo); la salida greedy diverge del BF16.
- Solo expertos MoE cuantizados: torre de vision, expertos compartidos, atencion, lm_head y MTP permanecen en BF16, por lo que el ahorro de memoria no es proporcional al de un 4-bit completo.
- Dependencia estricta del backend: requiere vLLM >= 0.19 con kernel Marlin y no documenta soporte para llama.cpp, Ollama, TGI ni SGLang en esta variante.
- En Ampere no hay fp8 para KV cache: hay que usar --kv-cache-dtype auto.
- Idiomas y sesgos: no disponibles; el autor no documenta cobertura linguistica ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; como cualquier modelo de 4 bits en tareas de razonamiento, conviene validar salidas en produccion.
- Recuentos de parametros no verificados: 35B/3B proceden del nombre del modelo y del autor; el sistema de Hugging Face advierte que su recuento no esta verificado.
- Licencia MIT: permite uso comercial, pero incluye el codigo y los pesos sin garantia; hay que atribuir correctamente al modelo base, a ulkaa y a MIRALABS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIRALABS/Ornith-1.5-35B-A3B-W4A16-SYM
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Checkpoint asimetrico de origen: https://huggingface.co/ulkaa/Ornith-1.5-35B-A3B-AWQ-INT4

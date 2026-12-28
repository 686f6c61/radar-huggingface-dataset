# LeonidasTGBU/Temple-Tiny-Phi4-Mini-Complete

## Resumen

Temple-Tiny-Phi4-Mini-Complete es un paquete de publicación autocontenido del modelo Phi-3 (arquitectura `Phi3ForCausalLM`) afinado y empaquetado por el usuario LeonidasTGBU dentro de un ecosistema propio denominado "temple-models" / "runa-os". Se distribuye en formato safetensors con un único shard de 7,15 GiB y 3.836.021.760 parámetros totales, sin arquitectura MoE (todos los parámetros son activos). El paquete incluye, además de los pesos, parches de motor para vLLM, kernels de servicio, un manifiesto de integridad SHA-256 y artefactos cuantizados propietarios ("H-Tern 5-Trit").

El modelo resuelve tareas de generación de texto conversacional en inglés y razonamiento aritmético de nivel escolar, con resultados verificados de 0,756 en GSM8K (exact match, configuración strict-match con 5 ejemplos) y 0,484 en IFEval (precisión estricta a nivel de prompt). Es relevante para desarrolladores que quieran experimentar con un bundle reproducible y verificable que incluye su propio pipeline de servicio, pero debe tratarse con cautela por la ausencia de información sobre licencia, idiomas declarados, datos de entrenamiento y procedencia del ajuste.

El contexto nativo es de 131.072 tokens según la configuración de arquitectura, con soporte experimental de 200.000 tokens mediante RoPE escalado (YaRN, factor 1,0), validado por el autor con una prueba de aguja en pajar de 4/4 aciertos. El bundle está orientado a despliegue con `transformers`, vLLM (mediante plugin propio) y scripts de inferencia con "engrams" acoplados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Phi-3 (`Phi3ForCausalLM`, `model_type: phi3`) |
| Parametros totales | 3.836.021.760 (3,836 B) |
| Parametros activos | No aplica (no es MoE; `is_moe: false`) |
| Longitud de contexto | 131.072 tokens nativos (`max_position_embeddings: 131072`); 200.000 tokens validados experimentalmente con RoPE escalado |
| Tipos de cuantizacion | No disponible oficialmente; el bundle incluye artefactos propietarios "H-Tern 5-Trit" y kernels asociados (`packed_5trit_kernel.py`) sin especificación pública de esquema estándar (GGUF, GPTQ, AWQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (1 shard, 7,15 GiB); repo total 9,5 GB |

Datos adicionales de arquitectura extraídos del recibo de servicio: 32 capas (`num_hidden_layers: 32`), `hidden_size: 3072`, 24 cabezas de atención, 8 cabezas KV (GQA), `head_dim: 128`, `rope_theta: 1000000.0`, `vocab_size: 200064`, `weight_bytes: 7672066248`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Phi-3 de Microsoft (`Phi3ForCausalLM`), con 32 capas, dimensión oculta de 3072, 24 cabezas de atención con 8 cabezas de clave-valor (atención de consulta agrupada) y dimensión de cabeza de 128. Emplea codificación posicional rotatoria con `rope_theta` de 1.000.000, lo que permite extender el contexto más allá del entrenamiento original. El vocabulario es de 200.064 tokens.

El usuario describe parches de motor propios, entre ellos una implementación de atención multi-latente (MLA) con compresión de caché KV (latente `d_c = 256`, RoPE `d_r = 64`, ratio de compresión 2,194 y reducción de 131.072 bytes/token a 4.224 bytes/token), una prueba de "needle in a haystack" a 200.000 tokens con 4/4 aciertos y un kernel de cuantización de 5 trits ("H-Tern"). También incorpora módulos denominados "engram" (sidecars de memoria) con métricas de reducción de pérdida (NLL base 3,624683 → 3,135182 en el engram cuad/3-donantes; NLL base 3,122772 → 0,395281 en el engram v2), pero no se especifica qué datos de entrenamiento, número de tokens, composición del corpus ni si hubo RLHF o DPO. No hay información verificable sobre el proceso de ajuste respecto al Phi-3 original.

## Capacidades

- Generación de texto conversacional (`conversational`, pipeline `text-generation`).
- Razonamiento aritmético de nivel escolar: 75,6 % de exact match en GSM8K (5-shot, strict-match), 76,1 % en flexible-extract.
- Seguimiento de instrucciones con formato: 48,4 % en IFEval prompt-level strict accuracy; 60,2 % en inst-level strict accuracy.
- Procesamiento de contexto largo: 131.072 tokens nativos declarados; el autor reporta 200.000 tokens con RoPE escalado y recuperación 4/4 en prueba NIAH.
- Compatibilidad con `text-generation-inference` y endpoints compatibles (`endpoints_compatible` en tags).
- Soporte de servicio con vLLM mediante plugin incluido (`engine_patches/temple_vllm_plugin`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think). No disponible.

## Casos de uso

- Atención al cliente multi-turno: el modelo puede sostener conversaciones largas dentro de la ventana de 131.072 tokens, suficiente para incorporar historial extenso de cliente y políticas internas sin truncar.
- Resolución de problemas aritméticos en herramientas educativas: con un 75,6 % de exact match en GSM8K puede usarse como tutor de matemáticas de primaria y secundaria, siempre con verificación posterior.
- Generación de texto formateado para automatizaciones: el 48,4 % en IFEval lo hace viable en tareas de salida estructurada con instrucciones explícitas, especialmente en pipelines internos donde el fallo de formato es tolerable.
- Servicio de inferencia en producción con vLLM: el bundle incluye el plugin `temple_vllm_plugin`, lo que facilita levantar un endpoint compatible con OpenAI para prototipos y pruebas de carga.
- Análisis de documentos largos mediante la ventana extendida: con 200.000 tokens verificados por el autor se puede resumir o extraer información de manuales técnicos y expedientes extensos.
- Evaluación comparativa de técnicas de compresión KV: el recibo de MLA con ratio 31,03 frente a BF16 supone un caso práctico para equipos que investigan reducción de memoria en contexto largo.
- Reproducibilidad de artefactos: el manifiesto `SHA256SUMS.txt` permite verificar cada fichero del bundle, útil en auditorías de modelos y despliegues regulados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| GSM8K (5-shot) | exact match strict-match | 0,7559 ± 0,0118 |
| GSM8K (5-shot) | exact match flexible-extract | 0,7612 ± 0,0117 |
| IFEval | prompt-level strict accuracy | 0,4843 ± 0,0215 |
| IFEval | prompt-level loose accuracy | 0,5213 ± 0,0215 |
| IFEval | inst-level strict accuracy | 0,6019 |
| IFEval | inst-level loose accuracy | 0,6319 |
| NIAH 200K (autor) | needled recall | 4/4 (1,0) |
| Engram v2 (autor) | NLL plugged vs base | 0,3953 vs 3,1228 (ganancia 2,7275) |
| Engram cuad (autor) | NLL true vs base | 3,1352 vs 3,6247 |

No se han publicado resultados de MMLU, HumanEval ni benchmarks de código en la información disponible. No hay comparativa oficial frente a modelos similares.

## Requisitos de hardware

- VRAM para inferencia en BF16: ~7,67 GB solo de pesos; con caché KV, entorno a 18-24 GB para contextos de 8-16K y mucha más para contexto completo (el recibo del autor indica 24,414 GiB de caché KV BF16 a 131K tokens, muy por encima del rango de GPUs de consumo).
- Caché KV comprimida mediante MLA del bundle: 0,7868 GiB a 131K tokens, con ratio 31,03.
- GPUs recomendadas: A100 40/80 GB, H100 para el contexto máximo en BF16; RTX 4090 (24 GB) viable en BF16 para contextos moderados (16K o menos) según el autor (`max-model-len 16384` en el ejemplo vLLM con `gpu-memory-utilization 0.85`).
- GPUs de consumo: una RTX 4080/4090 de 16-24 GB puede cargar los pesos en BF16; para contextos más largos o cuantización no estándar serían necesarias las técnicas de compresión propias del bundle.
- Opciones de despliegue: `transformers` (ejemplo oficial con `trust_remote_code=True`), vLLM con plugin `temple_vllm_plugin`, `text-generation-inference` (tag oficial). No hay soporte documentado de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles más allá de una métrica "3x tok/s roofline" mencionada en el recibo del autor (`empirical_stream_gb` truncado), sin cifras completas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Temple-Tiny-Phi4-Mini-Complete | 3,836 B | 131.072 nativos; 200K experimental | No disponible | Hugging Face (LeonidasTGBU) | Bundle propio con parches de motor y engrams; benchmarks limitados a GSM8K e IFEval |
| Phi-3 Mini 3.8B (Microsoft) | 3,8 B | 128.000 | MIT | Hugging Face (microsoft) | Base de la arquitectura; benchmarks públicos completos |
| Phi-3.5 Mini Instruct | 3,8 B | 128.000 | MIT | Hugging Face (microsoft) | Versión posterior con mejor ajuste instruct y soporte multi-idioma documentado |
| Qwen2.5-3B Instruct | 3,09 B | 32.768 (128K en variantes) | Apache 2.0 / Qwen Research | Hugging Face (Qwen) | Sin contexto de 131K; benchmarks públicos de código y matemáticas |

No hay datos de MMLU ni HumanEval para Temple-Tiny-Phi4-Mini-Complete que permitan una comparación directa en rendimiento general; solo la métrica de GSM8K (75,6 %) es directamente comparable con los publicados de modelos de ~3-4B.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor; al derivar de Phi-3 podría heredar la MIT original, pero no está documentado.
- Idiomas no declarados: la model card no especifica idiomas; el ejemplo y los benchmarks (GSM8K, IFEval) están en inglés, por lo que no hay evidencia de capacidad en castellano ni multilingüe.
- Riesgo de alucinación: con 3,8 B parámetros y sin datos de RLHF/DPO documentados, esperable en tareas abiertas; conviene verificación externa.
- Procedencia del ajuste sin documentar: no se detalla el dataset, número de tokens ni proceso de ajuste respecto al Phi-3 original; imposible auditar sesgos de entrenamiento.
- Artefactos propietarios: los engrams y la cuantización "H-Tern 5-Trit" carecen de especificación pública reproducible; los números reportados (NLL con engrams, compresión KV) son del propio autor y no han sido verificados de forma independiente.
- Requiere `trust_remote_code=True`: el código de carga ejecuta código Python del repositorio, lo que implica riesgo de seguridad en entornos no controlados.
- Contexto extendido a 200K: verificado solo con una única prueba NIAH (4/4) por el autor, sin benchmark público de contexto largo; reducir la confianza fuera de esa prueba.
- Tamaño del repo de 9,5 GB frente a 7,15 GiB de pesos: el resto corresponde a parches, artefactos cuantizados y scripts, lo que aumenta el espacio necesario sin aportar rendimiento estándar.
- Sin resultados públicos de MMLU, HumanEval ni código: limitada evidencia de rendimiento fuera de matemáticas de nivel escolar y seguimiento de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Phi4-Mini-Complete
- Repositorio base Phi-3 (Microsoft, referencia de arquitectura): https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Pipeline `transformers`: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- Text Generation Inference: https://github.com/huggingface/text-generation-inference

No se han encontrado papers, blogs, demos ni repositorios adicionales específicos del modelo en la información disponible.

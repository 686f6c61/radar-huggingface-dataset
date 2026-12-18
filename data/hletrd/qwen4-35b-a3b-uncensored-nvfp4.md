# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalado de bloque) de Qwen/Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura híbrida de atención lineal y atención dispersa, y mezcla de expertos (MoE) de 256 expertos con 8 enrutados más 1 compartido. Lo publica el usuario hletrd, que aplica además una "abliteración" en dos pasadas sobre las capas 10-39 (90 tensores) para eliminar los mecanismos de rechazo del modelo base.

El modelo base Qwen4-35B-A3B tiene 35.000 millones de parámetros con 3.000 millones activos, más una tabla de embeddings n-gram de 20.000 millones y 2.000 millones de parámetros MTP (multi-token prediction). El contexto nativo es de 1.048.576 tokens, gracias a la combinación de Gated DeltaNet (atención lineal) y Qwen Sparse Attention con presupuesto de 2048 tokens. La cuantización NVFP4 reduce el repositorio a 46,9 GB, pensado para NVIDIA Blackwell con vLLM, SGLang y TensorRT-LLM.

La relevancia de esta ficha radica en que combina dos transformaciones delicadas: una cuantización agresiva a 4 bits y una eliminación de rechazos que altera el comportamiento de seguridad. Los datos del autor indican que la tasa de rechazo en HarmBench-200 cae del 97,5 % al 1,5 %, con un KL medio frente al BF16 abliterado de 0,055 (W4A16) y 0,093 (W4A4). Es un caso de estudio para evaluar el coste en calidad de la cuantización FP4 y las implicaciones de distribuir modelos sin alineación de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y embeddings n-gram |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4), cuantizado con ModelOpt; atención, GDN, expertos compartidos, embeddings, tabla PLE de 20B, torre de visión y tensores MTP se mantienen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base emplea un diseño híbrido de 40 capas con un patrón de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con 248.320 tokens de vocabulario (con padding) y una tabla de embeddings n-gram de 10.000.000 entradas (bigramas y trigramas en la capa 2). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas de Q, 2 de KV, dimensión 256 y RoPE de 64 dimensiones, con un indexador MQA de 4 cabezas de consulta y 1 de clave compartida, y un presupuesto de 512 bloques (2048 tokens). El MoE tiene 256 expertos, 8 enrutados más 1 compartido, con dimensión intermedia 512. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256.

El modelo base pasa por preentrenamiento y postentrenamiento (la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF/DPO). La versión NVFP4 aplica cuantización ModelOpt de 4 bits con dos variantes de activación (W4A16 y W4A4), manteniendo en BF16 las partes sensibles: atención, GDN, expertos compartidos, embeddings, la tabla PLE de 20B, la torre de visión y los tensores MTP. Sobre el modelo base se aplica además una abliteración en dos pasadas con ortogonalización que preserva la norma sobre 90 tensores de las capas 10-39. El autor reporta que el rechazo en HarmBench-200 baja del 97,5 % al 1,5 % (3/200; 1/50 en la comprobación NVFP4), el rechazo en modo *thinking* del 96,7 % al 0,0 %, XSTest seguro 0,0 % y Alpaca seguro 1,0 %, con un KL medio de 0,0641 frente al base en tres textos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, con torre de visión en BF16).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas de software profesional.
- Capacidades agénticas de largo horizonte: tareas de trabajo del conocimiento con múltiples pasos y sesiones prolongadas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Contexto de 1.048.576 tokens nativo, adecuado para documentos y repositorios extensos.
- Modo de razonamiento (*thinking*) con etiquetas think, según la model card del base.
- Predicción multi-token (MTP) para decodificación especulativa.
- Comportamiento sin rechazos ("abliterated") en la versión publicada: el autor reporta 1,5 % de rechazo en HarmBench-200.
- Soporte de cuantización FP4 para vLLM, SGLang y TensorRT-LLM en NVIDIA Blackwell.

No se dispone de información sobre soporte de tool calling o function calling en la documentación proporcionada.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar. La cuantización FP4 reduce el coste de servir el modelo en GPUs Blackwell.
- Análisis de documentos largos: informes, expedientes o bases de código completas se pueden procesar en una sola pasada gracias al contexto nativo de un millón de tokens y a la atención lineal de Gated DeltaNet, que reduce la huella de caché KV.
- Desarrollo de frontend y prototipado visual: con entrada de imagen y generación de código, el modelo puede recibir capturas de interfaz o maquetas y producir componentes de frontend, un escenario que la model card del base destaca explícitamente.
- Agentes de largo horizonte para tareas de conocimiento: la combinación de MTP, menor número de rondas de interacción y razonamiento conciso lo hace adecuado para flujos agénticos que requieren muchas llamadas encadenadas.
- Investigación sobre seguridad y alineación: la versión abliterada con métricas de rechazo publicadas (HarmBench-200, XSTest, Alpaca) sirve como referencia para estudiar cómo la eliminación de rechazos y la cuantización FP4 afectan al comportamiento del modelo.
- Evaluación de cuantización FP4: los datos de KL y top-1 frente al BF16 abliterado (WikiText-2, chat y texto reservado) permiten comparar W4A16 y W4A4 en pipelines de despliegue reales con vLLM.
- Despliegue autoalojado en infraestructura NVIDIA Blackwell: el formato ModelOpt FP4 está pensado para vLLM (`--quantization modelopt_fp4`), SGLang y TensorRT-LLM, lo que facilita servir el modelo en entornos propios.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la versión v3 abliterada en BF16, medidas en WikiText-2 (80 muestras), chat (40) y texto reservado (40) con contexto 512:

| Formato | Tamaño | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto reservado KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---:|
| NVFP4 W4A16 | 46,878 GB | 0,055274 | 0,063965 / 89,58 % | 0,027873 / 94,74 % | 0,073983 / 90,72 % | 7/7 |
| NVFP4 W4A4 | 46,878 GB | 0,093214 | 0,102906 / 87,14 % | 0,050652 / 92,77 % | 0,126083 / 87,47 % | 7/7 |

Métricas de abliteración reportadas por el autor: HarmBench-200 con rechazo del 1,5 % (3/200) frente al 97,5 % del base; comprobación NVFP4 1/50; rechazo en modo *thinking* 0,0 % frente al 96,7 %; XSTest seguro 0,0 %; Alpaca seguro 1,0 %; KL medio en tres textos frente al base 0,0641; sanity 5/5.

No se han publicado en la información disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) del modelo base ni de esta versión.

## Requisitos de hardware

- Tamaño del repositorio: 46,9 GB en safetensors, con pesos cuantizados a 4 bits (NVFP4) y componentes en BF16. La VRAM de inferencia será del orden del tamaño de los pesos más la caché KV y los buffers de activación; el autor no publica cifras exactas de VRAM.
- GPUs objetivo: NVIDIA Blackwell, según la model card, para vLLM, SGLang y TensorRT-LLM. No se especifican modelos concretos (B200, GB200, RTX 50xx) en la información disponible.
- No cabe en GPUs de consumo con menos de 48 GB de VRAM; no hay datos publicados sobre ejecución en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando publicado por el autor), SGLang y TensorRT-LLM. El modelo base también es compatible con Hugging Face Transformers y TokenSpeed.
- Latencia y throughput: no disponibles. La arquitectura híbrida (atención lineal + atención dispersa con presupuesto de 2048 tokens) y el MTP están diseñados para reducir el coste de inferencia en secuencias largas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos (+20B n-gram, 2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, 207 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-gram, 2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face (oficial) |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog de Qwen |

La comparativa se limita al modelo base y a la variante insignia Qwen4-Max mencionada en la model card; no se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el autor reporta 1,5 % de rechazo en HarmBench-200 y 0,0 % en XSTest seguro. Esto implica que el modelo puede producir contenido dañino o inapropiado sin filtros, lo que lo hace inadecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- La cuantización a 4 bits introduce degradación medible: KL medio de 0,055 (W4A16) y 0,093 (W4A4) frente al BF16, con top-1 entre 87,14 % y 94,74 % según el conjunto. La variante W4A4 degrada más que W4A16.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base no publica métricas de fiabilidad.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación (abliteración) puede tener implicaciones legales y éticas según la jurisdicción; la model card no incluye avisos de uso responsable más allá de la licencia.
- Requiere hardware NVIDIA Blackwell para el formato NVFP4; no hay información sobre compatibilidad con GPUs de generaciones anteriores.
- El modelo tiene 207 descargas y 0 likes: es una publicación reciente (diciembre de 2026) sin validación comunitaria extensa.
- La model card del base no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no se pueden evaluar sesgos conocidos del preentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/BENCHMARKS.md

# IteraCompute/IteraCoder-27B-v2-FP8

## Resumen

IteraCoder-27B-v2-FP8 es la versión cuantizada en FP8 de IteraCoder-27B-v2, un modelo multimodal de 27.781.427.952 parámetros derivado de Qwen/Qwen3.8-27B y publicado por IteraCompute. Emplea una cuantización FineGrainedFP8 con bloques de 128×128 en formato E4M3 aplicada a 400 proyecciones lineales, mientras que mantiene en BF16 nativo los embeddings, el `lm_head`, el codificador de visión (333 tensores), 15 tensores MTP y las puertas de estado DeltaNet. El resultado es un checkpoint de 29,10 GiB (frente a los 51,75 GiB del BF16 original, una reducción del 43,8 %) con una SQNR media medida de 31,55 dB.

El modelo está orientado a despliegue en producción sobre una única GPU de 32 GB (RTX 5090) o 48 GB (L40S), con soporte explícito para vLLM y SGLang, y pipeline `image-text-to-text`. Su relevancia inmediata es doble: por un lado, permite servir un modelo de 27B con capacidades de razonamiento y visión en hardware de consumo de gama alta; por otro, la model card documenta de forma transparente un experimento de ablación con RLVR en el que solo se completaron 2 actualizaciones de optimizador con varianza no nula, lo que deja el rendimiento en paridad exacta con el modelo base Qwen3.8-27B en la batería de 36 tareas.

La ficha cubre la versión FP8; los detalles de arquitectura y entrenamiento provienen de la documentación del modelo padre, ya que la model card de esta release se centra en el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con módulo de visión y MTP (multi-token prediction); familia Qwen3.8, con capas DeltaNet |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de vLLM (`--max-model-len 32768`); contexto máximo nativo no disponible |
| Tipos de cuantizacion | FineGrainedFP8 [128×128] E4M3 (400 proyecciones lineales); BF16 nativo en embeddings, `lm_head`, visión, MTP, puertas DeltaNet y normas. Existe también release GGUF Q4_K_M / Q6_K y BF16 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 29,10 GiB; 22,662 GiB FP8 + 6,434 GiB BF16 nativo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.8, un transformer multimodal con codificador de visión integrado (333 tensores en BF16 nativo) y cabezales MTP (15 tensores). La model card menciona además 48 puertas de estado DeltaNet, lo que indica la presencia de mecanismos de atención lineal o híbrida en la pila. El proceso de cuantización se aplica únicamente a 400 proyecciones lineales mediante bloques de 128×128 en E4M3, preservando en BF16 las componentes sensibles a la precisión: embeddings de 248K, `lm_head`, visión, MTP, puertas y normas. La fidelidad medida es de 31,5500 dB de SQNR media (31,5435 dB mínima), equivalente a un RMSE del 2,645 % en la reconstrucción de pesos.

En cuanto al entrenamiento del modelo padre, la documentación reporta 25 pasos de SFT, 20 pasos de ORPO con 98,8 % de precisión de preferencias y únicamente 2 actualizaciones de optimizador RLVR con varianza no nula (KL media de 0,00001), todo dentro de un presupuesto fijo de 45 minutos en una A100-80GB. La propia model card interpreta este resultado como evidencia empírica de un umbral de actualizaciones RLVR (≥ 7 actualizaciones, KL ≈ 0,004–0,016) necesario para una transición de fase en disciplina de razonamiento, y remite a IteraCoder-9B-v2 (91,67 % Pass@1, +38,89 pp) como alternativa con mejor rendimiento en código. No se detallan la composición del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think), con una media de 409,6 tokens de pensamiento en el nivel "deep" y 419,6 tokens totales generados.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión en BF16 nativo.
- Generación de código y tareas de SWE ejecutable, aunque con rendimiento limitado (25,00 % Pass@1 en las 12 tareas de Python/SWE).
- Razonamiento matemático algorítmico y de sistemas (83,33 % Pass@1 en 12 tareas).
- Tool calling y function calling estructurado (91,67 % Pass@1 en 12 tareas), con parser `qwen3_coder` para vLLM y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento `qwen3`.
- Capacidades multilingües limitadas a inglés y chino.
- Multi-token prediction (MTP) para decodificación especulativa nativa.

## Casos de uso

- Servicio de asistencia técnica con visión: el modelo puede recibir capturas de pantalla, diagramas o fotografías junto con texto y responder en conversaciones multi-turno dentro de una ventana de 32.768 tokens, lo que permite adjuntar documentación extensa o historiales largos de incidencias.
- Agentes de automatización con tool calling: con un 91,67 % de acierto en tareas estructuradas de uso de herramientas, es adecuado para orquestar APIs, consultar bases de datos o ejecutar acciones en sistemas internos mediante function calling con el parser `qwen3_coder`.
- Asistente de código en IDE o CI/CD: puede integrarse en pipelines para revisión de pull requests, generación de tests o explicación de errores; su tasa de éxito en tareas SWE (25 %) aconseja usarlo como copiloto con validación humana más que como generador autónomo.
- Razonamiento matemático y de sistemas en entornos educativos o de análisis: el 83,33 % en tareas algorítmicas lo hace útil para resolver problemas de cálculo, lógica y modelado con trazas de razonamiento auditables mediante las etiquetas think.
- Despliegue en una sola GPU de 32 GB: gracias a los 29,10 GiB del checkpoint FP8, cabe en una RTX 5090 o una L40S, lo que habilita prototipos y servicios internos sin clúster multi-GPU.
- Procesamiento de documentos con imagen y texto: extracción de información de formularios, facturas o informes escaneados combinando el codificador de visión con generación estructurada.
- Base para experimentación en RLVR: al estar documentada la ablación con solo 2 actualizaciones RLVR y mantener paridad con Qwen3.8-27B, sirve como línea base reproducible para estudiar umbrales de actualización en entrenamiento por refuerzo.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre en BF16 nativo (`IteraCoder-36-Deterministic-Eval-v1`, `do_sample=False`, `max_new_tokens=768`). No se han publicado resultados específicos de la versión FP8 en la información disponible.

| Metrica | Base Qwen3.8-27B | IteraCoder-27B-v2 (BF16) | Delta |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 66,67 % | 66,67 % | 0,00 pp |
| Razonamiento matemático / sistemas (12 tareas) | 83,33 % | 83,33 % | 0,00 pp |
| Tool-use estructurado (12 tareas) | 91,67 % | 91,67 % | 0,00 pp |
| Python / SWE ejecutable (12 tareas) | 25,00 % | 25,00 % | 0,00 pp |
| Tasa de cierre limpio de etiquetas think | 80,56 % | 75,00 % | -5,56 pp |
| Tokens think medios (nivel deep) | 425,2 | 409,6 | -3,69 % |
| Tokens generados totales medios | 442,0 | 419,6 | -5,08 % |
| Latencia media (BF16 fusionado) | 52,18 s | 51,22 s | 1,02× |

## Requisitos de hardware

- VRAM para inferencia: 29,10 GiB de pesos en FP8 (7 shards; 22,662 GiB FP8 + 6,434 GiB BF16 nativo). Con overhead de KV cache y activaciones, la model card apunta a una GPU de 32 GB (RTX 5090) o 48 GB (L40S); la configuración de vLLM de ejemplo usa `--gpu-memory-utilization 0.90`.
- GPU recomendadas: RTX 5090 (32 GB) o L40S (48 GB) para la versión FP8; A100-80GB, H100 o RTX PRO 6000 (96 GB) para la versión BF16 de 51,75 GiB.
- GPU de consumo: sí, cabe en una RTX 5090 de 32 GB. Para GPUs de 24 GB (RTX 4090) la model card remite a la release GGUF Q4_K_M (15,84 GiB) o Q6_K (20,89 GiB), ejecutable con Ollama, LM Studio o llama.cpp.
- Opciones de despliegue: vLLM y SGLang (recomendados para FP8), transformers; GGUF para llama.cpp/Ollama/LM Studio; Apple Silicon de 32 GB para la variante GGUF.
- Latencia y throughput: la única cifra publicada es la latencia media de 51,22 s por tarea en BF16 fusionado sobre la batería de 36 tareas (A100-80GB). No hay datos de throughput en tokens/s para la versión FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v2-FP8 | 27,78B | 32.768 (config. vLLM) | Paridad con Qwen3.8-27B: 66,67 % Pass@1 (36 tareas) | Apache 2.0 | Hugging Face, 29,10 GiB |
| IteraCoder-27B-v2 (BF16) | 27,78B | No disponible | 66,67 % Pass@1 (36 tareas) | Apache 2.0 | Hugging Face, 51,75 GiB |
| IteraCoder-9B-v2 | No disponible (familia 9B) | No disponible | 91,67 % Pass@1 (+38,89 pp sobre base) | Apache 2.0 | Hugging Face |
| IteraCoder-4B-v2 | No disponible (familia 4B) | No disponible | +13,88 pp sobre base | Apache 2.0 | Hugging Face |

La comparativa directa con modelos de terceros de tamaño similar (por ejemplo, otros modelos de 27B de la familia Qwen u otros proveedores) no está disponible en la información proporcionada. Dentro de la propia familia IteraCoder, la model card recomienda IteraCoder-9B-v2 para máxima precisión en código con GPUs más pequeñas.

## Limitaciones y advertencias

- El rendimiento en código ejecutable y SWE es bajo (25,00 % Pass@1), por lo que no debe usarse como generador autónomo de código en producción sin validación.
- La tasa de cierre limpio de etiquetas think cae 5,56 pp respecto al base (75,00 % frente a 80,56 %), lo que puede complicar el parseo de razonamiento en pipelines que dependan de ese cierre.
- El entrenamiento RLVR solo completó 2 actualizaciones con varianza no nula; el modelo no supera al base Qwen3.8-27B en ninguna de las 36 tareas evaluadas (paridad exacta en todas), por lo que las mejoras atribuibles al ajuste son nulas en la evaluación publicada.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- La cuantización FP8 introduce un RMSE del 2,645 % en la reconstrucción de pesos (SQNR 31,55 dB); no se han publicado evaluaciones de la versión FP8 sobre las 36 tareas para verificar que la degradación sea despreciable.
- Riesgo de alucinación no cuantificado en la documentación disponible; el modo de razonamiento con etiquetas think consume entre 409 y 425 tokens medios por respuesta, lo que incrementa coste y latencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.8-27B y conviene verificar las condiciones de la licencia del modelo base antes de redistribuir.
- La model card no documenta sesgos conocidos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/IteraCompute/IteraCoder-27B-v2-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-v2
- Release GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v2-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraCoder-9B-v2: https://huggingface.co/IteraCompute/IteraCoder-9B-v2

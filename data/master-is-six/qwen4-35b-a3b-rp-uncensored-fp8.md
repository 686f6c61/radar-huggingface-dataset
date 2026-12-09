# master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-RP-Uncensored-FP8 es una cuantizacion en FP8 del modelo Qwen4-35B-A3B-RP-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "abliterated" y sin censura del modelo base Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text). El autor aplica una tecnica de abliteration de baja distorsion sobre el modelo original y despues realiza un post-entrenamiento completo en varias etapas, y finalmente publica esta version cuantizada a FP8 block-128x128 para su despliegue en vLLM y SGLang.

El modelo declara una arquitectura hibrida que combina atencion, capas SSM/Linear-Attn, shared experts, routers, hyper-connections y PLE, ademas de vision. El repositorio safetensors reporta 56.823.261.843 parametros totales, aunque el nombre del modelo indica 35B y 3B activos (formato A3B tipico de MoE). Esta discrepancia entre el nombre y el conteo real de parametros debe tenerse en cuenta. El repo ocupa 80,7 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen4 en su variante MoE multimodal; por otro, ilustra un caso de cuantizacion FP8 con verificacion de integridad (cosine similarity minima de 0.999646 por experto) orientada a servidores de inferencia de alto rendimiento. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks, idiomas ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion, SSM/Linear-Attn, shared experts, routers, hyper-connections y vision (segun model card) |
| Parametros totales | 56.823.261.843 (safetensors); el nombre indica 35B |
| Parametros activos | 3B (indicado en el nombre, A3B); no verificado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 block-128x128 (`float8_e4m3fn`) en tensores de expertos; vision, atencion, SSM, shared experts, routers, hyper-connections, PLE y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer MoE hibrido que, segun la model card, integra capas de atencion convencional junto con capas SSM/Linear-Attn, ademas de shared experts, routers, hyper-connections y PLE, y un componente de vision que lo habilita como modelo image-text-to-text. El autor menciona tambien un modulo MTP (multi-token prediction) con fecha 2026-12-07, lo que sugiere decodificacion especulativa o prediccion multi-token integrada. No se detalla el numero de capas, dimensiones ocultas ni el numero exacto de expertos.

En cuanto al entrenamiento, la model card indica que el modelo base paso por una "optimized low-distortion abliteration" seguida de un "full multi-stage post-training". No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion FP8 se aplica unicamente a los tensores de expertos (31.488 tensores), manteniendo el resto de componentes en BF16 para preservar la fidelidad. El autor reporta una similitud coseno minima por experto de 0.999646 tras dequantizar y ausencia de NaN/Inf en las 31.488 proyecciones cuantizadas, lo que indica una perdida muy baja por la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Capacidades de codigo y matematicas propias de la familia Qwen4 (no verificadas con benchmarks en la informacion disponible).
- Modo "uncensored" / abliterated: el autor elimina mecanismos de rechazo del modelo original, lo que permite respuestas sin las restricciones tipicas de seguridad.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque el pipeline y los tags de endpoints_compatible sugieren compatibilidad con APIs.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidad especial: prediccion multi-token (MTP) mencionada en la model card.
- Despliegue optimizado para vLLM y SGLang con esquema 100% compatible con `Qwen/Qwen4-35B-A3B-FP8`.

## Casos de uso

- Investigacion sobre abliteration y seguridad de modelos: el modelo permite estudiar el efecto de eliminar mecanismos de rechazo y comparar el comportamiento con el modelo base original en tareas controladas.
- Despliegue de alto rendimiento en servidores de inferencia: gracias a la cuantizacion FP8 block-128x128 y a la compatibilidad con vLLM y SGLang, se puede servir con tensor-parallel-size 1 en una sola GPU, reduciendo costes frente a la version BF16.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas combinados con texto en pipelines de digitalizacion.
- Generacion de contenido creativo sin filtros: el caracter uncensored lo hace adecuado para escritura de ficcion, role-play (RP) y generacion de narrativa adulta en entornos controlados.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion introducida por FP8 frente a BF16 en un MoE multimodal, dado que el autor publica metricas de similitud coseno.
- Prototipado de asistentes multimodales en local o en una unica GPU: el tamano de 80,7 GB y el formato FP8 permiten experimentar con un modelo de gran escala sin necesidad de un cluster multi-GPU.
- Fine-tuning posterior sobre la base cuantizada: la licencia Apache 2.0 permite adaptar el modelo a dominios concretos, aunque el fine-tuning sobre FP8 requiere tecnicas especificas (por ejemplo, QLoRA o dequantizacion parcial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la similitud coseno minima por experto tras la dequantizacion (0.999646) y la ausencia de NaN/Inf en las 31.488 proyecciones cuantizadas, que miden la fidelidad de la cuantizacion, no el rendimiento del modelo en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 80,7 GB en disco; en FP8 con pesos mixtos se necesita aproximadamente esa cantidad de VRAM mas overhead de KV cache y activaciones, por lo que se recomienda al menos 96 GB de VRAM.
- GPU recomendadas: H100 80GB (posiblemente con tensor-parallel-size 2 si no cabe), H200 141GB, A100 80GB (puede requerir TP=2), B200.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin cuantizacion adicional a 4 bits, no soportada por esta publicacion FP8.
- Opciones de despliegue: vLLM (>= 0.8 con soporte Qwen4) y SGLang, segun la model card; llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-FP8 (este) | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | safetensors FP8/BF16 | Abliterated, multimodal, MTP |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B activos (segun nombre) | no disponible | Apache 2.0 | safetensors FP8 | Modelo oficial de referencia, con censura |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 56,8B totales (segun safetensors) | no disponible | Apache 2.0 | safetensors BF16 | Version sin cuantizar del mismo autor |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, por lo que el rendimiento real es desconocido.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 56,8B; conviene verificar el conteo real antes de dimensionar hardware.
- Modelo uncensored: la abliteration elimina los rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o sesgado; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala y agravado por la falta de evaluacion publicada.
- Idiomas no especificados: se desconoce el soporte real de castellano y de otras lenguas.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar casos de uso con documentos largos.
- Cuantizacion FP8: aunque la similitud coseno es alta, puede haber degradacion en tareas sensibles; se recomienda validar contra la version BF16.
- Soporte de tooling limitado a vLLM y SGLang: no hay confirmacion de soporte en llama.cpp, Ollama o TGI para esta arquitectura hibrida.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Fecha de creacion futura (2026-12-08): metadato anomalo que sugiere que el modelo podria no ser verificable o que la informacion esta incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Modelo base (sin cuantizar): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio SGLang: https://github.com/sgl-project/sglang

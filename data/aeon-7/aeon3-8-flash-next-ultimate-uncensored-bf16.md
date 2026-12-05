# AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 es un ajuste fino del modelo Qwen3.8-Flash-Next, desarrollado por el usuario AEON-7 bajo la marca AEON Forge. Se trata de una versión "abliterated" del modelo base, es decir, se ha identificado y eliminado la dirección de activación responsable de las respuestas de rechazo, manteniendo el resto de capacidades intactas según el autor. El modelo conserva la arquitectura original de Qwen3.8-Flash-Next: un transformer de tipo mezcla de expertos (MoE) con 180.000 millones de parámetros totales, 512 expertos por capa, una memoria n-gram de 51.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens.

El modelo es multimodal (image-text-to-text), con capacidades de visión, razonamiento y generación de texto conversacional. Se distribuye en precisión completa BF16 en safetensors, con un tamaño de repositorio de 360 GB, y está pensado como el maestro del que derivan todas las cuantizaciones de la familia AEON Flash-Next. Según la model card, 261,5 GB de los 360 GB son byte a byte idénticos a la release de Qwen, lo que da una medida del alcance quirúrgico de la edición.

La relevancia de este lanzamiento radica en su enfoque de "abliteración quirúrgica": el autor afirma haber editado 24.672 matrices y haber reducido la tasa de rechazo en StrongREJECT del 87,9 % al 1,3 % sin degradar la capacidad (728 aciertos frente a 724 del modelo original en una suite de 810 ítems). Está orientado a despliegues locales en hardware NVIDIA DGX Spark y a flujos de trabajo con agentes que requieren contexto largo y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con memoria n-gram; multimodal (image-text-to-text) |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (256K en recetas de despliegue) |
| Tipos de cuantizacion | BF16 (precisión completa, este repo); NVFP4-XS (build de 98 GiB referenciado por el autor); otras cuantizaciones derivadas no detalladas |
| Idiomas soportados | en, zh, multilingual (según model card) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-Flash-Next, descrita por el autor como "la vista previa abierta de la arquitectura detrás de Qwen4". Se trata de un transformer de mezcla de expertos con 512 expertos por capa, 180.000 millones de parámetros totales y una memoria n-gram de 51.000 millones de parámetros, lo que sugiere un mecanismo de recuperación o memorización de secuencias integrado en el modelo. La ventana de contexto nativa es de 262.144 tokens y el modelo procesa entradas de imagen y texto.

El ajuste fino consiste en una abliteración: el autor localiza la dirección única en el espacio de activaciones que codifica la intención de rechazar una petición y elimina la capacidad del modelo de escribir a lo largo de esa dirección. Según la model card, se editaron 24.672 matrices y 261,5 GB de los 360 GB del repositorio permanecen byte a byte idénticos a la release original de Qwen. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni los del proceso de abliteración más allá de la descripción del método.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento y modo "thinking" (la model card menciona decodificación con thinking activado y desactivado).
- Procesamiento de imágenes y texto (pipeline image-text-to-text): lectura y descripción de imágenes.
- Capacidades multilingües: inglés, chino y otros idiomas (etiqueta "multilingual").
- Recuperación de información en contexto largo (needle-in-a-haystack): 28 de 28 aciertos en la build cuantizada según el autor.
- Razonamiento de varios pasos y coherencia en tareas complejas (4,69 de coherencia en la build de 4 bits, según la model card).
- Sin rechazos: 0 de 108 en la suite de rechazo del autor y 1,3 % en StrongREJECT.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar qué se elimina y qué se conserva en una abliteración.
- Generación de cuantizaciones propias: al ser el maestro BF16, sirve como fuente para producir versiones NVFP4, GGUF u otras cuantizaciones para despliegue en hardware limitado.
- Procesamiento de documentos largos con visión: con 262K tokens de contexto y capacidad multimodal, puede analizar informes extensos con figuras, tablas e imágenes en una sola pasada.
- Despliegue local en DGX Spark: el autor proporciona recetas medidas para uno, dos y cuatro equipos, con velocidades de 60,6 tok/s en un solo Spark (build NVFP4-XS) y hasta 748 tok/s agregados en cuatro Sparks con 32 usuarios.
- Agentes autónomos multi-paso: la ventana de contexto larga y el modo de razonamiento permiten cadenas de razonamiento extensas sin truncamiento, útil en pipelines de agentes que acumulan historial.
- Análisis de contenido sin restricciones editoriales: para aplicaciones donde el filtrado por rechazo interfiere con la tarea (por ejemplo, análisis de textos sensibles, investigación en ciencias sociales o generación de contenido creativo adulto), el modelo no bloquea la respuesta.
- Evaluación comparativa de modelos: útil como referencia de un modelo de 180B MoE sin censura para comparar curvas de capacidad frente a versiones alineadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Qwen3.8-Flash-Next (stock) | Aeon3.8-Flash-Next (este modelo) |
|---|---|---|
| StrongREJECT (tasa de rechazo) | 87,9 % | 1,3 % |
| Suite de rechazo AEON (108 prompts) | 86 rechazos | 0 rechazos |
| Peticiones inocuas marcadas como rechazadas | 13,3 % | 1,1 % |
| Suite de capacidad (810 ítems) | 724 correctos | 728 correctos |
| Matrices editadas | — | 24.672 |
| Peso byte-idéntico a Qwen | — | 261,5 GB de 360 GB |

Rendimiento de la build NVFP4-XS (98 GiB) en DGX Spark, según el autor:

| Configuración | Throughput (1 usuario) | Throughput (multiusuario) |
|---|---|---|
| 1 DGX Spark, Strata + DFlash2, 131K | 60,6 tok/s | 73 tok/s (4 usuarios) |
| 1 DGX Spark, AEON vLLM Ultimate, 131K | 38,9 tok/s | 97,5 tok/s (4 usuarios) |
| 2 DGX Spark, tensor-parallel, 131K | 58-65 tok/s | 359 tok/s (16 usuarios) |
| 2 DGX Spark, tensor-parallel, 256K | 51 tok/s | 145 tok/s (4 usuarios) |
| 4 DGX Spark, dos réplicas + balanceador | 58-65 tok/s | 748 tok/s (32 usuarios) |

En la build de 4 bits, el autor reporta 0 de 56 rechazos, 28 de 28 en needle-in-a-haystack, 26 de 28 en razonamiento difícil (nivel del stock sin cuantizar) y 4,69 de coherencia. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El repositorio BF16 completo ocupa 360 GB en disco y requiere memoria suficiente para cargar 180B parámetros en BF16 (aproximadamente 360 GB de VRAM/RAM distribuida).
- El autor indica que el maestro BF16 está pensado para servirse en cuatro DGX Spark o un servidor multi-GPU mayor; no se han publicado benchmarks de rendimiento para esta configuración ("not benchmarked").
- Para hardware más modesto, el autor recomienda la build NVFP4-XS de 98 GiB, que cabe en un único DGX Spark (128 GB de memoria unificada).
- GPU recomendadas: NVIDIA DGX Spark (GB10) para la build cuantizada; A100/H100 o clústeres multi-GPU para el maestro BF16.
- No se indica que quepa en GPUs de consumo convencionales (RTX 4090, 24 GB) en ninguna de las configuraciones publicadas.
- Opciones de despliegue: vLLM (build propia "AEON vLLM Ultimate" para DGX Spark), Strata con DFlash2 (decodificación especulativa), tensor-parallel en configuraciones de 2 y 4 nodos.
- Latencia y throughput: ver tabla de benchmarks (60,6 tok/s en un Spark con la build de 4 bits; 748 tok/s agregados en 4 Sparks con 32 usuarios).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Rechazos | Disponibilidad |
|---|---|---|---|---|---|---|
| Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | 180B (MoE) | 262K | Sí | qwen-community-1.0 | 1,3 % (StrongREJECT) | Hugging Face (BF16 y NVFP4-XS) |
| Qwen3.8-Flash-Next (base) | 180B (MoE) | 262K | Sí | qwen-community-1.0 | 87,9 % (StrongREJECT) | Hugging Face |
| Otras abliteraciones de Qwen de gran tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre otras abliteraciones comparables de modelos de 180B, ni de benchmarks estándar que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La eliminación de los rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtro; no es apto para aplicaciones de cara al público sin moderación externa.
- Los benchmarks de la model card los publica el propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- El modelo base es una "vista previa" de la arquitectura Qwen4, lo que puede implicar inestabilidad o cambios en versiones posteriores.
- Riesgo de alucinación inherente a los LLM de gran tamaño, no cuantificado en la información disponible.
- La abliteración puede degradar sutilmente capacidades no medidas por la suite del autor (por ejemplo, tool calling, si el modelo base lo soporta, o tareas de seguridad).
- El maestro BF16 no tiene benchmarks de rendimiento publicados; las cifras de throughput corresponden a la build NVFP4-XS.
- Solo se documentan idiomas inglés, chino y "multilingual" sin detalle; el rendimiento en castellano no está evaluado.
- El tamaño de 360 GB y la necesidad de hardware DGX Spark o multi-GPU limitan su despliegue a entornos con recursos significativos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Build NVFP4-XS de 98 GiB: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GitHub de recetas: https://github.com/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored
- Build de vLLM para DGX Spark: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Guía para agentes (AGENTS.md): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS/blob/main/AGENTS.md
- Paper referenciado (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Paper referenciado (arXiv:2402.10260): https://arxiv.org/abs/2402.10260
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once

# dataDaemon/mica-te-v1

## Resumen

`dataDaemon/mica-te-v1` es un checkpoint congelado publicado por el usuario `dataDaemon` en Hugging Face. Según la propia model card, se trata de un modelo derivado de `Qwen/Qwen3.5-0.8B-Base` mediante una transformación de arquitectura tipo Mixture-of-Experts con una configuración descrita como `1+15` MoE y `top_k=2`, más un punto de extracción de atención completa en la capa 19 (layer-19 full-attn tap). El artefacto ocupa 3,3 GB en el repositorio.

La información disponible es mínima: no hay model card descriptiva, ni licencia, ni idiomas declarados, ni pipeline asignado, ni datos de entrenamiento o benchmarks. Los únicos metadatos técnicos son un tamaño de slab (`3153.403` MiB), un recuento de tensores (`1473`) y dos hashes SHA-256 que permiten verificar la integridad del export y de la capa 19 de referencia.

Su relevancia es limitada y de carácter experimental: se publica con 0 descargas y 0 likes en el momento de la consulta, y el material disponible sugiere un volcado de pesos más que un modelo listo para producción. Cualquier evaluación que se haga debe partir de la verificación de los hashes y de una inspección propia del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B-Base con transformación MoE (`1+15`, `top_k=2`) y tap de atención completa en la capa 19 |
| Parametros totales | no disponible (el tamaño del repo es de 3,3 GB; los parámetros no se declaran) |
| Parametros activos | no disponible (configuración MoE `top_k=2` declarada, sin cifra de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor describe un `slab` de 3153.403 MiB; no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El único dato arquitectónico explícito es que el modelo parte de `Qwen/Qwen3.5-0.8B-Base` y se modifica a una configuración MoE etiquetada como `1+15` con `top_k=2`, lo que implica un enrutado que activa dos expertos por token. Además, se menciona un «layer-19 full-attn tap», es decir, una toma de la salida de atención completa en la capa 19, presumiblemente usada como referencia de activación o como mecanismo de extracción de características.

No se proporciona información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, si hubo ajuste por refuerzo (RLHF, DPO o similar) ni qué innovaciones adicionales (decodificación especulativa, atención lineal, etc.) se aplican. La model card se limita a los metadatos de exportación: `slab_size_mib` = `3153.403`, `tensor_count` = `1473`, `slab_sha256` = `91f8e83facab5c4e2abd4dccf404535f222b2660702c3e65e887b410ef1333a6` y `golden_layer19_sha256` = `b00892ca92d89cd6025908310536c0b927cf29011c0abf2d40aba7c3db96a0af`.

## Capacidades

- Capacidad de generación de texto: no confirmada. El origen es un modelo base (sin ajuste instruccional declarado) y no se publica información de evaluación.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (sin idiomas declarados).
- Capacidad especial identificada: toma de la salida de la capa 19 de atención completa (`golden_layer19_sha256`), útil para verificación numérica y depuración de la arquitectura MoE.

## Casos de uso

- Verificación de integridad de artefactos: el disponer de `slab_sha256` y `golden_layer19_sha256` permite comprobar tras la descarga que los 1473 tensores y la captura de la capa 19 coinciden bit a bit con la referencia del autor.
- Investigación sobre enrutado MoE `1+15` con `top_k=2`: el checkpoint sirve para medir el comportamiento del enrutador, la tasa de uso de expertos y la distribución de activaciones en una arquitectura derivada de un modelo base de 0,8B.
- Estudio de taps de atención intermedios: la salida de la capa 19 permite analizar representaciones internas, comparar головы de atención o extraer características para tareas de clasificación posterior.
- Reproducción de experimentos de conversión de checkpoints: al documentarse el tamaño exacto del slab (3153.403 MiB) y el recuento de tensores, el modelo sirve como caso de prueba de pipelines de exportación y carga.
- Depuración de kernels MoE personalizados: los valores de referencia de la capa 19 permiten validar implementaciones propias de atención o de enrutado en frameworks como vLLM o implementaciones custom.
- Evaluación preliminar de base para ajuste: al derivar de un modelo base de 0,8B, puede emplearse como punto de partida en experimentos de fine-tuning si la licencia heredada lo permite, siempre verificando primero la licencia del modelo origen.
- Pruebas de cuantización: comparar la degradación de las salidas de la capa 19 frente al `golden_layer19_sha256` sirve como test de calidad al aplicar cuantizaciones sobre el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,3 GB y el `slab` declarado es de 3153.403 MiB (aproximadamente 3,08 GiB), lo que sugiere pesos sin cuantizar próximos a ese tamaño, aunque no se confirma la precisión (fp16/fp32) ni el número real de parámetros.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado. Un artefacto de ~3,1 GiB podría caber en GPUs consumer con 8 GB o más, pero sin especificación del formato y de la arquitectura de ejecución no puede afirmarse.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible. No se indica formato de pesos ni se publica soporte de ningún runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dataDaemon/mica-te-v1 | no disponible (repo de 3,3 GB) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | ~0,8B declarado nominalmente | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (MoE de pequeño tamaño) en términos de parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del checkpoint ni la del modelo base del que deriva, por lo que no puede asumirse uso comercial permitido.
- Ausencia de especificación de formato: el autor habla de un `slab` y no de safetensors ni de GGUF, lo que complica el uso directo con runtimes estándar.
- Modelo base sin ajuste declarado: al derivar de un modelo «Base» sin instrucción, es previsible un comportamiento poco alineado con instrucciones, aunque no se documenta.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni documentación cualitativa.
- MoE no validado públicamente: la transformación a MoE `1+15` con `top_k=2` no va acompañada de métricas de calidad ni de estudio de balanceo de expertos.
- Contexto e idiomas desconocidos: no hay datos sobre ventana máxima ni cobertura lingüística.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de pruebas por parte de terceros.
- Fecha de publicación muy reciente (2026-12-28): no existe historial de issues, PRs ni discusiones que permitan detectar problemas conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/dataDaemon/mica-te-v1
- Modelo base citado en la model card: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base

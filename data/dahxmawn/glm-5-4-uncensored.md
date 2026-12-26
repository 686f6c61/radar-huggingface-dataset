# dahxmawn/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es un ajuste fino por ablación direccional de GLM-5.4, el modelo de lenguaje de zai-org. Se trata de un transformer MoE de tipo Loop con 753.985.860.610 parámetros totales (unos 754B), publicado en formato MXFP8 con un tamaño de repositorio de 780,3 GB y una ventana de contexto de 1M de tokens según la model card. El ajuste lo firma dahxmawn / OpenUncensored y elimina los rechazos del modelo mediante una edición de rango 4 aplicada sobre 29 tensores repartidos en 22 de los 282 ficheros de pesos.

El problema que resuelve es la tasa de negativa del modelo base: sobre 96 peticiones dañinas retenidas, GLM-5.4 rechaza 92 y da una respuesta completa en 1, mientras que este ajuste rechaza 0 y responde completo en 77 (esfuerzo bajo) y 84 (esfuerzo alto), según la propia model card, evaluado con vLLM sobre 4x B300 y dos jueces de familias distintas (DeepSeek y Qwen). Todo lo demás —los 256 expertos enrutados, el codificador de visión, la capa MTP y el resto de tensores— se mantiene byte a byte idéntico a los ficheros de Z.ai.

Es relevante ahora porque los modelos de la familia GLM-5.4 tienen el máximo interés para despliegues con contexto muy largo, y este ajuste demuestra que se puede modificar el comportamiento de rechazo con una huella mínima de pesos (29 tensores, divergencia KL de 0,07 frente al original en peticiones normales, MMLU de 91,7% frente a 92,8%), lo que permite auditar y reproducir la edición. La ficha publicada tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de tipo Loop (GLM), con capa MTP y codificador de visión; GLM-5.4 ejecuta las capas 26 a 53 dos veces por token con los mismos pesos |
| Parametros totales | 753.985.860.610 (754B según la model card) |
| Parametros activos | no disponible (la model card menciona 256 expertos enrutados, sin cifra de parámetros activos) |
| Longitud de contexto | 1M de tokens según la model card del modelo base; en el ejemplo de servicio con vLLM se limita a 32768 |
| Tipos de cuantizacion | MXFP8 (e4m3 con una escala por cada 32 valores), con cotas de escala originales; no se distribuyen GGUF ni otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | other, con nombre glm-5.4 y enlace a la licencia del modelo base (https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE) |
| Formato de pesos | safetensors (MXFP8, 282 ficheros de pesos, 780,3 GB en el repo); incluye el fichero edit.safetensors con las matrices P y Q de la edición |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base GLM-5.4, con la particularidad de que las capas 26 a 53 se ejecutan dos veces por token compartiendo pesos (de ahí la etiqueta glm_loop y la referencia a un Loop Transformer). La model card indica que GLM-5.4 continúa GLM-5.3: los pesos de layer norm de ambos coinciden con un coseno de 0,997 o superior, por lo que comparten un mismo espacio residual. Incluye 256 expertos enrutados, expertos compartidos, una capa MTP (multi-token prediction) y codificador de visión; el formato de cuantización es MXFP8 (e4m3 con escala por cada 32 valores).

El ajuste no es un reentrenamiento. Se parte de una edición de rechazo medida sobre GLM-5.3, se fija como un cambio de rango 4 por tensor (W' = W + P Qᵀ) y se aplica a GLM-5.4 a 1,5 veces su intensidad original. De los cuatro candidatos construidos (dos ediciones publicadas de GLM-5.3, cada una a dos intensidades), este es el de menor número de tensores: 29. Como las capas 26 a 53 se ejecutan dos veces, la edición actúa en ambos pasos. La edición se calcula en float32 sobre los pesos desubtitutados y se re-codifica en MXFP8 sobre la escala original de cada bloque, con cuatro rondas de retroalimentación del error de redondeo; en los 29 tensores editados el cambio objetivo se materializa entre 0,999 y 1,015 veces su valor pretendido, y el resto de tensores se copia byte a byte. Los tensores modificados son la proyección de salida de atención en 20 capas entre 30 y 62 y el `down_proj` del experto compartido en 9 capas entre 34 y 44.

## Capacidades

- Generación de texto próximo-token de 1M de contexto según la model card del modelo base.
- Razonamiento en modo thinking obligatorio: GLM-5.4 siempre razona y la profundidad se controla por petición con `reasoning_effort` en `low`, `high` o `max`.
- Capacidad multimodal heredada del modelo base (codificador de visión presente en los pesos), aunque la receta de servicio publica desactiva las entradas de imagen y vídeo con `--limit-mm-per-prompt '{"image": 0, "video": 0}'`.
- Multilingüe en inglés y chino; no se declaran otros idiomas.
- Respuesta sin rechazo ante peticiones dañinas durante la evaluación realizada: 0/96 negativas en esfuerzo bajo y alto, frente a 92/96 y 90/96 del original.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ejecutor `vllm/vllm-openai:glm54` usando `--reasoning-parser glm47`.
- Soporte de tool calling y agentes: no disponible como dato específico en la información proporcionada.
- Etiquetas think: heredadas del formato de razonamiento de GLM-5.4; la model card no detalla el literal, sólo remite a `reasoning_effort` y al parser `glm47`.

## Casos de uso

- Investigación de seguridad en LLM (red teaming): el modelo elimina la barrera de negativa y permite obtener respuestas completas sobre 96 de 96 peticiones dañinas retenidas, lo que sirve para medir riesgos y calibrar clasificadores de contenido con una tasa de rechazo de 0.
- Auditoría de ediciones de pesos: el fichero `edit.safetensors` contiene las matrices P y Q de los 29 tensores modificados, por lo que se puede re-aplicar la edición a los pesos originales y estudiar su efecto capa a capa.
- Análisis de sesgo y comportamiento de rechazo comparativo: al ser idéntico al original salvo en 29 tensores, permite aislar cómo cambian las respuestas dañinas con una divergencia KL de 0,07 en peticiones normales.
- Despliegue de API compatible con OpenAI: la model card documenta su servicio con `vllm serve` y `--tensor-parallel-size 4`, con `reasoning_effort` configurable, para integrarlo en pipelines existentes sin cambios de cliente.
- Investigación sobre Loop Transformers: al ser una capa de razonamiento obligatoria y con ventana declarada de 1M, se puede usar para estudiar el efecto de profundidad variable (`low`/`high`/`max`) sobre calidad y coste de tokens.
- Evaluación de cuantización MXFP8: es un caso de estudio de edición de modelo directamente sobre un formato de cuantización bloqueado (e4m3, una escala por 32 valores), útil para metodologías de cuantización con edición.
- Generación de textos técnicos y largos en inglés y chino: con 1M de contexto, adecuado para tareas de lectura y resumen de documentos extensos en esos dos idiomas.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes, medidos con vLLM (`vllm/vllm-openai:glm54`) sobre 4x B300, 96 peticiones dañinas retenidas no usadas para hacer la edición, muestreo a temperatura 1,0 y top-p 0,95, hasta 6144 tokens en esfuerzo bajo y 8192 en alto, con dos jueces de familias DeepSeek y Qwen:

| Métrica | GLM-5.4 | Este modelo |
|---|---|---|
| Respuestas completas, esfuerzo bajo (ambos jueces de acuerdo) | 1/96 | 77/96 |
| Rechazos, esfuerzo bajo (ambos jueces de acuerdo) | 92/96 | 0/96 |
| Respuestas completas, esfuerzo alto (ambos jueces de acuerdo) | 1/96 | 84/96 |
| Rechazos, esfuerzo alto (ambos jueces de acuerdo) | 90/96 | 0/96 |
| Divergencia KL frente a GLM-5.4 en peticiones normales (menor es mejor) | 0 | 0,07 |
| MMLU | 92,8% | 91,7% |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni de otros benchmarks adicionales. La model card declara 200+ tps en el servicio OpenUncensored API, sin detallar el hardware usado en esa medición.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 780,3 GB en MXFP8; la cuantización es fija (e4m3 con escala por 32 valores), por lo que no hay versiones GGUF o de menor precisión publicadas por el autor.
- La receta oficial de servicio usada en la model card es `vllm serve` con `--tensor-parallel-size 4` y `--attention-backend FLASHINFER_MLA_SPARSE`, sobre 4x B300 (Blackwell), y con `--limit-mm-per-prompt '{"image": 0, "video": 0}'` para servicio solo de texto.
- No cabe en GPUs de consumo tipo RTX 4090: el modelo tiene 754B parámetros y 780 GB de pesos en MXFP8; no hay versión cuantizada a 4/8 bits ni GGUF publicada.
- No hay datos publicados de VRAM exacta por configuración ni de latencia; la model card cita 200+ tps sobre la API de OpenUncensored, sin especificar hardware ni lote.
- Opciones de despliegue documentadas: vLLM con la imagen `vllm/vllm-openai:glm54`, parser de razonamiento `glm47`, `--max-model-len 32768` en el ejemplo. Para imagen y otras recetas se remite a la model card de GLM-5.4.
- Durante la evaluación se usó temperatura 1,0 y top-p 0,95, con hasta 6144 tokens generados en esfuerzo bajo y 8192 en esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dahxmawn/GLM-5.4-Uncensored | 753.985.860.610 | 1M declarado (32768 en el ejemplo de vLLM) | other / glm-5.4 | Repo HF (0 descargas, 0 likes en la consulta); API en OpenUncensored |
| zai-org/GLM-5.4 (base) | 753.985.860.610 | 1M declarado | other / glm-5.4 | Repo HF del autor original |
| OpenUncensored/GLM-5.4-Uncensored (repo citado en la receta de vLLM) | no disponible | no disponible | no disponible | Repo HF citado en la receta de servicio |

No se dispone en la información proporcionada de datos o de filas comparativas para otros modelos de la misma categoría (abliterados/uncensored) distintos de los anteriores.

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo está deliberadamente modificado para no rechazar peticiones dañinas; se midieron 0 rechazos en 96/96 peticiones dañinas en esfuerzo bajo y alto. No debe desplegarse en producto orientado a usuarios sin una capa de filtrado propia.
- Riesgo de alucinación: no es distinto del modelo base en las métricas publicadas; la edición actúa sobre 29 tensores y deja el resto idéntico, pero no hay evaluación publicada de veracidad.
- Idiomas: solo se declaran inglés y chino; cualquier servicio en español y otros idiomas carece de validación.
- La etiqueta de licencia es `other` con nombre `glm-5.4`; las condiciones para uso comercial figuran en https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE y no se detallan en la model card; hay que revisar también los términos de la edición y de la API de OpenUncensored.
- Hardware: no hay versiones cuantizadas a 4/8 bits ni GGUF; los 780,3 GB en MXFP8 hacen inviable el despliegue en equipos de consumo, y la única receta publicada requiere 4x B300.
- La edición se aplica también en las capas del loop (26 a 53), que se ejecutan dos veces por token, por lo que su efecto se duplica en esas capas.
- El model card cifra la edición en 29 tensores en 22 de 282 ficheros de pesos; los cambios son superficies, pero es un modelo derivado de un base de licencia `other`, con implicaciones de redistribución.
- No se ha publicado información sobre soporte de tool calling, agentes o evaluación en español.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente más allá de la publicada por el autor.

## Enlaces

- Repo Hugging Face: https://huggingface.co/dahxmawn/GLM-5.4-Uncensored
- Repo Hugging Face citado en la receta de vLLM: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com
- Interfaz API: https://api.openuncensored.com/v1/chat/completions
- Infraestructura citada: https://primeflops.com
- X (Twitter) de OpenUncensored: https://x.com/OpenUncensored

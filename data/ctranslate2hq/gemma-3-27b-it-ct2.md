# CTranslate2HQ/gemma-3-27b-it-ct2

## Resumen

CTranslate2HQ/gemma-3-27b-it-ct2 es una conversión a CTranslate2 del modelo google/gemma-3-27b-it, la variante instruct de 27.000 millones de parámetros de la familia Gemma 3 de Google DeepMind. La conversión cuantiza los pesos a bfloat16 y elimina el componente de visión: solo se incluye el modelo de texto, por lo que las capacidades multimodales del original no están disponibles en este repositorio.

El interés de esta ficha radica en que CTranslate2 es un runtime de inferencia optimizado para CPU y GPU con soporte de cuantización int8, int16 y float16, lo que permite desplegar un modelo de 27B en hardware más modesto que el requerido por el modelo original en PyTorch. El repositorio ocupa 54,1 GB, coherente con pesos bfloat16 de 27B parámetros, y está pensado para pipelines de traducción automática y generación de texto en producción.

La licencia Gemma, heredada del modelo base, impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue. No hay descargas ni likes registrados en el momento de la consulta, lo que sugiere que es una conversión reciente y poco adoptada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), conversión a CTranslate2 |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Gemma 3 27B soporta hasta 128k tokens, pero no se confirma en esta conversión) |
| Tipos de cuantizacion | bfloat16 (única cuantización incluida en el repo) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; evaluación en en-uk) |
| Licencia | Gemma |
| Formato de pesos | CTranslate2 (directorio con pesos binarios CT2, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 27B IT, un transformer decoder-only denso de 27.000 millones de parámetros entrenado por Google DeepMind. La conversión a CTranslate2 no modifica la arquitectura: transforma los pesos de PyTorch a un formato binario propio del runtime y los cuantiza a bfloat16. El proceso se realizó con CTranslate2 4.9.4 y transformers 5.27.1, según la model card.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La única innovación técnica documentada en esta conversión es la propia cuantización bfloat16 y la eliminación de los pesos de visión, lo que reduce el tamaño del repositorio respecto al modelo original. La model card indica explícitamente que solo se convirtió el modelo de texto y que los pesos de visión no están incluidos.

## Capacidades

- Generación de texto conversacional en modo instruct, con plantilla de chat aplicable mediante `apply_chat_template`.
- Traducción automática multilingüe: la evaluación publicada mide en-uk con BLEU 30,31 y chrF 58,55 sobre FLORES-200 devtest.
- Razonamiento y generación de código: capacidades heredadas del modelo base Gemma 3 27B IT, aunque no se documentan benchmarks específicos en esta conversión.
- Soporte multilingüe según la etiqueta `multilingual` del repositorio.
- No incluye capacidades de visión: los pesos del componente visual fueron descartados en la conversión.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso específico para esta conversión.

## Casos de uso

- Traducción automática en producción: el modelo está evaluado específicamente en en-uk sobre FLORES-200 con resultados publicados (BLEU 30,31, chrF 58,55), lo que lo hace adecuado para pipelines de traducción neuronal desplegados con CTranslate2 en CPU o GPU.
- Servicio de generación de texto conversacional: la plantilla de chat y el modo instruct permiten integrarlo en APIs de chat multi-turno mediante `generate_batch` de CTranslate2.
- Despliegue en infraestructura sin GPU: CTranslate2 con cuantización bfloat16 y soporte de int8 permite ejecutar un modelo de 27B en servidores CPU, reduciendo costes frente a soluciones basadas en PyTorch.
- Procesamiento por lotes de documentos: la API `generate_batch` de CTranslate2 está diseñada para inferencia por lotes, adecuada para tareas de resumen, reescritura o clasificación de grandes volúmenes de texto.
- Integración en pipelines de CI/CD para generación de documentación técnica o mensajes de commit, aprovechando el modo instruct del modelo base.
- Evaluación comparativa de runtimes: este repositorio sirve como referencia para medir el rendimiento de CTranslate2 frente a vLLM o llama.cpp sobre el mismo modelo base Gemma 3 27B IT.

## Benchmarks y rendimiento

La única evaluación publicada en la model card es la siguiente:

| Benchmark | Tarea | Resultado |
|---|---|---|
| FLORES-200 devtest | Traducción en-uk (primeras 400 frases, decodificación greedy, CPU auto) | BLEU 30,31; chrF 58,55 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar en bfloat16, los pesos ocupan aproximadamente 54 GB, por lo que la inferencia requiere al menos 54-60 GB de memoria (VRAM o RAM) para cargar el modelo completo.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU. Una RTX 4090 de 24 GB no puede cargar el modelo en bfloat16 sin cuantización adicional a int8 o int4, que no está incluida en este repositorio.
- Cabe en GPU consumer: no en su configuración actual bfloat16; sería necesario generar una conversión int8 o int4 con `ct2-transformers-converter`.
- Opciones de despliegue: CTranslate2 (runtime nativo del repositorio), con soporte de CPU y GPU. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico de CTranslate2.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación en CPU con decodificación greedy sobre 400 frases sugiere viabilidad en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-3-27b-it-ct2 | 27B | No disponible | Gemma | CTranslate2 (bfloat16) | Solo texto, sin visión |
| google/gemma-3-27b-it | 27B | Hasta 128k (según modelo base) | Gemma | safetensors | Modelo original con visión |
| Gemma 3 27B en GGUF (conversiones comunitarias) | 27B | Hasta 128k | Gemma | GGUF | Compatible con llama.cpp y Ollama |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de esta conversión frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los términos de uso de Google; debe revisarse antes de cualquier despliegue en producción.
- La conversión elimina los pesos de visión: no es posible realizar tareas de imagen, vídeo o multimodalidad con este repositorio.
- Solo se incluye cuantización bfloat16, lo que limita el despliegue en GPUs consumer de 24 GB o menos sin una nueva conversión.
- Riesgo de alucinación inherente a los modelos de lenguaje de 27B; no se documentan mitigaciones específicas en esta conversión.
- Sesgos conocidos del modelo base Gemma 3 no documentados en la información proporcionada.
- La evaluación publicada se limita a una única dirección de traducción (en-uk) y 400 frases, por lo que el rendimiento en otros idiomas o tareas no está verificado.
- No se documenta soporte de tool calling ni modo de razonamiento, lo que limita su uso en aplicaciones agénticas.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-3-27b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2

# lotran12/clairic-W4A16

## Resumen

Clairic W4A16 es una conversión no oficial del modelo multimodal Cloudflare/clairic, realizada por el usuario lotran12 mediante LLM Compressor con cuantización de pesos a 4 bits y activaciones a 16 bits (W4A16, formato compressed-tensors). El modelo base, desarrollado por Cloudflare, es un image-text-to-text basado en la arquitectura qwen3_5, capaz de procesar entradas conjuntas de imagen y texto para generar respuestas conversacionales.

La relevancia de esta publicación es práctica: ofrece una versión cuantizada a 4 bits del modelo original pensada para despliegue con vLLM, lo que reduce la huella de memoria de los pesos respecto al modelo en precisión completa. Se trata de una conversión round-to-nearest (RTN), el método de cuantización más directo de LLM Compressor, que no requiere calibración con datos.

La información publicada es muy escasa: el autor indica explícitamente que la calidad no ha sido evaluada con benchmarks, no se especifica licencia ni idiomas soportados, y el repositorio (18,6 GB) no es oficial. Cualquier evaluador debe tratarla como una conversión experimental y validarla antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text de la familia qwen3_5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Cloudflare/clairic, etiquetado en Hugging Face con la arquitectura qwen3_5 y pipeline image-text-to-text. Esto implica un modelo multimodal que combina un codificador visual con un modelo de lenguaje de la familia Qwen 3.5, aunque no se dispone de detalles publicados sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

La única transformación aplicada respecto al modelo base es la cuantización: una conversión round-to-nearest con LLM Compressor que cuantiza los pesos lineales a 4 bits manteniendo las activaciones en 16 bits (W4A16), empaquetada en el formato compressed-tensors que consumen vLLM y transformers. El autor escribe explícitamente que la calidad no ha sido evaluada con benchmarks, por lo que se desconoce la degradación introducida frente al modelo original. No se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto y razonamiento conversacional en modo multimodal image-text-to-text.
- Comprensión de imágenes combinada con instrucciones en texto (descripción, preguntas sobre imágenes, extracción de información visual).
- Uso en pipelines conversacionales (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en vLLM.
- Capacidades concretas de tool calling, agentes, matemáticas o código: no disponibles en la documentación publicada.
- Idiomas soportados: no disponibles; se desconoce si se mantienen los del modelo base.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de documentos escaneados: el modelo recibe la imagen de un formulario o factura junto con una pregunta en texto y devuelve el contenido estructurado; el formato W4A16 reduce la memoria necesaria para servirlo en vLLM.
- Asistencia visual conversacional: atención al usuario en conversaciones multi-turno donde se adjuntan capturas de pantalla o fotografías; la etiqueta conversational indica soporte para este patrón.
- Moderación de contenido visual: clasificación y descripción de imágenes en pipelines automatizados, siempre que se valide previamente la calidad de la salida tras la cuantización.
- Etiquetado semiautomático de datasets multimodales: generación de descripciones o respuestas de referencia para pares imagen-texto antes de entrenar otros modelos.
- Prototipado de aplicaciones con API compatible con OpenAI: el tag endpoints_compatible permite conectarlo a clientes estándar apuntando a un servidor vLLM local o en la nube.
- Investigación sobre cuantización: servir como punto de partida para comparar calidad frente al modelo base Cloudflare/clairic en precisión completa, precisamente el experimento que el autor no ha realizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente en la model card que la calidad no ha sido evaluada ("Quality has not been benchmarked").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el tamaño del repositorio (18,6 GB) incluye pesos cuantizados en 4 bits, pero la estimación de VRAM no debe inferirse de los recuentos de parámetros no verificados.
- GPU recomendadas: no disponibles; al estar diseñado para vLLM, encaja en GPUs de datacenter (A100, H100, L40S) y en GPUs con soporte de kernels cuantizados, a validar en cada caso.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real del modelo base, que no se documenta.
- Opciones de despliegue: vLLM (explicitamente soportado por el formato compressed-tensors), transformers; llama.cpp, Ollama y TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| lotran12/clairic-W4A16 | Qwen3.5 multimodal cuantizado | no disponible | W4A16 compressed-tensors | no disponible | Conversión no oficial, sin evaluación |
| Cloudflare/clairic | Qwen3.5 multimodal (original) | no disponible | Modelo base | no disponible | Versión de referencia, origen de la cuantización |
| Alternativas multimodales similares | no disponible | no disponible | no disponible | no disponible | No hay datos publicados para comparar |

Únicamente es posible comparar con el modelo base Cloudflare/clairic, del que esta ficha es una derivada cuantizada; no se dispone de información sobre otros modelos comparables.

## Limitaciones y advertencias

- Conversión no oficial: el autor la describe como "unofficial round-to-nearest conversion", sin respaldo de Cloudflare.
- Calidad no verificada: no existen benchmarks y el método RTN, sin calibración, suele degradar más la precisión que algoritmos como GPTQ o AWQ; hay riesgo real de pérdida de calidad frente al modelo base.
- Licencia no disponible: antes de cualquier uso comercial debe consultarse la licencia del modelo base Cloudflare/clairic, ya que la conversión no declara términos propios.
- Idiomas no especificados: se desconoce qué idiomas conserva la versión cuantizada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación post-cuantización no puede acotarse su magnitud.
- Tamaño de parámetros sin verificar: Hugging Face advierte de que el recuento de parámetros no está verificado y no debe usarse para estimar pesos ni VRAM.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; el repositorio se publicó el 28 de diciembre de 2026 y no hay evidencia de mantenimiento.
- Advertencia de la model card: remite al modelo fuente para términos, uso y limitaciones; esta ficha se basa únicamente en la información publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lotran12/clairic-W4A16
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Revisión fuente del modelo base: https://huggingface.co/Cloudflare/clairic/tree/2c161be5cc71bacd6605b99a8c07547e58cfa434
- Documentación de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- LLM Compressor: https://github.com/vllm-project/llm-compressor

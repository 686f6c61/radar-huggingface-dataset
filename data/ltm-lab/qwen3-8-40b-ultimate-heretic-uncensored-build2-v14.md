# LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14

## Resumen

Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14 es una conversión de arquitectura, no un reentrenamiento, del modelo DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2, publicado por LTM-Lab. Los pesos son idénticos byte a byte al checkpoint original (39.958.026.224 parámetros en bfloat16); lo que cambia es el envoltorio: se renombra la arquitectura a `Qwen3_5V14ForConditionalGeneration`, se añade un `auto_map` y dos ficheros de código que implementan una memoria episódica persistente entre peticiones.

El modelo hereda la arquitectura Qwen3.5 densa con capas híbridas Gated DeltaNet y atención clásica, escalada a 96 capas (frente a las 64 de la conversión de 27B). Incorpora una cabeza MTP para decodificación especulativa EAGLE. La variante "Heretic/Uncensored/abliterated" del checkpoint base implica que se han eliminado las capas de rechazo del ajuste original, lo que condiciona fuertemente su uso responsable.

La relevancia de esta build v14 radica en la capa de memoria episódica: el servidor SGLang modificado del autor escribe en disco las claves y valores de atención de cada prompt, troceados en eventos de hasta 128 tokens, junto con un "engrama" de bajo rango del estado recurrente. En peticiones posteriores, un mecanismo de voto por capas y cabezas recupera eventos afines y los fusiona en la atención, de modo que el modelo puede responder a preguntas formuladas en conversaciones anteriores y separadas. No se recupera texto ni se inyecta en el prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa híbrida (Gated DeltaNet + atención), 96 capas, cabeza MTP; envoltorio `Qwen3_5V14ForConditionalGeneration` con memoria episódica |
| Parámetros totales | 39.958.026.224 (≈40B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (configuración de servicio recomendada; el máximo nativo del checkpoint base no se detalla) |
| Tipos de cuantización | pesos publicados en bfloat16; no se documentan GGUF, AWQ ni GPTQ en esta build |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), repo de 79,9 GB |

## Arquitectura y entrenamiento

El checkpoint base es un fine-tune multi-etapa del linaje Qwen3.8-40B "Ultimate-Heretic-Uncensored", entrenado por DavidAU con las técnicas que el autor denomina Cold Fusion, GAIN Training y multi-stage tuning, sobre los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets. Esta build v14 no entrena nada: copia los pesos y añade `configuration_qwen_dense_v14_reinstatement.py` y `modeling_qwen_dense_v14_reinstatement.py`, que implementan la memoria. El checkpoint fuente ya incluye la cabeza MTP usada para el borrador de decodificación especulativa.

La innovación técnica es la memoria episódica en disco. Durante la lectura de un prompt, las claves y valores de atención se segmentan en eventos de hasta 128 tokens y se almacenan con un engrama de bajo rango del estado recurrente resultante. En una petición posterior, un primer pase identifica la consulta, un voto agregado por capas y cabezas selecciona los eventos cuyas claves atraerían la atención, sus engramas se componen en el estado recurrente y se relee el prompt con esas claves y valores fusionados. Además, durante la generación se atiende al evento que el "modelo del mundo" de la memoria predice como siguiente (foresight). El servidor mantiene CUDA graphs, caché de prefijo y decodificación especulativa EAGLE activos, con backend de atención FlashInfer y backend de atención lineal Triton.

## Capacidades

- Generación de texto conversacional y de razonamiento en modo thinking, con 27 modos de razonamiento y 27 modos instruct declarados por el autor.
- Generación de código y soporte de tool calling (parser `qwen3_coder` en la configuración de servicio).
- Procesamiento image-text-to-text según el `pipeline_tag`, heredado del checkpoint base.
- Memoria episódica persistente entre peticiones y entre reinicios del servidor, con almacén en disco.
- Escritura creativa, ficción, roleplay y "todos los géneros" según los tags del autor.
- Multilingüismo en 16 idiomas, con especial cobertura de árabe, chino, japonés, coreano, hindi, tailandés y vietnamita además de las lenguas europeas.
- Constructos de agente declarados (Agent AI Construct, Coder AI Construct, Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct), sin especificación técnica pública de qué son.
- Decodificación especulativa EAGLE integrada en el despliegue recomendado.

## Casos de uso

- Asistentes con memoria entre sesiones: el almacén `/memory` conserva claves y valores de prompts anteriores, de modo que un usuario puede retomar un tema en una conversación nueva y el modelo recupera el contexto sin que el front-end reenvíe el historial. Adecuado para asistentes personales de larga duración.
- Atención al cliente multi-turno: con 65.536 tokens de contexto y memoria episódica, el modelo puede mantener hilos de soporte largos y recuperar incidencias previas del mismo cliente, siempre que se despliegue una instancia y un `/memory` por tenant.
- Generación de código en pipelines: el soporte de tool calling con parser `qwen3_coder` y la decodificación especulativa permiten integrarlo en flujos de CI/CD para generar parches, tests o revisiones, con la cautela de que el modelo está abliterado y puede producir contenido no filtrado.
- Escritura creativa y ficción larga: los tags de "all genres", story, fiction y roleplaying apuntan a un ajuste orientado a narrativa; la memoria persistente permite continuar una novela o campaña de rol entre sesiones.
- Agentes multi-paso: la combinación de tool calling, contexto de 64k y memoria de eventos permite construir agentes que consultan herramientas y recuerdan resultados de ejecuciones anteriores sin reinyectar todo el historial.
- Investigación sobre memoria en LLM: la implementación de recuperación por voto y engramas de bajo rango es un caso de estudio reproducible para medir hasta qué punto la memoria episódica altera las respuestas frente al modelo base (el autor documenta que una pregunta sin coincidencias puede no responder igual que el modelo plano).
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text, puede emplearse en tareas de extracción o descripción multimodal, aunque no se documentan benchmarks específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos; solo describe el comportamiento cualitativo de la memoria y las restricciones de despliegue.

## Requisitos de hardware

- VRAM: los pesos en bfloat16 ocupan aproximadamente 75 GB, por lo que se necesita una GPU de 96 GB (A100 80GB no basta; H100 80GB tampoco; se requiere H100 NVL 94GB, H200 141GB o similar).
- El autor indica que la configuración de servicio está ajustada para una única GPU de 96 GB y que no fue ejecutada en pruebas.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) en bfloat16; no se publican cuantizaciones GGUF ni AWQ que permitan reducir huella.
- Despliegue: exclusivamente mediante la imagen Docker `lovewin10/sglang-v14:nightly-dev-cu13-20260924-ffac53d7-v14` (SGLang modificado), con `--trust-remote-code` y montaje de un directorio `/memory` escribible.
- Parámetros de servicio recomendados: `--context-length 65536`, `--max-prefill-tokens 16384`, `--max-running-requests 2`, `--kv-cache-dtype fp8_e4m3`, `--mem-fraction-static 0.92`, decodificación especulativa EAGLE con 3 pasos y 4 tokens de borrador, `--max-mamba-cache-size 8`.
- Variables de entorno: `SGLANG_V14_MEMORY=0` desactiva la memoria, `SGLANG_V14_TRACE=1` registra cada decisión de recuperación, `SGLANG_V14_INDEX_GB` (por defecto 2) reserva VRAM para el índice.
- Latencia y throughput: no disponibles; el límite de dos peticiones simultáneas sugiere un throughput bajo orientado a calidad y memoria, no a serving masivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14 | ≈40B densos | 65.536 | Sí (SGLang modificado) | Apache 2.0 | Hugging Face, 161 descargas |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 (base) | ≈40B densos | no disponible | No | Apache 2.0 | Hugging Face |
| Conversión Qwen3.8-27B (referencia del autor) | ≈27B densos | no disponible | Sí (misma arquitectura, 64 capas) | Apache 2.0 | Hugging Face |
| Qwen3.5 densa original (upstream) | no disponible | no disponible | No | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante: los pesos son idénticos, por lo que cualquier diferencia de calidad en las respuestas se debe exclusivamente al mecanismo de memoria y a la recuperación de eventos. Frente a la conversión de 27B, esta build duplica aproximadamente el número de capas (96 frente a 64) y requiere el doble de VRAM.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": se han eliminado las capas de rechazo, por lo que puede generar contenido dañino, ilegal o sexualmente explícito sin filtros. No apto para exposición directa a usuarios sin moderación externa.
- El almacén `/memory` contiene los token ids y las claves y valores de atención de cada prompt leído: equivale a registros de conversación y debe tratarse como dato sensible. No hay separación entre usuarios; es obligatorio desplegar una instancia con su propio `/memory` por tenant.
- El texto generado no se escribe en memoria; solo se memoriza lo que un prompt posterior reenvía, lo que puede generar comportamientos inconsistentes según el front-end.
- La recuperación por voto puede activar eventos espurios: el autor advierte que una pregunta sin coincidencias claras puede no responder igual que el modelo plano, y que el mecanismo de foresight puede desviar la generación.
- La configuración de servicio recomendada no fue ejecutada por el autor; el rendimiento real en una GPU de 96 GB está sin validar.
- Dependencia de una imagen Docker concreta de SGLang modificado; no hay soporte en vLLM, llama.cpp, Ollama ni TGI documentado.
- Sin benchmarks publicados: no hay evidencia numérica de calidad frente al base ni frente a otros modelos de 40B.
- Riesgo de alucinación no cuantificado y sesgos no evaluados; el linaje de fine-tunes comunitarios sobre datasets propietarios del autor dificulta la auditoría.
- Contexto máximo efectivo limitado a 65.536 tokens en la configuración recomendada, con solo dos peticiones concurrentes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v14
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Imagen Docker del servidor SGLang modificado: https://hub.docker.com/r/lovewin10/sglang-v14
- Dataset DavidAU/Polar-STRICT-Datasets: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset DavidAU/F451-STRICT-Datasets: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Repositorio SGLang: https://github.com/sgl-project/sglang

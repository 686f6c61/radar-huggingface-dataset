# AtomGradient/Qwen3.5-Chronos-2B-4bit

## Resumen

Qwen3.5-Chronos-2B-4bit es un paquete de pesos cuantizados en 4 bits derivado de Qwen/Qwen3.5-2B, publicado por el usuario AtomGradient y adaptado para su uso con el SDK Chronos (versión 0.6.16) sobre backends Apple Metal y CPU SIMD. No es un modelo entrenado desde cero, sino una conversión de los pesos originales de Qwen3.5-2B a un formato safetensors de 4 bits empaquetado junto con ficheros puente `.v9rk` y un manifiesto con tamaños y sumas SHA-256 para verificación de integridad.

El objetivo declarado es la generación de texto en dispositivo (on-device), priorizando la ejecución local en hardware Apple y CPU sin GPU dedicada. El repositorio ocupa 2,8 GB, coherente con un empaquetado de pesos de 4 bits de un modelo de la familia 2B, aunque el autor no publica el número exacto de parámetros ni la arquitectura interna.

La relevancia es limitada pero concreta: ofrece una vía reproducible para ejecutar un modelo de la familia Qwen 3.5 en local con un runtime específico (Chronos), con verificación criptográfica de los ficheros y soporte de modo "thinking" desactivable. La información pública disponible es escasa: no hay licencia declarada, ni idiomas, ni benchmarks, ni pipeline asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-2B; arquitectura base no detallada en la ficha) |
| Parametros totales | No disponible (el identificador sugiere 2B, dato no verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (4-bit) + ficheros puente `.v9rk` + manifiesto con SHA-256 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del paquete en la model card. El autor indica únicamente que se trata de una adaptación de los pesos de Qwen/Qwen3.5-2B para el backend de Chronos 0.6.16, con cuantización a 4 bits y ejecución sobre Apple Metal y CPU SIMD. No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

Como innovación técnica destacable, el paquete incluye un manifiesto que lista los ficheros requeridos por el SDK con sus tamaños y checksums SHA-256, lo que permite verificar la integridad de la descarga. También se incluyen ficheros `.v9rk` que habilitan funciones opcionales de memoria de Chronos. El SDK expone un parámetro `disable_thinking` en la sesión de inferencia, lo que sugiere que el modelo base maneja etiquetas think, aunque no se detalla su comportamiento.

## Capacidades

- Generación de texto en local mediante el SDK Chronos (clase `LLMSession`).
- Ejecución en dispositivo sobre Apple Metal y CPU SIMD, sin requerir GPU dedicada.
- Modo de razonamiento desactivable mediante el parámetro `disable_thinking` de la sesión.
- Formateo de prompts mediante `format_capsule_prompt`, orientado a instrucciones cortas y directas.
- Funciones opcionales de memoria de Chronos a través de los ficheros `.v9rk`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Asistente local en macOS: el paquete está diseñado para ejecutarse sobre Apple Metal, por lo que encaja en aplicaciones de escritorio que necesiten generación de texto sin conexión y sin depender de una GPU externa.
- Respuestas cortas y deterministas: el ejemplo de la model card (devolver solo el nombre de la capital de Japón) ilustra un uso típico de preguntas directas con `max_new_tokens` bajo, adecuado para clasificación ligera o extracción de campos.
- Prototipado de pipelines con Chronos: al estar empaquetado con manifiesto y checksums SHA-256, sirve para validar el flujo de descarga, verificación e inferencia del SDK antes de integrar modelos mayores.
- Inferencia en equipos sin GPU: el backend CPU SIMD permite desplegar el modelo en servidores o portátiles sin acelerador gráfico, con la cuantización 4-bit reduciendo el espacio en disco a 2,8 GB.
- Evaluación de cuantización 4-bit: útil para comparar la calidad de salida de los pesos 4-bit frente a los pesos originales de Qwen3.5-2B en tareas de generación breve.
- Modo sin razonamiento explícito: con `disable_thinking=True` se puede forzar una respuesta directa, adecuada para entornos donde la latencia importa más que la cadena de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,8 GB, lo que da una cota superior del espacio en disco necesario para los pesos en 4 bits.
- Backends soportados según el autor: Apple Metal y CPU SIMD.
- VRAM estimada: no disponible; el paquete está orientado a ejecución en dispositivo y no se publican requisitos de memoria.
- GPU recomendadas: no disponible; el backend declarado es Apple Metal, no CUDA.
- Compatibilidad con GPU de consumo: no confirmada; no se mencionan RTX, A100 ni H100.
- Opciones de despliegue: SDK `chronos-infer==0.6.16` (instalación vía `pip`), con descarga mediante `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-4bit | No disponible (sugiere 2B) | No disponible | 4-bit safetensors | No disponible | Hugging Face (15 descargas) |
| Qwen/Qwen3.5-2B | No disponible en esta ficha | No disponible | Pesos originales | No disponible en esta ficha | Hugging Face (modelo base citado) |
| Otras conversiones 4-bit de la familia Qwen 3.5 | No disponible | No disponible | 4-bit | No disponible | No disponible |

La única comparación directa documentada es con el modelo base Qwen/Qwen3.5-2B, del que este paquete adapta los pesos. No se dispone de datos suficientes para comparar rendimiento, contexto o licencia frente a alternativas.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede asumir uso comercial sin consultar el fichero NOTICE.md del repositorio y la licencia del modelo base Qwen/Qwen3.5-2B.
- No se publican idiomas soportados; el comportamiento multilingüe no está garantizado.
- No hay benchmarks ni evaluaciones de calidad; se desconoce la degradación introducida por la cuantización 4-bit.
- El paquete depende de un SDK específico (`chronos-infer==0.6.16`) y de ficheros `.v9rk`; no es portable a runtimes estándar como llama.cpp o vLLM sin conversión adicional.
- El backend declarado es Apple Metal y CPU SIMD; no hay soporte CUDA documentado.
- El recuento de descargas (15) y de likes (0) indica un uso muy limitado y poca validación comunitaria.
- El alcance del recuento de parámetros no está verificado; el tamaño "2B" del identificador no debe tomarse como dato confirmado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-4bit
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-2B
- Aviso de atribución de pesos: NOTICE.md dentro del repositorio del modelo

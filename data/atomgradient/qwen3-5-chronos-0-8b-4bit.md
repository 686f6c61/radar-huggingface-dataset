# AtomGradient/Qwen3.5-Chronos-0.8B-4bit

## Resumen

Qwen3.5-Chronos-0.8B-4bit es una adaptación cuantizada a 4 bits del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario AtomGradient en Hugging Face. Su propósito es ejecutar generación de texto de un modelo Qwen 3.5 de 0,8 mil millones de parámetros en dispositivos locales mediante el runtime Chronos (versión 0.6.16), con soporte para Apple Metal y CPU SIMD. El paquete emplea pesos en formato safetensors cuantizados a 4 bits y se distribuye junto a ficheros puente `.v9rk` para funciones opcionales de memoria del runtime.

La relevancia de esta ficha es limitada: se trata de un repositorio con 8 descargas y 0 likes, creado en diciembre de 2026, sin model card técnica detallada, sin licencia declarada y sin resultados de benchmarks. El único dato verificable sobre el modelo base es su nombre (Qwen3.5-0.8B) y su origen en Qwen; el resto de especificaciones (arquitectura, contexto, idiomas, licencia) no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `qwen3_5` sugiere familia Qwen 3.5, sin detalle de arquitectura) |
| Parámetros totales | no disponible (el nombre indica 0.8B, dato no verificado en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (4-bit) + ficheros puente `.v9rk` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-0.8B en la documentación proporcionada. La model card únicamente indica que el paquete adapta los pesos de Qwen/Qwen3.5-0.8B para el backend Chronos 0.6.16, con cuantización a 4 bits y ejecución sobre Apple Metal o CPU SIMD. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica declarada se limita al propio runtime Chronos: un SDK (`chronos-infer==0.6.16`) que expone una sesión de inferencia (`LLMSession`) con opción `disable_thinking=True`, formateo de prompts mediante `format_capsule_prompt` y generación con `max_new_tokens`. El manifiesto del repositorio incluye tamaños y checksums SHA-256 de los ficheros, y los ficheros `.v9rk` habilitan funciones opcionales de memoria del runtime. No se mencionan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto autoregresiva mediante el runtime Chronos.
- Modo de razonamiento desactivable (`disable_thinking=True` en la API del SDK), lo que sugiere que el modelo base soporta etiquetas think.
- Ejecución en dispositivo local sobre Apple Metal y CPU SIMD.
- Funciones opcionales de memoria del runtime a través de ficheros `.v9rk`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: el paquete está diseñado para ejecutarse sobre Metal con pesos de 4 bits, lo que permite generar texto en un Mac sin GPU dedicada usando el SDK Chronos.
- Prototipado de aplicaciones de chat offline: el ejemplo de la model card muestra una sesión `LLMSession` que responde a preguntas cortas ("What is the capital of Japan?"), útil para asistentes locales sin conexión.
- Evaluación de runtimes alternativos: sirve para probar el SDK Chronos 0.6.16 frente a otros runtimes (llama.cpp, Ollama) con un modelo pequeño de la familia Qwen 3.5.
- Pruebas de cuantización 4-bit en safetensors: el repositorio permite validar la calidad de la cuantización 4-bit de un modelo de 0,8B en tareas de generación corta.
- Integración en pipelines de CI para verificación de formato de pesos: el manifiesto con checksums SHA-256 facilita comprobar la integridad de los ficheros descargados.
- Experimentación con funciones de memoria del runtime: los ficheros `.v9rk` permiten probar las capacidades opcionales de memoria de Chronos en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 0,5 GB, lo que da una cota superior aproximada del espacio en disco necesario, pero no se confirma el consumo en VRAM.
- GPU recomendadas: no disponible. La model card indica soporte para Apple Metal y CPU SIMD, sin mencionar GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no confirmado; el runtime declarado es Apple Metal / CPU SIMD.
- Opciones de despliegue: SDK Chronos (`chronos-infer==0.6.16`) con `LLMSession.open(...)`; descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-4bit | no disponible (nombre indica 0.8B) | no disponible | no disponible | Hugging Face (8 descargas) | Adaptación 4-bit para runtime Chronos |
| Qwen/Qwen3.5-0.8B | no disponible en la información | no disponible | no disponible | Hugging Face (modelo base citado) | Pesos originales sin cuantizar |
| Otras alternativas de 0,8B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables |

## Limitaciones y advertencias

- La licencia no está declarada en la información proporcionada; no se puede confirmar el uso comercial.
- No hay model card técnica con arquitectura, contexto, idiomas ni datos de entrenamiento.
- El repositorio tiene 8 descargas y 0 likes, lo que indica una validación comunitaria muy baja.
- El alcance del recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir del nombre.
- El runtime Chronos 0.6.16 es específico y poco extendido; la portabilidad a otros motores de inferencia no está documentada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La dependencia de ficheros `.v9rk` para funciones de memoria implica que su omisión desactiva esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Aviso de atribución de pesos: NOTICE.md (referenciado en la model card, sin URL directa en la información)
- SDK Chronos: `chronos-infer==0.6.16` (instalable vía pip, sin URL de repositorio en la información)

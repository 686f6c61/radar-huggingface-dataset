# hoilai-ltd/Adhara2-0.3B

## Resumen

Adhara2-0.3B es un modelo de lenguaje causal experimental en chino e inglés desarrollado por HoiLai, con 363.373.680 parámetros (342.402.160 pesos "lentos" más 20.971.520 pesos rápidos en vivo, excluyendo el momento). Emplea código PyTorch propio, un tokenizador byte BPE de 32.768 tokens y pesos rápidos neuronales por capa de inspiración Titans, lo que permite tanto generación en modo solo lectura como aprendizaje supervisado privado en el propio dispositivo.

Su relevancia radica en que explora una arquitectura híbrida poco habitual: 20 capas Transformer con atención global cada cuarta capa y memoria dinámica de dos matrices (512 de entrada, 1.024 ocultas) que se actualiza en línea. La versión publicada incluye herramientas de entrenamiento continuo, exportación de pesos adaptados y evaluaciones reproducibles, aunque los resultados publicados muestran que la memoria rápida por sí sola no mejora la recuperación de hechos (36/72 aciertos, igual que sin memoria).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 20 capas, ancho 1.024, 16 cabezas de consulta, 4 cabezas KV, SwiGLU, atención global cada cuarta capa; memoria rápida Titans de dos matrices (512 de entrada, 1.024 ocultas) |
| Parametros totales | 363.373.680 (342.402.160 lentos + 20.971.520 pesos rápidos en vivo, excluyendo el momento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; ventana local de 4.096 |
| Tipos de cuantizacion | No disponible (pesos base en BF16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `soul.pt` (formato 4, BF16); no hay safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El modelo es un Transformer causal con 20 capas, ancho 1.024, 16 cabezas de consulta y 4 cabezas KV (GQA), activación SwiGLU y atención global intercalada cada cuarta capa. Sobre esta base se añade una memoria rápida de dos matrices de estilo Titans (512 de entrada, 1.024 ocultas) que se actualiza en línea y se exporta de forma independiente, lo que permite adaptar el modelo a un usuario concreto sin reentrenar los pesos lentos.

El registro original de entrenamiento indica 47.500 pasos, 3.112.960.000 presentaciones de tokens y 459 pares de preferencia con 2 épocas de preferencia, sobre datos mixtos de lenguaje, diálogo, razonamiento y datos sintéticos. El corpus completo no está disponible en el paquete publicado. Las evaluaciones incluidas son de "solo pesos": en un ranking de 36 pares opuestos, sin historial ni escritura se obtienen 36/72 aciertos (0/36 en ambos sentidos); con historial solo, 57/72 (21/36 en ambos sentidos); la memoria rápida sola no mejora esos números. En generación libre tras enseñanza explícita, la adaptación en línea con guardas alcanza 5/36 en preguntas originales y 1/36 en reformulaciones retenidas, frente a 0/36 en todas las condiciones sin adaptación. Una prueba aritmética con 9 actualizaciones y 72 ensayos retenidos se quedó en 0 respuestas exactas.

## Capacidades

- Generación de texto causal en chino e inglés con contexto de 4.096 tokens.
- Aprendizaje continuo en línea con pesos rápidos por capa, con guardas que validan cada actualización antes de aplicarla (34 de 36 actualizaciones pasaron la guarda en las pruebas publicadas).
- Exportación y recarga de pesos adaptados (`POST /api/save`) para uso personal privado.
- Modo de solo lectura para inferencia sin modificar el estado.
- Servidor HTTP integrado (`python -m neural.serve`) con interfaz de chat web en `http://127.0.0.1:8766/chat`.
- Presets de investigación Adhara2.5 incluidos en el código fuente (no en el checkpoint).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre memoria dinámica en LLM: el modelo permite reproducir los experimentos de recuperación de hechos y comparar el efecto de la memoria rápida frente al historial explícito, con protocolos y mediciones incluidos en el repositorio.
- Experimentos de aprendizaje continuo en el dispositivo: un desarrollador puede ejecutar `neural.serve` con `--online-update-every 4` para que el modelo incorpore correcciones del propietario y exportar los pesos resultantes a un directorio personal.
- Prototipado de asistentes personales privados: el flujo de exportación a `souls/personal` permite mantener adaptaciones locales sin enviar datos a un servicio externo, útil para entornos con requisitos de privacidad.
- Docencia y reproducción de resultados: los scripts de evaluación (`weight_only_audit.json`, `eval_recall.json`, `eval_lifetime.json`) sirven para que estudiantes verifiquen cómo se mide la fidelidad del checkpoint frente a la precisión de recuperación.
- Pruebas de infraestructura de inferencia en PyTorch puro: al no requerir vLLM ni llama.cpp, el modelo se puede desplegar en un contenedor Docker con PyTorch y usarse como banco de pruebas de servidores HTTP mínimos.
- Evaluación de tokenizadores byte BPE con marcadores estructurales: el vocabulario de 32.768 tokens y el tokenizador incluido permiten estudiar el comportamiento de modelos pequeños en chino e inglés con un presupuesto de parámetros reducido.

## Benchmarks y rendimiento

| Prueba | Condicion | Resultado |
|---|---|---|
| Ranking de candidatos, 36 pares opuestos, semilla 42 | Sin historial ni escritura | 36/72 correctos, 0/36 en ambos sentidos |
| Ranking de candidatos | Solo escrituras rápidas | 36/72 correctos, 0/36 en ambos sentidos |
| Ranking de candidatos | Solo historial | 57/72 correctos, 21/36 en ambos sentidos |
| Ranking de candidatos | Historial y escrituras | 57/72 correctos, 21/36 en ambos sentidos |
| Generacion libre voraz tras ensenanza explicita | Antes de ensenar | 0/36 originales, 0/36 reformulaciones |
| Generacion libre voraz tras ensenanza explicita | Solo escrituras rapidas | 0/36 originales, 0/36 reformulaciones |
| Generacion libre voraz tras ensenanza explicita | Con adaptacion en linea con guardas | 5/36 originales, 1/36 reformulaciones |
| Generacion libre voraz tras ensenanza explicita | Tras recargar la exportacion adaptada | 5/36 originales, 1/36 reformulaciones |
| Generacion libre voraz tras ensenanza explicita | Tras reiniciar la memoria rapida | 5/36 originales, 1/36 reformulaciones |
| Prueba aritmetica solo chat, 72 ensayos retenidos | 9 actualizaciones con guardas | 0 respuestas exactas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas se ejecutaron en FP32 sobre una RTX 3060 con límite voraz de 16 tokens y coincidencia exacta tras recortar espacios.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en BF16 para los 363 millones de parámetros, más el estado de la memoria rápida y las cachés KV; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; las pruebas publicadas se hicieron en una RTX 3060 en FP32.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja (RTX 3060, RTX 4060, e incluso GPUs integradas con suficiente memoria).
- Opciones de despliegue: servidor propio `python -m neural.serve` con PyTorch; Docker Space incluido en `deploy/hf_space/README.md`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `soul.pt` y el código son propietarios.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Adhara2-0.3B | 363 M (342 M lentos + 21 M rápidos) | 4.096 | Apache-2.0 | Hugging Face, PyTorch propio |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Hugging Face, safetensors, GGUF, vLLM, llama.cpp |
| SmolLM2-360M | 362 M | 8.192 | Apache-2.0 | Hugging Face, safetensors, GGUF, llama.cpp |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache-2.0 | Hugging Face, safetensors, GGUF, llama.cpp |

Adhara2-0.3B se distingue por su memoria rápida actualizable en línea y su soporte de aprendizaje continuo, ausente en los modelos comparables. A cambio, ofrece un contexto menor (4.096 frente a 8.192 o 32.768), solo dos idiomas y un formato de pesos propietario que limita el ecosistema de despliegue.

## Limitaciones y advertencias

- El modelo es experimental y de tamaño reducido; la propia model card advierte de que puede generar contenido incorrecto.
- La memoria rápida por sí sola no mejora la recuperación de hechos en las pruebas publicadas (36/72 frente a 36/72 sin memoria).
- La adaptación en línea con guardas solo alcanza 5/36 respuestas exactas en preguntas originales y 1/36 en reformulaciones; no hay evidencia de adquisición autónoma de habilidades amplias.
- La prueba aritmética con 9 actualizaciones mantuvo 0 respuestas exactas en 72 ensayos retenidos.
- El corpus de entrenamiento original no está disponible en el paquete publicado, por lo que no se puede auditar la composición de los datos.
- Los archivos de preferencia se retiraron de la release, pero su posible influencia sobre los pesos entrenados permanece.
- Solo se soportan chino e inglés; no hay cobertura multilingüe documentada.
- El formato `soul.pt` y el código PyTorch propietario impiden usar herramientas estándar como vLLM, llama.cpp u Ollama.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está validado para producción y las mediciones publicadas son de laboratorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoilai-ltd/Adhara2-0.3B
- Revisión original del bundle: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/tree/a1e835027c443836c61172f021994f42872a1ff9
- Repositorio fuente: https://github.com/umr-xiaomai/Adhara
- Documentación en chino: https://github.com/umr-xiaomai/Adhara/blob/main/README_ZH.md
- Mediciones de evaluación: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/blob/main/evaluation/weight_only_audit.json
- Protocolo de recuperación de memoria: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/blob/main/spec/memory_recall.md
- Especificación de aprendizaje continuo: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/blob/main/spec/continual_learning.md
- Docker Space: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/blob/main/deploy/hf_space/README.md
- Licencia: https://huggingface.co/hoilai-ltd/Adhara2-0.3B/blob/main/LICENSE

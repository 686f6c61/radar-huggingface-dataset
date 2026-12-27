# lockR/qwen3-tts-1.7b-ru-voice-v1

## Resumen

lockR/qwen3-tts-1.7b-ru-voice-v1 es un modelo de síntesis de voz (text-to-speech) en ruso, de un solo hablante, obtenido mediante ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base del equipo Qwen. El autor, lockR, ha aplicado actualizaciones de bajo rango fusionadas en las proyecciones de atención, ha añadido un embedding de hablante dedicado y una configuración CustomVoice, e incluye el tokenizador de voz necesario para la síntesis.

El modelo resuelve la generación de voz sintética en ruso con una voz personalizada concreta, empaquetada como un checkpoint listo para usar con la librería `qwen-tts`. Con 1.916.676.352 parámetros (aproximadamente 1,9 mil millones), un repositorio de 4,5 GB en formato safetensors y una arquitectura derivada del TTS de Qwen a 12 Hz, es relevante para desarrolladores que necesitan integrar voz en ruso en aplicaciones locales sin depender de servicios en la nube.

El modelo se publica con fines de síntesis de voz personalizada y el autor impone restricciones explícitas de uso ético: solo debe emplearse con el consentimiento del hablante, etiquetar el audio como sintético y no suplantar a personas ni presentar declaraciones sintetizadas como grabaciones auténticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de síntesis de voz basado en tokenizador de voz a 12 Hz, derivado de Qwen/Qwen3-TTS-12Hz-1.7B-Base); detalles internos de capas no disponibles |
| Parámetros totales | 1.916.676.352 (aproximadamente 1,9 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor menciona una exportación ONNX compacta para la demo web, sin detallar el esquema de cuantización) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible en la información proporcionada (el modelo base es Apache 2.0 según la model card) |
| Formato de pesos | safetensors; incluye tokenizador de voz y configuración; existe una exportación ONNX para la demo en navegador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-Base, un sistema de text-to-speech de Qwen que opera con un tokenizador de voz a 12 Hz. Sobre esa base, el autor ha realizado un ajuste fino con actualizaciones de bajo rango (LoRA) fusionadas en las proyecciones de atención, ha incorporado un embedding de hablante dedicado y ha definido una configuración CustomVoice que permite invocar la síntesis mediante `generate_custom_voice` con un identificador de hablante (`local_voice`).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se distribuyen grabaciones fuente, transcripciones ni ejemplos de entrenamiento: el repositorio contiene únicamente el modelo fusionado, el tokenizador, la configuración y la documentación. Las recetas de entrenamiento y exportación están publicadas en el repositorio de GitHub del autor. La inferencia se ha probado con `qwen-tts==0.1.1`, PyTorch 2.7.1 y precisión BF16 sobre CUDA.

## Capacidades

- Síntesis de voz en ruso de un solo hablante con voz personalizada (`speaker="local_voice"`).
- Generación de audio a partir de texto mediante `generate_custom_voice`, con control de parámetros de muestreo: temperatura (0,78 por defecto en el ejemplo), temperatura del subtalker (0,88), top-k (50), top-p (0,98), penalización de repetición (1,05) y `max_new_tokens` (250).
- Modo no streaming (`non_streaming_mode=True`) en el ejemplo de uso documentado.
- Incluye el tokenizador de voz necesario para la síntesis, por lo que no requiere componentes externos adicionales.
- Uso offline tras la descarga, sin necesidad de iniciar sesión en el Hub.
- Demo en navegador mediante una exportación ONNX compacta de la versión v1.
- No se documentan capacidades de clonación de voz arbitraria, tool calling, razonamiento multimodal ni otros idiomas distintos del ruso.

## Casos de uso

- Narración de contenidos en ruso: el modelo puede generar locuciones de párrafos cortos para audiolibros, boletines o vídeos, etiquetando el audio como sintético. El autor recomienda generar un párrafo corto cada vez y revisar pronunciación, pausas e entonación antes de publicar.
- Asistentes de voz locales en ruso: integración en aplicaciones de escritorio o servidores propios que necesiten respuestas habladas sin enviar texto a servicios en la nube, aprovechando que el modelo se descarga y ejecuta offline.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o para lectura de documentos en ruso, con una voz coherente de un solo hablante.
- Prototipado de interfaces conversacionales: generación de respuestas de voz para demos de chatbots o agentes en ruso, usando la demo ONNX en navegador para pruebas rápidas sin GPU.
- Producción de material formativo: locuciones para cursos, tutoriales o presentaciones internas en ruso, con revisión humana de la pronunciación y la entonación antes de su distribución.
- Investigación en TTS: punto de partida para experimentos de ajuste fino o evaluación de síntesis en ruso, dado que el autor publica las recetas de entrenamiento y exportación en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante ni comparativas con otros sistemas TTS).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,9 B de parámetros en BF16, el peso del modelo ocupa aproximadamente 3,8 GB, por lo que se necesita una GPU con al menos 4-6 GB de VRAM libre, más el overhead del tokenizador de voz y del runtime.
- GPU recomendadas: el autor solo indica que se ha probado en CUDA con BF16; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 6 GB o más de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: librería `qwen-tts` (versión 0.1.1 probada) con PyTorch 2.7.1 y `attn_implementation="sdpa"`; exportación ONNX para la demo en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lockR/qwen3-tts-1.7b-ru-voice-v1 | 1,9 B | Ruso | No disponible | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (según nombre) | Multilingüe (base) | No disponible | Apache 2.0 | Hugging Face |
| Otros TTS en ruso de tamaño similar | No disponible | Ruso | No disponible | No disponible | No disponible |

El modelo base de Qwen es la referencia directa: misma familia arquitectónica, licencia Apache 2.0 y capacidades multilingües, frente a la especialización en ruso y la voz personalizada de esta variante. No se dispone de datos de benchmarks que permitan comparar el rendimiento de ambas variantes.

## Limitaciones y advertencias

- Licencia no disponible en la información proporcionada: aunque el modelo base es Apache 2.0, no se confirma la licencia de esta variante, lo que supone un riesgo para uso comercial hasta que el autor la aclare.
- Restricciones éticas explícitas del autor: solo debe usarse con el consentimiento del hablante, el audio generado debe etiquetarse como sintético y queda prohibido suplantar a personas o presentar declaraciones sintetizadas como grabaciones auténticas.
- Idioma único: solo ruso; no se documenta soporte para otros idiomas.
- Un solo hablante: la voz está fijada al embedding `local_voice`; no hay clonación de voz arbitraria documentada.
- Calidad variable: el autor advierte de que distintas semillas aleatorias pueden producir resultados diferentes y recomienda revisar pronunciación, pausas e entonación antes de usar el audio.
- Generación por párrafos cortos: se recomienda generar un párrafo corto cada vez, lo que limita la síntesis de textos largos en una sola pasada.
- Sin datos de entrenamiento publicados: no se conocen la composición del dataset ni el número de tokens, lo que dificulta evaluar sesgos o cobertura lingüística.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta o entonación inadecuada en palabras poco frecuentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.
- No se documentan requisitos de contexto ni límites de longitud de texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lockR/qwen3-tts-1.7b-ru-voice-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Demo en navegador (ONNX): https://slog-webgpu.adored-pear-7171.chatgpt.site/
- Recetas de entrenamiento y exportación: https://github.com/L0ckR/voice-cloning

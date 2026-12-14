# ggml-org/phonon-31m-en-GGUF

## Resumen

phonon-31m-en-GGUF es la conversión a formato GGUF del modelo de síntesis de voz (text-to-speech) phonon-31m-en, desarrollado originalmente por gradium y empaquetado por ggml-org para su uso con llama.cpp. Se trata de un modelo de apenas 31 millones de parámetros (20.936.704 pesos según los metadatos del Hub) especializado en generar audio de voz en inglés a partir de texto, construido sobre la arquitectura Pocket TTS. El repositorio ocupa 0,2 GB e incluye cuantización, lo que lo hace extremadamente ligero para despliegue en local.

Su relevancia radica en que permite ejecutar TTS de forma local con un consumo de recursos mínimo, integrándose en el ecosistema llama.cpp mediante los comandos `llama-tts` y `llama serve` con el endpoint `/tts`. La conversión incluye la voz `default` del repositorio original y requiere un archivo mmproj adicional que contiene la cabeza de flujo (flow head) y el decodificador Mimi, ambos necesarios para la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (modelo TTS con flow head y decodificador Mimi) |
| Parámetros totales | 20.936.704 (aproximadamente 31M según el nombre) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF cuantizado (niveles concretos no disponibles) |
| Idiomas soportados | inglés (según el nombre del modelo y la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj adicional obligatorio) |

## Arquitectura y entrenamiento

phonon-31m-en se construye sobre Pocket TTS, un sistema de síntesis de voz que combina una cabeza de flujo (flow head) con el decodificador de audio Mimi. La conversión a GGUF separa estos componentes en dos archivos: los pesos principales y un mmproj que aloja tanto la flow head como el decodificador Mimi. Ambos archivos son obligatorios para la inferencia, según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card tampoco detalla innovaciones técnicas específicas más allá de la propia arquitectura Pocket TTS. El modelo base es gradium/phonon-31m-en y la conversión se ha generado automáticamente con la herramienta ggml-org/convert.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Selección de voz mediante el parámetro `--tts-voice`; esta conversión incluye únicamente la voz `default`.
- Ejecución desde terminal con `llama-tts` y salida a archivo WAV (`--output out.wav`).
- Servicio HTTP mediante `llama serve` con el endpoint `/tts`.
- Soporte para voces adicionales colocando archivos `voices/<name>.safetensors` del repositorio gradium/phonon-voices junto a los pesos antes de la conversión.
- No soporta clonación de voz (`--tts-speaker-file` no está disponible).
- No realiza normalización de texto: los números, fechas y símbolos deben escribirse como palabras.

## Casos de uso

- Generación de audiolibros y narración de contenido: el modelo puede convertir texto en audio WAV mediante `llama-tts`, adecuado para narraciones en inglés con la voz `default` y un consumo de recursos mínimo.
- Integración en asistentes de voz locales: el endpoint `/tts` de `llama serve` permite que aplicaciones cliente soliciten síntesis de voz bajo demanda sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: con solo 31M de parámetros y 0,2 GB de repositorio, es viable ejecutarlo en máquinas de desarrollo para probar flujos de voz antes de escalar a modelos mayores.
- Sistemas de accesibilidad: conversión de texto a audio para lectores de pantalla o avisos hablados en inglés, con despliegue embebido gracias al bajo peso del modelo.
- Generación de avisos y notificaciones habladas: en pipelines automatizados que produzcan mensajes en inglés (por ejemplo, alertas de monitorización), el modelo sintetiza el audio localmente sin latencia de red.
- Investigación en TTS y cuantización: como modelo pequeño y abierto (Apache 2.0), sirve de base para experimentar con cuantizaciones GGUF, comparar voces del repositorio phonon-voices o evaluar la calidad del decodificador Mimi.
- Pruebas de integración con llama.cpp: útil para validar builds que incluyan el PR 34439 y el flujo `llama-tts` en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con un modelo de aproximadamente 31M de parámetros y un repositorio de 0,2 GB; el dato exacto no está disponible.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna debería ser suficiente, aunque no hay confirmación en la documentación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del modelo (no confirmado explícitamente).
- Opciones de despliegue: llama.cpp (comandos `llama-tts` y `llama serve` con endpoint `/tts`); requiere un build de llama.cpp que incluya el PR https://github.com/ggml-org/llama.cpp/pull/34439.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es gradium/phonon-31m-en (mismo tamaño, licencia Apache 2.0, formato original no GGUF), pero no hay datos de rendimiento para comparar.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ggml-org/phonon-31m-en-GGUF | ~31M (20.936.704 pesos) | no disponible | Apache 2.0 | GGUF |
| gradium/phonon-31m-en | ~31M | no disponible | Apache 2.0 | no disponible |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicación de capacidades multilingües.
- No soporta clonación de voz: `--tts-speaker-file` no está disponible en esta conversión.
- El texto no se normaliza: números, fechas y símbolos deben escribirse como palabras para obtener una pronunciación correcta.
- Esta conversión solo incluye la voz `default`; para otras voces hay que añadir archivos `voices/<name>.safetensors` del repositorio gradium/phonon-voices antes de la conversión.
- Requiere un build de llama.cpp que incluya el PR 34439; versiones sin ese cambio no podrán cargar el modelo.
- El archivo mmproj (flow head y decodificador Mimi) es obligatorio junto con los pesos; no funciona con un único archivo.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; al ser un modelo TTS, el riesgo se centra en errores de pronunciación o prosodia más que en contenido factual.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggml-org/phonon-31m-en-GGUF
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Voces adicionales: https://huggingface.co/gradium/phonon-voices
- Herramienta de conversión: https://github.com/ggml-org/convert
- PR requerido de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34439

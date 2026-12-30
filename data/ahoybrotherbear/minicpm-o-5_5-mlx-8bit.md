# ahoybrotherbear/MiniCPM-o-5_5-MLX-8bit

## Resumen

MiniCPM-o 5.5 en cuantización MLX de 8 bits es una conversión comunitaria, realizada por ahoybrotherbear, del modelo omnicanal openbmb/MiniCPM-o-5_5 de OpenBMB, pensada para ejecutarse en Apple Silicon mediante mlx-vlm. El modelo original es un mixture of experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, con arquitectura any-to-any capaz de aceptar texto, imagen y audio y de producir texto y voz.

La conversión mantiene el modelo de lenguaje en 8 bits (grupos de 64) mientras conserva los módulos de visión, audición y síntesis de voz en 16 bits, como en el original. El repositorio ocupa 39,5 GB en disco. Su interés actual radica en que permite probar interacción omnicanal en tiempo real (conversación en vivo con interrupción, cámara y herramientas) en hardware de consumo de Apple, algo que normalmente requiere GPUs de datacenter.

Es una cuantización no oficial: el soporte de mlx-vlm para este modelo está en una rama y en una pull request no fusionada, por lo que la instalación exige clonar código en desarrollo y la validación se limita a pruebas manuales sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal any-to-any, con codificadores de visión y audio y decodificador de voz causal (causal HIFT) |
| Parámetros totales | 35B (modelo base); el repositorio no declara el recuento exacto tras la cuantización |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (grupos de 64) en el modelo de lenguaje; 16 bits en visión, audición y voz |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx / mlx-vlm |
| Librería | mlx (requiere rama específica de mlx-vlm, PR 3087) |
| Tamaño en disco | 39,5 GB |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de 35B parámetros totales con 3B activos por token, de tipo any-to-any: integra entrada de texto, imagen y audio, y salida de texto y voz. La generación de voz corre a cargo de un vocoder causal (causal HIFT) de OpenBMB, portado a MLX por el autor de la conversión, con un fichero de 83 MB (live/causal_hift.safetensors); en el primer arranque se descarga también el decodificador de voz, de unos 0,8 GB.

Esta ficha corresponde a una cuantización, no a un nuevo entrenamiento: no se han publicado datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible. La conversión cuantiza únicamente el modelo de lenguaje a 8 bits con tamaño de grupo 64 y deja los módulos de visión, audición y síntesis en 16 bits, criterio que prioriza la fidelidad de las modalidades sensoriales sobre el ahorro de memoria.

## Capacidades

- Generación de texto y razonamiento multilingüe limitado a inglés y chino.
- Comprensión de imágenes: descripción de escenas, lectura de carteles y texto en imagen, envío de primeros planos para letra pequeña.
- Comprensión de audio: transcripción de grabaciones y respuesta a preguntas habladas.
- Síntesis de voz (text-to-speech) con clonación de voz a partir de una grabación corta de referencia (ref_audio).
- Modo de conversación en vivo: escucha mientras habla, admite interrupciones, procesa un fotograma por segundo de cámara o pantalla y puede invocar herramientas durante la llamada.
- Soporte de tool calling con descripciones en formato OpenAI; incluye una herramienta de reloj de ejemplo.
- Reconocimiento de voz y respuesta hablada en una sola pasada (any-to-any).
- Ejecución local en Apple Silicon sin envío de datos a servidores en el modo de conversación en vivo.

## Casos de uso

- Asistente de conversación por voz en local: el modo live (live/page.py y live/talk.py) mantiene una llamada con interrupción, cámara y pantalla sobre un Mac, sin que el audio o la imagen salgan del equipo; adecuado para entornos con requisitos de privacidad.
- Transcripción de reuniones y notas de voz: procesa un fichero WAV y devuelve la transcripción literal con mlx_vlm.generate --audio, útil para pipelines de documentación en inglés o chino.
- Accesibilidad visual: descripción de imágenes y lectura de carteles o etiquetas mediante --image, con envío de primeros planos para texto pequeño; encaja en aplicaciones de asistencia para personas con baja visión.
- Agente con herramientas durante una llamada: el modelo puede invocar funciones (reloj, clima, búsqueda web) a mitad de conversación y continuar hablando, lo que permite asistentes telefónicos que consultan datos en tiempo real.
- Atención al cliente con voz clonada: genera respuestas habladas con una voz de referencia autorizada (--voice o ref_audio_path) para probar interfaces telefónicas en inglés o chino.
- Asistente de escritorio con contexto de pantalla: captura un fotograma por segundo de la pantalla y responde por voz mientras el usuario trabaja, con la limitación de que el rendimiento se degrada en llamadas largas.
- Evaluación e investigación de modelos omnicanal: sirve como banco de pruebas para comparar cuantizaciones de 4 y 8 bits del mismo modelo base en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark y que las comprobaciones fueron manuales en un M3 Ultra (unos 43 GB de memoria con voz, aproximadamente 90 tokens por segundo) con preguntas de texto, una imagen con un cartel, una pregunta hablada, dos grabaciones con imagen y una respuesta hablada transcrita después.

Los únicos datos de latencia publicados corresponden a la versión de 4 bits en un M3 Ultra en modo de conversación en vivo: 0,15 s de trabajo al inicio y 0,24 s tras diez minutos escuchando, con unos 0,4 s adicionales mientras habla; el envío de pantalla o imagen fija con primeros planos añade unos 0,25 s. Para la versión de 8 bits el autor señala que no la ha probado en modo live.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; el autor recomienda empezar por la versión de 4 bits para conversación en tiempo real.
- Memoria: aproximadamente 43 GB de memoria unificada con la síntesis de voz activada, medidos en un M3 Ultra con esta misma cuantización de 8 bits.
- GPU recomendadas: Apple M3 Ultra; no hay datos de funcionamiento en GPUs NVIDIA, AMD ni en Mac con menos memoria.
- No cabe en GPUs de consumo con 16-24 GB (RTX 4090, etc.) por el tamaño, de 39,5 GB en disco y unos 43 GB en memoria; el modelo está empaquetado para MLX, no para CUDA.
- Despliegue: mlx-vlm (rama minicpm-o-5.5-live de BurntToastGPT y PR 3087 de Neywa-Labs), más mlx-audio >= 0.4.8, sounddevice y soundfile; el modo live se sirve en http://localhost:8842 sobre Chrome. Para formato GGUF con conversación en vivo existe llama.cpp-omni de OpenBMB.
- Latencia y throughput: 90 tokens por segundo aproximados en M3 Ultra (8 bits, texto); en 4 bits, 0,15-0,24 s de trabajo por segundo de audio escuchado y unos 0,4 s extra mientras habla.
- La interfaz de conversación en vivo añade carga al GPU y puede entrecortarse si otros programas compiten por él.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 MLX 8 bits (esta ficha) | 35B MoE, 3B activos | no disponible | texto, imagen, audio, voz | Apache-2.0 | Hugging Face, MLX (rama en desarrollo) |
| MiniCPM-o 5.5 MLX 4 bits (ahoybrotherbear) | 35B MoE, 3B activos | no disponible | texto, imagen, audio, voz | Apache-2.0 | Hugging Face, MLX; probado en vivo en M3 Ultra |
| MiniCPM-o 5.5 original (openbmb) | 35B MoE, 3B activos | no disponible | texto, imagen, audio, voz | Apache-2.0 | Hugging Face, pesos originales |
| MiniCPM-o 5.5 GGUF (openbmb) | 35B MoE, 3B activos | no disponible | texto, imagen, audio, voz | Apache-2.0 | Hugging Face, llama.cpp-omni |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Es una cuantización comunitaria no oficial; el autor no garantiza paridad con el modelo original y no se han ejecutado benchmarks.
- Requiere una rama no publicada de mlx-vlm (PR 3087 sin fusionar) y otra rama para el modo en vivo; el código puede cambiar sin aviso.
- El modo de conversación en vivo con esta versión de 8 bits no ha sido probado por el autor; se recomienda la de 4 bits para tiempo real.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La clonación de voz exige usar únicamente voces para las que se tenga permiso; el modelo puede replicar voces de referencia.
- La latencia crece a lo largo de una llamada con cámara activada y el modelo puede interrumpirse a sí mismo con altavoces (se recomienda auriculares).
- Riesgo de alucinación y de invocaciones de herramientas no solicitadas: el autor observa que a veces consulta el reloj sin pedirlo.
- No se dispone de información sobre longitud de contexto, sesgos ni evaluación de seguridad del modelo base.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero la responsabilidad del model card recae en OpenBMB y del script de cuantización en el autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Versión de 4 bits: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Organización OpenBMB: https://huggingface.co/openbmb
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Pull request de soporte: https://github.com/Neywa-Labs/mlx-vlm/pull/3087
- Rama de conversación en vivo: https://github.com/BurntToastGPT/mlx-vlm/tree/minicpm-o-5.5-live
- llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni

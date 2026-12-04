# Kaffeesee/Trendyol-TTS-GGUF

## Resumen

Trendyol-TTS-GGUF es una conversión a formato GGUF de cuantización Q8_0 del modelo Trendyol/Trendyol-TTS, un ajuste fino en turco del modelo de síntesis de voz VoxCPM2 de OpenBMB. El modelo lo publica el usuario Kaffeesee y está pensado para su uso con audio.cpp, el runtime de inferencia de audio que da soporte a la familia de modelos VoxCPM2. No se ha reentrenado ni modificado ningún peso: tanto el `model.safetensors` original como el VAE de audio (`audiovae.pth`) se han convertido con el conversor propio de audio.cpp en su versión 0.9.5.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar un modelo TTS turco-inglés en entornos donde el formato GGUF y audio.cpp son la opción preferente, reduciendo la fricción de despliegue respecto al repositorio original en safetensors. Por otro, documenta las condiciones de licencia de una conversión derivada de un modelo con doble capa de licencia (MIT declarada por Trendyol, Apache 2.0 del VoxCPM2 subyacente) y con la advertencia explícita de que el modelo base se describe como prototipo de investigación.

El repositorio ocupa 3,0 GB y contiene un único archivo GGUF de 2.955.003.008 bytes. El pipeline declarado es text-to-speech y los idiomas indicados en las etiquetas son turco (tr) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (familia de modelo TTS de OpenBMB), ajuste fino con LoRA de Trendyol sobre la base; VAE de audio propio (`audiovae.pth`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | MIT (declarada por Trendyol); el modelo base VoxCPM2 es Apache 2.0 |
| Formato de pesos | GGUF (`trendyol-tts-q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de VoxCPM2 más allá de que se trata de un modelo de text-to-speech con un VAE de audio asociado (`audiovae.pth`) y de que Trendyol-TTS se construye fusionando un adaptador LoRA entrenado por Trendyol sobre la base VoxCPM2 de OpenBMB. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de conversión: los pesos originales en safetensors y el VAE se han transformado a GGUF Q8_0 mediante el conversor de audio.cpp v0.9.5, sin reentrenamiento ni alteración de los tensores. El resultado es un único archivo de 2.955.003.008 bytes con SHA-256 `856767bb5ea4caa7a18d2581f23cd4fba264202efb24d55d81a78488a7f319f0`, lo que permite verificar la integridad de la descarga.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada, en el pipeline declarado por el repositorio.
- Soporte de dos idiomas: turco e inglés, según las etiquetas del modelo.
- Compatibilidad con el runtime audio.cpp, que implementa la familia VoxCPM2.
- Conversión de pesos verificable mediante hash SHA-256 publicado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio de entrada.
- No se documenta modo de pensamiento ni etiquetas think.
- No se documentan capacidades de clonación de voz, control de prosodia o emoción; no disponible.

## Casos de uso

- Locución de contenidos en turco para medios digitales: el modelo permite generar audio narrado a partir de guiones de texto, aprovechando el ajuste específico en turco de Trendyol sobre VoxCPM2.
- Atención al cliente con respuestas de voz: integrado en un pipeline de audio.cpp, puede sintetizar respuestas de un chatbot en turco o inglés para canales telefónicos o asistentes virtuales.
- Accesibilidad y lectura de textos: conversión de artículos, documentación o avisos a voz para usuarios con discapacidad visual, en entornos donde se prefiera un runtime GGUF ligero.
- Prototipado rápido de productos de voz: al ser un único archivo GGUF de ~3 GB, facilita pruebas de concepto en máquinas de desarrollo sin necesidad de gestionar safetensors y VAE por separado.
- Generación de audiolibros o pódcast en turco: síntesis por lotes de capítulos o episodios a partir de texto, con la salvedad de que el modelo base se declara prototipo de investigación.
- Evaluación comparativa de TTS en entornos de investigación: sirve como referencia cuantizada de VoxCPM2 en turco para experimentos de calidad de síntesis, latencia y naturalidad.
- Despliegue en entornos con requisitos de formato: equipos que ya utilizan audio.cpp para otros modelos de audio pueden incorporar este TTS sin cambiar de stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 2,955 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime; una estimación razonable es de 3,5 a 4,5 GB de VRAM para el modelo y el VAE en Q8_0, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo con 6-8 GB de VRAM o más.
- ¿Cabe en GPU de consumo? Probablemente sí en modelos con 8 GB o más (RTX 3060, RTX 4060, RTX 4070), aunque no se confirma oficialmente.
- Opciones de despliegue: audio.cpp (runtime objetivo declarado, versión del conversor 0.9.5). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Trendyol-TTS-GGUF (esta ficha) | no disponible | no disponible | tr, en | MIT (base Apache 2.0) | GGUF Q8_0 | Hugging Face, 563 descargas |
| Trendyol/Trendyol-TTS (original) | no disponible | no disponible | tr, en | MIT | safetensors + `audiovae.pth` | Hugging Face |
| openbmb/VoxCPM2 (base) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con otras alternativas TTS. La comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo base Trendyol-TTS se describe como prototipo de investigación; no se garantiza su robustez en producción.
- La licencia es MIT según Trendyol, pero el repositorio original no incluye un archivo de licencia separado y su model card pide comprobar también los términos de openbmb/VoxCPM2 (Apache 2.0). Conviene revisar ambas licencias antes de un uso comercial.
- No se documentan sesgos conocidos, pero al ser un ajuste fino en turco e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación o de artefactos de audio: no documentado; en TTS, la calidad depende de la entrada de texto y de la prosodia, y no se han publicado métricas objetivas.
- Solo se ofrece cuantización Q8_0; no hay variantes Q4, Q5 ni FP16 en este repositorio.
- El runtime soportado es audio.cpp; no se documenta compatibilidad con otros motores de inferencia.
- El repositorio tiene 0 likes y 563 descargas, lo que sugiere una validación comunitaria limitada.
- No se especifican limitaciones de longitud de contexto ni de duración máxima del audio generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaffeesee/Trendyol-TTS-GGUF
- Modelo base Trendyol/Trendyol-TTS: https://huggingface.co/Trendyol/Trendyol-TTS
- Modelo base de OpenBMB VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp

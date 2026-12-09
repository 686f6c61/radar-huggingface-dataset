# mehmetolmez/chatterbox-multilingual-v3-mlx-fp16

## Resumen

Chatterbox Multilingual v3 MLX fp16 es una conversión a medio precisión (fp16) del modelo de síntesis de voz Chatterbox Multilingual v3 de Resemble AI, empaquetada específicamente para inferencia en dispositivos Apple Silicon (iOS, iPadOS y macOS) mediante la librería `mlx-audio` y el runtime `speech-swift` / `ChatterboxTTS`. El autor de la conversión es el usuario de Hugging Face mehmetolmez, mientras que los pesos originales y la licencia MIT pertenecen a Resemble AI. El modelo resuelve el problema de ejecutar síntesis de voz multilingüe con clonación de voz en hardware de consumo Apple sin depender de GPUs dedicadas ni de servicios en la nube.

Se trata de un modelo TTS de aproximadamente 643 millones de parámetros (según los safetensors reales del repositorio, 643.332.015), distribuidos en varios componentes: un codificador de voz (VE), el módulo T3 de generación de tokens acústicos y el decodificador S3Gen con bloques conformer. El repositorio ocupa 1,4 GB en total y emplea formato safetensors en fp16, lo que reduce el peso respecto a la versión original en precisión completa y lo hace viable en dispositivos con memoria unificada limitada.

Su relevancia actual radica en que cubre 23 idiomas (incluido el español) con capacidad de clonación de voz zero-shot, bajo licencia MIT, y está optimizado para el stack MLX de Apple, una alternativa creciente a PyTorch para inferencia local en Mac, iPhone e iPad. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con encoder de voz (VE), módulo T3 (generación de tokens acústicos) y decodificador S3Gen con bloques conformer; conversión MLX |
| Parametros totales | 643.332.015 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (única precisión incluida en este repositorio) |
| Idiomas soportados | tr, en, ar, da, de, el, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, zh (23 idiomas) |
| Licencia | MIT (Copyright 2025 Resemble AI) |
| Formato de pesos | safetensors (model.safetensors 1,29 GB fp16; conformer.safetensors 68,3 MB); requiere S3TokenizerV2 aparte |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Chatterbox de Resemble AI, compuesta por un encoder de voz (VE) que extrae representaciones del audio de referencia para la clonación, un módulo T3 que genera tokens acústicos a partir del texto y la referencia de voz, y un decodificador S3Gen que convierte esos tokens en waveform de audio. La conversión MLX reorganiza estos componentes en dos ficheros safetensors: `model.safetensors` (1,29 GB) que combina VE, T3 v3 y S3Gen en fp16, y `conformer.safetensors` (68,3 MB) con los bloques conformer del encoder de flujo de S3Gen. Adicionalmente se incluyen `config.json`, `tokenizer.json` y `Cangjie5_TC.json`, y en tiempo de ejecución se descarga por separado el tokenizador `mlx-community/S3TokenizerV2` (Apache-2.0).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card tampoco documenta innovaciones técnicas específicas más allá de la propia conversión a MLX fp16 y la integración con el runtime `speech-swift` / `ChatterboxTTS` para inferencia en dispositivo. Toda la información de entrenamiento del modelo original queda fuera del alcance de esta ficha.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 23 idiomas, incluido el español.
- Clonación de voz zero-shot: el encoder de voz (VE) permite condicionar la generación con una muestra de audio de referencia.
- Generación de audio en formato waveform a partir de texto y referencia de voz.
- Inferencia en dispositivo en Apple Silicon (iOS, iPadOS, macOS) mediante MLX.
- Soporte de medio precisión (fp16) para reducir huella de memoria.
- Integración con la librería `mlx-audio` y el runtime `speech-swift` / `ChatterboxTTS`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de contenido en aplicaciones iOS/iPadOS: integrar el modelo vía `speech-swift` para narrar artículos, libros o notificaciones con voz natural en el propio dispositivo, sin enviar texto a servidores externos.
- Accesibilidad en macOS: generar voz sintética para usuarios con discapacidad visual o del habla, con la ventaja de que la clonación permite preservar una voz personalizada.
- Asistentes de voz locales en Mac: alimentar un asistente de escritorio que responda en español u otros idiomas soportados sin depender de la nube, reduciendo latencia y preservando privacidad.
- Doblaje y localización de contenido: producir pistas de voz en varios de los 23 idiomas soportados a partir de un mismo texto, útil para prototipos de audiolibros o vídeos.
- Pruebas de voz en desarrollo de apps: generar muestras de voz sintética para tests de interfaz de usuario y QA en simuladores iOS sin coste de API.
- Prototipado de clonación de voz: experimentar con voces personalizadas en entornos controlados (por ejemplo, avatares o personajes de ficción) aprovechando el encoder de voz y la licencia MIT.
- Investigación en TTS sobre Apple Silicon: usar la conversión MLX como referencia para comparar rendimiento de inferencia local frente a implementaciones PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 1,4 GB y los pesos principales están en fp16 (1,29 GB + 68,3 MB), por lo que se necesita al menos ~1,5 GB de memoria unificada libre, más el overhead del runtime y del tokenizador S3TokenizerV2 descargado aparte.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada; el modelo está pensado para iOS, iPadOS y macOS, no para GPUs NVIDIA.
- Cabe en dispositivos de consumo Apple: sí, en iPhone/iPad y Mac con suficiente memoria unificada; no se especifica el mínimo exacto de RAM del dispositivo.
- Opciones de despliegue: `mlx-audio`, `speech-swift` / `ChatterboxTTS`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLMs, no aplicables directamente a este TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Chatterbox Multilingual v3 MLX fp16 (este) | 643.332.015 | 23 | MIT | safetensors fp16, MLX / speech-swift | Hugging Face, 0 descargas |
| ResembleAI/chatterbox (original) | no disponible en la informacion | no disponible en la informacion | MIT | pesos originales (PyTorch) | Hugging Face |
| mlx-community/chatterbox-multilingual-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | MLX | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Conversión no validada por la comunidad: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia pública de calidad o estabilidad.
- Solo se ofrece fp16; no hay variantes cuantizadas a 8 o 4 bits en este repositorio, lo que limita el ajuste fino de memoria.
- Dependencia externa: requiere descargar `mlx-community/S3TokenizerV2` (Apache-2.0) en tiempo de ejecución, lo que añade un paso de configuración y una dependencia de red.
- Plataforma restringida: diseñado exclusivamente para Apple Silicon vía MLX; no funciona en GPUs NVIDIA ni en CPU x86 sin conversión adicional.
- Riesgo de uso indebido de clonación de voz: la capacidad de clonación zero-shot puede emplearse para suplantación; es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- Sesgos y alucinaciones acústicas: no se documentan sesgos conocidos ni tasas de error; al ser un modelo TTS, los fallos se manifiestan como artefactos o prosodia incorrecta, no como alucinaciones de texto.
- Idiomas: aunque se listan 23, no se especifica la calidad relativa por idioma; el español está incluido pero sin métricas publicadas.
- Licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright de Resemble AI.
- No se documentan limitaciones de longitud de texto de entrada ni de duración de la referencia de voz.

## Enlaces

- Hugging Face: https://huggingface.co/mehmetolmez/chatterbox-multilingual-v3-mlx-fp16
- Modelo base original: https://huggingface.co/ResembleAI/chatterbox
- Conversión MLX de referencia: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
- Tokenizador requerido: https://huggingface.co/mlx-community/S3TokenizerV2

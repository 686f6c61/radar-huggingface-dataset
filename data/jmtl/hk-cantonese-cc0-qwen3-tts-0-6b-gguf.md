# jmtl/hk-cantonese-cc0-qwen3-tts-0.6B-GGUF

## Resumen

hk-cantonese-cc0-qwen3-tts-0.6B-GGUF es la conversión a formato GGUF del modelo de síntesis de voz hk-cantonese-cc0 0.6B, un ajuste fino de Qwen3-TTS 12Hz 0.6B especializado en cantónés de Hong Kong. Lo publica el usuario jmtl bajo licencia Apache 2.0 y está pensado para ejecutarse en el runtime C++ qwen3-tts.cpp sin dependencias de Python ni PyTorch. Se trata de una versión pre-release (v0.0.1) de la línea de 0.6B, orientada a dispositivos donde el modelo hermano de 1.7B resulta demasiado pesado.

El modelo parte de `Qwen/Qwen3-TTS-12Hz-0.6B-Base` y ha sido sometido a un ajuste fino completo sobre una única voz femenina de Hong Kong, la `hk_voice_343` (id de hablante 3000). El resultado es un TTS de un solo hablante con tokenizador de audio a 12 Hz, distribuido en dos ficheros GGUF cuantizados en q8_0. El repositorio ocupa 1,4 GB y acumula 652 descargas desde su publicación a finales de noviembre de 2026.

La relevancia de esta ficha radica en su naturaleza explícitamente provisional: el autor advierte de que el modelo todavía no supera el control de calidad que sí pasan las versiones de 1.7B, con más pérdidas de finales de frase, aproximadamente el doble de tasa de error de caracteres, pasajes fuertes más silenciosos y frases finales cortas que a veces se alargan. Es, por tanto, una opción de compromiso para entornos con recursos limitados, no un sustituto del modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech, tokenizador de audio a 12 Hz) |
| Parametros totales | 905.788.672 (~0,9B, etiquetado como 0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: talker y codec) |
| Modelo base | jmtl/hk-cantonese-cc0-qwen3-tts-0.6B y Qwen/Qwen3-TTS-Tokenizer-12Hz |
| Hablante | hk_voice_343 (id 3000), voz femenina única |
| Version | v0.0.1 (pre-release) |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del base Qwen3-TTS 12Hz 0.6B, que emplea un tokenizador de audio a 12 Hz para representar la señal de voz. El entrenamiento se realizó con el trainer del repositorio qwen3-tts-cantonese-recipe sobre una tarjeta gráfica de 12 GB, usando AdamW en 8 bits, bf16 con redondeo estocástico y embedding de texto congelado. Posteriormente se aplicó la misma fase de hablante y el mismo proceso de "bake" (fijado de la voz) que en las versiones de 1.7B.

La conversión a GGUF está pensada para el runtime qwen3-tts.cpp, que permite inferencia en C++ puro sin Python ni PyTorch. La distribución se separa en dos artefactos: el modelo "talker" (generador de tokens de audio) y el modelo "codec" (tokenizador de 12 Hz), ambos cuantizados en q8_0. El autor indica que un perfil de 0.6B de un solo comando todavía no está integrado en la receta (issue #33 del repositorio), por lo que el flujo de reproducción requiere invocar el CLI con ambos ficheros y el identificador de hablante.

## Capacidades

- Síntesis de voz (text-to-speech) en cantonés de Hong Kong a partir de texto escrito.
- Soporte de chino (zh) además del cantonés (yue), según los metadatos del modelo.
- Voz femenina única predefinida (`hk_voice_343`), sin clonación ni selección de hablante.
- Generación determinista mediante semilla (`--seed`), lo que permite reproducir muestras idénticas.
- Ejecución sin Python ni PyTorch mediante qwen3-tts.cpp, y también mediante la librería ggtts (C y Android).
- Salida en formatos de audio WAV y FLAC según la herramienta empleada.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los LLM: es exclusivamente un modelo de voz.

## Casos de uso

- Lectura de contenido en cantonés en dispositivos de gama baja: el modelo cabe en el presupuesto de memoria de un móvil o una placa embebida donde el 1.7B no entra, y genera audio con el runtime C++ sin dependencias pesadas.
- Integración en aplicaciones Android mediante ggtts: la librería incluye bindings para Android, de modo que puede incorporarse a una app nativa para leer notificaciones o textos de interfaz en cantonés.
- Sistemas de accesibilidad sin conexión: al ejecutarse en local y sin Python, permite convertir texto a voz en entornos aislados o con conectividad limitada, manteniendo la privacidad del contenido.
- Pruebas y prototipado de pipelines TTS: sirve como banco de pruebas barato para validar la cadena talker + codec antes de desplegar el modelo de 1.7B en producción.
- Generación de avisos y locuciones cortas: el autor recomienda trocear el texto por puntuación en fragmentos de hasta 45 caracteres, lo que encaja con anuncios breves, mensajes de sistema o prompts de voz.
- Investigación sobre TTS de bajos recursos: al ser un ajuste fino reproducible con una GPU de 12 GB y una receta pública, resulta útil para estudiar el efecto del tamaño del modelo en la calidad de la síntesis en lenguas de bajos recursos como el cantonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente aporta comparaciones cualitativas frente al modelo de 1.7B: aproximadamente el doble de tasa de error de caracteres, más pérdidas de finales de frase, pasajes fuertes más silenciosos y alargamiento ocasional de frases finales cortas. Las muestras de audio comparativas están en la carpeta `samples/` del repositorio principal.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 1,4 GB en q8_0; la inferencia en CPU no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; el autor documenta el entrenamiento en una tarjeta de 12 GB, pero la inferencia está pensada para CPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque el runtime objetivo es CPU (qwen3-tts.cpp y ggtts).
- Opciones de despliegue: qwen3-tts.cpp (commit `16bb5afcd06311031c72a8488f8d59660dc2fb46`), CLI `qwen3-tts-cli`, y ggtts con `ggtts-render` (C y Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hk-cantonese-cc0 0.6B (este) | ~0,9B | no disponible | Pre-release; no supera el control de calidad | apache-2.0 | GGUF en HF |
| hk-cantonese-cc0 1.7B | no disponible | no disponible | Supera el control de calidad (v0.0.5) | apache-2.0 | Pesos completos y GGUF en HF |
| Qwen3-TTS-12Hz-0.6B-Base | 0.6B | no disponible | Base sin ajuste a cantonés | no disponible | HF |

El modelo de 1.7B del mismo autor es la alternativa directa cuando el presupuesto de memoria lo permite; el base de Qwen sirve como referencia de partida antes del ajuste fino.

## Limitaciones y advertencias

- Versión pre-release (v0.0.1): no supera el control de calidad de las versiones de 1.7B.
- Tasa de error de caracteres aproximadamente el doble que el modelo de 1.7B.
- Pérdida de finales de frase más frecuente y alargamiento ocasional de frases finales cortas.
- Pasajes fuertes reproducidos a menor volumen del esperado.
- Un solo hablante fijo (`hk_voice_343`); no hay clonación ni selección de voz.
- El texto debe trocearse por puntuación en fragmentos de hasta 45 caracteres para obtener resultados estables.
- Idiomas limitados a cantonés y chino; no se documenta soporte de otras lenguas.
- Riesgo de sesgos y alucinaciones acústicas propio de un ajuste fino sobre una única voz y un corpus limitado; no se detallan en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero la calidad actual desaconseja producción sin evaluación previa.
- Un perfil de reproducción de un solo comando para 0.6B aún no está en la receta (issue #33).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-0.6B-GGUF
- Pesos completos 0.6B: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-0.6B
- GGUF 1.7B: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo 1.7B: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Runtime qwen3-tts.cpp: https://github.com/Danmoreng/qwen3-tts.cpp
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Librería ggtts: https://github.com/dandelion-love/ggtts
- Issue del perfil 0.6B: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe/issues/33
- Muestras de audio: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-0.6B/tree/main/samples
- Paper referenciado (arXiv:2601.15621): https://arxiv.org/abs/2601.15621

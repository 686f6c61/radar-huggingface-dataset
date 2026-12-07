# Micklavin/qwen3-tts-1.7b-anglophile-voiceclone-v2-mlx-8bit

## Resumen

Anglophile VoiceClone v2 (MLX 8-bit) es una conversión y fusión de un adaptador LoRA de clonación de voz sobre Qwen3-TTS, el modelo de síntesis de voz de Alibaba Qwen. El autor, Mick Lavin (Micklavin), ha integrado el adaptador `qwen3-tts-1.7b-anglophile-voiceclone-v2` en el modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` y lo ha convertido al formato MLX cuantizado a 8 bits, pensado para ejecución eficiente en hardware Apple Silicon.

El modelo resuelve el problema de la clonación de voz con acento anglófilo (inglés británico) sobre una base TTS de 1.700 millones de parámetros con tokenizador de audio a 12 Hz. Con 1.928.677.440 parámetros reales en safetensors y un repositorio de 3,1 GB, es un modelo de tamaño medio que cabe en memoria unificada de equipos de sobremesa y portátiles Apple.

Es relevante ahora porque demuestra el flujo completo de adaptación de un TTS open source: LoRA sobre un modelo base Apache-2.0, fusión, cuantización y conversión a un runtime alternativo (MLX), con licencia ShareAlike que obliga a mantener la atribución. No hay descargas ni likes registrados, lo que indica que es un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de sintesis de voz, tokenizador de audio a 12 Hz) |
| Parametros totales | 1.928.677.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afín, group size 64 |
| Idiomas soportados | no disponible (la model card no los enumera; el adaptador se orienta a ingles britanico) |
| Licencia | CC BY-SA 4.0 (derivado del adaptador; el modelo base es Apache-2.0) |
| Formato de pesos | safetensors en formato MLX (8-bit) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS-12Hz-1.7B-Base, un sistema de texto a voz de Qwen que emplea un tokenizador de audio con frecuencia de 12 Hz. Sobre esta base se ha entrenado un adaptador LoRA para clonación de voz con acento anglófilo. El adaptador se ha fusionado con los pesos base y el resultado se ha cuantizado a 8 bits con esquema afín y group size 64, y se ha convertido al formato MLX para su ejecución en Apple Silicon.

Los datos de entrenamiento del adaptador, según la atribución de la model card, proceden de CSTR VCTK 0.92, OpenSLR 83 y Mozilla Common Voice. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El repositorio incluye `respellings.json`, una lista de reescrituras fonéticas que debe aplicarse al texto de entrada antes de la síntesis.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Clonación de voz: el adaptador está entrenado para reproducir una voz de referencia con acento anglófilo.
- Control de pronunciación mediante la lista de respellings (`respellings.json`), que se aplica al texto antes de la síntesis.
- Ejecución en MLX, lo que permite inferencia en hardware Apple Silicon.
- Capacidades multilingües: no disponibles según la información proporcionada.
- Soporte de tool calling, agentes, visión o audio de entrada: no disponible.

## Casos de uso

- Generación de audiolibros y narración en inglés británico: el modelo sintetiza texto largo con una voz clonada consistente, adecuado para contenido editorial donde se requiere un acento concreto.
- Doblaje y localización de vídeo: permite generar pistas de voz en inglés británico para material ya producido, manteniendo la identidad de la voz del hablante original cuando se cuenta con su consentimiento.
- Asistentes de voz en aplicaciones macOS/iOS: al ejecutarse en MLX, puede integrarse en apps nativas de Apple Silicon para respuestas habladas en local, sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz sintética realista para pruebas de UX pueden desplegar el modelo en un Mac y validar flujos multi-turno.
- Accesibilidad: conversión de texto a voz personalizada para usuarios que prefieren una voz concreta, con la posibilidad de clonar una voz autorizada.
- Investigación en clonación de voz: sirve como punto de partida para estudiar técnicas de LoRA, fusión de adaptadores y cuantización en pipelines TTS.
- Contenido educativo y pódcast: generación de locuciones en inglés británico para materiales formativos, con control de pronunciación mediante respellings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,1 GB en 8 bits; la inferencia requiere al menos esa cantidad de memoria más el overhead del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4), dado que el formato es MLX. No es compatible directamente con CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o superior, aunque se recomienda 16 GB para margen.
- Opciones de despliegue: MLX (librería `mlx`), con la herramienta `mlx-lm`/`mlx-audio` según corresponda; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Anglophile VoiceClone v2 (MLX 8-bit) | 1,93 B | no disponible | CC BY-SA 4.0 | MLX safetensors 8-bit | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (aprox.) | no disponible | Apache-2.0 | safetensors | Hugging Face (Qwen) |
| Adaptador LoRA Anglophile VoiceClone v2 | no disponible | no disponible | CC BY-SA 4.0 | safetensors (adaptador) | Hugging Face (Micklavin) |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con CSTR VCTK, OpenSLR 83 y Common Voice, puede heredar sesgos de acento y género de esas fuentes.
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos de audio; la lista de respellings mitiga parcialmente este riesgo.
- Limitaciones de contexto e idioma: no se especifican; el adaptador está orientado al inglés británico y no se garantiza calidad en otros idiomas.
- Restricciones de licencia: CC BY-SA 4.0 obliga a mantener `LICENSE` y `ATTRIBUTION.md` en cualquier copia, distribución o exhibición, y las obras derivadas deben compartirse bajo la misma licencia. El audio generado no queda cubierto por la licencia, pero la clonación requiere consentimiento del hablante.
- Caveat para producción: es un artefacto de nicho sin descargas ni validación comunitaria; conviene verificar la integridad de los pesos (hashes sha256 indicados en la model card) y probar el checklist del adaptador antes de desplegar.
- Compatibilidad: el formato MLX limita su uso a hardware Apple Silicon; para otros entornos sería necesaria una reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micklavin/qwen3-tts-1.7b-anglophile-voiceclone-v2-mlx-8bit
- Adaptador LoRA: https://huggingface.co/Micklavin/qwen3-tts-1.7b-anglophile-voiceclone-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- CSTR VCTK 0.92: no disponible
- OpenSLR 83: no disponible
- Mozilla Common Voice: no disponible

# HaochenLuo/pitch-rope-qwen2.5-omni-7b

## Resumen

Pitch-RoPE es un adaptador ligero sobre Qwen2.5-Omni-7B que incorpora una rama lateral de codificación posicional rotacional basada en frecuencia logarítmica para mejorar el razonamiento musical en modelos de audio-lenguaje. Lo desarrollan Haochen Luo y Qi Liu, y se publica junto al artículo *Hearing Notes, Missing Melodies: Why Frontier Audio Models Need Relational Pitch Geometry* (arXiv:2612.25128).

El problema que aborda es la dificultad de los modelos de audio frontera para razonar sobre geometría relacional de tono: intervalos entre notas, armonía o acordes que comparten los mismos intervalos por pares (mayor frente a menor). Pitch-RoPE rota la atención por frecuencia logarítmica de modo que un cambio de tono se convierte en una rotación y los intervalos se preservan, añadiendo además un bispectro cromático de tercer orden y un conmutador que decide si una pregunta requiere tono relativo, absoluto o ninguno. La rama lateral no añade tokens de contexto.

El repositorio contiene únicamente los pesos del adaptador (LoRA del modelo de lenguaje, rama de fusión y cabeza de saliencia congelada); el modelo base Qwen2.5-Omni-7B debe descargarse por separado. Es relevante porque demuestra mejoras sustanciales en tareas de tono con muy pocos parámetros adicionales y sin degradar el reconocimiento de voz ni los benchmarks generales de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre Qwen2.5-Omni-7B (modelo multimodal audio-texto de Qwen) con rama lateral Pitch-RoPE |
| Parametros totales | No disponible (el adaptador LoRA usa r = 16, alpha = 32; la rama de fusión y el conmutador suman unos 36M parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Omni-7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el uso del modelo base se rige por la licencia de Qwen2.5-Omni-7B) |
| Formato de pesos | safetensors (LoRA), `fusion.pt`, `salience_head.pt`, `fusion_config.json` |

## Arquitectura y entrenamiento

Pitch-RoPE se implementa como una rama lateral ligera acoplada a Qwen2.5-Omni-7B. La rama rota la atención según frecuencia logarítmica, de forma que un cambio de tono equivale a una rotación y los intervalos entre notas permanecen invariantes. Un bispectro cromático de tercer orden permite distinguir acordes con los mismos intervalos por pares, como mayor y menor. Un pequeño conmutador que lee solo la pregunta decide si esta requiere tono relativo, tono absoluto o ninguno. La rama no añade tokens de contexto al modelo base.

El adaptador LoRA del modelo de lenguaje usa r = 16 y alpha = 32. La rama de fusión y el conmutador suman aproximadamente 36M parámetros. El entrenamiento emplea unos 49.000 ítems sintéticos de tono generados con cuatro osciladores (seno, diente de sierra, cuadrada y vocales cantadas) en el rango MIDI 43-79, mezclados con un 30% de reproducción de voz y audio ambiental (LibriSpeech, AISHELL-1, Clotho, Magpie spoken QA), decontaminados frente a todos los conjuntos de evaluación. No se usaron grabaciones musicales reales. La cabecera frontal de tono se entrenó con notas individuales del split de entrenamiento de NSynth. El repositorio contiene la semilla 0 de tres semillas de entrenamiento.

## Capacidades

- Respuesta a preguntas sobre tono, intervalos, melodía y acordes a partir de audio.
- Razonamiento de tono relativo (intervalos entre notas) y de tono absoluto.
- Distinción de armonía (acordes mayor frente a menor) mediante el bispectro cromático.
- Conmutador que decide el tipo de razonamiento de tono requerido según la pregunta.
- Capacidades heredadas de Qwen2.5-Omni-7B: procesamiento de audio y texto, reconocimiento de voz y benchmarks generales de audio preservados según el artículo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de intervalos musicales en producción: el modelo nombra el intervalo entre dos notas en el 92,2% de los 240 ítems de PitchBench respondidos solo desde audio, lo que lo hace adecuado para herramientas de entrenamiento auditivo o corrección de ejercicios de intervalos.
- Detección de acordes mayor/menor: el bispectro cromático separa acordes con los mismos intervalos por pares (83,1% en cuerdas reales de guitarra en MusicListenBench), útil en aplicaciones de análisis armónico automatizado.
- Transcripción de melodías de guitarra real: alcanza 82,9% en melodías reales de guitarra en MusicListenBench, adecuado para sistemas de anotación musical asistida.
- Evaluación de modelos de audio: como referencia de investigación para medir la geometría de tono relacional de otros modelos de audio-lenguaje.
- Asistencia a la composición: responder preguntas sobre intervalos y armonía de un clip dado para validar progresiones antes de la producción.
- Análisis de audio con voz y entorno: al entrenarse con un 30% de reproducción de voz y audio ambiental, puede operar en escenarios mixtos donde el clip contiene voz y música.
- Investigación sobre codificación posicional: la rama Pitch-RoPE sirve como componente reutilizable para estudiar rotaciones de atención basadas en frecuencia en modelos de audio.

## Benchmarks y rendimiento

Medias de tres semillas sobre Qwen2.5-Omni-7B, según el artículo:

| Benchmark | Fine-tuning con los mismos datos | Pitch-RoPE |
|---|---|---|
| PitchBench, 12 tareas de tono relativo y armonía | 36,3 | 51,9 |
| PitchBench, armonía | 23,2 | 53,5 |
| MusicListenBench, melodías reales de guitarra | 56,9 | 82,9 |
| MusicListenBench, acordes reales de guitarra | 56,4 | 83,1 |

En los mismos 240 ítems de PitchBench, respondidos solo desde audio y sin herramientas, Pitch-RoPE nombra el intervalo entre dos notas el 92,2% de las veces, frente al 13,3% de GPT-6.3 Astra. El reconocimiento de voz y los benchmarks generales de audio se preservan según el artículo (tablas completas en el paper).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0,3 GB, pero requiere cargar el modelo base Qwen2.5-Omni-7B completo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la librería `pitch_rope` del proyecto (carga mediante `load_run` y `Paths`), no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tono | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pitch-RoPE (Qwen2.5-Omni-7B) | Adaptador sobre 7B + ~36M | No disponible | PitchBench 51,9; intervalo 92,2% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-Omni-7B con fine-tuning de los mismos datos | 7B | No disponible | PitchBench 36,3; armonía 23,2 | Licencia de Qwen2.5-Omni-7B | Hugging Face |
| Qwen2.5-Omni-7B base | 7B | No disponible | No disponible | Licencia de Qwen2.5-Omni-7B | Hugging Face |
| GPT-6.3 Astra | No disponible | No disponible | Intervalo 13,3% | Propietaria | API |

## Limitaciones y advertencias

- El modelo responde preguntas sobre tono, intervalos, melodía y acordes; no fue entrenado para generación musical, transcripción de piezas largas ni letras.
- El entrenamiento de tareas de tono usa datos sintéticos de cuatro osciladores, sin grabaciones musicales reales; el rendimiento en repertorios reales fuera de los conjuntos evaluados no está documentado.
- El repositorio contiene solo el adaptador y la rama de fusión; es obligatorio descargar Qwen2.5-Omni-7B por separado y usar el código del proyecto para la inferencia.
- El uso del modelo base está sujeto a la licencia de Qwen2.5-Omni-7B, distinta de la Apache 2.0 del adaptador.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Los resultados publicados corresponden a la semilla 0 de tres semillas de entrenamiento; las medias de tres semillas están reportadas en el artículo.
- El número de descargas y likes del repositorio es 0, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/HaochenLuo/pitch-rope-qwen2.5-omni-7b
- Artículo: https://arxiv.org/abs/2612.25128
- Página del proyecto: https://haochen-luo.github.io/pitch-rope/
- Código: https://github.com/Haochen-Luo/pitch-rope
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B

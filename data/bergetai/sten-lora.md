# bergetai/sten-lora

## Resumen

Sten-lora es un adaptador LoRA para el modelo de síntesis de voz openbmb/VoxCPM2, desarrollado por Berget AI. Su propósito es corregir la pronunciación y la prosodia del sueco, un idioma que el modelo base, entrenado mayoritariamente con otros idiomas, no reproduce de forma natural. El adaptador se ha afinado sobre un audiolibro sueco narrado profesionalmente de aproximadamente 7,5 horas, con 5.139 pares de (fragmento de audio, transcripción) de un único hablante.

La relevancia de este adaptador es doble. Por un lado, cierra una brecha concreta de calidad en TTS sueco: según la model card, el modelo base se evaluó frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper en sueco y ninguno producía habla natural. Por otro, sirve como ejemplo reproducible de ajuste fino de un modelo de difusión autorregresiva sin tokenizador sobre hardware AMD (MI300X con ROCm), con notas de entrenamiento detalladas.

El adaptador no convierte al modelo base en multilingüe: incorpora el timbre del narrador y la prosodia sueca para una única voz. Se distribuye con licencia Apache 2.0 y la librería voxcpm, y su uso previsto es la generación de voz en sueco con esa identidad concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre VoxCPM2, modelo de difusión autorregresiva sin tokenizador (enable_lm + enable_dit) |
| Parametros totales | Modelo base de 2B; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; max_len por defecto de 4096 en generación |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos LoRA en el repositorio junto con lora_config.json (estructura anidada); formato exacto no disponible |
| Frecuencia de muestreo de salida | La del modelo base (sample_rate del tts_model); fuente de entrenamiento a 24 kHz remuestreada a 16 kHz para el codificador AudioVAE |
| Hardware de entrenamiento | 1× AMD MI300X (ROCm 7.2), fp32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VoxCPM2, un modelo de 2B de difusión autorregresiva sin tokenizador. El ajuste fino emplea LoRA con rango 16 y alpha 32, activando tanto el módulo de lenguaje (enable_lm) como el módulo de difusión (enable_dit). El entrenamiento se realizó en fp32 con learning rate 1e-4, batch 1 con acumulación de gradiente 4, durante 4.000 pasos (aproximadamente 3,3 épocas) sobre una única AMD MI300X con ROCm 7.2.

Los datos proceden de un audiolibro sueco narrado profesionalmente: 5.139 segmentos de 2 a 15 segundos (4.883 de entrenamiento y 256 de validación), con transcripciones obtenidas por alineamiento forzado mediante KBLab/kb-whisper-large. El audio fuente a 24 kHz se remuestreó a la tasa del codificador AudioVAE (16 kHz). La model card documenta además notas específicas de ROCm: emparejar torch y torchaudio de la misma versión del índice ROCm, forzar fp32 porque la mezcla bf16/fp32 falla en el forward, y usar `--config_path` con YAML de argbind en el script de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en sueco con prosodia natural: erre alveolar, acentuación sueca y estrés de palabras compuestas.
- Clonación de voz implícita: el adaptador incorpora el timbre del narrador del audiolibro.
- Generación condicionada por texto con parámetros de inferencia ajustables (cfg_value, inference_timesteps).
- Ejecución en CUDA, CPU y MPS (Apple Silicon), según el ejemplo de uso de la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo TTS.
- No añade capacidades multilingües; el alcance es exclusivamente el sueco.
- No dispone de modo thinking, visión ni audio de entrada más allá del condicionamiento propio del TTS.

## Casos de uso

- Audiolibros en sueco: el adaptador se entrenó con narración de audiolibro, por lo que es adecuado para sintetizar textos largos por frases, manteniendo pausas naturales si se respetan los saltos de línea a nivel de oración.
- Locución de contenidos editoriales y corporativos en sueco: permite generar voces consistentes para vídeos, pódcast o material formativo con una identidad de voz estable.
- Accesibilidad y lectura de textos: conversión de documentos suecos a audio para usuarios con discapacidad visual, con pronunciación correcta de compuestos.
- Prototipado de asistentes de voz en sueco: integración en pipelines de TTS para probar experiencias conversacionales antes de invertir en grabaciones profesionales.
- Doblaje y previsualización de material audiovisual: generación rápida de pistas de voz en sueco para maquetas y revisiones internas.
- Investigación en TTS y ajuste fino: referencia reproducible de LoRA sobre un modelo de difusión autorregresiva, con receta de entrenamiento y notas de ROCm documentadas.
- Evaluación comparativa de TTS sueco: útil como línea base afinada frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS o Piper en pruebas de naturalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación cualitativa del modelo base frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper en sueco, sin cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base es de 2B parámetros y el adaptador LoRA añade una sobrecarga reducida, pero no se publican cifras.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una AMD MI300X con ROCm 7.2; la inferencia de ejemplo admite CUDA, CPU y MPS.
- GPU de consumo: no se confirma compatibilidad ni requisitos mínimos; el ejemplo de la model card usa `device="mps"` y menciona cuda/cpu como alternativas.
- Opciones de despliegue: librería voxcpm (`VoxCPM.from_pretrained` con `lora_config` y `lora_weights_path`), Python 3.12 y torch ≥ 2.5; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `inference_timesteps=10` y `cfg_value=2.0`, sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sten-lora (este adaptador) | Base 2B + LoRA | No disponible | Sueco | Apache 2.0 | Afinado para prosodia sueca y una voz concreta |
| Zonos 3 Mini | No disponible | No disponible | No disponible | No disponible | Evaluado en sueco sin habla natural según la model card |
| KugelAudio | No disponible | No disponible | No disponible | No disponible | Evaluado en sueco sin habla natural según la model card |
| Qwen3-TTS | No disponible | No disponible | No disponible | No disponible | Evaluado en sueco sin habla natural según la model card |
| Piper | No disponible | No disponible | No disponible | No disponible | Evaluado en sueco sin habla natural según la model card |

No se dispone de datos técnicos detallados de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Los números deben escribirse con letras en el texto de entrada ("fyrtiotre" en lugar de "43") para una pronunciación correcta.
- Los saltos de línea a nivel de oración producen pausas naturales; un formato deficiente del texto degrada el resultado.
- Para textos largos hay que aumentar `max_len` (por defecto 4096) o sintetizar frase por frase.
- El adaptador incorpora el timbre del narrador; no debe usarse para generar voz que suplante a esa persona, según la propia model card.
- No convierte el modelo base en multilingüe: solo cubre el sueco.
- Riesgo de alucinación acústica y de artefactos en entradas fuera de distribución no documentado.
- Sesgos: al entrenarse con un único hablante y un único dominio (audiolibro), la naturalidad fuera de ese registro puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones éticas sobre suplantación de identidad deben respetarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del adaptador.
- La configuración de LoRA requiere leer `lora_config.json` anidado bajo la clave `lora_config`, un detalle que puede provocar errores de carga si se ignora.

## Enlaces

- Hugging Face: https://huggingface.co/bergetai/sten-lora
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Blog de Berget AI con la evaluación completa: no disponible (enlace no incluido en la información proporcionada)
- Repositorio de la librería voxcpm: no disponible
- KBLab/kb-whisper-large (transcripción): https://huggingface.co/KBLab/kb-whisper-large

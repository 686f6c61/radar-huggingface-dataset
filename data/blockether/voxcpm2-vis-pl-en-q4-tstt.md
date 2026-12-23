# Blockether/VoxCPM2-Vis-PL-EN-Q4-TSTT

## Resumen

VoxCPM2-Vis-PL-EN-Q4-TSTT es un checkpoint de texto a voz (TTS) derivado del modelo openbmb/VoxCPM2, publicado por el usuario Blockether. Se trata de una adaptación mediante LoRA (rango 4 sobre las proyecciones de valor, alpha 8) entrenada para producir una voz sintética de barítono compartida en polaco e inglés, con salida de audio mono a 48 kHz. El checkpoint empaqueta los pesos fusionados y cuantizados a Q4 en un formato propietario denominado TSTT (1.308 MiB), pensado para ejecutarse con un runner nativo en Metal sobre Apple Silicon, sin necesidad de servidor Python ni de MLX.

La relevancia de esta ficha es limitada: el propio autor indica que el candidato no ha superado la cualificación de release, que el LoRA no ha completado la evaluación completa de 2.000 prompts y que los resultados disponibles provienen de una muestra pequeña (80 prompts, tres semillas emparejadas). La arquitectura original de VoxCPM2 se preserva sin destilación, y el entrenamiento se realizó exclusivamente con datos sintéticos generados por el modelo profesor y filtrados con Whisper y Parakeet.

El modelo está orientado a experimentación con TTS multilingüe (pl/en) en hardware Apple, no a despliegue en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (arquitectura original preservada, sin destilacion); adaptacion LoRA rango 4 sobre proyecciones de valor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (formato TSTT empaquetado); adaptador LoRA en safetensors para base BF16 |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TSTT (VOX2.tstt, 1.308 MiB), safetensors (lora_weights.safetensors) |
| Frecuencia de muestreo de salida | 48 kHz mono |
| Tamano del repositorio | 1.4 GB |
| Modelo base | openbmb/VoxCPM2 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El checkpoint mantiene la arquitectura VoxCPM2 original y aplica una actualización LoRA de rango 4 con alpha 8 sobre las proyecciones de valor, entrenada durante dos épocas con AdamW y una tasa de aprendizaje máxima de 0.0001. La base congelada se ejecutó en BF16 y las actualizaciones del adaptador en FP32 se fusionaron en las proyecciones base antes de recuantizar a Q4. El tokenizador, la referencia de voz sintética y el códec AudioVAE permanecen sin cambios. No se aplicó destilación.

El entrenamiento utilizó únicamente datos sintéticos: el modelo profesor generó una continuación por prompt, y Whisper y Parakeet filtraron 240 clips sintéticos, de los que se retuvieron 91 por idioma para equilibrar el conjunto (aproximadamente seis minutos totales). No se aportaron grabaciones humanas. Los textos de entrenamiento incluyen nombres e inflexiones polacas. El autor advierte que los errores del profesor pueden propagarse mediante este proceso de autoentrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en polaco e inglés con una voz sintética de barítono compartida entre ambos idiomas.
- Salida de audio mono a 48 kHz.
- Inferencia nativa en Apple Silicon mediante el runner Metal incluido en el paquete (sin servidor Python ni MLX).
- Adaptador LoRA independiente incluido para reentrenamiento sobre la base BF16 (no debe aplicarse dos veces).
- Incluye 2.000 prompts de evaluación y 182 secuencias latentes sintéticas de referencia con manifiesto de selección.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Evaluación experimental de TTS multilingüe en Apple Silicon: el checkpoint permite probar síntesis pl/en con un runner Metal nativo sin montar infraestructura Python, útil para prototipos de voz en macOS.
- Generación de audio sintético para pruebas de pipelines de ASR: los 2.000 prompts y las secuencias latentes de referencia permiten generar material controlado para validar reconocedores Whisper o Parakeet.
- Investigación sobre autoentrenamiento con datos sintéticos: el paquete incluye el código de captura, filtrado y entrenamiento LoRA, lo que permite reproducir el proceso y estudiar la propagación de errores del profesor.
- Estudio de adaptación LoRA de bajo rango en modelos TTS: la configuración (rango 4, alpha 8, dos épocas) y los scripts de exportación sirven como referencia para experimentos de ajuste eficiente.
- Desarrollo de voces sintéticas para contenido en polaco e inglés: el barítono compartido puede emplearse en demos y prototipos, siempre que se verifique el audio crítico y se divulgue su naturaleza sintética.
- Benchmarking de calidad TTS con evaluaciones emparejadas: el repositorio incluye benchmark.json con matrices de errores por grupo y ASR antes y después de fusionar el adaptador, reutilizable como plantilla metodológica.

## Benchmarks y rendimiento

El autor publica errores de palabra sobre los mismos recuentos de referencia antes y después de fusionar el adaptador, en el runner nativo, con 80 prompts y tres semillas emparejadas por prompt (48 casos de desarrollo con errores conocidos y 32 nuevos):

| Idioma | Reconocedor | Original | Candidato |
|---|---|---:|---:|
| Polaco | Whisper | 46/714 | 28/714 |
| Polaco | Parakeet | 83/714 | 67/714 |
| Ingles | Whisper | 18/585 | 12/585 |
| Ingles | Parakeet | 18/585 | 18/585 |

En las 10 frases de control inglesas más antiguas, con tres semillas, los errores de Whisper aumentaron de 2 a 5 y los de Parakeet de 4 a 6. El autor advierte que el test sobrerrepresenta ejemplos difíciles, que las semillas repetidas comparten texto y que estos resultados no permiten establecer WER global, naturalidad ni identidad de hablante.

## Requisitos de hardware

- Checkpoint TSTT de 1.308 MiB cuantizado a Q4; el repositorio completo ocupa 1.4 GB.
- Requiere Apple Silicon (Mac) con Xcode command line tools, Python 3.12 y el runner Metal incluido en vis-vox.tar.gz.
- No se documenta soporte para GPU NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI; el runner nativo Metal es el único camino de inferencia descrito.
- El adaptador LoRA independiente está pensado para la base BF16 y el entrenamiento se ejecutó en dispositivo MPS con VOXCPM_MPS_DTYPE=bfloat16.
- La primera ejecución de ASR descarga Whisper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Blockether/VoxCPM2-Vis-PL-EN-Q4-TSTT | no disponible | no disponible | pl, en | Apache 2.0 | TSTT (Metal, Apple Silicon) |
| openbmb/VoxCPM2 (base) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | BF16 (base del LoRA) |
| Alternativas TTS multilingues de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El candidato no ha superado la cualificación de release según el propio autor; debe revisarse el audio crítico frente al texto fuente.
- Saludos en inglés como "Hi, Karol" pueden comenzar con habla corrupta o perder palabras según la semilla.
- Los nombres difíciles siguen siendo poco fiables en ambos idiomas.
- El entrenamiento es totalmente sintético; los errores del profesor pueden propagarse.
- La evaluación se basa en 80 prompts con semillas emparejadas y sobrerrepresenta ejemplos difíciles; no establece WER global, naturalidad ni identidad de hablante.
- Las transcripciones automáticas no miden timbre.
- El LoRA no ha completado la ejecución completa de los 2.000 prompts de evaluación.
- El bundle TSTT requiere el runner Metal correspondiente en Apple Silicon y verificación previa de SHA256SUMS; no hay soporte documentado para otras plataformas.
- El adaptador LoRA no debe aplicarse dos veces; para reentrenar debe mantenerse separado.
- Uso prohibido para suplantación de identidad, fraude o desinformación; debe divulgarse que el audio es sintético.
- Restricciones comerciales: la licencia es Apache 2.0, pero el autor remite a LICENSE y NOTICE del repositorio para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Blockether/VoxCPM2-Vis-PL-EN-Q4-TSTT
- Repositorio fuente (commit fijado): https://github.com/Blockether/vis-vox/tree/ed8974e022604a5277e6c78bccbc4615a182c0f2
- Modelo base: https://huggingface.co/openbmb/VoxCPM2

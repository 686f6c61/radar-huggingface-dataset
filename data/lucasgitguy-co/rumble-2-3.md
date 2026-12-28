# Lucasgitguy-co/Rumble-2.3

## Resumen

Rumble-2.3 es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario Lucasgitguy-co, obtenido al fusionar un LoRA de galés y suajili sobre el modelo base Reson8/Rumble-2-Flash (etiquetado como qwen3_asr en el Hub). El modelo tiene 508.631.552 parámetros y un repositorio de 1,0 GB en formato safetensors, bajo licencia Apache 2.0.

El objetivo declarado es mejorar la transcripción en galés y suajili sin degradar el resto de idiomas del modelo original. Según la propia model card, la compuerta de calidad (release gate) **falla**: el WER en galés baja a 33,39 en FLEURS, el mejor resultado de la familia Rumble en ese idioma, pero el suajili empeora respecto a Rumble-2.1 (30,80 frente a 26,63) y cuatro idiomas no objetivo presentan un deterioro pequeño pero estadísticamente significativo.

Es relevante principalmente como ejemplo de ajuste fino con LoRA escalado en fusión y conjuntos de replay para contener el olvido catastrófico, además de por su entrenamiento íntegro en un Apple M4 de 16 GB con MPS y la disponibilidad de exportaciones GGUF, ONNX y OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica la etiqueta qwen3_asr y el pipeline automatic-speech-recognition; no se detalla la arquitectura interna) |
| Parametros totales | 508.631.552 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe una variante GGUF publicada, pero no se listan niveles concretos (Q4_K_M, etc.) |
| Idiomas soportados | Galés (cy) y suajili (sw) declarados en metadatos; la model card evalua además arabe, aleman, griego, ingles, espanol, frances, holandes, hindi, turco, sueco, indonesio, ruso, japones, coreano, chino y tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tambien GGUF, ONNX y OpenVINO |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Lo que sí se documenta es el procedimiento de ajuste: se parte de Reson8/Rumble-2-Flash y se fusiona un único LoRA de galés y suajili a la mitad de su fuerza, de modo que los pesos resultantes son base + 0,5 × LoRA. El LoRA se entrenó con datos de FLEURS y Common Voice 17.0 para esos dos idiomas (15.000 clips por idioma en Common Voice, frente al único shard usado en Rumble-2.2) y con un conjunto de "replay" formado por 100 clips de validación de FLEURS en 20 idiomas, etiquetados por el propio modelo original e incluidos tres veces cada uno (12 % de las filas), con el fin de que el modelo reproduzca sus transcripciones previas en idiomas no objetivo.

Las diferencias respecto a Rumble-2.2 son explícitas: se elimina la destilación de 13 idiomas desde Cohere Transcribe (que no aportó mejoras), los checkpoints se seleccionan únicamente con galés y suajili bajo una guarda que exige que seis idiomas con deriva previa (hindi, turco, sueco, indonesio, árabe y griego) mantengan su error total dentro del 3 % del modelo original, y se reduce la escala del LoRA en la fusión porque a fuerza completa todos los checkpoints incumplían la guarda (entre un 26 % y un 28 % por encima). Todo el entrenamiento se realizó en un MacBook de 16 GB con Apple M4 y MPS, en lugar de en una GPU en la nube. No se menciona RLHF, DPO ni ninguna innovación de decodificación.

## Capacidades

- Reconocimiento automático del habla en galés y suajili como objetivo principal del ajuste, con transcripción de audio a texto.
- Transcripción en más de una veintena de idiomas heredados del modelo base, verificada en la model card para árabe, alemán, griego, inglés, español, francés, neerlandés, hindi, turco, sueco, indonesio, ruso, japonés, coreano, chino y tailandés.
- Admite la indicación explícita del idioma en la decodificación (las evaluaciones se realizaron con "language given" y decodificación greedy en float16).
- Soporte de decodificación greedy en float16 sobre MPS según la configuración de evaluación descrita.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo, modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de audio en galés: es la mejor opción medida de la familia Rumble para este idioma, con 33,39 WER en FLEURS y 34,05 en Common Voice, por delante de Rumble-2.1 y 2.2.
- Procesamiento de archivos de audio en suajili donde la calidad esté por debajo de lo exigible y se pueda asumir un WER de en torno al 30 %: por ejemplo, generación de borradores para revisión humana en tareas de anotación o archivística.
- Transcripción multilingüe mixta en inglés y español: el modelo mantiene 5,05 WER en inglés y 4,28 en español, dentro del ruido estadístico respecto al base, lo que permite usarlo como transcriptor genérico cuando el reto principal es el galés.
- Despliegue en entorno local sin GPU dedicada: el tamaño de 508 millones de parámetros y las exportaciones GGUF, ONNX y OpenVINO permiten ejecución en CPU y en equipos con chip Apple.
- Integración en pipelines de subtitulado y accesibilidad: el formato GGUF y ONNX facilita su incorporación a infraestructuras de inferencia ya existentes con llama.cpp o runtime ONNX, siempre con revisión posterior en los idiomas de bajo rendimiento.
- Investigación sobre ajuste fino con LoRA escalado y replay: los pesos fusionados a escala 0,5 y las métricas por idioma sirven como caso de estudio reproducible para medir olvido catastrófico y deriva entre checkpoints.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. El WER en galés y suajili se calcula sobre los conjuntos de test completos de FLEURS; el resto de idiomas usa una muestra fija de 300 clips (semilla 2101). Todas las métricas figuran con verification = false y con la etiqueta "WER, release gate FAILED". La configuración de inferencia es MPS, float16, decodificación greedy y con idioma indicado. Los intervalos son bootstrap emparejado de 2.000 remuestras.

| Idioma | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | Rumble-2.3 | 2.3 menos referencia, IC 95 % (puntos) |
|---|---:|---:|---:|---:|---:|---|
| Galés | 1021 | 44,09 | 38,23 | 36,39 | 33,39 | -5,67 a -4,00 frente a Rumble-2.1 |
| Suajili | 487 | 65,84 | 26,63 | 28,39 | 30,80 | +3,09 a +5,23 frente a Rumble-2.1 |
| Árabe | 300 | 18,68 | n/d | 20,42 | 18,91 | -0,41 a +0,85 frente al base |
| Alemán | 300 | 5,22 | n/d | 5,57 | 5,37 | -0,17 a +0,48 frente al base |
| Griego | 300 | 11,28 | n/d | 12,78 | 12,00 | +0,10 a +1,35 frente al base |
| Inglés | 300 | 5,51 | n/d | 5,07 | 5,05 | -1,13 a +0,03 frente al base |
| Español | 300 | 4,29 | n/d | 4,37 | 4,28 | -0,30 a +0,28 frente al base |

Datos adicionales declarados en el texto: WER de 34,05 en Common Voice para galés (frente a 38,34 en Rumble-2.2) y deterioro de 0,3 a 0,8 puntos en cuatro idiomas no objetivo (griego, italiano, ruso e hindi), con todo el intervalo del 95 % por encima de cero. Para comparar, el autor cita cohere-transcribe-2x2-nano con 28,2 y 16,9 en los mismos clips de FLEURS de galés y suajili, y 28,5 y 23,8 en Common Voice.

## Requisitos de hardware

- Huella en memoria: con 508.631.552 parámetros, en float16 se estiman aproximadamente 1,0 GB de pesos (16 bits por parámetro); en cuantizaciones GGUF de 8 bits rondaría los 0,5 GB y en 4 bits alrededor de 0,25 GB, sin contar el codificador de audio ni el margen de contexto.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente para float16.
- GPU de consumo: cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o RTX 4090 y en Apple Silicon; el propio autor entrenó y evaluó en un Apple M4 con 16 GB de memoria unificada usando MPS.
- Opciones de despliegue: transformers (librería declarada), llama.cpp o cualquier runtime GGUF, runtime ONNX, OpenVINO y despliegue en CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Galés (FLEURS WER) | Suajili (FLEURS WER) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Rumble-2.3 | 508,6 M | no disponible | 33,39 | 30,80 | Apache 2.0 | Hugging Face |
| Rumble-2.1 | no disponible | no disponible | 38,23 | 26,63 | no disponible | Hugging Face |
| Rumble-2.2 | no disponible | no disponible | 36,39 | 28,39 | no disponible | Hugging Face |
| Reson8/Rumble-2-Flash | no disponible | no disponible | 44,09 | 65,84 | no disponible | Hugging Face |
| cohere-transcribe-2x2-nano | no disponible | no disponible | 28,20 | 16,90 | no disponible | Hugging Face |

Según la model card, la mejor opción medida es Rumble-2.3 para galés, Rumble-2.1 para suajili en FLEURS de habla leída y Rumble-2.2 para suajili en Common Voice. Para cualquier otro idioma recomienda Reson8/Rumble-2-Flash.

## Limitaciones y advertencias

- La compuerta de calidad del propio autor está marcada como fallida en todas las métricas publicadas; ninguna de las cifras está verificada.
- El suajili empeora de forma estadísticamente significativa frente a Rumble-2.1: entre +3,09 y +5,23 puntos de WER.
- Existe deriva en idiomas no objetivo: griego, italiano, ruso e hindi pierden entre 0,3 y 0,8 puntos, y el intervalo del 95 % queda por completo por encima de cero en esos casos.
- En el resto de idiomas evaluados, el rendimiento está dentro del ruido o ligeramente por debajo del modelo base, por lo que el modelo no aporta ventajas fuera de galés.
- Existe una alternativa publicada por el mismo autor, cohere-transcribe-2x2-nano, con mejor WER tanto en galés como en suajili.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero son habituales en modelos ASR de entrenamiento limitado en idiomas de bajos recursos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de licencia, sin garantías del autor.
- El modelo base Reson8/Rumble-2-Flash no declara su licencia en la información disponible; conviene comprobar la compatibilidad antes de un uso comercial.
- No se especifican arquitectura, longitud de contexto, cuantizaciones concretas ni datos de RLHF, lo que dificulta auditar el modelo para producción.

## Enlaces

- [Modelo en Hugging Face: Lucasgitguy-co/Rumble-2.3](https://huggingface.co/Lucasgitguy-co/Rumble-2.3)
- [Modelo base: Reson8/Rumble-2-Flash](https://huggingface.co/Reson8/Rumble-2-Flash)
- [Rumble-2.1](https://huggingface.co/Lucasgitguy-co/Rumble-2.1)
- [Rumble-2.2](https://huggingface.co/Lucasgitguy-co/Rumble-2.2)
- [Exportación GGUF de Rumble-2.3](https://huggingface.co/Lucasgitguy-co/Rumble-2.3-GGUF)
- [Exportación ONNX de Rumble-2.3](https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX)
- [Exportación OpenVINO de Rumble-2.3](https://huggingface.co/Lucasgitguy-co/Rumble-2.3-OpenVINO)
- [cohere-transcribe-2x2-nano](https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano)
- [Repositorio de código en GitHub](https://github.com/Gitguy268/rumble)
- [Dataset google/fleurs](https://huggingface.co/datasets/google/fleurs)
- [Dataset fixie-ai/common_voice_17_0](https://huggingface.co/datasets/fixie-ai/common_voice_17_0)

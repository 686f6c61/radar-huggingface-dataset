# Lucasgitguy-co/Rumble-2.2

## Resumen

Rumble-2.2 es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario Lucasgitguy-co en Hugging Face. Se construye a partir de Rumble-2-Flash de Reson8, sobre el que se fusiona un LoRA multilingüe entrenado con galés y suajili (FLEURS y Common Voice) y con voz de YouTube en 13 idiomas etiquetada por Cohere Transcribe 2.0. La arquitectura corresponde a la familia qwen3_asr, con 508.631.552 parámetros en el checkpoint y un tamaño de repositorio de 1,0 GB.

El modelo es relevante como ejercicio de destilación y ajuste multilingüe documentado con rigor: el autor publica una puerta de calidad predefinida y los resultados completos por idioma, incluyendo los fallos. La conclusión declarada es que la puerta no se superó: Rumble-2.2 mejora al modelo base en galés y en suajili sobre Common Voice, pero no supera a Rumble-2.1 en suajili sobre FLEURS, no mejora ninguno de los 13 idiomas destilados y empeora de forma medible en hindi, turco, sueco e indonesio.

La licencia es Apache 2.0 y el modelo se distribuye en formato transformers/safetensors, con conversiones oficiales a GGUF, ONNX y OpenVINO, lo que facilita su despliegue en distintos runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (familia Qwen3 ASR, transformer de reconocimiento de voz) |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existen conversiones a GGUF, ONNX y OpenVINO) |
| Idiomas soportados | cy, sw, ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (16 idiomas declarados; las evaluaciones cubren ademas ru, hi, tr, sv, id y th) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); conversiones GGUF, ONNX y OpenVINO |

## Arquitectura y entrenamiento

El modelo parte de Reson8/Rumble-2-Flash y aplica un único LoRA multilingüe fusionado en los pesos, de modo que el resultado es un modelo plano sin enrutado de adaptadores. El LoRA se entrenó con datos de galés y suajili procedentes de FLEURS y Common Voice, y con voz de YouTube en 13 idiomas etiquetada por Cohere Transcribe 2.0. Los conjuntos de datos citados en la model card son google/fleurs, espnet/yodas2.1 y fixie-ai/common_voice_17_0.

La evaluación se realizó en un Mac con MPS, float16, decodificación greedy y el idioma indicado explícitamente. Los intervalos de confianza son bootstraps emparejados sobre clips (2.000 remuestreos). El autor documenta que la destilación no funcionó como se esperaba y atribuye el resultado a tres causas probables: unos 1.000 clips por idioma (178 en árabe, 349 en vietnamita) son pocos datos; el estilo de voz de YouTube etiquetado como "clean" por Cohere no coincide con el estilo de lectura de FLEURS; y un único adaptador compartido entre idiomas. Antes del entrenamiento, Cohere Transcribe 2.0 superaba a Rumble-2-Flash entre 1,5 y 9 puntos en cada idioma destilado sobre validación de FLEURS (60 clips por idioma), pero el estudiante no aprendió esa ganancia.

## Capacidades

- Reconocimiento automático del habla en 16 idiomas declarados: galés, suajili, árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción con el idioma indicado explícitamente en la inferencia (la evaluación se hizo con language given).
- Evaluación adicional sobre ruso, hindi, turco, sueco, indonesio y tailandés, aunque estos idiomas no están en la lista declarada de soporte.
- Conversión a GGUF, ONNX y OpenVINO para despliegue en distintos runtimes.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en galés: Rumble-2.2 es la mejor opción medida del autor para galés, con 36,39 % de WER en FLEURS y 38,34 % en Common Voice 17, frente a 44,09 % y 47,30 % del modelo base. Adecuado para proyectos de ASR en lengua galesa donde se prioriza la precisión sobre otros idiomas.
- Transcripción de suajili en audio conversacional o espontáneo: sobre Common Voice 17 obtiene 42,56 % de WER, mejor que Rumble-2-Flash (77,72 %) y que Rumble-2.1 (47,46 %), por lo que es la opción recomendada para ese tipo de audio.
- Despliegue en dispositivos sin GPU dedicada: las conversiones a GGUF, ONNX y OpenVINO permiten ejecutar el modelo en CPU con llama.cpp, ONNX Runtime u OpenVINO, con un checkpoint de 508 millones de parámetros y un repositorio de 1,0 GB.
- Integración en pipelines de transformers: al ser un modelo plano sin enrutado de adaptadores, se carga directamente con la librería transformers y el pipeline automatic-speech-recognition, lo que simplifica la integración en servicios existentes.
- Evaluación reproducible de técnicas de destilación: el repositorio incluye transcripciones por clip en eval/ y el resumen con intervalos en metrics.json, lo que permite reutilizar el protocolo de puerta de calidad y bootstrap emparejado en otros experimentos.
- Transcripción en español, francés, italiano, alemán, portugués, neerlandés, polaco, griego, árabe, japonés, coreano, vietnamita y chino: el modelo mantiene un rendimiento dentro del ruido estadístico respecto al base en estos idiomas, por lo que es utilizable cuando ya se usa Rumble-2-Flash y se quiere un único artefacto con mejor galés y suajili, aunque el autor recomienda Rumble-2-Flash para cualquier idioma distinto de galés y suajili.

## Benchmarks y rendimiento

Resultados en FLEURS test, tasa de error en porcentaje (menor es mejor). La mayoría de filas son WER; japonés, coreano y chino son CER. Galés y suajili usan los splits completos; el resto, una muestra aleatoria fija de 300 clips (semilla 2101). El intervalo compara 2.2 con 2.1 en galés y suajili, y con Rumble-2-Flash en el resto.

| Idioma | Clips | Entrenado | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | 2.2 menos referencia, IC 95 % (puntos) |
|---|---:|---|---:|---:|---:|---|
| Galés | 1021 | sí | 44,09 | 38,23 | 36,39 | -2,71 a -0,91 vs 2.1 |
| Suajili | 487 | sí | 65,84 | 26,63 | 28,39 | +0,77 a +2,75 vs 2.1 |
| Árabe | 300 | sí | 18,68 | n/a | 20,42 | +0,93 a +2,59 vs base |
| Alemán | 300 | sí | 5,22 | n/a | 5,57 | -0,03 a +0,73 vs base |
| Griego | 300 | sí | 11,28 | n/a | 12,78 | +0,79 a +2,20 vs base |
| Inglés | 300 | no | 5,51 | n/a | 5,07 | -1,12 a +0,06 vs base |
| Español | 300 | sí | 4,29 | n/a | 4,37 | -0,30 a +0,44 vs base |
| Francés | 300 | sí | 6,39 | n/a | 6,42 | -0,36 a +0,41 vs base |
| Italiano | 300 | sí | 3,44 | n/a | 3,76 | -0,06 a +0,68 vs base |
| Japonés (CER) | 300 | sí | 7,81 | n/a | 8,35 | +0,01 a +1,06 vs base |
| Coreano (CER) | 300 | sí | 6,21 | n/a | 6,61 | +0,16 a +0,67 vs base |
| Neerlandés | 300 | sí | 7,89 | n/a | 7,93 | -0,51 a +0,62 vs base |
| Polaco | 300 | sí | 7,55 | n/a | 8,32 | +0,19 a +1,37 vs base |
| Portugués | 300 | sí | 5,18 | n/a | 5,23 | -0,27 a +0,37 vs base |
| Vietnamita | 300 | sí | 6,97 | n/a | 7,32 | -0,04 a +0,76 vs base |
| Chino (CER) | 300 | sí | 9,04 | n/a | 9,25 | -0,26 a +0,75 vs base |
| Ruso | 300 | no | 7,46 | n/a | 7,69 | -0,20 a +0,70 vs base |
| Hindi | 300 | no | 13,47 | n/a | 15,24 | +1,15 a +2,42 vs base |
| Turco | 300 | no | 7,40 | n/a | 8,25 | +0,29 a +1,36 vs base |
| Sueco | 300 | no | 11,37 | n/a | 12,32 | +0,20 a +1,67 vs base |
| Indonesio | 300 | no | 6,17 | n/a | 6,86 | +0,21 a +1,18 vs base |
| Tailandés (CER, re-puntuado) | 300 | no | 8,81 | n/a | 9,31 | -0,05 a +1,13 vs base |

Resultados en Common Voice 17 test:

| Test Common Voice 17 | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 |
|---|---:|---:|---:|---:|
| Galés | 500 | 47,30 | 56,03 | 38,34 |
| Suajili | 500 | 77,72 | 47,46 | 42,56 |

Nota sobre el tailandés: se registró con puntuación por palabras y se volvió a puntuar por caracteres a partir de las mismas transcripciones, porque el tailandés no separa palabras con espacios. metrics.json conserva el intervalo con puntuación por palabras.

Puerta de calidad fijada antes del entrenamiento y resultado:

| Criterio | Resultado |
|---|---|
| Galés y suajili deben superar a Rumble-2.1 | Fallo en suajili (no supera a 2.1 en FLEURS); éxito en galés |
| Cada idioma destilado debe superar a Rumble-2-Flash | Fallo en los 13 idiomas destilados; en alemán, español, francés, italiano, neerlandés, portugués, vietnamita y chino el intervalo incluye cero (dentro del ruido) |
| Ningún otro idioma puede empeorar con todo su IC 95 % por encima de cero | Fallo en hindi, turco, sueco e indonesio |
| Idiomas dentro del ruido | Inglés, ruso y tailandés |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamaño, el checkpoint tiene 508.631.552 parámetros y el repositorio ocupa 1,0 GB en safetensors.
- GPU recomendadas: no disponible. La evaluación se realizó en un Mac con MPS y float16; la model card menciona que Rumble-2.1 se evaluó en CUDA BF16, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se documentan requisitos de VRAM ni pruebas en tarjetas concretas.
- Opciones de despliegue: transformers (librería declarada, pipeline automatic-speech-recognition), GGUF, ONNX y OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Rumble-2.2 | 508.631.552 | no disponible | apache-2.0 | Hugging Face, GGUF, ONNX, OpenVINO | Mejor en galés (36,39 WER FLEURS) y suajili en Common Voice (42,56); peor o dentro del ruido en el resto |
| Rumble-2.1 | no disponible | no disponible | no disponible | Hugging Face | Mejor en suajili sobre FLEURS (26,63); peor en galés (38,23 FLEURS, 56,03 Common Voice) |
| Rumble-2-Flash | no disponible | no disponible | no disponible | Hugging Face | Base; mejor opción para cualquier idioma distinto de galés y suajili segun el autor |
| Rumble-2.3 | no disponible | no disponible | no disponible | Hugging Face | Mejor que 2.2 en galés sobre FLEURS y Common Voice; en suajili Common Voice, 2.2 sigue siendo la mejor opción medida |
| Cohere Transcribe 2.0 | no disponible | no disponible | no disponible | no disponible | Usado para etiquetar datos de destilación; superaba a Rumble-2-Flash entre 1,5 y 9 puntos en validación FLEURS de los idiomas destilados |

## Limitaciones y advertencias

- La puerta de calidad falló: el modelo no supera a Rumble-2.1 en suajili sobre FLEURS y no mejora ninguno de los 13 idiomas destilados respecto a Rumble-2-Flash.
- Regresión medible en hindi, turco, sueco e indonesio, con el intervalo de confianza completo por encima de cero respecto al modelo base.
- El autor recomienda Rumble-2-Flash para cualquier idioma que no sea galés o suajili; el inglés solo mejora 0,4 puntos, dentro del ruido.
- Datos de entrenamiento escasos en algunos idiomas destilados: unos 1.000 clips por idioma, con 178 en árabe y 349 en vietnamita.
- Desajuste de dominio: el audio de YouTube etiquetado como "clean" no se corresponde con el estilo de lectura de FLEURS, lo que probablemente explica la falta de mejora.
- Un único adaptador compartido entre idiomas puede haber limitado la especialización por lengua.
- Evaluación realizada en un Mac con MPS y float16, con decodificación greedy y el idioma indicado; los números pueden diferir en CUDA BF16, como ya ocurrió con Rumble-2.1 (galés 44,09 en MPS frente a 44,66 en CUDA BF16).
- El tailandés se registró inicialmente con puntuación por palabras, inadecuada para un idioma sin espacios; metrics.json conserva ese intervalo y no el re-puntuado por caracteres.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan cláusulas adicionales ni restricciones específicas del modelo base Reson8/Rumble-2-Flash en la información disponible.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos para este modelo ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Conversión GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-GGUF
- Conversión ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Conversión OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Versión Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Modelo base Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas2.1: https://huggingface.co/datasets/espnet/yodas2.1
- Dataset fixie-ai/common_voice_17_0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0

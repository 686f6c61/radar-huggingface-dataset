# Lucasgitguy-co/Rumble-2.3

## Resumen

Rumble-2.3 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Lucasgitguy-co, obtenido mediante ajuste fino (fine-tuning) del modelo base Reson8/Rumble-2-Flash. Se trata de un LoRA entrenado sobre galés (cy) y suajili (sw) que se ha fusionado en los pesos base a media intensidad (escala 0,5), dando como resultado un único modelo plano sin enrutamiento de adaptadores.

El modelo aborda el problema de mejorar el rendimiento en dos idiomas de bajos recursos (galés y suajili) sin degradar las capacidades del modelo original en otros veinte idiomas. Para ello se entrenó con los conjuntos de datos google/fleurs y fixie-ai/common_voice_17_0, complementados con un conjunto de "replay" de transcripciones del propio modelo base en otros idiomas. Es relevante porque documenta de forma transparente un resultado de "gate fallido": mejora notablemente el galés, pero empeora ligeramente varios idiomas no objetivo.

El modelo tiene 508.631.552 parámetros, ocupa 1,0 GB en el repositorio y se distribuye bajo licencia Apache 2.0 en formatos safetensors, GGUF, ONNX y OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (pipeline automatic-speech-recognition, transformers) |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen GGUF, ONNX y OpenVINO, sin detalle de niveles) |
| Idiomas soportados | cy (gales), sw (suajili); el modelo base cubre además otros 20 idiomas evaluados |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; tambien GGUF, ONNX y OpenVINO |

## Arquitectura y entrenamiento

El modelo parte de Reson8/Rumble-2-Flash, un modelo de reconocimiento automático del habla de la familia qwen3_asr con 508,6 millones de parámetros. Sobre él se entrenó un LoRA específico para galés y suajili usando google/fleurs y fixie-ai/common_voice_17_0 (15.000 clips por idioma en Common Voice). Para mitigar el olvido catastrófico se añadió un conjunto de "replay": 100 clips de validación de FLEURS por cada uno de 20 idiomas, etiquetados por el propio modelo original, repetidos tres veces y representando el 12% de las filas.

El LoRA se fusionó en los pesos base con escala 0,5 (pesos finales = base + 0,5 × LoRA). La selección de checkpoints se realizó únicamente sobre galés y suajili, bajo una restricción ("guard") que exigía que seis idiomas que habían derivado en la versión 2.2 (hindi, turco, sueco, indonesio, árabe y griego) mantuvieran un error total dentro del 3% del modelo original. El entrenamiento se realizó en un MacBook de 16 GB (Apple M4, MPS) en lugar de una GPU en la nube. Respecto a la versión 2.2 se eliminó la destilación de Cohere Transcribe en 13 idiomas, que no aportaba mejoras.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en galés y suajili como idiomas objetivo.
- Transcripción en otros idiomas heredados del modelo base (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita, chino, ruso, hindi, turco, sueco, indonesio y tailandés), aunque con ligeras degradaciones en algunos de ellos.
- Decodificación greedy con el idioma especificado como entrada, según la configuración de evaluación documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: sí, limitadas a los idiomas del modelo base y con calidad desigual.
- Capacidades especiales (modo thinking, visión, audio de entrada sí por ser ASR): únicamente ASR.

## Casos de uso

- Transcripción de audio en galés para medios públicos o archivos audiovisuales: el modelo alcanza 33,39 de WER en FLEURS y 34,05 en Common Voice, el mejor resultado de la familia Rumble en galés, lo que lo hace adecuado para digitalizar contenido en un idioma de bajos recursos.
- Subtitulado y transcripción de contenido en suajili en entornos de Common Voice: con 44,76 de WER en Common Voice 17 supera al modelo base (77,72) y a Rumble-2.1 (47,46), aunque Rumble-2.2 obtiene 42,56; es una opción razonable cuando se prioriza el galés en el mismo despliegue.
- Despliegue en dispositivos con recursos limitados: al tener 508,6 millones de parámetros y distribuirse en GGUF, ONNX y OpenVINO, puede ejecutarse en portátiles y hardware de borde sin GPU dedicada, como demuestra el propio entrenamiento en un MacBook M4 de 16 GB.
- Integración en pipelines de transcripción multilingüe: el modelo conserva el rendimiento del base en la mayoría de los veinte idiomas evaluados (por ejemplo, español 4,28 frente a 4,29 del base; inglés 5,05 frente a 5,51), por lo que puede usarse como transcriptor general con mejora específica en galés.
- Evaluación e investigación en ASR de bajos recursos: la model card documenta intervalos de confianza por bootstrap pareado (2.000 remuestreos) y un protocolo de "gate" reproducible, útil como referencia metodológica para estudiar el olvido catastrófico en fine-tuning de ASR.
- Procesamiento de audio en aplicaciones de accesibilidad para hablantes de galés y suajili: la licencia Apache 2.0 permite uso comercial y modificación, facilitando su incorporación en productos de transcripción en tiempo real o diferido.
- Análisis de llamadas o grabaciones en entornos bilingües: aunque el modelo no tiene tool calling ni capacidades de agente, su salida de texto puede alimentar etapas posteriores de un pipeline (resumen, búsqueda, clasificación) gestionadas por otros componentes.

## Benchmarks y rendimiento

Resultados de la model card en FLEURS (error rate en porcentaje, menor es mejor; WER salvo japonés, coreano, chino y tailandés que usan CER). Galés y suajili usan el conjunto de test completo; el resto, una muestra fija de 300 clips (semilla 2101). Evaluación en MPS, float16, decodificación greedy y con idioma indicado.

| Idioma | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | Rumble-2.3 | 2.3 menos referencia, IC 95% (puntos) |
|---|---:|---:|---:|---:|---:|---|
| Gales | 1021 | 44.09 | 38.23 | 36.39 | 33.39 | -5.67 a -4.00 vs rumble-2.1 |
| Suajili | 487 | 65.84 | 26.63 | 28.39 | 30.80 | +3.09 a +5.23 vs rumble-2.1 |
| Arabe | 300 | 18.68 | n/a | 20.42 | 18.91 | -0.41 a +0.85 vs base |
| Aleman | 300 | 5.22 | n/a | 5.57 | 5.37 | -0.17 a +0.48 vs base |
| Griego | 300 | 11.28 | n/a | 12.78 | 12.00 | +0.10 a +1.35 vs base |
| Ingles | 300 | 5.51 | n/a | 5.07 | 5.05 | -1.13 a +0.03 vs base |
| Espanol | 300 | 4.29 | n/a | 4.37 | 4.28 | -0.30 a +0.28 vs base |
| Frances | 300 | 6.39 | n/a | 6.42 | 6.56 | -0.15 a +0.47 vs base |
| Italiano | 300 | 3.44 | n/a | 3.76 | 3.81 | +0.04 a +0.69 vs base |
| Japones (CER) | 300 | 7.81 | n/a | 8.35 | 8.17 | -0.11 a +0.83 vs base |
| Coreano (CER) | 300 | 6.21 | n/a | 6.61 | 6.31 | -0.13 a +0.34 vs base |
| Neerlandes | 300 | 7.89 | n/a | 7.93 | 8.03 | -0.32 a +0.61 vs base |
| Polaco | 300 | 7.55 | n/a | 8.32 | 8.13 | 0.00 a +1.12 vs base |
| Portugues | 300 | 5.18 | n/a | 5.23 | 5.18 | -0.67 a +0.50 vs base |
| Vietnamita | 300 | 6.97 | n/a | 7.32 | 7.17 | -0.13 a +0.54 vs base |
| Chino (CER) | 300 | 9.04 | n/a | 9.25 | 9.27 | -0.06 a +0.54 vs base |
| Ruso | 300 | 7.46 | n/a | 7.69 | 7.99 | +0.13 a +0.95 vs base |
| Hindi | 300 | 13.47 | n/a | 15.24 | 14.29 | +0.29 a +1.38 vs base |
| Turco | 300 | 7.40 | n/a | 8.25 | 7.76 | -0.12 a +0.82 vs base |
| Sueco | 300 | 11.37 | n/a | 12.32 | 11.83 | -0.08 a +0.99 vs base |
| Indonesio | 300 | 6.17 | n/a | 6.86 | 6.40 | -0.15 a +0.58 vs base |
| Tailandes (CER, re-puntuado) | 300 | 8.81 | n/a | 9.31 | 9.10 | -0.03 a +0.62 vs base |

Resultados en Common Voice 17 test:

| Conjunto | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | Rumble-2.3 | 2.3 menos 2.1, IC 95% (puntos) |
|---|---:|---:|---:|---:|---:|---|
| Gales | 500 | 47.30 | 56.03 | 38.34 | 34.05 | -28.07 a -17.15 |
| Suajili | 500 | 77.72 | 47.46 | 42.56 | 44.76 | -4.70 a -0.76 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 508,6 millones de parámetros, en float16 el peso ocupa aproximadamente 1,0 GB y en cuantizaciones de 4-8 bits menos de 0,5 GB, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible; el autor entrenó en un MacBook de 16 GB (Apple M4, MPS), lo que sugiere que la inferencia es viable en hardware de consumo.
- Cabe en GPU de consumo: sí, por tamaño (1,0 GB en safetensors); modelos concretos no disponibles.
- Opciones de despliegue: transformers (librería declarada); se distribuyen variantes GGUF, ONNX y OpenVINO, lo que habilita llama.cpp/Ollama (GGUF), ONNX Runtime y OpenVINO. No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER gales (FLEURS) | WER suajili (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rumble-2.3 | 508.631.552 | no disponible | 33.39 | 30.80 | apache-2.0 | HF (safetensors, GGUF, ONNX, OpenVINO) |
| Rumble-2.2 | no disponible | no disponible | 36.39 | 28.39 | no disponible en la informacion | HF |
| Rumble-2.1 | no disponible | no disponible | 38.23 | 26.63 | no disponible en la informacion | HF |
| Rumble-2-Flash (base) | no disponible | no disponible | 44.09 | 65.84 | no disponible en la informacion | HF |

Según la model card, la elección recomendada es Rumble-2.3 para galés, Rumble-2.1 para suajili en habla leída de FLEURS y Rumble-2.2 para suajili en Common Voice; para cualquier otro idioma se recomienda Rumble-2-Flash.

## Limitaciones y advertencias

- Gate fallido: el modelo no supera el criterio de aceptación fijado antes del entrenamiento. Mejora el galés, pero el suajili en FLEURS (30,80) queda por detrás de Rumble-2.1 (26,63), con un intervalo de confianza de +3,09 a +5,23 puntos.
- Deriva en idiomas no objetivo: griego, italiano, ruso e hindi empeoran entre 0,3 y 0,8 puntos respecto al modelo base, con todo el intervalo del 95% por encima de cero. La deriva es menor que en Rumble-2.2, pero no es nula.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (es un modelo ASR; el riesgo se manifiesta como errores de transcripción, con WER de 33-45% en galés y suajili).
- Limitaciones de contexto o idioma: el modelo está pensado para galés y suajili; en el resto de idiomas está dentro del ruido o ligeramente peor que el base. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo es un único modelo plano sin enrutamiento de adaptadores; la evaluación se hizo en MPS con float16 y decodificación greedy, por lo que el rendimiento puede variar con otras configuraciones. La métrica de tailandés en `metrics.json` está puntuada por palabras, no por caracteres, y debe re-puntuarse para comparar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-GGUF
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-OpenVINO
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Rumble-2.1: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Codigo en GitHub: https://github.com/Gitguy268/rumble
- Dataset FLEURS: google/fleurs
- Dataset Common Voice 17: fixie-ai/common_voice_17_0

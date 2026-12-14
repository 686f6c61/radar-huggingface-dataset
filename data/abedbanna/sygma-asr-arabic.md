# abedbanna/Sygma-ASR-Arabic

## Resumen

Sygma ASR Arabic es un método de decodificación para el modelo abierto `CohereLabs/cohere-transcribe-arabic-07-2026`, desarrollado por Abedal-kareem Al-banna y Basel A. Al-banna. No se trata de un modelo nuevo entrenado desde cero, sino de una capa de decodificación que reduce el error de palabra (WER) medio en los conjuntos de prueba del Open Universal Arabic ASR Leaderboard del 24,16 % al 23,04 %, sin reentrenamiento y sin emplear datos de entrenamiento ni de test del propio leaderboard para el ajuste.

El modelo acústico subyacente es de Cohere, con 2.060 millones de parámetros y licencia Apache-2.0, y se utiliza sin modificar. La contribución de Sygma se concentra en tres componentes de decodificación: una búsqueda por haces de 8 hipótesis con una bonificación por recuento de palabras (β = 1,0, penalización de longitud 0), un detector de degradaciones sin referencia que descarta hipótesis degeneradas (bucles de palabras, secuencias de símbolos como guiones bajos o asteriscos) y una decodificación por fragmentos para clips de más de 35 segundos.

Es relevante porque demuestra que es posible mejorar de forma medible un sistema ASR árabe en producción sin tocar los pesos del modelo ni disponer de datos etiquetados del dominio objetivo, un enfoque de bajo coste aplicable a otros modelos acústicos. La ficha se centra en el comportamiento del pipeline completo (modelo base más decodificación Sygma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico transformer de Cohere (no detallada en la información disponible) con capa de decodificación Sygma (beam search de 8 hipótesis, bonificación por recuento de palabras, filtro de degradaciones, decodificación por fragmentos) |
| Parametros totales | 2,06 B (modelo base Cohere, sin cambios) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible; decodificación por fragmentos para clips de más de 35 s |
| Tipos de cuantizacion | no disponible (la configuración de referencia usa bf16 en GPU) |
| Idiomas soportados | Árabe (incluye árabe dialectal y saudí) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio tiene 0,0 GB; se descarga la revisión fijada del modelo base) |

## Arquitectura y entrenamiento

Sygma no entrena parámetros: reutiliza el modelo acústico de Cohere en la revisión fijada `c3e911b42149bf7a1e53d5cef9878aee87515a23`, con el código del modelo incluido en el paquete (`cohere_asr/`). La innovación está en la selección de hipótesis. Se genera una lista de 8 mejores hipótesis mediante beam search con penalización de longitud 0 y un límite de tokens por segundo (12 tokens por segundo más 20). Sobre esa lista se aplica una bonificación por recuento de palabras con β = 1,0, que corrige el sesgo del beam search hacia hipótesis cortas que omiten palabras.

El segundo componente es un detector de degradaciones sin referencia que elimina hipótesis degeneradas, como bucles de palabras desbocados o secuencias de símbolos. El tercero es la decodificación por fragmentos para audios de más de 35 segundos, usando la rutina de transcripción del propio modelo base. El valor de β se ajustó únicamente con audio saudí ajeno al test (`ahmedsamirtarjama/youtube_najdi`, 600 clips, más 8 clips de `HuggingPanda/Saudi_Podcasts_ASR`). El entorno de referencia es transformers 4.57.6, beam 8, β = 1,0 y autocast bf16 en GPU.

## Capacidades

- Reconocimiento automático de voz en árabe, con cobertura específica de árabe dialectal y saudí.
- Transcripción de audio limpio, ruidoso, con música de fondo y con varios hablantes (evaluado en el subconjunto SADA).
- Manejo de clips largos mediante decodificación por fragmentos a partir de 35 segundos.
- Mitigación de fallos típicos del beam search: omisión de palabras e hipótesis degeneradas con bucles o secuencias de símbolos.
- Dos modos de operación: `benchmark` (recuento de palabras tras la normalización del leaderboard, reordenación de las 8 hipótesis si todas son degeneradas) y `deployment` (recuento sobre texto sin puntuación, conservación de la mejor hipótesis o reparación con `repair=True`).
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en árabe: el pipeline procesa clips largos mediante fragmentación y reduce las omisiones de palabras gracias a la bonificación por recuento, lo que mejora la fidelidad de actas y resúmenes posteriores.
- Subtitulado de contenido audiovisual dialectal: el modo `deployment` con `repair=True` aporta una vía de recuperación cuando todas las hipótesis del haz son degeneradas, útil en emisiones en directo o grabaciones ruidosas.
- Atención al cliente con voz en árabe saudí: el modelo base más Sygma transcribe llamadas con varios hablantes y ruido de fondo, condiciones en las que el pipeline mejora al greedy en todos los grupos medidos de SADA.
- Archivado y búsqueda de podcasts: con clips de más de 35 segundos, la decodificación por fragmentos permite indexar episodios completos sin recortes manuales.
- Investigación en ASR dialectal: el repositorio publica las listas de 8 mejores hipótesis y las reglas de selección exactas, lo que permite reproducir cada tabla del paper y experimentar con nuevas funciones de reordenación.
- Evaluación comparativa de sistemas ASR árabes: al integrarse sobre el modelo de Cohere con una configuración fijada, sirve como referencia reproducible para medir mejoras de decodificación frente a otros sistemas del leaderboard.
- Prototipado rápido en entornos con GPU: el paquete `sygma_asr` se instala con transformers y torch y expone una API mínima (`SygmaASR(device="cuda").transcribe(["clip.wav"])`), adecuada para pruebas de concepto.

## Benchmarks y rendimiento

Resultados en WER de corpus (%) con el mismo pipeline para todas las filas: audio reconstruido desde réplicas públicas de los seis conjuntos del leaderboard y puntuado con la normalización oficial (`eval.py`).

| Conjunto de test | Cohere greedy (base) | Sygma ASR Arabic | Audar-ASR-V1-Turbo* |
|---|---|---|---|
| SADA | 36,57 | 33,60 | 28,24 |
| Common Voice 18 | 5,41 | 5,26 | 8,13 |
| MASC clean | 16,33 | 15,95 | 17,20 |
| MASC noisy | 25,78 | 25,13 | 28,49 |
| MGB-2 | 15,19 | 13,56 | 12,03 |
| Casablanca | 45,70 | 44,75 | 50,18 |
| Media | 24,16 | 23,04 | 24,05 |

Desglose de SADA con clips idénticos:

| Grupo SADA | Cohere greedy | Sygma | Audar-ASR-V1-Turbo* |
|---|---|---|---|
| Grabación limpia | 30,09 | 28,47 | 23,80 |
| Grabación con ruido | 41,12 | 37,25 | 31,84 |
| Música de fondo | 39,20 | 35,60 | 29,42 |
| Varios hablantes | 40,73 | 37,38 | 31,45 |
| Voces femeninas | 33,40 | 29,68 | 24,16 |
| Voces masculinas | 31,07 | 28,92 | 24,50 |

Notas: los valores de Audar-ASR-V1-Turbo se obtuvieron en el pipeline de los autores con la receta de su model card (bf16, greedy, lote 16) y la misma protección frente a bucles aplicada a sus 90 salidas en bucle; sin esa protección su media es 26,37. Su media oficial en el leaderboard es 23,17. Cobertura: SADA 6.087 de 6.189 clips (98,4 %); el resto de conjuntos, 100 %. Estas cifras no son números oficiales del leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,06 B parámetros en bf16 el modelo base requiere del orden de 4-5 GB solo para pesos, más memoria para el haz de 8 hipótesis y el audio.
- GPU recomendadas: no especificadas en la información; la configuración de referencia se ejecuta con autocast bf16 en GPU CUDA.
- GPU de consumo: no confirmado; por tamaño de parámetros, es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados al respecto.
- Opciones de despliegue: paquete propio `sygma_asr` sobre transformers 4.57.6, torch, soundfile, librosa, huggingface_hub y sentencepiece. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el paper menciona que la inferencia con lotes puede variar ligeramente según tipo de GPU, batching y precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (pipeline de los autores) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sygma ASR Arabic (sobre Cohere) | 2,06 B (base) | no disponible; fragmentos >35 s | 23,04 | Apache-2.0 | Hugging Face (repo de decodificación) |
| Cohere transcribe Arabic (greedy) | 2,06 B | no disponible | 24,16 | Apache-2.0 | Hugging Face |
| Audar-ASR-V1-Turbo | no disponible | no disponible | 24,05 (23,17 oficial) | no disponible | Hugging Face |

Sygma mejora al modelo base en todos los conjuntos y grupos de SADA. Frente a Audar-ASR-V1-Turbo, pierde claramente en habla saudí (SADA 33,60 frente a 28,24) pero gana en Casablanca, MASC y Common Voice, lo que explica su ventaja en la media de los seis conjuntos.

## Limitaciones y advertencias

- En habla saudí, Audar-ASR-V1-Turbo es claramente superior en todas las condiciones medidas (SADA 28,24 frente a 33,60); Sygma no mejora el reconocimiento acústico del modelo base.
- El método no corrige errores acústicos del modelo subyacente: solo selecciona mejor entre las hipótesis generadas.
- Los números publicados no son oficiales del leaderboard; proceden de una reproducción propia con audio reconstruido y pueden diferir de la evaluación oficial.
- La cobertura de SADA es del 98,4 % (102 clips no emparejados en la réplica pública).
- El modo `deployment` con `repair=True` no forma parte de la configuración evaluada en el paper.
- El ajuste de β se hizo solo con audio saudí, por lo que la generalización a otros dialectos no está validada de forma independiente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un sistema ASR, el riesgo principal es la transcripción incorrecta, no la generación libre.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Cohere y de las dependencias.
- La información sobre cuantización, formatos de pesos y requisitos de hardware es escasa, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abedbanna/Sygma-ASR-Arabic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Paper (DOI): https://doi.org/10.13140/RG.2.2.33818.20164
- Código y audio de prueba: https://github.com/abedbanna/Sygma-ASR-Arabic
- Demo: https://huggingface.co/spaces/abedbanna/Sygma-ASR-Arabic-demo
- Open Universal Arabic ASR Leaderboard: https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard
- Audar-ASR-V1-Turbo: https://huggingface.co/audarai/Audar-ASR-V1-Turbo
- Dataset de ajuste de β: https://huggingface.co/datasets/ahmedsamirtarjama/youtube_najdi
- Dataset complementario: https://huggingface.co/datasets/HuggingPanda/Saudi_Podcasts_ASR

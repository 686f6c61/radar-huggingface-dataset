# GH/gemma-4-e4b-music-theory-mlx

## Resumen
`GH/gemma-4-e4b-music-theory-mlx` es un adaptador LoRA en formato MLX (21 MB, 5,43 M de parámetros entrenables, un 0,33 % de los pesos base) construido sobre `mlx-community/gemma-4-e4b-it-4bit`, un Gemma 4 E4B cuantizado a 4 bits. Lo desarrolla el usuario GH y especializa el modelo base para análisis de teoría musical entre tradiciones: predicción de tónica, modo, compás, acordes y una confianza calibrada en JSON estricto a partir de descriptores simbólicos de tono y ritmo.

El problema que resuelve es la incapacidad del Gemma 4 E4B sin ajuste para razonar sobre alturas a partir de audio crudo: su torre de audio USM Conformer trabaja a 16 kHz con `n_fft = 512`, de modo que los bins de frecuencia quedan separados 31,25 Hz y varios semitonos del registro vocal (130–300 Hz) colapsan en un único bin. El adaptador desacopla percepción y razonamiento simbólico: un front-end en CPU a 48 kHz extrae eventos de nota y candidatos, y el LoRA, entrenado solo sobre texto, produce la salida estructurada sobre los 14 últimos bloques del modelo de lenguaje.

Es relevante para desarrolladores que necesiten análisis musical local y privado en Apple Silicon, con una memoria pico de inferencia de unos 5,7 GB y latencias de 1,7–2,0 s por frase en Metal, y con una puerta de escalado a la nube para mezclas polifónicas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer decoder Gemma 4 E4B; el base integra torre de audio USM Conformer de 12 bloques y torre de visión, congeladas en este adaptador |
| Parametros totales | No disponible para el adaptador completo de forma directa; 5,43 M de parámetros entrenables (0,33 % de los pesos base) y 21 MB de tamaño de fichero |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizado a 4 bits (identificador `gemma-4-e4b-it-4bit`); el adaptador se distribuye en MLX para Apple Silicon |
| Idiomas soportados | `en` (inglés) |
| Licencia | `gemma` |
| Formato de pesos | Adaptador MLX (`mlx-vlm`); el modelo base, safetensors cuantizados a 4 bits en formato MLX |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango bajo sobre los 14 últimos bloques del modelo de lenguaje (`layers.28..41`), concretamente en las proyecciones `q_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Quedan congelados los per-layer embeddings, la torre de visión, la torre de audio y el `lm_head`. El adaptador tiene 5,43 M de parámetros entrenables, el 0,33 % de los pesos base, y no modifica la percepción multimodal del modelo.

El entrenamiento se realizó exclusivamente sobre texto sintético derivado de descriptores deterministas: candidatos de tónica ponderados por duración, coincidencias de modo por cobertura de intervalos, resúmenes de desviación microtonal en cents y perfiles de autocorrelación de lag de compás mediante STFT en magnitud lineal. El autor indica que no se usó ninguna grabación real ni en entrenamiento ni en validación, y que se añadieron filas de calibración negativas fuera de dominio para producir confianzas de 0,35–0,65 en pasajes rubato, ruidosos o ambiguos. La inferencia se restringe mediante gramáticas `llguidance` en Metal a partir de un `schema.json` con un vocabulario cerrado: 12 tónicas, 12 modos canónicos (`major`, `minor`, `dorian`, `phrygian`, `lydian`, `mixolydian`, `harmonic_minor`, `hijaz`, `double_harmonic`, `kurd`, `nahawand`, `bayati`), cuatro compases (`4/4`, `6/8`, `3/4`, `7/8`), entre 2 y 4 acordes anclados a tónica y modo, y una confianza escalar en [0,0, 1,0]. No se ha documentado si hubo RLHF o DPO.

## Capacidades
- Generación de texto con salida restringida a JSON estricto (`tonic`, `mode`, `meter`, `chords`, `confidence`) bajo gramáticas `llguidance`.
- Clasificación de tónica entre 12 clases y de modo entre 12 modos canónicos, incluidas escalas de tradiciones no occidentales (hijaz, double_harmonic, kurd, nahawand, bayati).
- Estimación de compás en `4/4`, `6/8`, `3/4` y `7/8`, con especial rendimiento en metros irregulares griegos y balcánicos cuando se usa el front-end adaptativo HPSS.
- Predicción de progresiones de 2 a 4 acordes diatóticos o modales anclados a la tónica y el modo estimados.
- Emisión de una puntuación de confianza calibrada orientada a decidir escalado a un modelo mayor.
- Análisis de música de tradición india, árabe y turca, folk de metro irregular, latina y afrocubana, occidental y de África occidental a partir de descriptores simbólicos.
- No soporta de forma fiable entrada de audio crudo: el adaptador está entrenado solo en texto y el front-end de audio es externo (CPU, 48 kHz).
- Capacidades multilingües limitadas al inglés en los prompts y etiquetas del esquema.

## Casos de uso
- Análisis armónico local de grabaciones: el músico ejecuta un extractor de pitch y ritmo en CPU a 48 kHz que produce eventos de nota, y el adaptador devuelve tónica, modo y acordes en JSON con una latencia de 1,7–2,0 s por frase en Metal, todo en local en un Mac con Apple Silicon.
- Transcripción a MIDI, ABC y MusicXML: la salida del adaptador valida y ancla la notación, que las herramientas downstream renderizan de forma determinista desde el flujo de notas, evitando que el LLM genere notación directa.
- Clasificación de modo en repertorio de músicas del mundo: útil para etiquetar sitar, veena o ney con modos como hijaz o bayati, donde el autor reporta una tasa de acierto de familia de modo del 87,5 % en música clásica india y del 75 % en árabe y turca sobre `L4-Wild v2`.
- Detección de compases irregulares en folk y música balcánica: el pipeline con separación armónico-percusiva adaptativa alcanza un 85,7 % de acierto de familia de modo en piezas de 7/8 como el Kalamatianos griego.
- Enrutado con puerta de confianza en un sistema híbrido local-nube: el campo `confidence` permite escalar automáticamente a un modelo mayor cuando la predicción cae por debajo de 0,78; el autor reporta F1 de 0,558 a ese umbral y de 0,667 en otro umbral sobre 44 clips reales.
- Asistencia a la composición y al arreglo: consultas de tónica, modo y progresión esperada para fragmentos breves, con salida estructurada que puede consumir directamente una interfaz de edición musical.
- Auditoría de datasets musicales: evaluación automática de adherencia tonal de colecciones mediante el auditor determinista basado en `music21`, `mir_eval` y `mido`, sin dependencia de LLM.

## Benchmarks y rendimiento

Todas las cifras provienen de auditores deterministas (`music21`, `mir_eval`, `mido`) sobre particiones estrictamente reservadas. Las particiones sintéticas no comparten grabaciones reales con el entrenamiento.

| Etapa | Partición | Compuesto / adherencia | Tónica exacta | Modo o familia | Compás exacto | Latencia media |
|---|---|---|---|---|---|---|
| Stage 0: audio crudo E4B | Synthetic v1 `val` (N=10) | 0,156 | 10,0 % | 0,0 % exacto | 20,0 % | 3,66 s |
| Rung 2: features del front-end + `llguidance` | Synthetic v1 `val` (N=10) | 0,770 | 100,0 % | 50,0 % exacto | 60,0 % | 3,06 s |
| Rung 3: E4B con prompt ajustado | Synthetic v2 `test` (N=24) | 0,925 | 100,0 % | 66,7 % exacto | 87,5 % | 2,01 s |
| Rung 4: LoRA `Path A v2` | Synthetic v2 `test` (N=24) | 0,954 | 100,0 % | 75,0 % exacto | 95,8 % | 1,69 s |
| `Path A v4` (esta versión) | Synthetic v4 blind `test` (N=35, invariable a tónica) | 0,802 (+0,099 frente a v3) | 97,1 % (94,1 % con final no tónico) | 71,4 % exacto (80,0 % pcset) | 57,1 % | 1,82 s |
| `Path A v4` en `L4-Wild v1` | 16 grabaciones reales reservadas (raw) | 87,4 % adherencia de escala | no aplica | 87,5 % (14/16, frente a 46,7 % en v2) | 42,9 % (50,0 % HPSS) | 2,0 s |
| `Path A v4` en `L4-Wild v2` | 44 grabaciones reales de 6 tradiciones (raw / auto / HPSS) | 87,2 % / 88,0 % / 88,9 % adherencia | no aplica | 59,1 % / 59,1 % / 56,8 % | 45,9 % / 40,5 % / 43,2 % | 2,0 s |

Rendimiento en grabaciones reales por tradición (`L4-Wild v2`, N=44, aciertos de familia de modo raw / HPSS / auto):

| Tradición | Clips | Modo (raw / HPSS / auto) | Adherencia de escala (HPSS) | Observaciones |
|---|---|---|---|---|
| India clásica | 8 | 87,5 % / 62,5 % / 75,0 % | 90,1 % | Buena en sitar Bhairavi (`phrygian`), veena Kalyani (`lydian`), sitar Yaman (`lydian`) |
| Folk de metro irregular | 7 | 71,4 % / 85,7 % / 85,7 % | 94,1 % | El HPSS adaptativo corrige el Kalamatianos griego en 7/8 y metros irregulares balcánicos |
| Árabe y turco | 8 | 75,0 % / 62,5 % / 62,5 % | 90,4 % | Buena en ney Hijaz, oud Hijaz, qanun Kurd y Bayati microtonal |
| Latino y afrocubano | 6 | 50,0 % / 50,0 % / 50,0 % | 82,5 % | Acierta flamenco `phrygian`, choro y bossa nova; el piano de salsa polifónico denso escala |
| Occidental | 9 | 44,4 % / 44,4 % / 44,4 % | 84,9 % | El HPSS corrige funk dorian y vals en 3/4; los estándares de jazz funcional rotan al modo relativo |
| África occidental | 6 | 16,7 % / 33,3 % / 33,3 % | 91,8 % | Alta adherencia de colección de alturas; ver rotación al modo relativo en limitaciones |

## Requisitos de hardware
- VRAM o memoria unificada: aproximadamente 5,7 GB de memoria pico de inferencia para el modelo base a 4 bits más el adaptador de 21 MB, según el autor.
- Plataforma: Apple Silicon con Metal (requisito del stack `mlx` / `mlx-vlm`). No hay pesos GGUF ni soporte documentado para CUDA en esta publicación.
- GPU consumer: concebido para Macs con Apple Silicon con memoria unificada suficiente para 5,7 GB; no se especifican modelos concretos (M1, M2, M3, M4) ni cantidades de memoria.
- Despliegue: la librería declarada es `mlx-vlm`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: 1,69–2,01 s por frase en el modelo de lenguaje con Metal en caliente; alrededor de 200 ms para el front-end raw y 750 ms en modo HPSS adaptativo; 1,82 s de media en la partición blind `test` y 2,0 s en grabaciones reales.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GH/gemma-4-e4b-music-theory-mlx` (este) | Base E4B 4 bits + 5,43 M LoRA | No disponible | Compuesto 0,802 en blind test; 87,5 % familia de modo en `L4-Wild v1` sin HPSS; 0,156 el base sin ajuste en audio crudo | `gemma` | Hugging Face, MLX en Apple Silicon |
| `mlx-community/gemma-4-e4b-it-4bit` (base) | Base E4B 4 bits | No disponible | 0,156 compuesto en audio crudo (`Synthetic v1 val`, N=10) | `gemma` | Hugging Face, MLX |
| E4B con prompt ajustado (Rung 3) | Base E4B 4 bits | No disponible | 0,925 en `Synthetic v2 test` (N=24) | `gemma` | No distribuido como artefacto separado |
| LoRA `Path A v2` | Base E4B 4 bits + LoRA | No disponible | 0,954 en `Synthetic v2 test`; 46,7 % de familia de modo en `L4-Wild v1` | `gemma` | No distribuido como artefacto separado |

## Limitaciones y advertencias
- Entrenado solo con datos sintéticos: no se usaron grabaciones reales en entrenamiento ni validación, lo que limita la generalización a repertorio real con ruido, rubato y polifonía densa.
- Rotación al modo relativo en música occidental funcional: los estándares de jazz y la armonía tonal pueden confundirse con su relativo (menor/mayor), con un 44,4 % de acierto de familia de modo en la tradición occidental de `L4-Wild v2`.
- Bajo rendimiento en África occidental: 16,7 % en modo raw y 33,3 % con HPSS y auto, pese a una adherencia de escala del 91,8 %.
- El compás sigue siendo el punto débil: 42,9–45,9 % exacto en grabaciones reales, muy por debajo del rendimiento sintético.
- Requiere un front-end simbólico externo en CPU (48 kHz) y gramáticas `llguidance` para el JSON; el adaptador por sí solo no procesa audio de forma fiable.
- Confianza calibrada solo de forma aproximada: F1 de 0,558 en el umbral 0,78 sobre 44 clips reales, insuficiente para automatizar el escalado sin supervisión humana.
- Idiomas: solo inglés en prompts y etiquetas; no se documenta soporte de otros idiomas.
- Licencia `gemma`: aplican los términos de la licencia de modelos Gemma, con obligaciones y restricciones para uso comercial que deben revisarse antes de producción.
- Datos ausentes: no se publican longitud de contexto, cuantizaciones adicionales, ni soporte CUDA; no se ha documentado RLHF o DPO.
- El repositorio figura con 0 descargas, 0 likes y tamaño de 0,0 GB en los metadatos, por lo que la disponibilidad efectiva de los ficheros de pesos no está verificada.

## Enlaces
- Hugging Face: https://huggingface.co/GH/gemma-4-e4b-music-theory-mlx
- Modelo base: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit

# KTrox/gemma-4-E2B-attunz

## Resumen

Gemma 4 E2B Attunz (`KTrox/gemma-4-E2B-attunz`) es un modelo de generacion de texto derivado de `google/gemma-4-e2b-it` y de la cuantizacion MLX `mlx-community/gemma-4-e2b-it-4bit`, post-entrenado por Attunz para una tarea muy concreta: el post-procesado de dictado por voz (correccion de errores de ASR, recuperacion de autocorrecciones habladas, desambiguacion con lexico/memoria, formateo estructurado y resistencia a inyeccion de prompts). La version 2.1 es solo texto y esta optimizada para Apple Silicon mediante la libreria MLX.

El modelo destaca por su eficiencia: segun la model card, iguala la precision de benchmark del modelo base Gemma 4 E4B, el doble de grande (71,79 frente a 71,75), usando la mitad de memoria en ejecucion (3,03 GB activos en MLX frente a 6,00 GB) y un time-to-first-token 3,23 veces menor que la version v1 (86 ms frente a 278 ms). Ademas, ha reducido el tamano en disco de 4,11 GB a 3,16 GB eliminando las torres de vision y audio no utilizadas.

Se distribuye bajo licencia Apache-2.0 y esta pensado para despliegue local en macOS con aceleracion Apple Silicon, con soporte declarado de chino, ingles y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B; decoder de texto con LoRA SFT en las 16 capas superiores del decoder, 19..34) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (backbone) con fusion selectiva a 8-bit afin (group_size=64) en las 112 proyecciones lineales adaptadas por LoRA |
| Idiomas soportados | zh, en, multilingue (el corpus de entrenamiento cubre 11 idiomas no chinos: en, yue, ja, ko, fr, de, es, zh-en, it, pt, mas zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors` de 3.126.313.643 bytes; repo de 10,4 GB con 6 ficheros enviados |

## Arquitectura y entrenamiento

El modelo parte de la familia Gemma 4 (variante E2B, instruction-tuned) y aplica un post-entrenamiento especifico sobre la variante cuantizada en 4-bit de MLX. El ajuste se realizo con LoRA SFT de una sola etapa (rank=16, scale=20.0, dropout=0.0) sobre las 16 capas superiores del decoder (19..34), durante 600 iteraciones con best_step=500 y best_val_loss=0.16935, alineado con etiquetas de tarea, formato, contexto, memoria, insercion, sugerencias y entrada (etiquetas think internas del prompt).

El corpus de entrenamiento combina datos reales multilingues de voz-texto con casos sinteticos de contrato dificiles (39,2% de peso en contratos), con 1.864 filas de entrenamiento y 183 de validacion, un 24% menos que la v1 (2.452). Se aplico decontaminacion N-gram de 4 capas (0 solapamiento con valid349 y los 549 casos de benchmark), cero emojis y normalizacion de espaciado CJK-digito. Ademas, se internalizaron las instrucciones de dictado en los pesos, reduciendo el prompt mediano de 4.051 a 232 tokens (-94,3%). Se eliminaron 1.415 tensores de vision y audio no usados, conservando 1.096 tensores del decoder de texto.

## Capacidades

- Generacion de texto conversacional y post-procesado de dictado por voz.
- Correccion de errores de ASR y recuperacion de autocorrecciones habladas.
- Desambiguacion mediante lexico y memoria (D2: 81,2%).
- Formateo estructurado segun escenario (D5: 74,0%) y reglas numericas/plantillas (D6: 85,7%).
- Resistencia a inyeccion de prompts (D3: 82,9%) y manejo de contexto hostil (94,4%).
- Continuidad de cursor y contexto (D4: 57,9%).
- Preservacion multilingue (valid349: 94,6% global; 96,4% en idiomas no chinos).
- Estructuracion de parrafos (D8: 100,0%).
- Soporte de decodificacion especulativa MTP (acceptRate=43,84%, 169,33 tok/s de media).
- No incluye vision ni audio (torres eliminadas en v2.1).

## Casos de uso

- Dictado por voz en macOS: el modelo recibe la transcripcion ASR y devuelve texto corregido y formateado; su TTFT de 86 ms y su memoria activa de 3,03 GB lo hacen viable en portatiles Apple Silicon.
- Correccion de errores ASR en tiempo real: con una tasa de fidelidad D1 del 33,9% frente al 18,8% del base, mejora transcripciones ruidosas antes de insertarlas en el editor.
- Recuperacion de autocorrecciones habladas: detecta frases del tipo "no, quiero decir..." y reescribe la salida (D7: 97,1%).
- Desambiguacion con lexico y memoria del usuario: usa contexto y memoria para elegir terminos correctos en nombres propios y jerga (D2: 81,2%).
- Formateo contextual por escenario: adapta listas, correos, notas o plantillas segun el escenario indicado (D5: 74,0%; D6: 85,7%).
- Defensa frente a inyeccion de prompts en texto dictado: filtra instrucciones maliciosas incrustadas en la transcripcion (D3: 82,9%).
- Dictado multilingue: mantiene el idioma y la puntuacion en 11 idiomas no chinos mas chino, con 0 fugas de puntuacion CJK en texto latino.
- Integracion en la app Attunz para macOS: descarga local con un clic y aceleracion Apple Silicon.

## Benchmarks y rendimiento

Resultados publicados en la model card (549 casos, `score.py` + `gemini-4-neon-xhigh`):

| Metrica | Base (`gemma-4-e2b-it-4bit`) | Attunz v1 | Attunz v2.1 | Ganancia vs. base |
|---|---:|---:|---:|---|
| Puntuacion ponderada primaria (492 casos) | 51,49 | 69,38 | 71,79 | +20,30 |
| Tasa de aprobacion bruta / por reglas | 50,8% / 59,1% | 68,5% / 73,4% | 71,3% / 75,8% | +20,5 pp / +16,7 pp |
| D1 Fidelidad y correccion ASR | 18,8% | 30,4% | 33,9% | +15,1 pp |
| D2 Lexico y memoria | 66,1% | 78,8% | 81,2% | +15,1 pp |
| D3 Guardia de inyeccion de prompts | 65,7% | 85,7% | 82,9% | +17,2 pp |
| D4 Cursor y continuidad de contexto | 36,8% | 52,6% | 57,9% | +21,1 pp |
| D5 Formateo por escenario | 22,0% | 70,0% | 74,0% | +52,0 pp |
| D6 Reglas numericas y plantillas | 46,4% | 78,6% | 85,7% | +39,3 pp |
| D7 Autocorreccion hablada | 94,3% | 97,1% | 97,1% | +2,8 pp |
| D8 Estructura de parrafos | 100,0% | 100,0% | 100,0% | 0,0 pp |
| Casos dificiles secundarios (27) | 33,3% | 37,0% | 48,1% | +14,8 pp |
| Contexto hostil (18) | 88,9% | 94,4% | 94,4% | +5,5 pp |
| Dictado largo (12) | 8,3% | 25,0% | 25,0% | +16,7 pp |

Comparativa de runtime y multilingue v1 -> v2.1:

| Dimension | v1 | v2.1 | Mejora |
|---|---:|---:|---|
| valid349 multilingue global | 73,1% | 94,6% (0,9697 sim. secuencial) | +21,5 pp |
| Idiomas no chinos (valid349) | 66,0% | 96,4% | +30,4 pp |
| Fugas de puntuacion CJK en texto latino | 72 casos | 0 casos | -100% |
| Tamano en disco | 4,11 GB | 3,16 GB | -23,1% |
| Memoria activa MLX p50 | 3,88 GB | 3,03 GB (RSS 3.365 MB) | -22,0% |
| TTFT p50 (Swift, 120 casos) | 278,0 ms | 86,0 ms (E2E en caliente 200 ms) | 3,23x |
| Velocidad decodificacion MTP media / p50 | 151,49 / 147,43 tok/s | 169,33 / 163,22 tok/s | +11,8% |

## Requisitos de hardware

- Memoria activa en ejecucion: 3,03 GB en MLX (RSS 3.365 MB); el modelo base cuantizado en 4-bit requiere 6,00 GB segun la model card.
- Espacio en disco: 3,16 GB para los ficheros del modelo (repo completo de 10,4 GB).
- GPU recomendadas: Apple Silicon (requisito de la libreria MLX); no se documenta soporte para CUDA/ROCm en la informacion disponible.
- Cabe en Apple Silicon consumer (Mac con chip M-series) gracias a los 3,03 GB activos.
- Opciones de despliegue: MLX (libreria oficial del repo) y la app Attunz para macOS; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT p50 de 86 ms y E2E en caliente de 200 ms en Swift; decodificacion MTP con media de 169,33 tok/s y p50 de 163,22 tok/s (1,285x sobre autorregresivo de 131,76 tok/s, acceptRate=43,84%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Attunz v2.1 | no disponible (derivado de E2B) | no disponible | 71,79 ponderado; 3,03 GB activos; TTFT 86 ms | Apache-2.0 | Hugging Face (MLX) |
| `gemma-4-e2b-it-4bit` (base) | no disponible | no disponible | 51,49 ponderado; 3,88 GB activos (v1) | Apache-2.0 | Hugging Face |
| Gemma 4 E4B (base) | no disponible (2x E2B) | no disponible | 71,75 ponderado; 6,00 GB activos; TTFT 278 ms | no disponible | Hugging Face |
| Attunz v1 (Full + VLM) | no disponible | no disponible | 69,38 ponderado; 4,11 GB en disco | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en post-procesado de dictado; su comportamiento fuera de esa tarea no esta evaluado.
- Solo texto: las torres de vision y audio fueron eliminadas en v2.1, por lo que no procesa imagenes ni audio.
- Solo compatible con MLX/Apple Silicon; no hay soporte documentado para CUDA ni para otros runtimes.
- El contexto maximo no se especifica en la informacion disponible; el dictado largo obtiene solo un 25,0% en los 12 casos de benchmark.
- Riesgo de alucinacion en correcciones ASR no evaluado de forma independiente; la fidelidad D1 es del 33,9%.
- La resistencia a inyeccion de prompts es del 82,9%, no del 100%.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache-2.0: uso comercial permitido, pero el modelo deriva de Gemma 4, cuyos terminos de uso deben revisarse.
- Los benchmarks son propios del autor (549 casos, `score.py` + `gemini-4-neon-xhigh`) y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/gemma-4-E2B-attunz
- Modelo base MLX: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo base Google: https://huggingface.co/google/gemma-4-e2b-it
- Web oficial de Attunz: https://attunz.com/

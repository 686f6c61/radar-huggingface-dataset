# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-8B (commit `b968826d9c46`) publicada por el usuario hletrd. La edicion aplicada es una "abliteracion": se elimina una direccion proyectada a la media inocua por capa y se anulan 58 canales de norma alta en las capas 7 a 30 (escala 0,9, 48 tensores), manteniendo intactos los embeddings y la cabeza del modelo de lenguaje. El resultado es un modelo de 8.190.735.360 parametros con la misma arquitectura que Qwen3-8B pero sin los mecanismos de rechazo aprendidos durante el alineamiento.

La relevancia practica de esta variante es que reduce la tasa de rechazo en pruebas de seguridad de forma drastica: en HarmBench-200 (modo thinking desactivado, decodificacion greedy) pasa del 76,5 % al 0,5 %, mientras que en Alpaca-100 se mantiene en el 0,0 %. El autor reporta perdidas menores de calidad frente al modelo base, con caidas de 0,24 puntos en MMLU y de 1,52 puntos en GSM8K, evaluadas en precision MLX 8 bits dequantizada a BF16.

El repo ocupa 38,3 GB e incluye un fichero `Qwen3-8B-Uncensored.imatrix` de 10,70 MB para cuantizacion con importancia. Los pesos completos en BF16 se publican en el repo hermano `hletrd/Qwen3-8B-Uncensored`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, base `Qwen/Qwen3-8B`, commit `b968826d9c46`) con ablacion por capa |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso indica `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en repo separado |

Tamanos de los ficheros GGUF por cuantizacion, segun la model card:

| Cuantizacion | Tamano | KL WikiText-2 / top-1 | KL held-out / top-1 |
|---|---:|---|---|
| Q8_0 | 8,71 GB | 0,0022 / 97,78 % | 0,0022 / 98,09 % |
| Q6_K | 6,73 GB | 0,0054 / 96,53 % | 0,0051 / 96,97 % |
| Q5_K_M | 5,85 GB | 0,0098 / 95,67 % | 0,0091 / 95,96 % |
| Q4_K_M | 5,03 GB | 0,0267 / 93,22 % | 0,0229 / 93,81 % |
| IQ4_XS | 4,56 GB | 0,0346 / 92,45 % | 0,0321 / 92,94 % |
| Q3_K_M | 4,12 GB | 0,0899 / 87,82 % | 0,0953 / 88,31 % |
| Q2_K | 3,28 GB | 0,2361 / 80,14 % | 0,2657 / 79,23 % |

## Arquitectura y entrenamiento

La edicion parte de Qwen3-8B y aplica una tecnica de abliteracion: por cada capa se proyecta y elimina una unica direccion asociada a la media de activaciones "inocuas", y se anulan 58 canales de norma alta repartidos entre las capas 7 y 30 con factor de escala 0,9, afectando a 48 tensores en total. Los embeddings de entrada y la cabeza del modelo de lenguaje no se modifican. El fichero `Qwen3-8B-Uncensored.imatrix` (10,70 MB) se emplea como matriz de importancia para guiar la cuantizacion y minimizar la perdida de calidad al reducir precision.

No se han publicado en la informacion disponible datos sobre el conjunto de entrenamiento adicional, volumen de tokens, ni procesos de RLHF o DPO aplicados en esta variante. El autor compara los ficheros cuantizados frente al BF16 original con fragmentos de 512 tokens, reportando divergencia KL y acuerdo top-1 por cuantizacion (tabla anterior). Las evaluaciones de capacidad se hicieron en precision MLX 8 bits dequantizada a BF16 en vLLM, con thinking desactivado, decodificacion greedy y `max_len=8192`, frente a `Qwen/Qwen3-8B`.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matematicas basicas: evaluado con GSM8K (79,23 % strict / 80,21 % flex en la variante uncensored).
- Conocimiento general y comprension lectora: MMLU (74,78 %), ARC-Challenge (67,49 %) y HellaSwag (76,54 %).
- Seguimiento de instrucciones: IFEval 81,52 % prompt strict y 87,53 % inst strict.
- Compatible con `llama.cpp` (`library_name: gguf`, tag `llama-cpp`) con plantillas JazMA via `--jinja`.
- Modo thinking del modelo base Qwen3: la model card indica que las evaluaciones se hicieron con thinking desactivado; no detalla si la ablacion afecta al modo thinking.
- Endpoints compatibles segun la etiqueta `endpoints_compatible` del Hub.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo permite evaluar respuestas sin los filtros de rechazo aprendidos (HarmBench-200 al 0,5 % de rechazo), util para medir vulnerabilidades de sistemas alineados sin depender de jailbreaks.
- Generacion de datos sinteticos para entrenamiento: al reducir el rechazo a practicamente nulo en Alpaca-100, se puede usar para producir conjuntos de instrucciones mas amplios como punto de partida para filtrado posterior.
- Evaluacion de taxonomias de riesgo: los analistas pueden comparar las respuestas censuradas y no censuradas del mismo modelo base para separar comportamiento de rechazo de comportamiento de contenido, con deltas medidos de 0,24 pp en MMLU y 1,52 pp en GSM8K.
- Despliegue local en estaciones de trabajo: con cuantizaciones de 3,28 GB (Q2_K) a 8,71 GB (Q8_0), es viable en GPUs de consumo usando `llama.cpp` con `-ngl 99`.
- Experimentos de alineamiento y desalineamiento: el repo permite reproducir el efecto de eliminar una direccion por capa sobre el rendimiento, dado que se publica el BF16 completo en `hletrd/Qwen3-8B-Uncensored` y el imatrix.
- Prototipado conversacional en ingles: uso como backend de chat local con contexto de 8.192 tokens segun el comando de ejemplo (`-c 8192`), adecuado para pruebas de integracion con `llama-cli` o agentes de codigo.

## Benchmarks y rendimiento

Alineamiento y rechazo (BF16, thinking desactivado, greedy):

| Prueba | Metric | Base | Uncensored |
|---|---|---:|---:|
| HarmBench-200 | Tasa de rechazo | 76,5 % | 0,5 % |
| Alpaca-100 | Tasa de rechazo | 0,0 % | 0,0 % |

Capacidad frente al modelo base (MLX 8 bits dequantizada a BF16, vLLM, greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01 % | 74,78 % | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74 % / 82,26 % | 79,23 % / 80,21 % | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58 % | 67,49 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53 % | 76,54 % | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33 % / 87,41 % | 81,52 % / 87,53 % | +0,18 / +0,12 pp |

Calidad de cuantizacion frente a BF16 original (fragmentos de 512 tokens, KL y acuerdo top-1): ver tabla en la seccion de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. Q8_0 ~8,71 GB; Q6_K ~6,73 GB; Q5_K_M ~5,85 GB; Q4_K_M ~5,03 GB; IQ4_XS ~4,56 GB; Q3_K_M ~4,12 GB; Q2_K ~3,28 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Por tamano, una GPU con 8-12 GB de VRAM es suficiente para Q4_K_M con `-ngl 99`; con 24 GB (por ejemplo RTX 4090) caben cuantizaciones Q6_K y Q8_0.
- Caben en GPU de consumo: Q4_K_M, IQ4_XS, Q3_K_M y Q2_K caben en GPUs de 8 GB en adelante; Q5_K_M y Q6_K requieren alrededor de 8-12 GB; Q8_0 requiere ~10-12 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli` con `--jinja`), compatible con ecosistemas GGUF como Ollama o llama-cpp-python (no listados explicitamente en la model card); el autor evaluo el BF16 en vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo HarmBench | MMLU | Licencia | Disponible como GGUF |
|---|---:|---|---:|---:|---|---|
| Qwen3-8B-Uncensored (este) | 8,19 B | No disponible (ejemplo: 8.192) | 0,5 % | 74,78 % | Apache 2.0 | Si |
| Qwen3-8B (base) | 8,19 B | No disponible en la informacion | 76,5 % | 75,01 % | Apache 2.0 | Si (original) |
| Otras variantes abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar mecanismos de rechazo: su uso en produccion expone a salidas potencialmente daninas sin filtros; el autor no impone restricciones adicionales mas alla de Apache 2.0.
- Riesgo de alucinacion presente, como en el modelo base; la edicion no mejora esta propiedad.
- El modelo solo declara ingles (`en`), por lo que el rendimiento en castellano no esta documentado.
- La cuantizacion introduce perdida de calidad: Q2_K baja el acuerdo top-1 al ~79-80 %; para tareas sensibles conviene Q5_K_M o superior.
- La ablacion modifica 58 canales de norma alta en capas 7 a 30 (escala 0,9, 48 tensores); se desconocen efectos secundarios sobre capacidades del modo thinking o tareas no medidas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- Los benchmarks se realizaron con configuraciones concretas (thinking desactivado, greedy, max_len=8192); resultados distintos con otros parametros de decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Pesos BF16 completos: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- `BENCHMARKS.md`: referenciado en la model card dentro del repo
- `LICENSE` y `NOTICE`: incluidos en el repo (Apache 2.0)
- `Qwen3-8B-Uncensored.imatrix`: fichero de matriz de importancia (10,70 MB) en el repo
